from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from common.models import BaseModel

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        from roles.models import Role   

        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if 'role' not in extra_fields:
            admin_role = Role.objects.filter(name__iexact='admin').first()
            if not admin_role:
                raise ValueError('Admin role does not exist. Create it first.')
            extra_fields['role'] = admin_role

        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin, BaseModel):

    STATUS = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    )

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=STATUS)

    role = models.ForeignKey(
        'roles.Role',
        on_delete=models.PROTECT,
        related_name='users'
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.email
