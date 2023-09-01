import json
import time
from datetime import datetime

import jdatetime
from django.conf import settings
from django.utils import timezone


class CoreFunctions:
    @staticmethod
    def get_absolute_url(url: str) -> str:
        if url.startswith('http'):
            return url
        else:
            if url.startswith('/'):
                if settings.SSL_ENABLED:
                    return "https://" + settings.HOST_NAME + url
                else:
                    return "http://" + settings.HOST_NAME + url

    @staticmethod
    def get_timestamp(date: datetime) -> datetime.timestamp:
        try:
            return int(date.timestamp() * 1000)
        except:
            return time.mktime(date.timetuple()) * 1000

    @staticmethod
    def get_date(timestamp: int) -> datetime:
        tz = timezone.get_current_timezone()
        return timezone.datetime.fromtimestamp(timestamp / 1000, tz=tz)

    @staticmethod
    def convert_date_to_datetime(date: datetime.date) -> datetime:
        tz = timezone.get_current_timezone()
        return timezone.datetime.combine(date, datetime.min.time(), tzinfo=tz)

    @staticmethod
    def get_boolean(variable: any, default=None) -> bool:
        if variable in [True, "True", "true", 1, "1"]:
            return True
        elif variable in [False, "False", "false", 0, "0"]:
            return False
        return default

    @staticmethod
    def get_list(variable: any, default=None) -> list:
        if isinstance(variable, str):
            variable = eval(variable)
        if isinstance(variable, list):
            return variable
        return default

    @staticmethod
    def get_dict(variable: any, default=None) -> dict:
        if isinstance(variable, str):
            variable = eval(variable)
        if isinstance(variable, dict):
            return variable
        return default

    @staticmethod
    def get_int(variable: any, default=None) -> int:
        try:
            return int(variable)
        except:
            return default

    @staticmethod
    def get_json(variable: any, default=None) -> json:
        try:
            return json.loads(variable)
        except:
            return default

    @staticmethod
    def get_str(variable: any, default=None) -> str:
        try:
            return str(variable)
        except:
            return default

    @staticmethod
    def get_int_list(variable: any, default=None) -> list:
        try:
            variable_list = CoreFunctions.get_list(variable, default)
            temp_list = []
            for var in variable_list:
                temp_list.append(CoreFunctions.get_int(var, default))
            return temp_list
        except:
            return default

    @staticmethod
    def get_persian_date(data, string=False):
        try:
            _date = jdatetime.datetime.fromtimestamp(time.mktime(data.timetuple()))
        except:
            _date = jdatetime.datetime.fromtimestamp(data)

        if string:
            return str(_date.strftime("%Y/%m/%d"))
        return _date

    @staticmethod
    def get_month_date(last_month=False):
        j_days_in_month = [31, 31, 31, 31, 31, 31, 30, 30, 30, 30, 30, 29]

        year = jdatetime.datetime.now().year
        month = jdatetime.datetime.now().month
        if last_month:
            if month == 1:
                month = 13
                year -= 1
            month -= 1

        s_date = jdatetime.date(year=year, month=month, day=1).togregorian()
        f_date = jdatetime.date(year=year, month=month, day=j_days_in_month[month - 1]).togregorian()
        return s_date, f_date


class CheckType:
    @staticmethod
    def is_int(variable: any) -> bool:
        try:
            return isinstance(variable, int) or isinstance(variable, str) and variable.isdigit()
        except:
            return False

    @staticmethod
    def is_bool(variable: any) -> bool:
        try:
            return isinstance(variable, bool) or variable.lower() in ["true", "false"]
        except:
            return False

    @staticmethod
    def is_str(variable: any) -> bool:
        try:
            return isinstance(variable, str)
        except:
            return False

    @staticmethod
    def is_list(variable: any) -> bool:
        try:
            return isinstance(variable, list) or isinstance(eval(variable), list)
        except:
            return False

    @staticmethod
    def is_int_list(variable: any) -> bool:
        try:
            input_list = eval(variable) if isinstance(
                variable, str) else variable
            if not isinstance(input_list, list):
                return False

            for item in input_list:
                if isinstance(item, int) or isinstance(item, str) and item.isdigit():
                    continue
                return False
            return True
        except:
            return False

    @staticmethod
    def is_str_list(variable: any) -> bool:
        try:

            input_list = eval(variable) if isinstance(
                variable, str) else variable
            if not isinstance(input_list, list):
                return False

            for item in input_list:
                if not isinstance(item, str):
                    return False
            return True

        except:
            return False

    @staticmethod
    def is_json(variable: any) -> bool:
        try:
            json.loads(variable)
            return True
        except:
            return False
