from django.db.models import Q
from drf_yasg.utils import swagger_auto_schema

from core.decorators import validate_data, is_admin, login_required
from core.standard_api import StandardApi
from service.models import ServiceType
from service.serializers.service_type import ServiceTypeSerializer, GetServiceTypeListParam, PostServiceTypeParam, \
    DeleteServiceTypeParam, PutServiceTypeParam, PostUserServicesParam


class ServiceTypes(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetServiceTypeListParam(),
        tags=["service type"],
        responses={200: ServiceTypeSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @is_admin
    @validate_data(GetServiceTypeListParam)
    def get(self, request):
        """
        مشاهده انواع سرویس ها

        get service types
        """
        try:
            service_types = ServiceType.objects.filter(~Q(name='other'))
            self.log_info(identifier='info8100', msg='get service types')
            return self.response_200(query_set=service_types, serializer=ServiceTypeSerializer, paginate=True,
                                     sort=True, message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8100', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        request_body=PostServiceTypeParam(),
        tags=["service type"],
        responses={200: ServiceTypeSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @is_admin
    @validate_data(PostServiceTypeParam)
    def post(self, request):
        """
        ساخت نوع سرویس

        create service type
        """
        try:
            service_type = ServiceType.objects.create(**self.get_params())
            self.log_info(identifier='info8110', msg='create service type')
            return self.response_200(query_set=service_type, serializer=ServiceTypeSerializer,
                                     message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8110', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        request_body=PutServiceTypeParam(),
        tags=["service type"],
        responses={200: ServiceTypeSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @is_admin
    @validate_data(PutServiceTypeParam)
    def put(self, request):
        """
        ویرایش نوع سرویس

        edit service type
        """
        try:
            service_type = ServiceType.objects.get(id=self.get_param('id'))
            if self.get_param('name'):
                service_type.name = self.get_param('name')
            if self.get_param('translate'):
                service_type.translate = self.get_param('translate')
            service_type.save()
            self.log_info(identifier='info8120', msg='create service type')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8120', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=DeleteServiceTypeParam(),
        tags=["service type"],
        responses={200: ServiceTypeSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @is_admin
    @validate_data(DeleteServiceTypeParam)
    def delete(self, request):
        """
        حدف نوع سرویس

        delete service type
        """
        try:
            service_type = ServiceType.objects.get(id=self.get_param('id'))
            if service_type == 'other':
                return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.',
                                         error={'code': 'err8130', 'msg': 'permission denied'})
            service_type.delete()
            self.log_info(identifier='info8130', msg='delete service type')
            return self.response_200(query_set=service_type, serializer=ServiceTypeSerializer,
                                     message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8131', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class UserServices(StandardApi):
    @swagger_auto_schema(
        request_body=PostUserServicesParam(),
        tags=["service type"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(PostUserServicesParam)
    def post(self, request):
        """
        سفارشی سازی سرویس ها

        set user services
        """
        try:
            user = self.get_user()
            services = self.get_param('services')

            service_types_count = ServiceType.objects.filter(id__in=services).count()
            if service_types_count != len(services):
                return self.response_400(message='سرویس به درستی انتخاب نشده است.',
                                         error={'code': 'err8140', 'msg': 'service type selection err'})

            user.settings['services'] = services
            user.save()
            self.log_info(identifier='info8140', msg='set user services')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8141', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

    @swagger_auto_schema(
        query_serializer=GetServiceTypeListParam(),
        tags=["service type"],
        responses={200: ServiceTypeSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetServiceTypeListParam)
    def get(self, request):
        """
        مشاهده انواع سرویس کاربر

        get user service types
        """
        try:
            service_types = ServiceType.objects.all()
            service_id = self.get_user().settings.get('services')

            if service_id is not None:
                service_types = service_types.filter(Q(id__in=service_id) | Q(name='other'))

            self.log_info(identifier='info8150', msg='get user service types')
            return self.response_200(query_set=service_types, serializer=ServiceTypeSerializer, paginate=True,
                                     sort=True, message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(identifier='err8150', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
