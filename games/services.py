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
    def get_genres():
        genres = Game.objects.filter(genre__isnull=False).values_list('genre', flat=True)
        return sorted(list(set(genres)))

    @staticmethod
    def get_games_by_genre(genre):
        return Game.objects.filter(genre=genre)



    

    # @staticmethod
    # def create_user(data):
    #     return User.objects.create(**data)

    # @staticmethod
    # def update_user(user_id, data):
    #     user = UserService.get_user_or_404(user_id)
    #     for key, value in data.items():
    #         setattr(user, key, value)
    #     user.save()
    #     return user

    # @staticmethod
    # def delete_user(user_id):
    #     user = UserService.get_user_by_id(user_id)
    #     if user:
    #         user.delete()
    #         return True
    #     return False