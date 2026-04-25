from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .gemini_client import extract_skills_from_text, analyze_career_path


class SkillExtractView(APIView):
    """Extract skills from profile text using Gemini."""

    def post(self, request):
        text = request.data.get('text', '')
        if not text:
            return Response(
                {'error': 'text field is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        skills = extract_skills_from_text(text)
        return Response({'skills': skills}, status=status.HTTP_200_OK)


class CareerAnalyzeView(APIView):
    """Analyze career trajectory from profile text."""

    def post(self, request):
        text = request.data.get('text', '')
        if not text:
            return Response(
                {'error': 'text field is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        analysis = analyze_career_path(text)
        return Response({'analysis': analysis}, status=status.HTTP_200_OK)
