from drf_yasg.utils import swagger_auto_schema

from car.models import Car
from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from repair.models import Repair
from repair.serializers import PostRepairParam, RepairSerializer, GetRepairParam, PutRepairParam, GetRepairListParam, \
    GetRepairReportParam
from repair.utils import create_repair, edit_repair, get_repair_report
from common.common import CoreFunctions as cf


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
            self.log_info(identifier='info7000', msg='create repair')
            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            self.log_error(identifier='err7000', msg=str(e), stack_info=True)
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
                return self.response_403(message='شما دسترسی مشاهده این تعمیر را ندارید.',
                                         error={'code': 'err7010', 'msg': 'permission denied'})
            self.log_info(identifier='info7010', msg='get repair')
            return self.response_200(query_set=repair, serializer=RepairSerializer)
        except Exception as e:
            self.log_error(identifier='err7011', msg=str(e), stack_info=True)
            return self.response_404(message='تعمیر موردنظر یاقت نشد.')

    @swagger_auto_schema(
        request_body=PutRepairParam(),
        tags=["repair"],
        responses={200: RepairSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   403: 'شما دسترسی ویرایش این تعمیر را ندارید.'},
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
                return self.response_403(message='شما دسترسی ویرایش این تعمیر را ندارید.',
                                         error={'code': 'err7020', 'msg': 'permission denied'})

            repair, top_service = edit_repair(repair, self.get_params())
            data = RepairSerializer(repair).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info7020', msg='edit repair')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err7021', msg=str(e), stack_info=True)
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
                return self.response_403(message='شما دسترسی حذف این تعمیر را ندارید.',
                                         error={'code': 'err7030', 'msg': 'permission denied'})

            car = Car.objects.get(user=repair.user)
            top_service = car.check_mileage_type(type='repair', type_id=repair.pk)

            repair.delete()
            data = RepairSerializer(repair).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info7030', msg='delete repair')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err7030', msg=str(e), stack_info=True)
            return self.response_404(message='تعمیر موردنظر یاقت نشد.')


class RepairListApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetRepairListParam(),
        tags=["repair"],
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
            repair_list = Repair.objects.filter(user=self.get_user())
            if self.get_param('search'):
                repair_list = repair_list.filter(title__contains=self.get_param('search'))
            self.log_info(identifier='info7040', msg='get repairs list')
            return self.response_200(query_set=repair_list, serializer=RepairSerializer, paginate=True, sort=True)
        except Exception as e:
            self.log_error(identifier='err7040', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class RepairReportApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetRepairReportParam(),
        tags=["repair"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetRepairReportParam)
    def get(self, request):
        """
        مشاهده گزارش تعمیرات

        get repair report
        """
        try:
            start_date = self.get_param('start_date')
            if start_date is not None:
                start_date = cf.get_date(start_date)
            finish_date = self.get_param('finish_date')
            if finish_date is not None:
                finish_date = cf.get_date(finish_date)

            report = get_repair_report(self.get_user(), start_date, finish_date, self.get_param('type'))

            self.log_info(identifier='info7050', msg='get repair report')
            return self.response_200_custom(data=report)
        except Exception as e:
            self.log_error(identifier='err7050', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
