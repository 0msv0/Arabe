from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

from upload_file.models import UploadFile
from common.common import CoreFunctions as cf
from django.conf import settings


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
    objects = MyUserManager()

    settings = models.JSONField(default=dict, blank=True)

    def get_avatar(self):
        if self.avatar:
            return cf.get_absolute_url(self.avatar.file.url)
        return cf.get_absolute_url(f'{settings.STATIC_URL}base/img/default-user-avatar.png')

    def set_avatar(self, pk: str):
        upload_file = UploadFile.objects.filter(pk=pk)
        if upload_file:
            self.avatar = upload_file.first()
            self.save()
            return True
        return False

    def get_full_name(self):
        if self.first_name and self.last_name:
            full_name = self.first_name + ' ' + self.last_name
        elif self.first_name:
            full_name = self.first_name
        elif self.last_name:
            full_name = self.last_name
        else:
            full_name = 'کاربر سایت'
        return full_name