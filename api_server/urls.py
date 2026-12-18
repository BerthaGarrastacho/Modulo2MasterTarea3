from django.contrib import admin
from django.urls import include, path
from api_view.home import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api-view/', include('api_view.urls')),
    path('users/', include('users.urls')),
    path('games/', include('games.urls')),
    path('channels/', include('channels.urls')),
    path('twitch/', include('twitch.urls')),
]
