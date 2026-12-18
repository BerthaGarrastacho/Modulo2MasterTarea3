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
    
    def post(self, request):
        serializer = GamesSerializer(data=request.data)
        if serializer.is_valid():
            GameService.create_game(serializer.validated_data)
            return Response(
                {
                    "message": "Juego creado correctamente",
                    "data": serializer.data
                }, status=status.HTTP_201_CREATED)
        return Response(
            {
                "message": "Error al crear Juego",
                "errors": serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)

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
    
    def put(self, request, id):
        game = GameService.get_game_or_404(id)
        serializer = GamesSerializer(game, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'message': 'Juego actualizado correctamente',
                    'game': serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(
            {
                'message': 'No se pudo actualizar el juego, revisa los datos',
                'errors': serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    
    def delete(self, request, id):
        deleted = GameService.delete_game(id)
        if not deleted:
            return Response(
                {
                    'message': f'No existe un juego con id {id}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'El Juego se ha eliminado correctamente'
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