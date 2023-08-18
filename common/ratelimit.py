from datetime import datetime

from django.core.cache import cache

from common.consts import RedisKeys
from core.standard_api import StandardApi
from config.utils import get_config_value


class RateLimit(StandardApi):
    def __init__(self, **kwargs: any):
        super().__init__(**kwargs)
        self._request = None
        self._ip = None
        self._user_task_count = 0
        self._task_count = 0
        self._task_per_sec = 0
        self._task_ban_sec = 0
        self._blacklist_info = None
        self._data = None
        self._message = None
        self._status_code = None
        self._phone = None
        self.task = None
        self._phone = None
        self._password = None
        self._method = None

    def initialize(self, task):
        self.set_ip()
        self.task = task
        self._user_task_count = cache.get(RedisKeys.RATE_LIMIT_COUNT(self.task, self._ip), 0)
        failed_task_info = get_config_value(namespace='rate_limit', key=f'{self.task}_limit')
        self._task_count = int(failed_task_info.get('count'))
        self._task_per_sec = int(failed_task_info.get('per_min')) * 60
        self._task_ban_sec = int(failed_task_info.get('ban_min')) * 60
        self._blacklist_info = cache.get(RedisKeys.RATE_LIMIT_BLACKLIST(self.task, self._ip))
        self._phone = self.get_param("phone")

    def set_ip(self):
        x_forwarded_for = self._request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self._request.META.get('REMOTE_ADDR')
        self._ip = ip

    def check_blacklist(self) -> bool:
        if self._blacklist_info:
            time_delta = datetime.now() - self._blacklist_info
            seconds = 60 - (time_delta.seconds % 60)
            minute = ((self._task_ban_sec - time_delta.seconds) % 3600) // 60
            hour = (self._task_ban_sec - time_delta.seconds) // 3600
            if seconds == 60:
                seconds = 0
            self._message = f"شما برای "
            if hour:
                self._message += f"{hour}" " ساعت"
            if hour and (minute or seconds):
                self._message += " و "
            if minute:
                self._message += f"{minute}" " دقیقه"
            if minute and seconds:
                self._message += " و "
            if seconds:
                self._message += f"{seconds}" " ثانیه"
            self._message += " مسدود شده اید. لطفا بعدا تلاش کنید."
            self._status_code = 400
            self.log_warning(identifier='err28000', msg='IP exists in the blacklist')
            return True
        return False

    def check_task_limit(self) -> bool:
        if self._user_task_count >= self._task_count:
            cache.set(RedisKeys.RATE_LIMIT_BLACKLIST(self.task, self._ip), datetime.now(), self._task_ban_sec)
            minute = (self._task_ban_sec % 3600) // 60
            hour = self._task_ban_sec // 3600
            self._message = f"شما برای "
            if hour:
                self._message += f"{hour}" " ساعت"
            if hour and minute:
                self._message += " و "
            if minute:
                self._message += f"{minute}" " دقیقه"
            self._message += " مسدود شده اید. لطفا بعدا تلاش کنید."
            self._status_code = 400
            self.log_warning(identifier='err28010', msg=f'IP blocking for excessive {self.task} requests')
            return True
        return False

    def get_custom_response(self):
        if self._status_code == 200:
            return self.response_200_custom(data=self._data, message=self._message)
        else:
            return self.response_400(message=self._message)

    def add_task_count(self):
        cache.set(RedisKeys.RATE_LIMIT_COUNT(self.task, self._ip), self._user_task_count + 1, self._task_per_sec)
