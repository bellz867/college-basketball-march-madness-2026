from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'), # The visual frontend
    path('api/sync-espn/', views.sync_espn_data, name='sync_espn'), # The backend API
]