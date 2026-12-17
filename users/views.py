import json

from django.http import JsonResponse
from django.shortcuts import render

# from django.views.decorators.http import require_http_methods
# from django.views.decorators.csrf import csrf_exempt

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from users.service import UserService
from .models import User
from .serializers import UserSerializer

class UserListaAPIView(APIView):
    def get(self, request):
        users = UserService.get_all_users()
        data = UserSerializer(users, many=True).data
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            UserService.create_user(serializer.validated_data)
            return Response(
                {
                    "message": "Usuario creado correctamente",
                    "data": serializer.data
                }, status=status.HTTP_201_CREATED)
        return Response(
            {
                "message": "Error al crear usuario",
                "errors": serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)



class UserDetailAPIView(APIView):
    def get(self, request, pk):
        user = UserService.get_user_by_id(pk)
        if user is None:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'Usuario encontrado', 
                'user': UserSerializer(user).data
            },
            status=status.HTTP_200_OK,
        )

    def put(self, request, pk):
        user = UserService.get_user_or_404(pk)
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'message': 'Usuario actualizado correctamente',
                    'user': serializer.data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(
            {
                'message': 'No se pudo actualizar el usuario, revisa los datos',
                'errors': serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, pk):
        deleted = UserService.delete_user(pk)
        if not deleted:
            return Response(
                {
                    'message': f'No existe un usuario con id {pk}'
                },
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                'message': 'El Usuario se ha eliminado correctamente'
            },
            status=status.HTTP_200_OK,
        )

# es testing, eliminar en fase final

# def users_view(request):
#     from users.models import User

#     User.create_demo_users()

#     users = User.objects.all().values('id', 'username', 'email', 'age')
#     user_list = list(users)
#     return JsonResponse({'users': user_list}, status= 200)

# @csrf_exempt
# @require_http_methods(["POST"])
# def user_post(request):
#     from django.db import IntegrityError
#     from users.models import User

#     try:
#         body = json.loads(request.body) if request.body else {}
#     except:
#         return JsonResponse({'error': 'Invalid Json'}, status= 400)

#     username = body.get("username")
#     email = body.get("email")
#     age = body.get("age")

#     if not username or not email:
#         return JsonResponse ({'error': ' los campos de username y email son obligatorios'},
#                              status=400)
#     try:
#         user = User.objects.create(username= username, email = email, age = age)
#     except IntegrityError:
#         return JsonResponse({'error': 'el ususario con est eemail ya existe'},
#                             status = 400)
#     return JsonResponse(
#         {
#             'message': 'User Created',
#             'user':{
#                 'id':user.id,
#                 'username': user.username,
#                 'email': user.email,
#                 'age': user.age,
#             }
#         }, status = 201
#     )
