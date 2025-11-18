from django.urls import path
from . import views

app_name = 'analyzer'

urlpatterns = [
    path('', views.analyze_arff_view, name='analyze'),
    # API endpoints
    path('api/health/', views.health, name='health'),
    path('api/analyze/', views.analyze_arff_api, name='analyze_api'),
]
