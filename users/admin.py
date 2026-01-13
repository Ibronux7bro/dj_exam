from django.contrib import admin
# ...existing code...
from django.contrib import admin
from django.contrib.auth.base_user import BaseUserManager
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
