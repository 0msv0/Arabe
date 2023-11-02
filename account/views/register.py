import hashlib

from django.conf import settings
from django.contrib.auth import login
from django.core.cache import cache
from drf_yasg.utils import swagger_auto_schema
from rest_framework_simplejwt.tokens import RefreshToken

from account.serializers import RegisterGetParam, User
from account.utils import is_valid_phone, check_password
from common.consts import RedisKeys
from common.ratelimit import RateLimit
from core.decorators import validate_data


class Register(RateLimit):
    def __init__(self, **kwargs: any):
        super().__init__(**kwargs)
        self._user = None

    def set_token(self, user):
        token = RefreshToken.for_user(user)
        self._data = {
            "refresh": str(token),
            "access": str(token.access_token),
        }
        self.log_info(identifier='info1009', msg='create jwt token')
        self._status_code = 200

    def check_otp(self) -> bool:
        otp = cache.get(RedisKeys.OTP(self._phone))
        if otp:
            if otp == hashlib.sha256(self.get_param('otp').encode(encoding='UTF-8')).hexdigest():
                cache.delete(RedisKeys.OTP(self._phone))
                cache.delete(RedisKeys.OTP_COUNT(self._ip))
                cache.delete(RedisKeys.REGISTER_COUNT(self._ip))
                return True
            else:
                self._data = "کد اعتبار سنجی اشتباه وارد شده است"
                self._status_code = 400
                self.log_warning(identifier='err1300', msg='wrong otp')
        else:
            self._data = "کد اعتبار سنجی منقضی شده است"
            self._status_code = 400
            self.log_warning(identifier='err1301', msg='expired otp')
        self.add_task_count()
        return False

    def get_custom_response(self):
        if self._status_code == 200:
            return self.response_200_custom(data=self._data, message="ثبت نام با موفقیت انجام شد")
        if self._status_code == 400:
            return self.response_400(message=self._data)

    def phone_validate(self) -> bool:
        if not is_valid_phone(self._phone):
            self._data = "شماره وارد شده معتبر نیست"
            self._status_code = 400
            self.log_warning(identifier='err1302', msg='invalid number')
            self.add_task_count()
            return False
        if User.objects.filter(phone=self._phone).exists():
            self._data = "شماره وارد شده تکراری است"
            self._status_code = 400
            self.log_warning(identifier='err1303', msg='number exists')
            self.add_task_count()
            return False
        return True

    def create_user(self) -> bool:
        self._user = User.objects.create_user(phone=self._phone, password=self.get_param('password'))
        if not self._user:
            self._data = "مشکلی در ساخت کاربر به وجود آمده است"
            self._status_code = 400
            self.log_warning(identifier='err1304', msg='create user field')
            return False
        self.set_token(self._user)
        # login(self.request, self._user)
        return True

    @swagger_auto_schema(
        request_body=RegisterGetParam(),
        tags=["authentication"],
        responses={200: 'ثبت نام با موفقیت انجام شد',
                   400: 'نام کاربری معتبر نیست,\n'
                        'شماره وارد شده تکراری است,\n'
                        'مشکلی در ساخت کاربر به وجود آمده است,\n'
                        'درخواست شما با مشکلی رو به رو شده است'}
    )
    @validate_data(RegisterGetParam)
    def post(self, request):
        """
        ثبت نام در سایت

        register to site
        """
        try:
            self._request = request
            self.initialize('register')

            if settings.SERVER_MODE == "cloud" and self.check_blacklist():
                return self.get_custom_response()

            if settings.SERVER_MODE == "cloud" and self.check_task_limit():
                return self.get_custom_response()

            self._phone = self.get_param('phone')
            if not self.phone_validate():
                return self.get_custom_response()

            if not check_password(self.get_param('password')):
                self._data = "رمز وارد شده معتبر نیست"
                self._status_code = 400
                return self.get_custom_response()

            if not self.check_otp():
                return self.get_custom_response()

            if not self.create_user():
                return self.get_custom_response()

            self._status_code = 200
            self.log_info(identifier='info1305', msg=f'register user {self._phone}')
            return self.get_custom_response()
        except Exception as e:
            self.log_error(identifier='err1306', msg=str(e), stack_info=True)
            self._data = "درخواست شما با مشکلی رو به رو شده است"
            self._status_code = 400
            return self.get_custom_response()
