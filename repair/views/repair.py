from drf_yasg.utils import swagger_auto_schema

from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from repair.models import Repair
from repair.serializers import PostRepairParam, RepairSerializer, GetRepairParam, PutRepairParam, GetRepairListParam
from repair.utils import create_repair, edit_repair


class RepairApi(StandardApi):
    @swagger_auto_schema(
        request_body=PostRepairParam(),
        tags=["repair"],
        responses={200: RepairSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'نوع تعمیر موردنظر یافت نشد.'},
    )
    @login_required
    @validate_data(PostRepairParam)
    def post(self, request):
        """
        ساخت تعمیر جدید

        create repair
        """
        try:
            repair = create_repair(self.get_params(), self.get_user())
            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=GetRepairParam(),
        tags=["repair"],
        responses={200: RepairSerializer,
                   403: 'شما دسترسی مشاهده این تعمیر را ندارید.',
                   404: 'تعمیر موردنظر یاقت نشد.'},
    )
    @login_required
    @validate_data(GetRepairParam)
    def get(self, request):
        """
        مشاهده تعمیر

        get repair
        """
        try:
            repair = Repair.objects.get(uuid=self.get_param('uuid'))
            if repair.user != self.get_user():
                return self.response_403(message='شما دسترسی مشاهده این تعمیر را ندارید.')
            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_404(message='تعمیر موردنظر یاقت نشد.')

    @swagger_auto_schema(
        request_body=PutRepairParam(),
        tags=["repair"],
        responses={200: RepairSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   403: 'شما دسترسی ویرایش این تعمیر را ندارید.',
                   404: 'تعمیر موردنظر یاقت نشد.'},
    )
    @login_required
    @validate_data(PutRepairParam)
    def put(self, request):
        """
        ویرایش تعمیر

        edit repair
        """
        try:
            repair = Repair.objects.get(uuid=self.get_param('uuid'))
            if repair.user != self.get_user():
                return self.response_403(message='شما دسترسی ویرایش این تعمیر را ندارید.')

            repair = edit_repair(repair, self.get_params())
            if not repair:
                return self.response_404(message='نوع تعمیر موردنظر یافت نشد.')

            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=GetRepairParam(),
        tags=["repair"],
        responses={200: RepairSerializer,
                   403: 'شما دسترسی حذف این تعمیر را ندارید.',
                   404: 'تعمیر موردنظر یاقت نشد.'},
    )
    @login_required
    @validate_data(GetRepairParam)
    def delete(self, request):
        """
        خذف تعمیر

        delete repair
        """
        try:
            repair = Repair.objects.get(uuid=self.get_param('uuid'))
            if repair.user != self.get_user():
                return self.response_403(message='شما دسترسی حذف این تعمیر را ندارید.')

            repair.delete()
            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_404(message='تعمیر موردنظر یاقت نشد.')


class RepairListApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetRepairListParam(),
        tags=["service"],
        responses={200: RepairSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetRepairListParam)
    def get(self, request):
        """
        مشاهده لیست تغمیرات

        get repairs list
        """
        try:
            service_list = Repair.objects.filter(user=self.get_user())
            return self.response_200(query_set=service_list, serializer=RepairSerializer, paginate=True, sort=True)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
