

from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('room/', include('rooms.urls')),
    
    path('api/', include('api.urls')),
    
    path("__reload__/", include("django_browser_reload.urls")),
]
