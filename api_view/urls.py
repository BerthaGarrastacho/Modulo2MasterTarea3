from django.urls import path
from .views import (
    api_view_hello_world,
    api_view_body_echo,
    api_view_query_params,
    api_view_path_params,
    api_view_echo_post,
    api_view_echo_delete
)

urlpatterns = [
    path('', api_view_hello_world, name='api_view_hello_world'),
    path('echo/', api_view_body_echo, name='api_view_body_echo'),
    path('query-params/', api_view_query_params, name='api_view_query-params'),
    path('path-params/<str:name>/', api_view_path_params, name='api_view_path_params-params'),
    path('post-echo/', api_view_echo_post, name='api_view_echo_post-params'),
    path('delete/', api_view_echo_delete, name='api_view_echo_post-api_view_echo_delete'),
]