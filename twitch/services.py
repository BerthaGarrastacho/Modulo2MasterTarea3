import os
import asyncio

from asgiref.sync import async_to_sync
from twitchAPI.twitch import Twitch


class TwitchService:
    _client = None
    _game_cache = {}

    @classmethod
    async def _get_client(cls):
        if cls._client is None:
            cls._client = await Twitch(
                os.environ['TWITCH_CLIENT_ID'],
                os.environ['TWITCH_CLIENT_SECRET'],
            )
            await cls._client.authenticate_app([])
        return cls._client

    @classmethod
    async def _close_client(cls):
        if cls._client:
            await cls._client.close()
            cls._client = None

    @staticmethod
    async def _retry_call(coro, max_retries=3, delay=1):
        for attempt in range(max_retries):
            try:
                return await coro
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                await asyncio.sleep(delay * (2 ** attempt))

    @staticmethod
    def _format_stream(stream):
        return {
            'login': stream.user_login,
            'display_name': stream.user_name,
            'title': stream.title,
            'game_name': stream.game_name,
            'viewer_count': stream.viewer_count,
            'started_at': stream.started_at,
            'game_id': stream.game_id,
        }

    @staticmethod
    def _format_user_stream(user, stream=None):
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

    @staticmethod
    async def _check_connection():
        twitch = await TwitchService._get_client()
        try:
            users = [u async for u in twitch.get_users(logins=['twitch'])]
            test_user = users[0] if users else None
            return {
                'authenticated': True,
                'test_user': test_user.display_name if test_user else None
            }
        except Exception:
            raise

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
    def get_live_channels(logins):
        return async_to_sync(TwitchService._fetch_live)(logins)

    @staticmethod
    def get_live_streams_by_games(game_ids):
        return async_to_sync(TwitchService._fetch_streams_by_games)(game_ids)

    @staticmethod
    def search_game(game_name):
        return async_to_sync(TwitchService._fetch_game_id)(game_name)
    
    @staticmethod
    def search_categories_by_genre(genre):
        return async_to_sync(TwitchService._search_categories)(genre)

    @staticmethod
    def get_top_streams_by_genre(genre, limit=10):
        return async_to_sync(TwitchService._top_streams_by_genre)(genre, limit)
    
    @staticmethod
    async def _fetch_streamer(login):
        twitch = await TwitchService._get_client()

        users = [u async for u in twitch.get_users(logins=[login])]
        user = users[0] if users else None
        if user is None:
            return None

        streams = [s async for s in twitch.get_streams(user_id=[user.id])]
        stream = streams[0] if streams else None

        return TwitchService._format_user_stream(user, stream)

    @staticmethod
    async def _fetch_streamers(logins):
        twitch = await TwitchService._get_client()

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
            found.append(TwitchService._format_user_stream(user, stream))
        return found

    @staticmethod
    async def _fetch_live(logins):
        twitch = await TwitchService._get_client()

        live = []
        async for s in twitch.get_streams(user_login=logins, first=100):
            stream_data = TwitchService._format_stream(s)
            stream_data['language'] = s.language  # Campo adicional para live
            live.append(stream_data)
        return live

    @staticmethod
    async def _fetch_game_id(game_name):
        # Verificar cache primero
        if game_name in TwitchService._game_cache:
            return TwitchService._game_cache[game_name]

        twitch = await TwitchService._get_client()
        categories = [c async for c in twitch.search_categories(query=game_name)]
        game_id = categories[0].id if categories else None

        # Guardar en cache
        TwitchService._game_cache[game_name] = game_id
        return game_id

    @staticmethod
    async def _fetch_streams_by_games(game_ids):
        if not game_ids:
            return []

        twitch = await TwitchService._get_client()
        streams = []
        async for s in twitch.get_streams(game_id=game_ids, first=100):
            streams.append(TwitchService._format_stream(s))
        return streams

    @staticmethod
    async def _search_categories(genre):
        twitch = await TwitchService._get_client()
        
        categories = []
        async for category in twitch.search_categories(query=genre):
            categories.append({
                'id': category.id,
                'name': category.name,
                'box_art_url': category.box_art_url,
            })
        return categories

    @staticmethod
    async def _top_streams_by_genre(genre, limit=10):
        """Top `limit` streams en vivo (por espectadores) de las categorías cuyo
        nombre coincide con `genre`. Twitch admite máx. 100 game_id por petición,
        así que se cruzan con el top 100 de categorías más vistas."""
        twitch = await TwitchService._get_client()

        matching = {c.id async for c in twitch.search_categories(query=genre)}
        if not matching:
            return {'categories_found': 0, 'streams': []}

        # Top 100 categorías por espectadores (get_top_games ya viene ordenado)
        top_ids, seen = [], 0
        async for g in twitch.get_top_games(first=100):
            seen += 1
            if g.id in matching:
                top_ids.append(g.id)
            if seen >= 100:
                break

        if not top_ids:
            return {'categories_found': len(matching), 'streams': []}

        # Twitch devuelve los streams ordenados por espectadores (desc): cortar en `limit`
        streams = []
        async for s in twitch.get_streams(game_id=top_ids, first=100):
            streams.append(TwitchService._format_stream(s))
            if len(streams) >= limit:
                break
        return {'categories_found': len(matching), 'streams': streams}