import json

from django.http import JsonResponse
from django.shortcuts import render

# from django.views.decorators.http import require_http_methods
# from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from users.service import UserService
from .models import User
from .serializers import UserSerializer

class UserListaAPIView(APIView):
    def get(self, request):
        users = UserService.get_all_users()
        return Response(users, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            UserService.create_user(serializer.validated_data)
            return Response(
                {
                    "message": "Usuario creado correctamente",
                    "data": serializer.data
                }, status=status.HTTP_201_CREATED)
        return Response(
                {
                "message": "Error al crear usuario",
                "errors": serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)

class UserDetailAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'Usuario encontrado',
                'user': user
            },
            status=status.HTTP_200_OK,
        )
    
    

    def put(self, request, pk):
        user = UserService.get_user_or_404(pk)
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'message': 'Usuario actualizado correctamente',
                    'user': serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(
            {
                'message': 'No se pudo actualizar el usuario, revisa los datos',
                'errors': serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, pk):
        deleted = UserService.delete_user(pk)
        if not deleted:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'El Usuario se ha eliminado correctamente'
            },
            status=status.HTTP_200_OK,
        )

class UserDetailGamesFavListAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {
                'name': user['name'],
                'favorite_games': user['favorite_games']
            },
            status=status.HTTP_200_OK,
        )

    def delete(self, request, pk):
        games = request.data
        if not isinstance(games, list):
            return Response(
                {
                    'message': 'El body debe ser una lista de IDs: [5, 6, 7]'
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        result = UserService.remove_games_from_user(pk, games)
        response_data = {
            'message': result['message'],
            'games_removed': result['games_removed'],
        }

        if result.get('games_not_in_favorites'):
            response_data['notification'] = f"Los IDs {result['games_not_in_favorites']} no estaban en favoritos"

        if result.get('duplicates'):
            response_data['notification_duplicates'] = f"Los IDs {result['duplicates']} estaban repetidos"

        if result.get('errors'):
            response_data['errors'] = result['errors']

        if not result['success']:
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)

        return Response(response_data, status=status.HTTP_200_OK)

    def post(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
                    return Response(
                        {
                            'message': f'No existe un usuario con id {pk} para agregar listado de juegos'
                        },
                        status=status.HTTP_404_NOT_FOUND,
                    )
        
        games = request.data
        if not isinstance(games, list):
            return Response(
                {
                    'message': 'El body debe ser una lista de IDs: [5, 6, 7]'
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        
        result = UserService.add_games_to_user(pk, games)
        response_data = {
            'message': result['message'],
            'games_added': result['games_added'],
        }

        if result['duplicates']:
            response_data['notification'] = f"Los IDs {result['duplicates']} estaban repetidos y se ignoraron los duplicados"
        
        if result.get('errors'):
            response_data['errors'] = result['errors']
        
        if result['games_added']:
            return Response(response_data, status=status.HTTP_201_CREATED)
        else:
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)
        
class UserDetailChannelsFavListAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {
                'name': user['name'],
                'favorite_channels': user['favorite_channels']
            },
            status=status.HTTP_200_OK,
        )

    def post(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk} para agregar listado de canales'
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        channels = request.data
        if not isinstance(channels, list):
            return Response(
                {
                    'message': 'El body debe ser una lista de IDs: [1, 2, 3]'
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        result = UserService.add_channels_to_user(pk, channels)
        response_data = {
            'message': result['message'],
            'channels_added': result['channels_added'],
        }

        if result.get('duplicates'):
            response_data['notification'] = f"Los IDs {result['duplicates']} estaban repetidos y se ignoraron los duplicados"

        if result.get('errors'):
            response_data['errors'] = result['errors']

        if result['channels_added']:
            return Response(response_data, status=status.HTTP_201_CREATED)
        else:
            return Response(response_data, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        channels = request.data
        if not isinstance(channels, list):
            return Response(
                {
                    'message': 'El body debe ser una lista de IDs: [5, 6, 7]'
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        result = UserService.remove_channels_from_user(pk, channels)
        response_data = {
            'message': result['message'],
            'channels_removed': result['channels_removed'],
        }

        if result.get('channels_not_in_favorites'):
            response_data['notification'] = f"Los IDs {result['channels_not_in_favorites']} no estaban en favoritos"

        if result.get('duplicates'):
            response_data['notification_duplicates'] = f"Los IDs {result['duplicates']} estaban repetidos"

        if result.get('errors'):
            response_data['errors'] = result['errors']

        if not result['success']:
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)

        return Response(response_data, status=status.HTTP_200_OK)
