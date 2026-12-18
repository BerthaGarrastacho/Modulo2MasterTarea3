from django.urls import path
from .views import ChannelsListaAPIView, ChannelsDetailsListaAPIView
urlpatterns = [
    path('', ChannelsListaAPIView.as_view(), name='channels_list'),
    path('<int:id>/', ChannelsDetailsListaAPIView.as_view(), name='channels_detail'),
]