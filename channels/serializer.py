from rest_framework import serializers
from .models import Channel


class ChannelsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Channel
        fields = ['id', 'name']
        read_only_fields = ['id']