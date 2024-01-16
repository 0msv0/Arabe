from drf_yasg.utils import swagger_auto_schema

from car.models import Car
from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from service.models import ServiceType, Service
from service.serializers.service import PostServiceParam, ServiceSerializer, GetServiceParam, PutServiceParam, \
    GetServiceListParam, GetServiceReportParam
from service.utils import create_service, edit_service, get_service_report
from common.common import CoreFunctions as cf


class ServiceApi(StandardApi):
    @swagger_auto_schema(
        request_body=PostServiceParam(),
        tags=["service"],
        responses={200: ServiceSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است',
                   404: 'نوع سرویس موردنظر یافت نشد'},
    )
    @login_required
    @validate_data(PostServiceParam)
    def post(self, request):
        """
        ساخت سرویس جدید

        create service
        """
        try:
            try:
                service_type = ServiceType.objects.get(id=self.get_param('type_id'))
            except:
                return self.response_404(message='نوع سرویس موردنظر یافت نشد',
                                         error={'code': 'err8000', 'msg': 'service type not found'})

            service = create_service(self.get_params(), self.get_user(), service_type)
            self.log_info(identifier='info8000', msg='create service')
            return self.response_200(query_set=service, serializer=ServiceSerializer)
        except Exception as e:
            self.log_error(identifier='err8001', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')

    @swagger_auto_schema(
        query_serializer=GetServiceParam(),
        tags=["service"],
        responses={200: ServiceSerializer,
                   403: 'شما دسترسی مشاهده این سرویس را ندارید',
                   404: 'سرویس موردنظر یاقت نشد'},
    )
    @login_required
    @validate_data(GetServiceParam)
    def get(self, request):
        """
        مشاهده سرویس

        get service
        """
        try:
            service = Service.objects.get(uuid=self.get_param('uuid'))
            if service.user != self.get_user():
                return self.response_403(message='شما دسترسی مشاهده این سرویس را ندارید',
                                         error={'code': 'err8010', 'msg': 'permission denied'})
            self.log_info(identifier='info8010', msg='get service')
            return self.response_200(query_set=service, serializer=ServiceSerializer)
        except Exception as e:
            self.log_error(identifier='err8011', msg=str(e), stack_info=True)
            return self.response_404(message='سرویس موردنظر یاقت نشد')

    @swagger_auto_schema(
        request_body=PutServiceParam(),
        tags=["service"],
        responses={200: ServiceSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است',
                   403: 'شما دسترسی ویرایش این سرویس را ندارید',
                   404: 'سرویس موردنظر یاقت نشد'},
    )
    @login_required
    @validate_data(PutServiceParam)
    def put(self, request):
        """
        ویرایش سرویس

        edit service
        """
        try:
            service = Service.objects.get(uuid=self.get_param('uuid'))
            if service.user != self.get_user():
                return self.response_403(message='شما دسترسی ویرایش این سرویس را ندارید',
                                         error={'code': 'err8020', 'msg': 'permission denied'})

            service, top_service = edit_service(service, self.get_params())
            if not service:
                return self.response_404(message='نوع سرویس موردنظر یافت نشد',
                                         error={'code': 'err8021', 'msg': 'service type not found'})

            data = ServiceSerializer(service).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info8020', msg='edit service')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err8022', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')

    @swagger_auto_schema(
        query_serializer=GetServiceParam(),
        tags=["service"],
        responses={200: ServiceSerializer,
                   403: 'شما دسترسی حذف این سرویس را ندارید',
                   404: 'سرویس موردنظر یاقت نشد'},
    )
    @login_required
    @validate_data(GetServiceParam)
    def delete(self, request):
        """
        خذف سرویس

        delete service
        """
        try:
            service = Service.objects.get(uuid=self.get_param('uuid'))
            if service.user != self.get_user():
                return self.response_403(message='شما دسترسی حذف این سرویس را ندارید',
                                         error={'code': 'err8030', 'msg': 'permission denied'})

            car = Car.objects.get(user=service.user)
            top_service = car.check_mileage_type(type='service', type_id=service.pk)

            service.delete()
            data = ServiceSerializer(service).data
            if top_service:
                data['force_enter_mileage'] = True
            self.log_info(identifier='info8030', msg='delete service')
            return self.response_200_custom(data=data)
        except Exception as e:
            self.log_error(identifier='err8031', msg=str(e), stack_info=True)
            return self.response_404(message='سرویس موردنظر یاقت نشد')


class ServiceListApi(StandardApi):
    @swagger_auto_schema(
        request_body=GetServiceListParam(),
        tags=["service"],
        responses={200: ServiceSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است'},
    )
    @login_required
    @validate_data(GetServiceListParam)
    def post(self, request):
        """
        مشاهده لیست سرویس

        get service list
        """
        try:
            service_list = Service.objects.filter(user=self.get_user()).order_by('-created_at')
            if self.get_param('service_type') and self.get_param('service_type') != [0]:
                service_list = service_list.filter(type__id__in=self.get_param('service_type'))
            self.log_info(identifier='info8040', msg='get service list')
            return self.response_200(query_set=service_list, serializer=ServiceSerializer, paginate=True, sort=True)
        except Exception as e:
            self.log_error(identifier='err8040', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')


class ServiceReportApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetServiceReportParam(),
        tags=["service"],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   400: 'درخواست شما با مشکلی رو به رو شده است'},
    )
    @login_required
    @validate_data(GetServiceReportParam)
    def get(self, request):
        """
        مشاهده گزارش سرویس

        get service report
        """
        try:
            start_date = self.get_param('start_date')
            if start_date is not None:
                start_date = cf.get_date(start_date)
            finish_date = self.get_param('finish_date')
            if finish_date is not None:
                finish_date = cf.get_date(finish_date)

            report = get_service_report(self.get_user(), start_date, finish_date, self.get_param('type'))

            self.log_info(identifier='info8050', msg='get service report')
            return self.response_200_custom(data=report)
        except Exception as e:
            self.log_error(identifier='err8050', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')
