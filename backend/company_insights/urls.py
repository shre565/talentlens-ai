from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.CompanyDashboardView.as_view(), name='company-dashboard'),
]

