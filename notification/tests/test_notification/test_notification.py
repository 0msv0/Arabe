from rest_framework import status

from core.standard_test import StandardTest
from notification.utils import test_only_check_notifications


class NotificationTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user()
        cls.service_type = cls.create_model_object('service:ServiceType')
        cls.service = cls.create_model_object('service:Service', data={'user': cls.user, 'type': cls.service_type[0]})

    def test_get_successful_notification_list(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('notification:notification_list', method='GET',
                                                title='successful get empty notification list')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 0, 'len data')
        test_only_check_notifications()
        res = self.create_request_with_response('notification:notification_list', method='GET',
                                                title='successful get notification list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'len data')

    def test_get_successful_notification_list_without_login(self):
        res = self.create_request_with_response('notification:notification_list', method='GET',
                                                title='unsuccessful get notification list without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_get_successful_notification(self):
        self.login_with_user(self.user.phone)
        test_only_check_notifications()
        res = self.create_request_with_response('notification:notification_list', method='GET')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'len data')
        uuid = str(res.data.get('data')[0].get('uuid'))
        res = self.create_request_with_response('notification:notification', method='GET', data={
            'uuid': uuid
        }, title='successful get notification')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        data = res.data.get('data')
        self.custom_assert_equal(res, data.get('uuid'), uuid, 'uuid')
        self.custom_assert_equal(res, data.get('receiver'), 15, 'receiver')
        self.custom_assert_equal(res, data.get('send_sms'), True, 'send_sms')
        self.custom_assert_equal(res, data.get('service').get('cost'), 50000, 'cost')
        self.custom_assert_equal(res, data.get('service').get('last_mileage'), 50000, 'last_mileage')
        self.custom_assert_equal(res, data.get('service').get('reminder_mileage'), 60000, 'reminder_mileage')
        self.custom_assert_equal(res, data.get('service').get('remaining_mileage'), 60000, 'remaining_mileage')

    def test_get_successful_notification_without_login(self):
        res = self.create_request_with_response('notification:notification', method='GET',
                                                title='unsuccessful get notification without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')
