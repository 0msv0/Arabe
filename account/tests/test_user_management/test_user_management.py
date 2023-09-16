from core.standard_test import StandardTest


class UserManagementTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.admin_user = cls.create_admin_user(phone='09131112233', first_name='hasan', last_name='naghibi')
        cls.user = cls.create_user(phone='09132223344', first_name='sadegh', last_name='alizede')
        cls.create_user(phone='09133334455', first_name='ali', last_name='mohammadi')

    def test_get_successful_user_list(self):
        self.login_with_user(self.admin_user.phone)
        self.create_request('account:user_info', 'successful get user list')

    def test_get_successful_user_info(self):
        self.login_with_user(self.admin_user.phone, password='pass')
        self.create_request('account:user_info', 'successful get user info')

    def test_get_successful_search_user_list(self):
        self.login_with_user(self.admin_user.phone, password='pass')
        self.create_request('account:user_info', 'successful get search in user list')

    def test_get_unsuccessful_user_list_with_permission_denied(self):
        self.login_with_user(self.user.phone)
        self.create_request('account:user_info', 'unsuccessful get user list with permission denied')

    def test_get_unsuccessful_user_list_without_login(self):
        self.create_request('account:user_info', 'unsuccessful get user list without login')
