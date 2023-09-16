import inspect
import os
import random
import string
import sys
import traceback
from importlib import import_module

from django.contrib.auth import login, authenticate
from django.urls import reverse
from faker import Faker
from rest_framework.response import Response
from rest_framework.test import APITestCase

from account.models import User


class StandardTest(APITestCase):
    @staticmethod
    def create_user(phone: str = '09132223344', password: str = 'pass', first_name=None, last_name=None,
                    random_phone=False) -> User:
        try:
            return User.objects.get(phone=phone)
        except:
            faker_obj = StandardFaker()
            if random_phone:
                phone = faker_obj.get_phone()
            if not first_name:
                first_name = faker_obj.get_first_name()
            if not last_name:
                last_name = faker_obj.get_last_name()

            user = User.objects.create_user(phone=phone,
                                            password=password,
                                            first_name=first_name,
                                            last_name=last_name)
            return user

    @staticmethod
    def create_admin_user(phone: str = '09132223344', first_name=None, last_name=None) -> User:
        user = StandardTest.create_user(phone, first_name=first_name, last_name=last_name)
        user.is_admin = True
        user.save()
        return user

    def login_with_user(self, phone='09132223344', password='pass'):
        self.create_request_with_response('account:login', method='POST', data={
            'phone': phone, 'password': password
        })

    @staticmethod
    def create_model_object(object_type, data: dict = {}, num: int = 1) -> any:
        # import obj_creator with object_type and create that object with fake, default or entered data
        temp_type = object_type.split(':')
        module = import_module(f'.factory', package=f'{temp_type[0]}')
        factory = getattr(module, f'{temp_type[1]}Factory')
        obj = []
        for _ in range(num):
            obj.append(factory(**data))
        return obj

    def get_test_cases(self, filename: str, func_name: str) -> list:
        # import test_cases from that folder
        module = import_module(
            f'.test_cases', package=self.__create_module_path(filename))
        return getattr(module, func_name)

    @staticmethod
    def __create_module_path(filename: str) -> str:
        # convert file path to module pass
        # example: user/view/user.py to user.view
        path = os.path.relpath(filename)
        module_path = path.replace('/', '.')[:-3]
        return module_path.rsplit('.', 1)[0]

    def assert_response(self, res: Response, expected_res: dict) -> None:
        # check response with expected response from test cases
        try:
            for key, value in expected_res.items():
                if key == '_status_code':
                    self.assertEqual(res.status_code, value)
                elif key == '_success':
                    self.assertEqual(res.data.get('success'), value)
                elif key == '_message':
                    self.assertEqual(res.data.get('message'), value)
                elif key == '_data':
                    self.assertEqual(res.data.get('data'), value)
                elif key == '_array':
                    self.assertEqual(res.data.get('data')[value.get('num')].get(
                        value.get('field')), value.get('value'))
                else:
                    self.assertEqual(res.data.get('data').get(key), value)

            print("\033[32mDone\033[0m")
        except:
            self.print_traceback(res)

    @staticmethod
    def print_traceback(res: Response) -> None:
        print("\x1b[31mFailed\033[0m")
        print("\n\x1b[31mresponse:", res.data, "\033[0m", '\n')
        traceback.print_exc()
        print('\n')

    def create_request(self, reverse_url: str, title='') -> None:
        # get file name
        calling_frame = inspect.currentframe().f_back
        filename = calling_frame.f_code.co_filename

        # get function name
        function_name = inspect.stack()[1][3]

        # get method from second word of function name
        method = function_name.split('_')[1].upper()

        METHOD = {
            'GET': self.client.get,
            'POST': self.client.post,
            'PUT': self.client.put,
            'DELETE': self.client.delete
        }

        # send request for each test case and assert response
        print(f"\n\x1b[33mTesting {title}\033[0m", reverse(reverse_url), method)
        for test_case in self.get_test_cases(filename, function_name):
            response = METHOD.get(method.upper())(
                reverse(reverse_url), test_case.get('data'))
            print("\033[34mCheck\033[0m", test_case.get('title'), end=' ')
            self.assert_response(response, test_case.get('response'))

    def create_request_with_response(self, reverse_url: str, method: str, data: dict = None, title=None) -> Response:
        if title is not None:
            print(f"\n\x1b[33mTesting {title}\033[0m", reverse(reverse_url), method)

        # create casual request and return response
        METHOD = {
            'GET': self.client.get,
            'POST': self.client.post,
            'PUT': self.client.put,
            'DELETE': self.client.delete
        }
        return METHOD.get(method.upper())(reverse(reverse_url), data)

    def custom_assert_equal(self, response: Response, data: any, expected_data: any, title: str) -> None:
        try:
            print("\033[34mCheck\033[0m", title, end=' ')
            self.assertEqual(data, expected_data)
            print("\033[32mDone\033[0m")
        except:
            self.print_traceback(response)


class StandardFaker:
    def __init__(self):
        self.faker = Faker()

    def set_seed(self, seed: int):
        if seed is not None:
            Faker.seed(seed)

    def get_first_name(self) -> str:
        return self.faker.name().split()[0]

    def get_last_name(self) -> str:
        return self.faker.name().split()[1]

    def get_phone(self) -> str:
        phone = '09'
        for _ in range(9):
            phone += random.choice(string.digits)
        return phone

    def get_text(self) -> str:
        return self.faker.text()

    def get_name(self, num: int = 2) -> str:
        text = self.faker.text()
        return " ".join(text.split()[:num])

    def get_email(self):
        return self.faker.email()
