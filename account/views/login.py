import hashlib

from django.conf import settings
from django.core.cache import cache
from django.utils.crypto import get_random_string
from drf_yasg.utils import swagger_auto_schema
from django.contrib.auth import authenticate, login, logout
from rest_framework_simplejwt.tokens import RefreshToken

from account.models import User
from account.serializers import LoginGetParam
from common.consts import RedisKeys
from common.ratelimit import RateLimit
from core.decorators import validate_data
from core.standard_api import StandardApi


# from notification.utils import send_system_notification


class Login(RateLimit):
    def __init__(self, **kwargs: any):
        super().__init__(**kwargs)
        self._phone = None
        self._password = None
        self._method = None

    def set_token(self, user):
        token = RefreshToken.for_user(user)
        self._data = {
            "refresh": str(token),
            "access": str(token.access_token),
        }
        self.log_info(identifier='info1009', msg='create jwt token')
        self._status_code = 200

    def otp_login(self) -> bool:
        otp = cache.get(RedisKeys.OTP(self._phone))
        if otp:
            if otp == hashlib.sha256(self._password.encode(encoding='UTF-8')).hexdigest():
                cache.delete(RedisKeys.OTP(self._phone))
                cache.delete(RedisKeys.OTP_COUNT(self._ip))
                cache.delete(RedisKeys.LOGIN_COUNT(self._ip))
                try:
                    user = User.objects.get(phone=self._phone)
                except User.DoesNotExist:
                    user = User.objects.create_user(phone=self._phone,
                                                    password=get_random_string(10))
                    if not user:
                        self._message = "خطایی در ساخت کاربر به وجود آمده است"
                        self._status_code = 401
                        self.log_error(identifier='err1000', msg='create user field')
                        return False

                    user.settings['otp_register'] = True
                self.add_login_counter(user)
                user.save()
                # login(self._request, user)
                self.set_token(user)
                self._status_code = 200
                return True
            else:
                self._message = "کد اعتبار سنجی اشتباه وارد شده است"
                self._status_code = 401
                self.log_warning(identifier='err1001', msg='wrong otp')
        else:
            self._message = "کد اعتبار سنجی منقضی شده است"
            self._status_code = 401
            self.log_warning(identifier='err1002', msg='expired otp')
        self.add_task_count()
        return False

    def normal_login(self, request) -> bool:
        user = authenticate(username=self._phone, password=self._password)
        if user:
            # login(request, user)
            self.set_token(user)
            self._status_code = 200
            self.add_login_counter(user)
            user.save()

            cache.delete(RedisKeys.LOGIN_COUNT(self._ip))
            return True
        self.add_task_count()
        self._message = "کاربری با این شماره و رمز یافت نشد"
        self._status_code = 401
        self.log_warning(identifier='err1003', msg='user not found')
        return False

    def add_login_counter(self, user):
        if user.settings.get('login_counter') is None:
            user.settings['login_counter'] = 0
        user.settings['login_counter'] += 1

    def get_custom_response(self):
        if self._status_code == 400:
            self._status_code = 401

        if self._status_code == 200:
            return self.response_200_custom(data=self._data, message="خوش آمدید")
        elif self._status_code == 401:
            return self.response_401(data=self._data, message=self._message)
        else:
            return self.response_400(message=self._message)

    @swagger_auto_schema(
        request_body=LoginGetParam(),
        tags=["authentication"],
    )
    @validate_data(LoginGetParam)
    def post(self, request):
        """
        ورود به سایت

        login
        """
        try:
            self._request = request
            self.initialize('login')

            if settings.SERVER_MODE == "cloud" and self.check_blacklist():
                return self.get_custom_response()

            if settings.SERVER_MODE == "cloud" and self.check_task_limit():
                return self.get_custom_response()

            self._phone = self.get_param("phone")
            self._password = self.get_param("password")
            self._method = self.get_param("method", 'normal')

            if self._method == 'otp':
                self.otp_login()
                return self.get_custom_response()
            elif self._method == 'normal':
                self.normal_login(request)
                return self.get_custom_response()
        except Exception as e:
            self.log_error(identifier='err1004', msg=str(e), stack_info=True)
            self._message = "درخواست شما با مشکلی رو به رو شده است"
            self._status_code = 401
            return self.get_custom_response()


class Logout(StandardApi):
    @swagger_auto_schema(
        tags=["authentication"],
    )
    def post(self, request):
        """
        خروج از سایت

        logout
        """
        logout(request)
        return self.response_200_custom(message='درخواست شما با موفقیت انجام شد')
