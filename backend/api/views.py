import threading
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser

from .models import Profile, SearchQuery, Resume, ChatMessage
from .serializers import ProfileSerializer, SearchQuerySerializer, ResumeSerializer, ChatMessageSerializer
from ai_engine.search_service import search_google
from ai_engine.gemini_client import extract_skills_from_text, analyze_career_path, chat_search_response
from ai_engine.vector_store import semantic_search, add_to_collection


class ProfileListCreateView(generics.ListCreateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer


class ProfileDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer


class SearchProfilesView(APIView):
    def get(self, request):
        name = request.query_params.get('name', '').strip()
        company = request.query_params.get('company', '').strip()

        if not name:
            return Response({'error': 'Name is required'}, status=status.HTTP_400_BAD_REQUEST)

        query = f"{name} {company}".strip()
        sq = SearchQuery.objects.create(query=query, query_type='name_company')

        raw_results = search_google(query)

        all_results = []
        filtered_results = []

        for r in raw_results:
            result_item = {
                'title': f"{r.get('name', '')} - {r.get('title', '')}",
                'link': r.get('linkedin_url', ''),
            }
            all_results.append(result_item)

            # Build extracted_info for AI-curated results
            extracted = {
                'name': r.get('name', ''),
                'company': r.get('company', ''),
            }

            filtered_item = {
                'title': r.get('title', ''),
                'link': r.get('linkedin_url', ''),
                'extracted_info': extracted,
            }

            # Only include in filtered if name matches reasonably
            if name.lower() in r.get('name', '').lower() or r.get('name', '').lower() in name.lower():
                if not company or (company.lower() in r.get('company', '').lower() or r.get('company', '').lower() in company.lower()):
                    filtered_results.append(filtered_item)

            # Also enhance and save to DB/vector store asynchronously
            def save_profile(data):
                try:
                    profile_data = {
                        'name': data.get('name', ''),
                        'title': data.get('title', ''),
                        'company': data.get('company', ''),
                        'location': data.get('location', ''),
                        'linkedin_url': data.get('linkedin_url', ''),
                        'summary': data.get('summary', ''),
                        'source': data.get('source', 'search')
                    }
                    profile, created = Profile.objects.update_or_create(
                        linkedin_url=profile_data['linkedin_url'],
                        defaults=profile_data
                    )
                    vector_text = f"{profile_data['name']} {profile_data['title']} {profile_data['company']}"
                    add_to_collection(
                        profile.id,
                        vector_text,
                        {
                            'name': profile_data['name'],
                            'title': profile_data['title'],
                            'company': profile_data['company'],
                            'linkedin_url': profile_data['linkedin_url'],
                            'summary': profile_data['summary'],
                        },
                        collection_name='profiles'
                    )
                except Exception as e:
                    print(f"Save profile error: {e}")

            threading.Thread(target=save_profile, args=(r,)).start()

        sq.results_count = len(raw_results)
        sq.save()

        return Response({
            'query': query,
            'all_results': all_results,
            'filtered_results': filtered_results,
        })


class ChatSearchView(APIView):
    def post(self, request):
        message = request.data.get('message', '').strip()
        session_id = request.data.get('session_id', 'default')

        if not message:
            return Response({'error': 'Message is required'}, status=status.HTTP_400_BAD_REQUEST)

        ChatMessage.objects.create(role='user', content=message, session_id=session_id)

        # Get semantic context for better responses
        vector_results = semantic_search(message, collection_name='profiles', top_k=5)
        context_profiles = []
        metadatas = vector_results.get('metadatas', [[]])[0]
        for meta in metadatas:
            if meta:
                context_profiles.append(meta)

        # Generate AI response
        ai_response = chat_search_response(message, context_profiles)

        ChatMessage.objects.create(role='assistant', content=ai_response, session_id=session_id)

        # Also return matching profiles
        matching_profiles = []
        for meta in metadatas:
            if meta:
                matching_profiles.append({
                    'name': meta.get('name', ''),
                    'title': meta.get('title', ''),
                    'company': meta.get('company', ''),
                    'linkedin_url': meta.get('linkedin_url', ''),
                    'summary': meta.get('summary', '')
                })

        return Response({
            'message': ai_response,
            'profiles': matching_profiles
        })


class ResumeUploadView(generics.CreateAPIView):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer
    parser_classes = [MultiPartParser]

    def perform_create(self, serializer):
        instance = serializer.save()

        # Extract text (simple approach)
        try:
            if instance.file:
                content = instance.file.read().decode('utf-8', errors='ignore')
                instance.extracted_text = content[:5000]  # Limit length
                skills = extract_skills_from_text(instance.extracted_text)
                instance.skills = skills
                instance.save()

                # Add to vector store
                vector_text = f"Resume skills: {' '.join(skills)} {instance.extracted_text[:1000]}"
                add_to_collection(
                    instance.id,
                    vector_text,
                    {'type': 'resume', 'skills': ', '.join(skills)},
                    collection_name='resumes'
                )
        except Exception as e:
            print(f"Resume processing error: {e}")


class ResumeMatchView(APIView):
    def get(self, request, pk):
        resume = get_object_or_404(Resume, pk=pk)

        search_text = f"{' '.join(resume.skills)} {resume.extracted_text[:1000]}"
        vector_results = semantic_search(search_text, collection_name='profiles', top_k=10)

        matches = []
        metadatas = vector_results.get('metadatas', [[]])[0]
        distances = vector_results.get('distances', [[]])[0]

        for meta, dist in zip(metadatas, distances):
            if meta:
                matches.append({
                    'name': meta.get('name', ''),
                    'title': meta.get('title', ''),
                    'company': meta.get('company', ''),
                    'linkedin_url': meta.get('linkedin_url', ''),
                    'summary': meta.get('summary', ''),
                    'match_score': round((1 - float(dist)) * 100, 1) if dist else 75.0
                })

        return Response({
            'resume_id': pk,
            'skills': resume.skills,
            'matches': matches
        })


class ResumeTextMatchView(APIView):
    def post(self, request):
        resume_text = request.data.get('resume_text', '').strip()
        if not resume_text:
            return Response({'error': 'resume_text is required'}, status=status.HTTP_400_BAD_REQUEST)

        skills = extract_skills_from_text(resume_text)
        search_text = f"{' '.join(skills)} {resume_text[:1000]}"
        vector_results = semantic_search(search_text, collection_name='profiles', top_k=10)

        matches = []
        metadatas = vector_results.get('metadatas', [[]])[0]
        distances = vector_results.get('distances', [[]])[0]

        for meta, dist in zip(metadatas, distances):
            if meta:
                matches.append({
                    'name': meta.get('name', ''),
                    'title': meta.get('title', ''),
                    'company': meta.get('company', ''),
                    'linkedin_url': meta.get('linkedin_url', ''),
                    'summary': meta.get('summary', ''),
                    'match_score': round((1 - float(dist)) * 100, 1) if dist else 75.0
                })

        return Response({
            'skills': skills,
            'matches': matches
        })


class IndexView(APIView):
    def get(self, request):
        return Response({
            'message': 'Welcome to the TalentLens AI API',
            'endpoints': {
                'admin': '/admin/',
                'api': '/api/',
                'ai_engine': '/api/ai/',
                'insights': '/api/insights/',
            }
        })

