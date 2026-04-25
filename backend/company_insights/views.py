from rest_framework.views import APIView
from rest_framework.response import Response
from api.models import Profile


class CompanyDashboardView(APIView):
    """Return aggregate stats for all companies or a specific company."""

    def get(self, request):
        company = request.query_params.get('company', '').strip()

        if company:
            profiles = Profile.objects.filter(company__icontains=company)
        else:
            profiles = Profile.objects.all()

        total_profiles = profiles.count()

        # If no profiles yet, return empty structure the frontend expects
        if total_profiles == 0:
            return Response({
                'total_profiles': 0,
                'companies': [],
                'skills': []
            })

        # Aggregate by company
        company_map = {}
        all_skill_counts = {}
        experience_sum = 0

        for p in profiles:
            comp_name = p.company or 'Unknown'
            if comp_name not in company_map:
                company_map[comp_name] = {
                    'name': comp_name,
                    'count': 0,
                    'skills': {}
                }
            company_map[comp_name]['count'] += 1

            for skill in p.skills or []:
                company_map[comp_name]['skills'][skill] = company_map[comp_name]['skills'].get(skill, 0) + 1
                all_skill_counts[skill] = all_skill_counts.get(skill, 0) + 1

            experience_sum += p.experience_years or 0

        companies = sorted(
            [
                {
                    'name': v['name'],
                    'count': v['count'],
                    'skills': sorted(v['skills'].items(), key=lambda x: x[1], reverse=True)[:5]
                }
                for v in company_map.values()
            ],
            key=lambda x: x['count'],
            reverse=True
        )[:15]

        skills = sorted(
            [{'name': s, 'count': c} for s, c in all_skill_counts.items()],
            key=lambda x: x['count'],
            reverse=True
        )[:10]

        return Response({
            'total_profiles': total_profiles,
            'avg_experience_years': round(experience_sum / total_profiles, 1) if total_profiles else 0,
            'companies': companies,
            'skills': skills
        })
