from django.urls import path
from . import views

urlpatterns = [
    path('profiles/', views.ProfileListCreateView.as_view(), name='profile-list'),
    path('profiles/<int:pk>/', views.ProfileDetailView.as_view(), name='profile-detail'),
    path('search/', views.SearchProfilesView.as_view(), name='search-profiles'),
    path('chat/', views.ChatSearchView.as_view(), name='chat-search'),
    path('resumes/', views.ResumeUploadView.as_view(), name='resume-upload'),
    path('resumes/<int:pk>/match/', views.ResumeMatchView.as_view(), name='resume-match'),
    path('match-resume/', views.ResumeTextMatchView.as_view(), name='resume-text-match'),
]

