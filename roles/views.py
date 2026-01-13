from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from users.models import User
from roles.models import Role
from services.permission_service import has_permission, can_manage_user

# Create your views here.
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_user(request):

    user = request.user

    # check permission
    if not has_permission(user, 'Users', 'create'):
        return Response(
            {'error': 'Permission denied'},
            status=status.HTTP_403_FORBIDDEN
        )

    data = request.data

    try:
        role = Role.objects.get(id=data.get('role_id'))
    except Role.DoesNotExist:
        return Response({'error': 'Invalid role'}, status=400)

    # check role hierarchy
    if not can_manage_user(user, User(role=role)):
        return Response(
            {'error': 'You cannot create user with this role'},
            status=403
        )

    new_user = User.objects.create_user(
        email=data.get('email'),
        password=data.get('password'),
        name=data.get('name'),
        role=role,
        status='active',
        created_by=user
    )

    return Response(
        {'message': 'User created successfully'},
        status=status.HTTP_201_CREATED
    )
