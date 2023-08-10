from django.core.cache import cache
from django.utils.crypto import get_random_string
from drf_yasg.utils import swagger_auto_schema

from common.common import CoreFunctions
from config.models import Config
from config.serializers.config import (ConfigSerializer,
                                       SystemConfigDeleteParams,
                                       SystemConfigGetParams,
                                       SystemConfigPostParams, PublicConfigSerializer)
from config.utils import (delete_config_from_cache, get_config,
                          get_configs_list, set_config_to_cache,
                          validate_value)
from core.views.standard_api import (StandardAPI, check_permission, check_required_params)


class SystemConfig(StandardAPI):
    @swagger_auto_schema(
        query_serializer=SystemConfigGetParams(),
        tags=["config"],
        responses={200: PublicConfigSerializer,
                   400: 'قالب ورودی اشتباه است.,\n'
                        'قالب نوع پیکربندی اشتباه است.,\n'
                        'درخواست شما با مشکلی رو به رو شده است.',
                   403: 'شما دسترسی لازم را ندارید.',
                   404: 'پیکربندی موردنظر یافت نشد.'}
    )
    @check_required_params('type:str', 'namespace:str')
    def get(self, request):
        """
        مشاهده پیکربندی

        get config group based on namespace by set type=list or one config by set type=object and key field
        """
        try:
            # => get config
            type = self.get_param("type")
            if type == "object":
                if not self.get_param("key"):
                    return self.response_400(message="لطفا کلید را مشخص کنید.", error={'code': 'err12000'})
                config = get_config(self.get_param("namespace"), self.get_param("key"))
                if config:
                    if self.is_user_authenticated() and self.request.user.has_permissions_by_name(["get_config"]):
                        self.log_info(msg='get privet config')
                        return self.response_200(query_set=config, serializer=ConfigSerializer)
                    else:
                        if config.public:
                            self.log_info(msg='get public config')
                            return self.response_200(query_set=config, serializer=PublicConfigSerializer)
                        else:
                            return self.response_403(message="", error={'code': 'err12001'})
            elif type == "list":
                namespace = self.get_param("namespace").split(',')
                if not namespace:
                    return self.response_400(message="قالب ورودی اشتباه است.", error={'code': 'err12002'})
                configs = get_configs_list(namespace)
                if configs:
                    if self.is_user_authenticated() and self.request.user.has_permissions_by_name(["get_config"]):
                        self.log_info(msg='get config list')
                        return self.response_200(query_set=configs, serializer=ConfigSerializer, paginate=True,
                                                 sort=True)
                    else:
                        for config in configs:
                            if not config.public:
                                return self.response_403(message="شما دسترسی لازم را ندارید.",
                                                         error={'code': 'err12003'})
                        self.log_info(msg='get config list')
                        return self.response_200(query_set=configs, serializer=PublicConfigSerializer, paginate=True,
                                                 sort=True)
            else:
                return self.response_400(message="قالب نوع پیکربندی اشتباه است.", error={'code': 'err12004'})
            return self.response_404(message="پیکربندی موردنظر یافت نشد.", error={'code': 'err12005'})
        except Exception as e:
            self.log_error(msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است.")

    @swagger_auto_schema(
        request_body=SystemConfigPostParams(),
        tags=["config"],
        responses={200: ConfigSerializer,
                   400: 'مقدار پیکربندی با نوع آن یکسان نیست.,\n'
                        'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @check_permission
    @check_required_params('namespace:str', 'value:str')
    def post(self, request):
        """
        بروزرسانی و اضافه کردن پیکربندی

        insert or update config record
        """
        try:
            key = self.get_param('key')
            if not key:
                key = get_random_string(6)
            # =>get params
            namespace = self.get_param('namespace')
            value = self.get_param('value')
            try:
                # =>check exist namespace, key
                config = Config.objects.get(namespace=namespace, key=key)
                # => check value type
                value = validate_value(value, config.data_type)
                if not value:
                    return self.response_400(message='مقدار پیکربندی با نوع آن یکسان نیست.', error={'code': 'err12010'})
                config.value = value
                config.updated_by = request.user
                if self.get_param('public') is not None:
                    config.public = CoreFunctions.get_boolean(self.get_param('public'))
                config.save()
            except Config.DoesNotExist:
                data_type = self.get_param('data_type', 'string')
                is_array = CoreFunctions.get_boolean(self.get_param('is_array', False))
                array_type = self.get_param('array_type', 'string')
                public = CoreFunctions.get_boolean(self.get_param('public', False))
                # => check value type
                value = validate_value(value, data_type)
                if not value:
                    return self.response_400(message='مقدار پیکربندی با نوع آن یکسان نیست.', error={'code': 'err12011'})
                # =>create config, if not exist
                config = Config.objects.create(
                    namespace=namespace,
                    key=key,
                    data_type=data_type,
                    value=value,
                    is_array=is_array,
                    array_type=array_type,
                    public=public,
                    created_by=request.user,
                    updated_by=request.user)
            # # =>clear old cached config
            set_config_to_cache(config)
            self.log_info(msg='add or edit config')
            return self.response_200(query_set=config, serializer=ConfigSerializer,
                                     message='پیکربندی با موفقیت بروزرسانی شد.')
        except Exception as e:
            self.log_error(msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است.")

    @swagger_auto_schema(
        query_serializer=SystemConfigDeleteParams(),
        tags=["config"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'پیکربندی موردنظر یافت نشد.'}
    )
    @check_permission
    @check_required_params('namespace:str', 'key:str')
    def delete(self, request):
        """
        حذف پیکربندی

        delete config record
        """
        try:
            # =>get params
            namespace = self.get_param('namespace')
            key = self.get_param('key')
            # =>check exist namespace, key
            try:
                obj = Config.objects.get(namespace=namespace, key=key)
            except Config.DoesNotExist:
                return self.response_404(message="پیکربندی موردنظر یافت نشد.", error={'code': 'err12020'})
            obj.delete()
            delete_config_from_cache(namespace, key)
            self.log_info(msg='delete config')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            self.log_error(msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است.")


class ClearConfigCache(StandardAPI):
    @swagger_auto_schema(
        tags=["config"],
        responses={200: 'درخواست شما با موفقیت انجام شد.'}
    )
    @check_permission
    def post(self, request):
        """
        حذف حافظه پنهان پیکربندی ها

        clear config cache
        """
        # cache example => {"config:namespace:key" : config}
        cached_keys = cache.keys('config:*')
        cache.delete_many(cached_keys)
        self.log_info(msg='clear config cache')
        return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
