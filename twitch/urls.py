from django.urls import path
from .views import TwitchStatusAPIView, StreamerAPIView

urlpatterns = [
    path('status/', TwitchStatusAPIView.as_view(), name='twitch_status'),
    path('streamers/<str:login>/', StreamerAPIView.as_view(), name='twitch_streamer'),
]