from django.urls import path
from .views import TwitchStatusAPIView, StreamerAPIView, UserDetailChannelsInfoAPIView, UserDetailChannelsOnliveInfoAPIView, UserDetailGamesStreamsOnliveInfoAPIView, UserDetailGamesbyGenreStreamsOnliveInfoAPIView

urlpatterns = [
    path('status/', TwitchStatusAPIView.as_view(), name='twitch_status'),
    path('streamers/<str:login>/', StreamerAPIView.as_view(), name='twitch_streamer'),
    path('users/<int:pk>/channels/info/', UserDetailChannelsInfoAPIView.as_view(), name='twitch_user_channels_info'),
    path('users/<int:pk>/channels/onlive/', UserDetailChannelsOnliveInfoAPIView.as_view(), name='twitch_user_channels_onlive'),
    path('users/<int:pk>/games-fav/onlive/', UserDetailGamesStreamsOnliveInfoAPIView.as_view(), name='twitch_user_games_onlive'),
    path('streams/<str:genre>/onlive/', UserDetailGamesbyGenreStreamsOnliveInfoAPIView.as_view(), name='twitch_streams_by_genre_onlive'),
    ]