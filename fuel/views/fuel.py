from drf_yasg.utils import swagger_auto_schema

from car.models import Car
from common.common import CoreFunctions as cf
from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from fuel.models import Fuel
from fuel.serializers import PostFuelParam, FuelSerializer, GetFuelParam, PutFuelParam, GetFuelListParam, \
    GetFuelReportParam
from fuel.utils import create_fuel, edit_fuel, get_fuel_report
from report.utils import get_queries


class FuelApi(StandardApi):
    @swagger_auto_schema(
        request_body=PostFuelParam(),
        tags=["fuel"],
        responses={200: FuelSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(PostFuelParam)
    def post(self, request):
        """
        ساخت اظلاعات سوخت جدید

        create fuel
        """
        try:
            fuel = create_fuel(self.get_params(), self.get_user())
            self.log_info(identifier='info4000', msg='create fuel')
            return self.response_200(query_set=fuel, serializer=FuelSerializer)
        except Exception as e:
            self.log_error(identifier='err4000', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=GetFuelParam(),
        tags=["fuel"],
        responses={200: FuelSerializer,
                   403: 'شما دسترسی مشاهده این اظلاعات سوخت را ندارید.',
                   404: 'اظلاعات سوخت موردنظر یاقت نشد.'},
    )
    @login_required
    @validate_data(GetFuelParam)
    def get(self, request):
        """
        مشاهده اظلاعات سوخت

        get fuel
        """
        try:
            fuel = Fuel.objects.get(uuid=self.get_param('uuid'))
            if fuel.user != self.get_user():
                return self.response_403(message='شما دسترسی مشاهده این اظلاعات سوخت را ندارید.',
                                         error={'code': 'err4010', 'msg': 'permission denied'})
            self.log_info(identifier='info4010', msg='get fuel')
            return self.response_200(query_set=fuel, serializer=FuelSerializer)
        except Exception as e:
            self.log_error(identifier='err4011', msg=str(e), stack_info=True)
            return self.response_404(message='اظلاعات سوخت موردنظر یاقت نشد.')

    @swagger_auto_schema(
        request_body=PutFuelParam(),
        tags=["fuel"],
        responses={200: FuelSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   403: 'شما دسترسی ویرایش این اظلاعات سوخت را ندارید.'}
    )
    @login_required
    @validate_data(PutFuelParam)
    def put(self, request):
        """
        ویرایش اظلاعات سوخت

        edit fuel
        """
        try:
            fuel = Fuel.objects.get(uuid=self.get_param('uuid'))
            if fuel.user != self.get_user():
                return self.response_403(message='شما دسترسی ویرایش این اظلاعات سوخت را ندارید.',
                                         error={'code': 'err4020', 'msg': 'permission denied'})

            fuel, top_service = edit_fuel(fuel, self.get_params())

            data = FuelSerializer(fuel).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info4020', msg='edit fuel')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err4021', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=GetFuelParam(),
        tags=["fuel"],
        responses={200: FuelSerializer,
                   403: 'شما دسترسی حذف این اظلاعات سوخت را ندارید.',
                   404: 'اظلاعات سوخت موردنظر یاقت نشد.'},
    )
    @login_required
    @validate_data(GetFuelParam)
    def delete(self, request):
        """
        خذف اظلاعات سوخت

        delete fuel
        """
        try:
            fuel = Fuel.objects.get(uuid=self.get_param('uuid'))
            if fuel.user != self.get_user():
                return self.response_403(message='شما دسترسی حذف این اظلاعات سوخت را ندارید.',
                                         error={'code': 'err4030', 'msg': 'permission denied'})

            car = Car.objects.get(user=fuel.user)
            top_service = car.check_mileage_type(type='fuel', type_id=fuel.pk)

            fuel.delete()
            data = FuelSerializer(fuel).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info4030', msg='delete fuel')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err4031', msg=str(e), stack_info=True)
            return self.response_404(message='اظلاعات سوخت موردنظر یاقت نشد.')


class FuelListApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetFuelListParam(),
        tags=["fuel"],
        responses={200: FuelSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetFuelListParam)
    def get(self, request):
        """
        مشاهده لیست اطلاعات سوخت

        get fuel list
        """
        try:
            fuel_list = Fuel.objects.filter(user=self.get_user())
            self.log_info(identifier='info4040', msg='get fuel list')
            return self.response_200(query_set=fuel_list, serializer=FuelSerializer, paginate=True, sort=True)
        except Exception as e:
            self.log_error(identifier='err4040', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class FuelReportApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetFuelReportParam(),
        tags=["fuel"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetFuelReportParam)
    def get(self, request):
        """
        مشاهده گزارش سوخت

        get fuel report
        """
        try:
            start_date = self.get_param('start_date')
            if start_date is not None:
                start_date = cf.get_date(start_date)
            finish_date = self.get_param('finish_date')
            if finish_date is not None:
                finish_date = cf.get_date(finish_date)
            get_queries(self.get_user())
            report = get_fuel_report(self.get_user(), start_date, finish_date)

            self.log_info(identifier='info4050', msg='get fuel report')
            return self.response_200_custom(data=report)
        except Exception as e:
            self.log_error(identifier='err4050', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
