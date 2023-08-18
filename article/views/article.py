from django.db.models import Q
from drf_yasg.utils import swagger_auto_schema

from article.serializer import *
from article.serializer import ArticleSerializer, PostArticleSerializer
from article.utils import create_article, update_article, set_latest_article
from common.common import CoreFunctions as cf
from core.standard_api import StandardApi
from core.decorators import is_admin, validate_data


class ArticleApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetArticleParam(),
        tags=["article"],
        responses={200: ArticleSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'آموزش مورد نظر یافت نشد.'},
    )
    @validate_data(GetArticleParam)
    def get(self, request):
        """
        مشاهده آموزش

        get article with article id or article url
        """
        try:
            try:
                print(self.get_param('uuid'))
                article = Article.objects.get(uuid=self.get_param('uuid'))
            except Exception as e:
                return self.response_404(message='آموزش مورد نظر یافت نشد.',
                                         error={'code': 'err2001', 'msg': 'article not found'})
            article.visits += 1
            article.save()

            set_latest_article(self.get_user(), article)
            # self.log_info(identifier='info2000', msg='get article')
            return self.response_200(query_set=article, serializer=ArticleSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        request_body=PostArticleSerializer(),
        tags=["article"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'آدرس آموزش تکراری است.,\n'
                        'کلمات کلیدی باید به صورت لیست باشد.,\n'
                        'در ساختن آموزش مشکلی به وجود آمده است.'}
    )
    @is_admin
    @validate_data(PostArticleSerializer)
    def post(self, request):
        """
        ساخت آموزش جدید

        Create new article
        """
        try:
            status, data, err = create_article(self.get_user(), self.get_params())
            if status:
                # self.log_info(identifier='info2010', msg='create article')
                return self.response_200(query_set=data, serializer=ArticleSerializer,
                                         message='درخواست شما با موفقیت انجام شد.')
            return self.response_400(message=data, error=err)

        except Exception as e:
            # self.log_error(identifier='err2013', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=DeleteArticleParam(),
        tags=["article"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'آموزش مورد نظر یافت نشد.'}
    )
    @is_admin
    @validate_data(DeleteArticleParam)
    def delete(self, request):
        """
        حذف آموزش
        
        Delete article with article id
        """
        try:
            try:
                data = Article.objects.get(uuid=self.get_param('uuid'))
            except:
                return self.response_404(message='آموزش مورد نظر یافت نشد.',
                                         error={'code': 'err2020', 'msg': 'article not found'})

            data.delete()
            # self.log_info(identifier='info2020', msg='delete article')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            # self.log_error(identifier='err2021', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        request_body=UpdateArticleSerializer(),
        tags=["article"],
        responses={200: ArticleSerializer,
                   400: 'آدرس آموزش تکراری است.,\n'
                        'کلمات کلیدی باید به صورت لیست باشد.,\n'
                        'در ساختن آموزش مشکلی به وجود آمده است.',
                   404: 'آموزش مورد نظر یافت نشد.'}
    )
    @is_admin
    @validate_data(UpdateArticleSerializer)
    def put(self, request):
        """
        بروزرسانی آموزش
        
        Update article fields
        """
        try:
            data = Article.objects.filter(uuid=self.get_param('uuid'))
            if not data:
                return self.response_404(message='آموزش مورد نظر یافت نشد.',
                                         error={'code': 'err2030', 'msg': 'article not found'})

            status, message, err = update_article(data, self.get_user(), self.get_params())

            if status:
                # self.log_info(identifier='err2030', msg='edit article')
                return self.response_200(query_set=data.first(), serializer=ArticleSerializer,
                                         message='درخواست شما با موفقیت انجام شد.')
            return self.response_400(message=message, error=err)

        except Exception as e:
            # self.log_error(identifier='err2034', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class ActiveArticleList(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetArticleSearchParam(),
        tags=["article"],
        responses={200: ArticleSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @validate_data(GetArticleSearchParam)
    def get(self, request):
        """
        مشاهده لیست آموزش فعال

        get active articles
        """
        try:
            search = self.get_param('search', '')
            data = Article.objects.filter(is_active=True).order_by('-created_at')

            if search != '':
                data = data.filter(
                    Q(title__contains=search) | Q(short_text__contains=search) | Q(text__contains=search))

            # self.log_info(identifier='info2040', msg='get active article list')
            return self.response_200(query_set=data, serializer=ArticleSerializer, paginate=True, sort=True)
        except Exception as e:
            # self.log_error(identifier='err2040', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class ArticleList(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetArticleListParam(),
        tags=["article"],
        responses={200: ArticleSerializer,
                   404: 'آموزش مورد نظر یافت نشد.'}
    )
    @is_admin
    @validate_data(GetArticleListParam)
    def get(self, request):
        """
        مشاهده لیست آموزش

        Get article list
        """
        try:
            data = Article.objects.all().order_by('-created_at')

            active_param = cf.get_boolean(self.get_param('active'))
            if active_param is not None:
                data = data.filter(is_active=active_param)

            # self.log_info(identifier='info2050', msg='get article list')
            return self.response_200(query_set=data, serializer=ArticleSerializer, paginate=True, sort=True)
        except Exception as e:
            # self.log_error(identifier='err2050', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
