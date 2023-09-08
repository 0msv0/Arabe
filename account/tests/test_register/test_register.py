from rest_framework import status

from account.models import User
from core.standard_test import StandardTest, StandardFaker


class RegisterTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.create_admin_user()
        cls.user = cls.create_user()

    def test_successful_register(self):
        sf = StandardFaker()
        phone = sf.get_phone()
        otp_res = self.create_request_with_response('account:OTP', 'POST', print_title=False, data={
            'phone': phone,
            'is_unique_phone': True
        })
        res = self.create_request_with_response('account:register', 'POST', data={
            'phone': phone,
            'password': 'TestPass1322',
            'otp': otp_res.data.get('data').get('otp')
        }, title='successful register')
        self.custom_assert_equal(otp_res, otp_res.status_code, status.HTTP_200_OK, 'otp response')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        user = User.objects.filter(phone=phone).count()
        self.custom_assert_equal(res, user, 1, 'create in db')

    def test_unsuccessful_register_with_existing_number(self):
        res = self.create_request_with_response('account:OTP', 'POST', data={
            'phone': self.user.phone,
            'is_unique_phone': True
        }, title='unsuccessful register with existing phone number (err in otp)')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')

    def test_unsuccessful_register_with_existing_number_r(self):
        otp_res = self.create_request_with_response('account:OTP', 'POST', print_title=False, data={
            'phone': self.user.phone,
        })
        res = self.create_request_with_response('account:register', 'POST', data={
            'phone': self.user.phone,
            'password': 'TestPass1322',
            'otp': otp_res.data.get('data').get('otp')
        }, title='unsuccessful register with weak password (err in register)')
        self.custom_assert_equal(otp_res, otp_res.status_code, status.HTTP_200_OK, 'otp response')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'شماره وارد شده تکراری است', 'message')

    def test_unsuccessful_register_with_wrong_otp(self):
        sf = StandardFaker()
        phone = sf.get_phone()
        otp_res = self.create_request_with_response('account:OTP', 'POST', print_title=False, data={
            'phone': phone,
            'is_unique_phone': True
        })
        res = self.create_request_with_response('account:register', 'POST', data={
            'phone': phone,
            'password': 'TestPass1322',
            'otp': '12345'
        }, title='unsuccessful register with wrong otp')
        self.custom_assert_equal(otp_res, otp_res.status_code, status.HTTP_200_OK, 'otp response')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'کد اعتبار سنجی اشتباه وارد شده است', 'message')

    def test_unsuccessful_register_with_weak_password(self):
        sf = StandardFaker()
        phone = sf.get_phone()
        otp_res = self.create_request_with_response('account:OTP', 'POST', print_title=False, data={
            'phone': phone,
            'is_unique_phone': True
        })
        res = self.create_request_with_response('account:register', 'POST', data={
            'phone': phone,
            'password': '123',
            'otp': otp_res.data.get('data').get('otp')
        }, title='unsuccessful register with weak password')
        self.custom_assert_equal(otp_res, otp_res.status_code, status.HTTP_200_OK, 'otp response')
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'رمز وارد شده معتبر نیست', 'message')
