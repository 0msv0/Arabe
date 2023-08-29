from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, AnonymousUser

from car.models import Car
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
        Car.objects.create(user=user)
        return user

    def create_superuser(self, phone, password):
        user = self.create_user(phone, password)
        user.is_admin = True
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
    location = models.CharField(max_length=500, null=True, blank=True)
    wallet = models.BigIntegerField(default=0)
    USERNAME_FIELD = 'phone'
    objects = MyUserManager()

    settings = models.JSONField(default=dict, blank=True)

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin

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

    def deduction(self, price: int):
        if price < 0:
            return False

        if int(self.wallet) >= price:
            self.wallet -= price
            self.save()
            return True
        return False

    def addition(self, price: int):
        self.wallet += price
        self.save()

    @staticmethod
    def get_user(self):
        """
        return the user, whose information should be born in APIs.
        return None if the user was not found or any error happened.
        """
        try:
            user = self.request.user
            user_pk = self.get_param('VID', None)
            if user_pk:
                if user and user.is_authenticated and user.is_admin:
                    user = User.objects.filter(pk=user_pk)
                    if user.exists():
                        return user.first()
                return None
            if type(user) != AnonymousUser:
                return user
            return None
        except Exception as e:
            return None

    def set_services_price(self, price, pre_price=0):
        services_price = self.settings.get('services_price')
        if services_price is None:
            services_price = 0
        services_price += price
        services_price -= pre_price
        self.settings['services_price'] = services_price
        self.save()
