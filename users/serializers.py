from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'age', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_age(self, value):
        if value is not None and not 0 <= value <= 125:
            raise serializers.ValidationError('La edad debe ser un valor entre 0 y 125')
        return value
