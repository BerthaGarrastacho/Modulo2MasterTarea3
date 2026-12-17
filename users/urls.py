from django.urls import path
from .views import UserListaAPIView, UserDetailAPIView

urlpatterns = [
    path('', UserListaAPIView.as_view(), name='users_list'),
    path('<int:pk>/', UserDetailAPIView.as_view(), name='users_detail'),

# no usar - modelo viejo
    # path('', users_view, name='users_view'),
    # path('create/', user_post, name='user_post'),

    # path('query-params/', api_view_query_params, name='api_view_query-params'),
    # path('path-params/<str:name>/', api_view_path_params, name='api_view_path_params-params'),
    # path('delete/', api_view_echo_delete, name='api_view_echo_post-api_view_echo_delete'),
]