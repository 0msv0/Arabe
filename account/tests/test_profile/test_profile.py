from rest_framework import status

from account.models import User
from car.models import Car
from core.standard_test import StandardTest


class ProfileTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user(first_name='sadegh', last_name='alizede')
        cls.car = cls.create_model_object('car:Car', data={'user': cls.user})

    def test_get_successful_profile(self):
        self.login_with_user(self.user.phone, password='pass')
        self.create_request('account:profile', 'successful get profile')

    def test_get_unsuccessful_profile(self):
        self.create_request('account:profile', 'unsuccessful get profile without login')

    def test_post_successful_profile(self):
        self.login_with_user(self.user.phone, password='pass')
        res = self.create_request_with_response('account:profile', method='POST', data={
            'first_name': 'hasan',
            'last_name': 'azizi',
            'location': 'yazd',
            'tag': 'iran 2',
            'model': 'L90',
            'previous_password': 'pass',
            'new_password': 'new_password'
        }, title='successful edit profile')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        user = User.objects.get(phone=self.user.phone)
        self.custom_assert_equal(res, user.first_name, 'hasan', 'first_name')
        self.custom_assert_equal(res, user.last_name, 'azizi', 'last_name')
        self.custom_assert_equal(res, user.location, 'yazd', 'location')

        car = Car.objects.filter(user=user).last()
        self.custom_assert_equal(res, car.model, 'L90', 'model')
        self.custom_assert_equal(res, car.tag, 'iran 2', 'tag')

    def test_post_unsuccessful_profile_without_login(self):
        res = self.create_request_with_response('account:profile', method='POST', data={
            'first_name': 'hasan',
            'last_name': 'azizi',
            'location': 'yazd',
            'tag': 'iran 2',
            'model': 'L90',
            'previous_password': 'pass',
            'new_password': 'new_password'
        }, title='unsuccessful edit profile without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'unauthorized', 'message')

    def test_post_unsuccessful_profile_wrong_password(self):
        self.login_with_user(self.user.phone, password='pass')
        res = self.create_request_with_response('account:profile', method='POST', data={
            'previous_password': 'pass1234',
            'new_password': 'new_password'
        }, title='unsuccessful edit profile with wrong previous password')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'رمز وارد شده صحیح نیست', 'message')

    def test_post_unsuccessful_profile_weak_password(self):
        self.login_with_user(self.user.phone, password='pass')
        res = self.create_request_with_response('account:profile', method='POST', data={
            'previous_password': 'pass',
            'new_password': '123'
        }, title='unsuccessful edit profile with weak password')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'رمز جدید معتبر نیست', 'message')
