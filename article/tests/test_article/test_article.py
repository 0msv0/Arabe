from rest_framework import status

from article.models import Article
from core.standard_test import StandardTest


class ArticleTest(StandardTest):
    @classmethod
    def setUpTestData(cls):
        cls.admin_user = cls.create_admin_user(phone='09131112233', first_name='hasan', last_name='naghibi')
        cls.user = cls.create_user()
        cls.article = cls.create_model_object('article:Article')

    # post
    def test_post_successful_article(self):
        self.login_with_user(self.admin_user.phone)
        res = self.create_request_with_response('article:article', method='POST',
                                                data={'title': 'test title', 'text': 'test text', 'is_active': True},
                                                title='successful post article')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')

        article = Article.objects.get(id=2)
        self.custom_assert_equal(res, article.title, 'test title', 'title')
        self.custom_assert_equal(res, article.text, 'test text', 'text')
        self.custom_assert_equal(res, article.is_active, True, 'is_active')
        self.custom_assert_equal(res, article.visits, 0, 'visit')

    def test_post_unsuccessful_article_without_login(self):
        self.create_request('article:article', 'unsuccessful create article without login')

    def test_post_unsuccessful_article_without_not_null_fields(self):
        self.login_with_user(self.admin_user.phone)
        self.create_request('article:article', 'unsuccessful create article without not null fields')

    def test_post_unsuccessful_article_without_permission(self):
        self.login_with_user(self.user.phone)
        self.create_request('article:article', 'unsuccessful create article without permission')

    # get
    def test_get_successful_article(self):
        res = self.create_request_with_response('article:article', method='GET',
                                                data={'uuid': self.article[0].uuid},
                                                title='successful get article')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        excepted = {'uuid': str(self.article[0].uuid),
                    'title': 'title 0',
                    'text': 'bla bla bla bla',
                    'banner': 'http://127.0.0.1:8000/static/base/img/default-article.gif',
                    'is_active': True,
                    'visits': 0}
        self.custom_assert_equal(res, excepted.items() <= res.data.get('data').items(), True, 'data')

    def test_get_unsuccessful_article_not_found(self):
        res = self.create_request_with_response('article:article', method='GET',
                                                data={'uuid': '234242342'},
                                                title='unsuccessful get article not found')
        self.custom_assert_equal(res, res.status_code, status.HTTP_404_NOT_FOUND, 'status')

    # list
    def test_get_successful_active_article_list(self):
        res = self.create_request_with_response('article:active_articles_list', method='GET',
                                                title='successful get article list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'data')

    def test_get_successful_article_list(self):
        self.login_with_user(self.admin_user.phone)
        res = self.create_request_with_response('article:articles_list', method='GET',
                                                title='successful get article list')
        self.custom_assert_equal(res, res.status_code, status.HTTP_200_OK, 'status')
        self.custom_assert_equal(res, len(res.data.get('data')), 1, 'data')

    def test_post_unsuccessful_article_list_without_login(self):
        self.create_request('article:article', 'unsuccessful get article list without login')

