from django.urls import path
from . import views

urlpatterns = [
    path('skills-extract/', views.SkillExtractView.as_view(), name='skills-extract'),
    path('career-analyze/', views.CareerAnalyzeView.as_view(), name='career-analyze'),
]
