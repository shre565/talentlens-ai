from django.contrib import admin
from django.urls import path, include
from api.views import IndexView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('api/ai/', include('ai_engine.urls')),
    path('api/insights/', include('company_insights.urls')),
]

