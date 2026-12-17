from django.urls import path
from .views import GamesListaAPIView, GenresAPIView, GamesByGenreAPIView, GamesDetailsListaAPIView

urlpatterns = [
    path('', GamesListaAPIView.as_view(), name='games_list'),
    path('<int:id>/', GamesDetailsListaAPIView.as_view(), name='game_detail'),
    path('genres/', GenresAPIView.as_view(), name='genres_list'),
    path('genres/<str:genre>/', GamesByGenreAPIView.as_view(), name='games_by_genre'),
]