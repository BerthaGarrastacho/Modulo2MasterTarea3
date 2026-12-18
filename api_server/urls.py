from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-view/', include('api_view.urls')),
    path('users/', include('users.urls')),
    path('games/', include('games.urls')),
    path('channels/', include('channels.urls')),
    path('twitch/', include('twitch.urls')),
]
