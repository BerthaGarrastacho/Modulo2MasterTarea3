from .models import User, UserGame, UserChannel
from django.shortcuts import get_object_or_404
from games.models import Game
from channels.models import Channel

class UserService:
    # @staticmethod old method NO USAR
    # def get_all_users():
    #     return User.objects.all()

    @staticmethod
    def get_all_users():
        users = User.objects.all()
        users_data = []

        for user in users:
            game_ids = UserGame.objects.filter(user=user).values_list('game_id', flat=True)

            favorite_games = []
            genres_set = set()

            for game_id in game_ids:
                game = Game.objects.filter(pk=game_id).first()
                if game:
                    favorite_games.append({
                        'id': game.id,
                        'name': game.name
                    })
                    if game.genre:
                        genres_set.add(game.genre)
            favorite_games_genres = sorted(list(genres_set))

            channel_ids = UserChannel.objects.filter(user=user).values_list('channel_id', flat=True)

            favorite_channels = []

            for channel_id in channel_ids:
                channel = Channel.objects.filter(pk=channel_id).first()
                if channel:
                    favorite_channels.append({
                        'id': channel.id,
                        'name': channel.name
                    })

            users_data.append({
                'id': user.id,
                'name': user.name,
                'username': user.username,
                'email': user.email,
                'favorite_games': favorite_games,
                'favorite_games_genres': favorite_games_genres,
                'favorite_channels': favorite_channels
            })

        return users_data

    # @staticmethod old method NO USAR
    # def get_user_by_id(user_id):
    #     return User.objects.filter(pk=user_id).first()

    @staticmethod
    def get_user_by_id(user_id):
        user = User.objects.filter(pk=user_id).first()
        if not user:
            return None
        
        game_ids = UserGame.objects.filter(user=user).values_list('game_id', flat=True)
        favorite_games = []
        genres_set = set()

        for game_id in game_ids:
            game = Game.objects.filter(pk=game_id).first()
            if game:
                favorite_games.append({
                    'id': game.id,
                    'name': game.name
                })
                if game.genre:
                    genres_set.add(game.genre)
        
        favorite_games_genres = sorted(list(genres_set))

        channel_ids = UserChannel.objects.filter(user=user).values_list('channel_id', flat=True)
        favorite_channels = []

        for channel_id in channel_ids:
            channel = Channel.objects.filter(pk=channel_id).first()
            if channel:
                favorite_channels.append({
                    'id': channel.id,
                    'name': channel.name
                })

        return {
            'id': user.id,
            'name': user.name,
            'username': user.username,
            'email': user.email,
            'favorite_games': favorite_games,
            'favorite_games_genres': favorite_games_genres,
            'favorite_channels': favorite_channels
        }

    @staticmethod
    def get_user_or_404(user_id):
        return get_object_or_404(User, pk=user_id)

    @staticmethod
    def create_user(data):
        return User.objects.create(**data)

    @staticmethod
    def update_user(user_id, data):
        user = UserService.get_user_or_404(user_id)
        for key, value in data.items():
            setattr(user, key, value)
        user.save()
        return user

    @staticmethod
    def delete_user(user_id):
        user = User.objects.filter(pk=user_id).first()
        if user:
            user.delete()
            return True
        return False

    @staticmethod
    def add_games_to_user(user_id, game_ids):
        user = User.objects.filter(pk=user_id).first()
        if not user:
            return {
                'success': False,
                'message': f'No se pudieron agregar juegos porque no existe un usuario con id {user_id}',
            }
        duplicates = [id for id in game_ids if game_ids.count(id) > 1]
        duplicates = list(set(duplicates))
        no_repeat_game_ids = list(set(game_ids))
   
        games_added = []
        errors = []
        for game_id in no_repeat_game_ids:
            game = Game.objects.filter(pk=game_id).first()
            if not game:
                errors.append(f'El juego con id {game_id} no existe')
                continue
            
            try:
                UserGame.objects.get_or_create(user=user, game_id=game_id)
                games_added.append(game_id)
            except Exception as e:
                errors.append(f'Error al agregar juego {game_id}: {str(e)}')
    
        return {
            'success': True,
            'message': f'Se agregaron {len(games_added)} juegos al usuario',
            'games_added': games_added,
            'duplicates': duplicates,
            'errors': errors if errors else None 
            
        }
    
    @staticmethod
    def remove_games_from_user(user_id, game_ids):
        user = User.objects.filter(pk=user_id).first()
        if not user:
            return {
                'success': False,
                'message': f'No existe usuario con id {user_id}',
                'games_removed': [],
                'duplicates': [],
                'errors': None
            }

        if not isinstance(game_ids, list):
            return {
                'success': False,
                'message': 'Los game_ids deben ser una lista',
                'games_removed': [],
                'duplicates': [],
                'errors': None
            }

        duplicates = [id for id in game_ids if game_ids.count(id) > 1]
        duplicates = list(set(duplicates))
        no_repeat_game_ids = list(set(game_ids))

        games_removed = []
        games_not_in_favorites = []
        errors = []

        for game_id in no_repeat_game_ids:
            try:
                deleted, _ = UserGame.objects.filter(user=user, game_id=game_id).delete()
                if deleted > 0:
                    games_removed.append(game_id)
                else:
                    games_not_in_favorites.append(game_id)
            except Exception as e:
                errors.append(f'Error al eliminar juego {game_id}: {str(e)}')

        message = f'Se eliminaron {len(games_removed)} juegos del usuario'
        if games_not_in_favorites:
            message += f'. {len(games_not_in_favorites)} juego(s) no estaban en favoritos'


        return {
            'success': True,
            'message': message,
            'games_removed': games_removed,
            'games_not_in_favorites': games_not_in_favorites if games_not_in_favorites else None,
            'duplicates': duplicates if duplicates else None,
            'errors': errors if errors else None
        }

    @staticmethod
    def add_channels_to_user(user_id, channel_ids):
        user = User.objects.filter(pk=user_id).first()
        if not user:
            return {
                'success': False,
                'message': f'No se pudieron agregar canales porque no existe un usuario con id {user_id}',
            }
        duplicates = [id for id in channel_ids if channel_ids.count(id) > 1]
        duplicates = list(set(duplicates))
        no_repeat_channel_ids = list(set(channel_ids))

        channels_added = []
        errors = []
        for channel_id in no_repeat_channel_ids:
            channel = Channel.objects.filter(pk=channel_id).first()
            if not channel:
                errors.append(f'El canal con id {channel_id} no existe')
                continue

            try:
                UserChannel.objects.get_or_create(user=user, channel_id=channel_id)
                channels_added.append(channel_id)
            except Exception as e:
                errors.append(f'Error al agregar canal {channel_id}: {str(e)}')

        return {
            'success': True,
            'message': f'Se agregaron {len(channels_added)} canales al usuario',
            'channels_added': channels_added,
            'duplicates': duplicates,
            'errors': errors if errors else None 
        }

    @staticmethod
    def remove_channels_from_user(user_id, channel_ids):
        user = User.objects.filter(pk=user_id).first()
        if not user:
            return {
                'success': False,
                'message': f'No existe usuario con id {user_id}',
                'channels_removed': [],
                'duplicates': [],
                'errors': None
            }

        if not isinstance(channel_ids, list):
            return {
                'success': False,
                'message': 'Los game_ids deben ser una lista',
                'channels_removed': [],
                'duplicates': [],
                'errors': None
            }

        duplicates = [id for id in channel_ids if channel_ids.count(id) > 1]
        duplicates = list(set(duplicates))
        no_repeat_channel_ids = list(set(channel_ids))

        channels_removed = []
        channels_not_in_favorites = []
        errors = []

        for channel_id in no_repeat_channel_ids:
            try:
                deleted, _ = UserChannel.objects.filter(user=user, channel_id=channel_id).delete()
                if deleted > 0:
                    channels_removed.append(channel_id)
                else:
                    channels_not_in_favorites.append(channel_id)
            except Exception as e:
                errors.append(f'Error al eliminar juego {channel_id}: {str(e)}')

        message = f'Se eliminaron {len(channels_removed)} canales del usuario'
        if channels_not_in_favorites:
            message += f'. {len(channels_not_in_favorites)} canal(s) no estaban en favoritos'


        return {
            'success': True,
            'message': message,
            'channels_removed': channels_removed,
            'channels_not_in_favorites': channels_not_in_favorites if channels_not_in_favorites else None,
            'duplicates': duplicates if duplicates else None,
            'errors': errors if errors else None
        }
