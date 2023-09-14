from rest_framework import status

from car.models import Car
from core.standard_test import StandardTest
from fuel.models import Fuel
from repair.models import Repair


class RepairTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user()
        cls.repair = cls.create_model_object('repair:Repair', data={'user': cls.user})

    # post
    def test_post_successful_repair(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('repair:repair', method='POST', data={
            'title': 'test title',
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'registration_date': 1694532115000
        }, title='successful create repair')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        repair = Repair.objects.get(pk=self.repair[0].pk)
        self.custom_assert_equal(res, repair.title, 'test title', 'title')
        self.custom_assert_equal(res, repair.user, self.user, 'user')
        self.custom_assert_equal(res, repair.cost, 50000, 'cost')
        self.custom_assert_equal(res, repair.last_mileage, 50000, 'last mileage')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 50000, 'car mileage')

    def test_post_unsuccessful_repair_without_login(self):
        res = self.create_request_with_response('repair:repair', method='POST', data={
            'title': 'test title',
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'registration_date': 1694532115000
        }, title='unsuccessful create repair without login')

        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # get
    def test_get_successful_repair(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('repair:repair', method='GET', data={
            'uuid': self.repair[0].uuid
        }, title='successful get repair')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        excepted = {'uuid': str(self.repair[0].uuid),
                    'title': 'test title',
                    'cost': 50000,
                    'last_mileage': 50000}
        self.custom_assert_equal(res, excepted.items() <= res.data.get('data').items(), True, 'data')

    def test_get_unsuccessful_repair_without_login(self):
        res = self.create_request_with_response('repair:repair', method='GET', data={
            'uuid': self.repair[0].uuid
        }, title='unsuccessful get repair without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # put
    def test_put_successful_repair(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('repair:repair', method='PUT', data={
            'uuid': self.repair[0].uuid,
            'title': 'test edited title',
            'cost': 1000,
            'last_mileage': 60000,
        }, title='successful put repair')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        repair = Repair.objects.get(pk=1)
        self.custom_assert_equal(res, repair.title, 'test edited title', 'title')
        self.custom_assert_equal(res, repair.user, self.user, 'user')
        self.custom_assert_equal(res, repair.cost, 1000, 'cost')
        self.custom_assert_equal(res, repair.last_mileage, 60000, 'last mileage')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 60000, 'car mileage')

    def test_put_unsuccessful_repair_without_login(self):
        res = self.create_request_with_response('repair:repair', method='PUT', data={
            'uuid': self.repair[0].uuid,
            'cost': 1000,
            'last_mileage': 60000,
        }, title='successful put fuel')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # delete
    def test_delete_successful_repair(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('repair:repair', method='DELETE', data={
            'uuid': self.repair[0].uuid,
        }, title='successful delete repair')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

    def test_delete_unsuccessful_repair_without_login(self):
        res = self.create_request_with_response('repair:repair', method='DELETE', data={
            'uuid': self.repair[0].uuid,
        }, title='unsuccessful delete repair without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # list
    def test_get_successful_repair_list(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('repair:repair_list', method='GET', title='successful get repair list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'data')

    def test_get_unsuccessful_repair_list_without_login(self):
        res = self.create_request_with_response('repair:repair_list', method='GET', title='successful get repair list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # report
    def test_get_successful_repair_report(self):
        self.login_with_user(self.user.phone)
        self.create_model_object('repair:Repair', data={'user': self.user}, num=4)
        res = self.create_request_with_response('repair:repair_report', method='GET',
                                                title='successful get repair report')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'count': 5, 'average_difference': 0, 'average_cost': 50000, 'total_cost': 250000},
                                 'status')
