from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from twitch.services import TwitchService

class TwitchStatusAPIView(APIView):
    def get(self, request):
        try:
            result = TwitchService.check_connection()
        except Exception as e:
            return Response(
                {'connected': False, 'error': type(e).__name__},
                status=status.HTTP_502_BAD_GATEWAY,
            )
        return Response({'connected': True, **result}, status=status.HTTP_200_OK)


class StreamerAPIView(APIView):
    def get(self, request, login):
        try:
            streamer = TwitchService.get_streamer_info(login)
        except Exception as e:
            return Response(
                {
                    'message': 'No se pudo consultar la API de Twitch',
                    'error': str(e),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )

        if streamer is None:
            return Response(
                {'message': f'No existe un streamer con el login {login}'},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {'message': 'Streamer encontrado', 'streamer': streamer},
            status=status.HTTP_200_OK,
        )