from rest_framework import status

from core.standard_test import StandardTest


class ProfileTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user(first_name='sadegh', last_name='alizede')
        cls.car = cls.create_model_object('car:Car', data={'user': cls.user})

    def test_get_successful_profile(self):
        self.login_with_user(self.user.phone, password='pass')
        self.create_request('account:profile', 'successful get profile')
