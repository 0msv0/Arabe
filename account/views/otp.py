import hashlib
import random

from django.conf import settings
from django.core.cache import cache
from drf_yasg.utils import swagger_auto_schema

from account.models import User
from account.serializers import OTPParam
from account.utils import is_valid_phone
from common.common import CoreFunctions
from common.consts import RedisKeys
from common.ratelimit import RateLimit
from core.decorators import validate_data


# from notification.utils import send_panel_sms


class OTP(RateLimit):
    def phone_validate(self) -> bool:
        if not is_valid_phone(self._phone):
            self._message = "شماره وارد شده معتبر نیست."
            self._status_code = 400
            # self.log_warning(identifier='err8400', msg='invalid number')
            self.add_task_count()
            return False
        return True

    def check_unique_phone(self) -> bool:
        if User.objects.filter(phone=self._phone).exists():
            self._message = "شماره وارد شده در سامانه ثبت شده است."
            self._status_code = 400
            self.log_warning(identifier='err1100', msg='number exist')
            self.add_task_count()
            return False
        return True

    def check_send_otp(self) -> bool:
        if cache.get(RedisKeys.OTP(self._phone)):
            self._message = "رمز عبور یکبار مصرف برای شما از قبل ارسال شده است."
            self._status_code = 200
            self.log_info(identifier='info1100', msg=f'get duplicate otp for {self._phone}')
            self.add_task_count()
            return True
        return False

    def send_otp(self):
        otp = str(random.randint(10000, 99999))
        otp_hash = hashlib.sha256(otp.encode(encoding='UTF-8')).hexdigest()
        cache.set(RedisKeys.OTP(self._phone), otp_hash, 120)
        self.add_task_count()

        if settings.FAKE_SMS:
            self.log_info(identifier='info1101', msg=f'send fake otp for {self._phone}')
            self._data = {'phone': self._phone, 'otp': otp}
            self._message = "رمز عبور یکبار مصرف برای شما ارسال شد."
            self._status_code = 200
        else:
            self._data = {'phone': self._phone}
            self._message = "رمز عبور یکبار مصرف برای شما ارسال شد."
            # send_panel_sms(method="otp", receiver={self._phone: "-1"}, tokens={"token": otp})
            self.log_info(identifier='info1102', msg=f'send otp for {self._phone}')
            self._status_code = 200

    @swagger_auto_schema(
        request_body=OTPParam(),
        tags=["authentication"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'شماره تلفن همراه نامعتبر است.,\n'
                        'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @validate_data(OTPParam)
    def post(self, request):
        """
        ارسال کد یکبار مصرف

        send otp code
        """
        try:
            self._request = request
            self.initialize('otp')

            if settings.SERVER_MODE == "cloud" and self.check_blacklist():
                return self.get_custom_response()

            if settings.SERVER_MODE == "cloud" and self.check_task_limit():
                return self.get_custom_response()

            if not self.phone_validate():
                return self.get_custom_response()

            if CoreFunctions.get_boolean(self.get_param('is_unique_phone', False)):
                if not self.check_unique_phone():
                    return self.get_custom_response()

            if self.check_send_otp():
                return self.get_custom_response()

            self.send_otp()
            return self.get_custom_response()
        except Exception as e:
            self.log_error(identifier='err1105', msg=str(e), stack_info=True)
            self._message = "درخواست شما با مشکلی رو به رو شده است."
            self._status_code = 400
            return self.get_custom_response()
