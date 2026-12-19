import os

from asgiref.sync import async_to_sync
from twitchAPI.twitch import Twitch


class TwitchService:
    @staticmethod
    async def _new_client():
        twitch = await Twitch(
            os.environ['TWITCH_CLIENT_ID'],
            os.environ['TWITCH_CLIENT_SECRET'],
        )
        await twitch.authenticate_app([])
        return twitch

    @staticmethod
    async def _check_connection():
        twitch = await TwitchService._new_client()
        try:
            async for user in twitch.get_users(logins=['twitch']):
                return {'authenticated': True, 'test_user': user.display_name}
            return {'authenticated': True, 'test_user': None}
        finally:
            await twitch.close()

    @staticmethod
    def check_connection():
        return async_to_sync(TwitchService._check_connection)()

    @staticmethod
    def get_streamer_info(login):
        return async_to_sync(TwitchService._fetch_streamer)(login)

    @staticmethod
    def get_streamers_info(logins):
        return async_to_sync(TwitchService._fetch_streamers)(logins)

    @staticmethod
    async def _fetch_streamer(login):
        twitch = await Twitch(
            os.environ['TWITCH_CLIENT_ID'],
            os.environ['TWITCH_CLIENT_SECRET'],
        )
        try:
            await twitch.authenticate_app([])

            user = None
            async for u in twitch.get_users(logins=[login]):
                user = u
            if user is None:
                return None

            stream = None
            async for s in twitch.get_streams(user_id=[user.id]):
                stream = s

            return {
                'id': user.id,
                'login': user.login,
                'display_name': user.display_name,
                'description': user.description,
                'profile_image_url': user.profile_image_url,
                'broadcaster_type': user.broadcaster_type,
                'created_at': user.created_at,
                'is_live': stream is not None,
                'stream': None if stream is None else {
                    'title': stream.title,
                    'game_name': stream.game_name,
                    'viewer_count': stream.viewer_count,
                    'started_at': stream.started_at,
                },
            }
        finally:
            await twitch.close()

    @staticmethod
    async def _fetch_streamers(logins):
        twitch = await Twitch(
            os.environ['TWITCH_CLIENT_ID'],
            os.environ['TWITCH_CLIENT_SECRET'],
        )
        try:
            await twitch.authenticate_app([])

            users = {}
            async for u in twitch.get_users(logins=logins):
                users[u.login] = u

            streams = {}
            if users:
                async for s in twitch.get_streams(user_id=[u.id for u in users.values()]):
                    streams[s.user_id] = s

            found = []
            for login in logins:
                user = users.get(login)
                if user is None:
                    continue
                stream = streams.get(user.id)
                found.append({
                    'id': user.id,
                    'login': user.login,
                    'display_name': user.display_name,
                    'description': user.description,
                    'profile_image_url': user.profile_image_url,
                    'broadcaster_type': user.broadcaster_type,
                    'created_at': user.created_at,
                    'is_live': stream is not None,
                    'stream': None if stream is None else {
                        'title': stream.title,
                        'game_name': stream.game_name,
                        'viewer_count': stream.viewer_count,
                        'started_at': stream.started_at,
                    },
                })
            return found
        finally:
            await twitch.close()

    @staticmethod
    def get_live_channels(logins):
        return async_to_sync(TwitchService._fetch_live)(logins)

    @staticmethod
    async def _fetch_live(logins):
        twitch = await Twitch(
            os.environ['TWITCH_CLIENT_ID'],
            os.environ['TWITCH_CLIENT_SECRET'],
        )
        try:
            await twitch.authenticate_app([])

            live = []
            async for s in twitch.get_streams(user_login=logins, first=100):
                live.append({
                    'login': s.user_login,
                    'display_name': s.user_name,
                    'title': s.title,
                    'game_name': s.game_name,
                    'viewer_count': s.viewer_count,
                    'started_at': s.started_at,
                    'language': s.language,
                })
            return live
        finally:
            await twitch.close()

    @staticmethod
    async def _fetch_game_id(game_name):
        twitch = await TwitchService._new_client()
        try:
            async for category in twitch.search_categories(query=game_name):
                return category.id
            return None
        finally:
            await twitch.close()

    @staticmethod
    async def _fetch_streams_by_games(game_ids):
        if not game_ids:
            return []

        twitch = await TwitchService._new_client()
        try:
            streams = []
            async for s in twitch.get_streams(game_id=game_ids, first=100):
                streams.append({
                    'login': s.user_login,
                    'display_name': s.user_name,
                    'title': s.title,
                    'game_name': s.game_name,
                    'viewer_count': s.viewer_count,
                    'started_at': s.started_at,
                    'game_id': s.game_id,
                })
            return streams
        finally:
            await twitch.close()

    @staticmethod
    def get_live_streams_by_games(game_ids):
        return async_to_sync(TwitchService._fetch_streams_by_games)(game_ids)

    @staticmethod
    def search_game(game_name):
        return async_to_sync(TwitchService._fetch_game_id)(game_name)