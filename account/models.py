from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

from upload_file.models import UploadFile


class MyUserManager(BaseUserManager):
    def create_user(self, phone: str, password: str, first_name: str = None, last_name: str = None):
        if not phone:
            raise ValueError('users must have Phone')

        user = self.model(phone=phone)
        user.set_password(password)
        user.first_name = first_name
        user.last_name = last_name
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    email = models.EmailField(max_length=255, unique=True, null=True, blank=True)
    phone = models.CharField(max_length=255, unique=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateField(auto_now_add=True, null=True, blank=True)
    avatar = models.ForeignKey(UploadFile, null=True, blank=True, on_delete=models.PROTECT, related_name='user_avatar')
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    wallet = models.BigIntegerField(default=0)
    USERNAME_FIELD = 'phone'

    settings = models.JSONField(default=dict, blank=True)
