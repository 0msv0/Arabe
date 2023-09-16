import datetime

from rest_framework import status

from core.standard_test import StandardTest


class DashboardTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.services = []
        cls.fuels = []
        cls.repairs = []

        cls.user = cls.create_user()
        cls.admin = cls.create_admin_user()
        cls.article = cls.create_model_object('article:Article')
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

    def test_get_successful_dashboard(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('article:article', method='GET',
                                                data={'uuid': self.article[0].uuid})

        res = self.create_request_with_response('account:dashboard', method='GET',
                                                title='successful get dashboard')

        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data').get('services')), 4, 'services')
        self.custom_assert_equal(res, res.data.get('data').get('articles')[0].get('uuid'), str(self.article[0].uuid),
                                 'articles')
        self.custom_assert_equal(res, res.data.get('data').get('total_cost'), 0, 'total_cost')
        self.custom_assert_equal(res, res.data.get('data').get('this_month_cost'), 300000, 'this_month_cost')
        self.custom_assert_equal(res, res.data.get('data').get('last_month_cost'), 0, 'last_month_cost')
        self.custom_assert_equal(res, res.data.get('data').get('graph_data')[0].get('value'), 200000,
                                 'first graph data')
        self.custom_assert_equal(res, res.data.get('data').get('graph_data')[2].get('value'), 300000,
                                 'third graph data')

    def test_get_unsuccessful_dashboard_without_login(self):
        res = self.create_request_with_response('account:dashboard', method='GET',
                                                title='unsuccessful get dashboard without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_get_successful_admin_dashboard(self):
        self.login_with_user(self.admin.phone)

        res = self.create_request_with_response('account:admin_dashboard', method='GET',
                                                title='successful get admin dashboard')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, res.data.get('data'),
                                 {'services_count': 4, 'user_count': 2, 'total_transaction': None}, 'status')

    def test_get_unsuccessful_admin_dashboard_without_login(self):
        res = self.create_request_with_response('account:admin_dashboard', method='GET',
                                                title='unsuccessful get admin dashboard without login')
        self.custom_assert_equal(res, res.status_code, status.HTTP_401_UNAUTHORIZED, 'status')

    def test_get_unsuccessful_admin_dashboard_without_permission(self):
        self.login_with_user(self.user.phone)
        res = self.create_request_with_response('account:admin_dashboard', method='GET',
                                                title='unsuccessful get admin dashboard without permission')
        self.custom_assert_equal(res, res.status_code, status.HTTP_403_FORBIDDEN, 'status')
