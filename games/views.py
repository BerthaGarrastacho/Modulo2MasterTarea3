import json

from django.http import JsonResponse
from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
# from django.shortcuts import get_object_or_404

from games.services import GameService
from .serializers import GamesSerializer

class GamesListaAPIView(APIView):
    def get(self, request):
        games = GameService.get_all_games()
        data = GamesSerializer(games, many=True).data
        return Response(data, status=status.HTTP_200_OK)

class GamesDetailsListaAPIView(APIView):
    def get(self, request, id):
        game = GameService.get_game_by_id(id)
        if game is None:
            return Response(
                {
                    'message': f'No existe un juego con id {id}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'Juego encontrado',
                'game': GamesSerializer(game).data
            },
            status=status.HTTP_200_OK,
        )

class GamesByGenreAPIView(APIView):
    def get(self, request, genre):
        games = GameService.get_games_by_genre(genre)
        if not games.exists():
            return Response(
                {
                    'message': f'No hay juegos con el género: {genre}',
                    'games': []
                },
                status=status.HTTP_404_NOT_FOUND
            )
        data = GamesSerializer(games, many=True).data
        return Response(
            {
                'message': f'Juegos del género: {genre}',
                'games': data
            },
            status=status.HTTP_200_OK
        )


class GenresAPIView(APIView):
    def get(self, request):
        genres = GameService.get_genres()
        return Response(
            {
                'message': 'Listado de Géneros',
                'genres': genres
            },
            status=status.HTTP_200_OK
        )

# agregar cuan vez finalizado el crud completo para games
#     def post(self, request):
#         serializer = UserSerializer(data=request.data)
#         if serializer.is_valid():
#             UserService.create_user(serializer.validated_data)
#             return Response(
#                 {
#                     "message": "Usuario creado correctamente",
#                     "data": serializer.data
#                 }, status=status.HTTP_201_CREATED)
#         return Response(
#             {
#                 "message": "Error al crear usuario",
#                 "errors": serializer.errors
#                 }, status=status.HTTP_400_BAD_REQUEST)



# class GamesDetailAPIView(APIView):
#     def get(self, request, pk):
#         user = UserService.get_user_by_id(pk)
#         if user is None:
#             return Response(
#                 {
#                     'message': f'No existe un usuario con id {pk}'
#                 },
#                 status=status.HTTP_404_NOT_FOUND,
#             )
#         return Response(
#             {
#                 'message': 'Usuario encontrado', 
#                 'user': UserSerializer(user).data
#             },
#             status=status.HTTP_200_OK,
#         )

#     def put(self, request, pk):
#         user = UserService.get_user_or_404(pk)
#         serializer = UserSerializer(user, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(
#                 {
#                     'message': 'Usuario actualizado correctamente',
#                     'user': serializer.data,
#                 },
#                 status=status.HTTP_200_OK,
#             )
#         return Response(
#             {
#                 'message': 'No se pudo actualizar el usuario, revisa los datos',
#                 'errors': serializer.errors,
#             },
#             status=status.HTTP_400_BAD_REQUEST,
#         )

#     def delete(self, request, pk):
#         deleted = UserService.delete_user(pk)
#         if not deleted:
#             return Response(
#                 {
#                     'message': f'No existe un usuario con id {pk}'
#                 },
#                 status=status.HTTP_404_NOT_FOUND,
#             )
#         return Response(
#             {
#                 'message': 'El Usuario se ha eliminado correctamente'
#             },
#             status=status.HTTP_200_OK,
#         )

