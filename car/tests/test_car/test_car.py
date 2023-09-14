from rest_framework import status

from car.models import Car
from core.standard_test import StandardTest


class CarTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.user = cls.create_user()

    def test_post_successful_car(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('car:set_mileage', method='POST', data={
            'mileage': 50000
        }, title='successful set new mileage')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        car = Car.objects.get(user=self.user)
        self.custom_assert_equal(res, car.mileage, 50000, 'data')
