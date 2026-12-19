from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from twitch.services import TwitchService
from users.service import UserService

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

class UserDetailChannelsInfoAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response({'message': f'No existe un usuario con id {pk}'},
                            status=status.HTTP_404_NOT_FOUND)

        channels = user['favorite_channels']
        if not channels:
            return Response({'name': user['name'], 'channels': [], 'not_found': []},
                            status=status.HTTP_200_OK)

        logins = list(dict.fromkeys(c['name'].strip().lower() for c in channels))
        try:
            found = TwitchService.get_streamers_info(logins)
        except Exception:
            return Response({'message': 'No se pudo consultar la API de Twitch'},
                            status=status.HTTP_502_BAD_GATEWAY)

        found_logins = {s['login'] for s in found}
        return Response({
            'User': user['name'],
            'Favorite channels Information': found,
            'not_found': [l for l in logins if l not in found_logins],
        }, status=status.HTTP_200_OK)

class UserDetailChannelsOnviveInfoAPIView(APIView):
    def get(self, request, pk):