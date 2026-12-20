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

class UserDetailChannelsOnliveInfoAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response({'message': f'No existe un usuario con id {pk}'},
                            status=status.HTTP_404_NOT_FOUND)

        channels = user['favorite_channels']
        if not channels:
            return Response({'user': user['name'], 'live': [], 'offline': []},
                            status=status.HTTP_200_OK)

        logins = list(dict.fromkeys(c['name'].strip().lower() for c in channels))
        try:
            live = TwitchService.get_live_channels(logins)
        except Exception:
            return Response({'message': 'No se pudo consultar la API de Twitch'},
                            status=status.HTTP_502_BAD_GATEWAY)

        live_logins = {s['login'] for s in live}
        return Response({
            'user': user['name'],
            'total_live': len(live),
            'live': live,
            'offline': [l for l in logins if l not in live_logins],
        }, status=status.HTTP_200_OK)

class UserDetailGamesStreamsOnliveInfoAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response({'message': f'No existe un usuario con id {pk}'},
                            status=status.HTTP_404_NOT_FOUND)

        games = user['favorite_games']
        if not games:
            return Response({'user': user['name'], 'favorite_games': []},
                            status=status.HTTP_200_OK)

        game_ids_map = {}
        not_found = []

        for game in games:
            try:
                game_id = TwitchService.search_game(game['name'])
                if game_id:
                    game_ids_map[game_id] = game['name']
                else:
                    not_found.append(game['name'])
            except Exception:
                not_found.append(game['name'])

        if not game_ids_map:
            return Response({
                'user': user['name'],
                'favorite_games': [],
                'not_found': not_found,
            }, status=status.HTTP_200_OK)

        try:
            all_streams = TwitchService.get_live_streams_by_games(list(game_ids_map.keys()))
        except Exception:
            return Response({'message': 'No se pudo consultar la API de Twitch'},
                            status=status.HTTP_502_BAD_GATEWAY)

        streams_by_game = {}
        for game_id, game_name in game_ids_map.items():
            streams_by_game[game_name] = []

        for stream in all_streams:
            game_name = game_ids_map.get(stream['game_id'])
            if game_name:
                streams_by_game[game_name].append(stream)

        return Response({
            'user': user['name'],
            'favorite_games': [
                {
                    'name': game_name,
                    'total_live': len(streams),
                    'streams': streams
                }
                for game_name, streams in streams_by_game.items()
            ],
            'total_live_across_games': len(all_streams),
            'not_found': not_found,
        }, status=status.HTTP_200_OK)

class UserDetailGamesbyGenreStreamsOnliveInfoAPIView(APIView):
    def get(self, request, genre):
        try:
            result = TwitchService.get_top_streams_by_genre(genre, limit=10)
        except Exception as e:
            return Response({'message': 'No se pudo consultar la API de Twitch', 'error': str(e)},
                            status=status.HTTP_502_BAD_GATEWAY)

        if result['categories_found'] == 0:
            return Response({
                'genre': genre,
                'total_live': 0,
                'top_10_streams': [],
                'message': f'No hay categorías en Twitch con el género {genre}'
            }, status=status.HTTP_200_OK)

        return Response({
            'genre': genre,
            'categories_found': result['categories_found'],
            'total_live': len(result['streams']),
            'top_10_streams': result['streams'],
        }, status=status.HTTP_200_OK)