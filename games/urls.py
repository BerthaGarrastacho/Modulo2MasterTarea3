from django.urls import path
from .views import GamesListaAPIView, GenresAPIView, GamesByGenreAPIView

urlpatterns = [
    path('', GamesListaAPIView.as_view(), name='games_list'),
    path('genres/', GenresAPIView.as_view(), name='genres_list'),
    path('genres/<str:genre>/', GamesByGenreAPIView.as_view(), name='games_by_genre'),
]