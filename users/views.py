from django.shortcuts import render

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from users.models import User
from roles.models import Role
from services.permission_service import has_permission, can_manage_user


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_user(request):

    current_user = request.user
    data = request.data

    if not has_permission(current_user, 'Users', 'create'):
        return Response(
            {'error': 'Permission denied'},
            status=status.HTTP_403_FORBIDDEN
        )

    try:
        role = Role.objects.get(id=data.get('role_id'))
    except Role.DoesNotExist:
        return Response({'error': 'Invalid role'}, status=400)

    fake_user = User(role=role)

    if not can_manage_user(current_user, fake_user):
        return Response(
            {'error': 'You cannot create user with this role'},
            status=status.HTTP_403_FORBIDDEN
        )

    user = User.objects.create_user(
        email=data.get('email'),
        password=data.get('password'),
        name=data.get('name'),
        role=role,
        status='active',
        created_by=current_user
    )

    return Response(
        {'message': 'User created successfully', 'id': user.id},
        status=status.HTTP_201_CREATED
    )
