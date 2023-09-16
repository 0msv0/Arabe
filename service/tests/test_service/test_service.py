from collections import OrderedDict

from rest_framework import status

from car.models import Car
from core.standard_test import StandardTest
from service.models import Service


class ServiceTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user()
        cls.service_type = cls.create_model_object('service:ServiceType')
        cls.service = cls.create_model_object('service:Service', data={'user': cls.user, 'type': cls.service_type[0]})

    # post
    def test_post_successful_service(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service', method='POST', data={
            'title': 'test title',
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'registration_date': 1694532115000,
            'reminder_date': 1694532215000,
            'reminder_mileage': 60000,
            'send_sms': True,
            'type_id': 6
        }, title='successful create service')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        service = Service.objects.get(pk=15)
        self.custom_assert_equal(res, service.title, 'test title', 'title')
        self.custom_assert_equal(res, service.send_sms, True, 'send sms')
        self.custom_assert_equal(res, service.sent_notif, False, 'sent notif')
        self.custom_assert_equal(res, service.reminder_mileage, 60000, 'reminder mileage')
        self.custom_assert_equal(res, service.user, self.user, 'user')
        self.custom_assert_equal(res, service.cost, 5000, 'cost')
        self.custom_assert_equal(res, service.last_mileage, 50000, 'last mileage')
        self.custom_assert_equal(res, service.type, self.service_type[0], 'service type')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 50000, 'car mileage')

    def test_post_unsuccessful_repair_without_login(self):
        res = self.create_request_with_response('service:service', method='POST', data={
            'title': 'test title',
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'registration_date': 1694532115000,
            'reminder_date': 1694532215000,
            'reminder_mileage': 60000,
            'send_sms': True
        }, title='unsuccessful create service without login')

        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # get
    def test_get_successful_service(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service', method='GET', data={
            'uuid': self.service[0].uuid
        }, title='successful get service')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        excepted = {'uuid': str(self.service[0].uuid),
                    'title': 'test title',
                    'type': OrderedDict([('id', 6), ('name', 'title 5'), ('translate', 'تعویض روغن موتور')]),
                    'send_sms': True,
                    'cost': 50000,
                    'last_mileage': 50000,
                    'reminder_mileage': 60000,
                    'remaining_mileage': 60000}
        self.custom_assert_equal(res, excepted.items() <= res.data.get('data').items(), True, 'data')

    def test_get_unsuccessful_service_without_login(self):
        res = self.create_request_with_response('service:service', method='GET', data={
            'uuid': self.service[0].uuid
        }, title='unsuccessful get service without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # put
    def test_put_successful_service(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service', method='PUT', data={
            'uuid': self.service[0].uuid,
            'title': 'test edited title',
            'cost': 1000,
            'last_mileage': 60000,
            'send_sms': False,
            'reminder_mileage': 6000,
        }, title='successful put service')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        service = Service.objects.get(pk=10)
        self.custom_assert_equal(res, service.title, 'test edited title', 'title')
        self.custom_assert_equal(res, service.user, self.user, 'user')
        self.custom_assert_equal(res, service.cost, 1000, 'cost')
        self.custom_assert_equal(res, service.last_mileage, 60000, 'last mileage')
        self.custom_assert_equal(res, service.reminder_mileage, 6000, 'reminder mileage')
        self.custom_assert_equal(res, service.send_sms, False, 'send sms')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 60000, 'car mileage')

    def test_put_unsuccessful_service_without_login(self):
        res = self.create_request_with_response('service:service', method='PUT', data={
            'uuid': self.service[0].uuid,
            'cost': 1000,
            'last_mileage': 60000,
        }, title='unsuccessful put service without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # delete
    def test_delete_successful_service(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service', method='DELETE', data={
            'uuid': self.service[0].uuid,
        }, title='successful delete service')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

    def test_delete_unsuccessful_service_without_login(self):
        res = self.create_request_with_response('service:service', method='DELETE', data={
            'uuid': self.service[0].uuid,
        }, title='unsuccessful delete service without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # list
    def test_get_successful_service_list(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('service:service_list', method='POST',
                                                title='successful get service list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'data')

    def test_get_unsuccessful_service_list_without_login(self):
        res = self.create_request_with_response('service:service_list', method='POST',
                                                title='unsuccessful get service list without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # report
    def test_get_successful_repair_report(self):
        self.login_with_user(self.user.phone)
        self.create_model_object('service:Service', data={'user': self.user, 'type': self.service_type[0]}, num=4)
        res = self.create_request_with_response('service:service_report', method='GET',
                                                title='successful get service report')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'count': 5, 'average_difference': 0, 'average_cost': 50000,
                                  'total_cost': 250000, 'total_remaining_services': 5}, 'status')
