from django.urls import path
from .views import UserListaAPIView, UserDetailAPIView, UserDetailGamesFavListAPIView

urlpatterns = [
    path('', UserListaAPIView.as_view(), name='users_list'),
    path('<int:pk>/', UserDetailAPIView.as_view(), name='users_detail'),
    path('<int:pk>/games/', UserDetailGamesFavListAPIView.as_view(), name='users_games'),
]