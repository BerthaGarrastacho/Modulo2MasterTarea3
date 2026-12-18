from django.contrib import admin
from django.urls import include, path
from api_server.views import home, docs

urlpatterns = [
    path('', home, name='home'),
    path('docs/', docs, name='docs'),
    path('admin/', admin.site.urls),
    path('api-view/', include('api_view.urls')),
    path('users/', include('users.urls')),
    path('games/', include('games.urls')),
    path('channels/', include('channels.urls')),
    path('twitch/', include('twitch.urls')),
]
