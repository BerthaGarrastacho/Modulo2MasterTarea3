from .models import User
from django.shortcuts import get_object_or_404

class UserService:
    @staticmethod
    def get_all_users():
        return User.objects.all()

    @staticmethod
    def get_user_by_id(user_id):
        return User.objects.filter(pk=user_id).first()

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
        user = UserService.get_user_by_id(user_id)
        if user:
            user.delete()
            return True
        return False