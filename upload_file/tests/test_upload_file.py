
import os
from accounts.models import User

from common.startup_functions import insert_initial_data
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class Test_UploadFile(APITestCase):
    @classmethod
    def setUpTestData(cls):
        insert_initial_data()
        user1 = User.objects.create_user(phone="09111111111", password="password")

    def test_login_required(self):
        response = self.client.post(reverse("upload_file:avatar"))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_required_file(self):
        sample_login = {"username": "09111111111", "password": "password"}
        self.client.post(reverse("accounts:login"), sample_login)
        script_dir = os.path.dirname(__file__)
        response = self.client.post(reverse("upload_file:avatar"))
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['message'], 'ارسال فایل الزامی است.')

    def test_file_count(self):
        sample_login = {"username": "09111111111", "password": "password"}
        self.client.post(reverse("accounts:login"), sample_login)
        script_dir = os.path.dirname(__file__)
        image = open(script_dir + '/test_image.png', 'rb')
        data = {
            'file': [image, image]
        }
        response = self.client.post(reverse("upload_file:avatar"),data=data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['message'], "تعداد فایل ها از تعداد مجاز بیشتر است.")

    def test_upload_avatar(self):
        sample_login = {"username": "09111111111", "password": "password"}
        self.client.post(reverse("accounts:login"), sample_login)
        script_dir = os.path.dirname(__file__)
        image = open(script_dir + '/test_image.png', 'rb')
        data = {
            'file': image
        }
        response = self.client.post(reverse("upload_file:avatar"),data=data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data'], {'uploaded_files_pks': [1]})

    # def test_file_size(self):
    #     pass

    # def test_bad_file_name(self):
    #     pass

    # def test_bad_file_type(self):
    #     pass

