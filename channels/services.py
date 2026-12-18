from .models import Channel

class ChannelService:
    @staticmethod
    def get_all_channels():
        return Channel.objects.all()

    @staticmethod
    def get_channel_by_id(game_id):
        return Channel.objects.filter(pk=game_id).first()
