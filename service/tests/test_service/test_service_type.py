from rest_framework import status

from core.standard_test import StandardTest
from service.models import ServiceType


class ServiceTypeTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.admin = cls.create_admin_user()
        cls.user = cls.create_user()
        cls.service_type = cls.create_model_object('service:ServiceType', num=5)

    # post
    def test_post_successful_service_type(self):
        self.login_with_user(self.admin.phone)
        res = self.create_request_with_response('service:service_type', method='POST', data={
            'name': 'test name',
            'translate': 'تست'
        }, title='successful create service type')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        service = ServiceType.objects.get(pk=12)
        self.custom_assert_equal(res, service.name, 'test name', 'name')
        self.custom_assert_equal(res, service.translate, 'تست', 'translate')

    def test_post_unsuccessful_service_type_without_login(self):
        res = self.create_request_with_response('service:service_type', method='POST', data={
            'name': 'test name',
            'translate': 'تست'
        }, title='unsuccessful create service type without login')

        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_post_unsuccessful_service_type_without_permission(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service_type', method='POST', data={
            'name': 'test name',
            'translate': 'تست'
        }, title='unsuccessful create service type without permission')

        self.custom_assert_equal(res, res.status_code, status.HTTP_403_FORBIDDEN, 'status')

    # put
    def test_put_successful_service_type(self):
        self.login_with_user(self.admin.phone)
        res = self.create_request_with_response('service:service_type', method='PUT', data={
            'id': self.service_type[0].id,
            'name': 'test edited name',
            'translate': 'ادیت تست',
        }, title='successful put service type')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        service_type = ServiceType.objects.get(pk=7)
        self.custom_assert_equal(res, service_type.name, 'test edited name', 'name')
        self.custom_assert_equal(res, service_type.translate, 'ادیت تست', 'translate')

    def test_put_unsuccessful_service_type_without_login(self):
        res = self.create_request_with_response('service:service_type', method='PUT', data={
            'id': self.service_type[0].id,
            'name': 'test edited name',
            'translate': 'ادیت تست',
        }, title='unsuccessful put service type without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_put_unsuccessful_service_type_without_permission(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service_type', method='PUT', data={
            'id': self.service_type[0].id,
            'name': 'test edited name',
            'translate': 'ادیت تست',
        }, title='unsuccessful put service type without permission')
        self.custom_assert_equal(res, res.status_code, status.HTTP_403_FORBIDDEN, 'status')

    # delete
    def test_delete_successful_service_type(self):
        self.login_with_user(self.admin.phone)
        res = self.create_request_with_response('service:service_type', method='DELETE', data={
            'id': self.service_type[0].id,
        }, title='successful delete service type')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

    def test_delete_unsuccessful_service_without_login(self):
        res = self.create_request_with_response('service:service_type', method='DELETE', data={
            'id': self.service_type[0].id,
        }, title='unsuccessful delete service type without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_delete_unsuccessful_service_without_permission(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service_type', method='DELETE', data={
            'id': self.service_type[0].id,
        }, title='unsuccessful delete service type without permission')
        self.custom_assert_equal(res, res.status_code, status.HTTP_403_FORBIDDEN, 'status')

    # list
    def test_get_successful_service_type_list(self):
        self.login_with_user(self.admin.phone)
        res = self.create_request_with_response('service:service_type', method='GET',
                                                title='successful get service type list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 5, 'data')

    def test_get_successful_user_service_type_list(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:user_service_types', method='GET',
                                                title='successful get user service type list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 5, 'status')

    def test_post_successful_user_service_type(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:user_service_types', method='POST',
                                                title='successful post user service type',
                                                data={'services': [9, 10, 11]})
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        res = self.create_request_with_response('account:profile', method='GET')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'profile status')
        self.custom_assert_equal(res, res.data.get('data').get('user').get('user_services'), [9, 10, 11], 'services')

    def test_post_unsuccessful_user_service_type_with_wrong_id(self):
        self.login_with_user(self.admin.phone)
        res = self.create_request_with_response('service:user_service_types', method='POST',
                                                title='unsuccessful post user service type with wrong id',
                                                data={'services': [404]})
        self.custom_assert_equal(res, res.status_code, status.HTTP_400_BAD_REQUEST, 'status')
        self.custom_assert_equal(res, res.data.get('message'), 'سرویس به درستی انتخاب نشده است', 'message')

    def test_post_unsuccessful_user_service_type_without_login(self):
        res = self.create_request_with_response('service:user_service_types', method='POST',
                                                title='unsuccessful post user service type without login',
                                                data={'services': [1]})
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')
