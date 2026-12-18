from .models import Game
from django.shortcuts import get_object_or_404


class GameService:
    @staticmethod
    def get_all_games():
        return Game.objects.all()

    @staticmethod
    def get_game_by_id(game_id):
        return Game.objects.filter(pk=game_id).first()

    @staticmethod
    def get_game_or_404(game_id):
        return get_object_or_404(Game, pk=game_id)

    @staticmethod
    def create_game(data):
        return Game.objects.create(**data)

    @staticmethod
    def update_game(game_id, data):
        game = GameService.get_game_or_404(game_id)
        for key, value in data.items():
            setattr(game, key, value)
        game.save()
        return game

    @staticmethod
    def delete_game(game_id):
        game = GameService.get_game_by_id(game_id)
        if game:
            game.delete()
            return True
        return False

    @staticmethod
    def get_genres():
        genres = Game.objects.filter(genre__isnull=False).values_list('genre', flat=True)
        return sorted(list(set(genres)))

    @staticmethod
    def get_games_by_genre(genre):
        return Game.objects.filter(genre=genre)