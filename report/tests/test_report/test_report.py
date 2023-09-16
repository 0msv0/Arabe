import datetime

from rest_framework import status

from core.standard_test import StandardTest
from common.common import CoreFunctions as cf


class ReportTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.services = []
        cls.fuels = []
        cls.repairs = []

        cls.user = cls.create_user()
        cls.service_type = cls.create_model_object('service:ServiceType', num=2)
        cls.services.extend(cls.create_model_object('service:Service',
                                                    data={'user': cls.user, 'type': cls.service_type[0],
                                                          'registration_date': datetime.date.today() - datetime.timedelta(
                                                              days=60)}))
        cls.services.extend(cls.create_model_object('service:Service',
                                                    data={'user': cls.user, 'type': cls.service_type[1],
                                                          'registration_date': datetime.date.today() - datetime.timedelta(
                                                              days=60)}))
        cls.services.extend(cls.create_model_object('service:Service',
                                                    data={'user': cls.user, 'type': cls.service_type[0],
                                                          'reminder_date': datetime.date.today() + datetime.timedelta(
                                                              days=60)}))
        cls.services.extend(cls.create_model_object('service:Service',
                                                    data={'user': cls.user, 'type': cls.service_type[1],
                                                          'reminder_date': datetime.date.today() + datetime.timedelta(
                                                              days=60)}))

        cls.repairs.extend(cls.create_model_object('repair:Repair', data={'user': cls.user, }))
        cls.repairs.extend(cls.create_model_object('repair:Repair',
                                                   data={'user': cls.user,
                                                         'registration_date': datetime.date.today() - datetime.timedelta(
                                                             days=60)}))

        cls.fuels.extend(cls.create_model_object('fuel:Fuel', data={'user': cls.user}))
        cls.fuels.extend(cls.create_model_object('fuel:Fuel',
                                                 data={'user': cls.user,
                                                       'registration_date': datetime.date.today() - datetime.timedelta(
                                                           days=60)}))

    def test_get_successful_cost_report(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('report:cost_report', method='GET',
                                                title='successful get cost reports')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'service_cost': 200000, 'repair_cost': 100000, 'fuel_cost': 100000,
                                  'all_cost': 400000}, 'data')

    def test_get_successful_cost_report_with_date(self):
        self.login_with_user(self.user.phone)
        timestamp = cf.get_timestamp(datetime.date.today() - datetime.timedelta(days=40))
        res = self.create_request_with_response('report:cost_report', method='GET',
                                                data={'finish_date': int(timestamp)},
                                                title='successful get cost reports with date filter')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'service_cost': 100000, 'repair_cost': 50000, 'fuel_cost': 50000, 'all_cost': 200000},
                                 'data')

    def test_get_successful_cost_report_with_type(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('report:cost_report', method='GET',
                                                data={'filter_type': 'service'},
                                                title='successful get cost reports with type filter')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'), {'service_cost': 200000}, 'data')

    def test_get_successful_cost_report_with_type_and_name(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('report:cost_report', method='GET',
                                                data={'filter_type': 'service', 'filter_name': 'title 0'},
                                                title='successful get cost reports with type and name filter')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'), {'service_cost': 100000}, 'data')

    def test_get_unsuccessful_cost_report_without_login(self):
        res = self.create_request_with_response('report:cost_report', method='GET',
                                                title='unsuccessful get cost reports without login')

        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_post_successful_graph_report(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('report:graph_report', method='POST',
                                                title='successful get graph reports')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 12, 'len data')
        self.custom_assert_equal(res, res.data.get('data')[4].get('value'), 200000, 'first data')
        self.custom_assert_equal(res, res.data.get('data')[6].get('value'), 200000, 'second data')

    def test_post_successful_graph_report_with_filter(self):
        self.login_with_user(self.user.phone)
        timestamp = cf.get_timestamp(datetime.date.today() - datetime.timedelta(days=60))
        res = self.create_request_with_response('report:graph_report', method='POST',
                                                data={'start_date': int(timestamp)},
                                                title='successful get graph reports with date filter')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 12, 'len data')
        self.custom_assert_equal(res, res.data.get('data')[0].get('value'), 200000, 'first data')
        self.custom_assert_equal(res, res.data.get('data')[2].get('value'), 200000, 'second data')

    def test_post_unsuccessful_graph_report_without_login(self):
        res = self.create_request_with_response('report:graph_report', method='POST',
                                                title='unsuccessful get graph reports without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')
