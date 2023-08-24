from django.db.models.functions import Concat
from drf_yasg.utils import swagger_auto_schema

from account.models import User
from account.serializers import BaseUserSerializer, UserSerializer, GetUserListParam
from core.decorators import is_admin, validate_data
from core.standard_api import StandardApi
from django.db.models import Value as V, Q, F


class UserInfo(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetUserListParam(),
        tags=['user management'],
        responses={200: BaseUserSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @is_admin
    @validate_data(GetUserListParam)
    def get(self, request, **kwargs):
        """
        مشاهده و جستجو در لیست کاربران

        get users list, with ability to search with some fields
        """
        pk = self.get_param('pk')
        search_text = self.get_param('search_text')
        order_by = self.get_param('order_by')

        try:
            if pk:
                user = User.objects.filter(pk=pk).order_by('-pk')
                # self.log_info(identifier='info8930', msg=f'get user info {user.first().phone}')
                return self.response_200(query_set=user, serializer=UserSerializer, paginate=True, sort=True)
            # start with group users if exist, else with all users...
            users = User.objects.all().order_by('-pk')

            if search_text:
                users = users.annotate(full_name=Concat('first_name', V(' '), 'last_name')). \
                    filter(Q(full_name__icontains=search_text) | Q(email__icontains=search_text) | Q(
                    phone__icontains=search_text))

            # sort users
            if order_by:
                if order_by.startswith('-'):
                    order_by = order_by.replace('-', '')
                    users = users.order_by(F(order_by).desc(nulls_last=True))
                else:
                    users = users.order_by(F(order_by).asc(nulls_last=True))
            # self.log_info(identifier='info8931', msg='get user list info')

            return self.response_200(query_set=users, serializer=BaseUserSerializer, paginate=True, sort=True)

        except Exception as e:
            print(e)
            # self.log_error(identifier='err8930', msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است.")
