from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This routes any blank URL or /api/ requests directly to your engine app
    path('', include('engine.urls')), 
]