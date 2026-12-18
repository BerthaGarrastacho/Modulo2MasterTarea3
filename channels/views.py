import json

from django.http import JsonResponse
from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from channels.services import ChannelService
from .serializer import ChannelsSerializer

class ChannelsListaAPIView(APIView):
    def get(self, request):
            channels = ChannelService.get_all_channels()
            data = ChannelsSerializer(channels, many=True).data
            return Response(data, status=status.HTTP_200_OK)

class ChannelsDetailsListaAPIView(APIView):
    def get(self, request, id):
        channel = ChannelService.get_channel_by_id(id)
        if channel is None:
            return Response(
                {
                    'message': f'No existe un canal con id {id}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'Juego encontrado',
                'channel': ChannelsSerializer(channel).data
            },
            status=status.HTTP_200_OK,
        )
