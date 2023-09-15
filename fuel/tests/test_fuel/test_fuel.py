from rest_framework import status

from car.models import Car
from core.standard_test import StandardTest
from fuel.models import Fuel


class FuelTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user()
        cls.fuel = cls.create_model_object('fuel:Fuel', data={'user': cls.user})

    # post
    def test_post_successful_Fuel(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('fuel:fuel', method='POST', data={
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'fuel_liter': 10,
            'registration_date': 1694532115000
        }, title='successful create fuel')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        fuel = Fuel.objects.get(pk=6)
        self.custom_assert_equal(res, fuel.user, self.user, 'user')
        self.custom_assert_equal(res, fuel.cost, 50000, 'cost')
        self.custom_assert_equal(res, fuel.last_mileage, 50000, 'last mileage')
        self.custom_assert_equal(res, fuel.fuel_liter, 10, 'fuel liter')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 50000, 'car mileage')

    def test_post_unsuccessful_Fuel_without_login(self):
        res = self.create_request_with_response('fuel:fuel', method='POST', data={
            'description': 'desc',
            'cost': 5000,
            'last_mileage': 50000,
            'fuel_liter': 10,
            'registration_date': 1694532115000
        }, title='unsuccessful create fuel without login')

        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # get
    def test_get_successful_Fuel(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('fuel:fuel', method='GET', data={
            'uuid': self.fuel[0].uuid
        }, title='successful get fuel')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        excepted = {'uuid': str(self.fuel[0].uuid),
                    'cost': 50000,
                    'last_mileage': 50000,
                    'fuel_liter': 10}
        self.custom_assert_equal(res, excepted.items() <= res.data.get('data').items(), True, 'data')

    def test_get_unsuccessful_Fuel_without_login(self):
        res = self.create_request_with_response('fuel:fuel', method='GET', data={
            'uuid': self.fuel[0].uuid
        }, title='unsuccessful get fuel without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # put
    def test_put_successful_Fuel(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('fuel:fuel', method='PUT', data={
            'uuid': self.fuel[0].uuid,
            'cost': 1000,
            'last_mileage': 60000,
            'fuel_liter': 20
        }, title='successful put fuel')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        fuel = Fuel.objects.get(pk=1)
        self.custom_assert_equal(res, fuel.user, self.user, 'user')
        self.custom_assert_equal(res, fuel.cost, 1000, 'cost')
        self.custom_assert_equal(res, fuel.last_mileage, 60000, 'last mileage')
        self.custom_assert_equal(res, fuel.fuel_liter, 20, 'fuel liter')

        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 60000, 'car mileage')

    def test_put_unsuccessful_Fuel_without_login(self):
        res = self.create_request_with_response('fuel:fuel', method='PUT', data={
            'uuid': self.fuel[0].uuid,
            'cost': 1000,
            'last_mileage': 60000,
            'fuel_liter': 20
        }, title='unsuccessful put fuel without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # delete
    def test_delete_successful_Fuel(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('fuel:fuel', method='DELETE', data={
            'uuid': self.fuel[0].uuid,
        }, title='successful delete fuel')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

    def test_delete_unsuccessful_Fuel_without_login(self):
        res = self.create_request_with_response('fuel:fuel', method='DELETE', data={
            'uuid': self.fuel[0].uuid,
        }, title='unsuccessful delete fuel without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # list
    def test_get_successful_Fuel_list(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('fuel:fuel_list', method='GET', title='successful get fuel list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'data')

    def test_get_unsuccessful_Fuel_list_without_login(self):
        res = self.create_request_with_response('fuel:fuel_list', method='GET',
                                                title='unsuccessful get fuel list without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    # report
    def test_get_successful_Fuel_report(self):
        self.login_with_user(self.user.phone)
        self.create_model_object('fuel:Fuel', data={'user': self.user}, num=4)
        res = self.create_request_with_response('fuel:fuel_report', method='GET', title='successful get fuel report')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'count': 5, 'average_difference': 0, 'average_cost': 50000,
                                  'total_cost': 250000, 'total_mileage': 50000, 'avg_liter': 0.0}, 'status')
