from rest_framework import status

from core.standard_test import StandardTest


class LoginTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.create_user('09129998877')
        cls.user = cls.create_user(random_phone=True)

    def test_post_successful_login(self):
        self.create_request('account:login', 'successful login')

    def test_post_unsuccessful_with_wrong_inputs(self):
        self.create_request('account:login', 'unsuccessful login with wrong inputs')

    def test_post_successful_login_otp(self):
        otp_res = self.create_request_with_response('account:OTP', 'POST', data={
            'phone': self.user.phone
        })
        res = self.create_request_with_response('account:login', 'POST', {
            'phone': self.user.phone,
            'password': otp_res.data.get('data').get('otp'),
            'method': 'otp'
        }, title='successful login with otp')
        self.custom_assert_equal(otp_res, otp_res.status_code, status.HTTP_200_OK, 'otp response')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

    def test_post_unsuccessful_login_wrong_otp(self):
        res = self.create_request_with_response('account:login', 'POST', {
            'phone': self.user.phone,
            'password': '12345',
            'method': 'otp'
        }, title='unsuccessful login with wrong otp')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'کد اعتبار سنجی منقضی شده است', 'message')
