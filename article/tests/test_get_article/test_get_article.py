from rest_framework import status

from core.standard_test import StandardTest


class GetArticleTests(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.create_admin_user()
        cls.create_user('09139998877')
        user = cls.create_user()
        # print(user.__dict__)
        article = cls.create_model_object('article:Article', num=5, data={'title': 'test'})

        # for i in article:
        #     print(i.__dict__)
        # print(article.__dict__)

    def test_get_article(self):
        self.create_request('article:article')

    def test_post_article(self):
        self.create_request('article:article')

        # create custom request and assert without test case
        res = self.create_request_with_response('article:article', 'GET')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'test_without_data')
