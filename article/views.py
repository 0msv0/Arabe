from drf_yasg.utils import swagger_auto_schema

from article.models import Article
from article.serializer import ArticleSerializer, PostArticleSerializer, GetArticleSerializer
from core.decorators import validate_data
from core.standard_api import StandardApi


class ArticleApi(StandardApi):
    @staticmethod
    def comment_callback(serialized_data, db_instance, self_object):
        serialized_data['rating'] = 2
        return serialized_data

    @swagger_auto_schema(
        tags=["post"],
        responses={200: ArticleSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'خبر مورد نظر یافت نشد.'},
    )
    @validate_data(GetArticleSerializer)
    def get(self, request):
        try:
            pk = self.get_param('pk')
            article = Article.objects.get(pk=pk)
            return self.response_200(query_set=article, serializer=ArticleSerializer)
        except:
            return self.response_404(message='article not found')

    @swagger_auto_schema(
        request_body=PostArticleSerializer(),
        tags=["article"],
        responses={200: ArticleSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'خبر مورد نظر یافت نشد.'},
    )
    @validate_data(PostArticleSerializer)
    def post(self, request):
        article = Article.objects.all()
        return self.response_200(query_set=article, serializer=ArticleSerializer, paginate=True,
                                 data_callback_func=self.comment_callback, sort=True)
