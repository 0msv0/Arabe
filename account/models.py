from django.db import models
from django.contrib.auth.models import AbstractBaseUser

from upload_file.models import UploadFile


class User(AbstractBaseUser):
    email = models.EmailField(max_length=255, unique=True, null=True, blank=True)
    phone = models.CharField(max_length=255, unique=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateField(auto_now_add=True, null=True, blank=True)
    avatar = models.ForeignKey(UploadFile, null=True, blank=True, on_delete=models.PROTECT, related_name='user_avatar')
    settings = models.JSONField(default=dict, blank=True)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    USERNAME_FIELD = 'phone'
