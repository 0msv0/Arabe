import logging
from time import time

from rest_framework.response import Response
from rest_framework.views import APIView

from account.models import User
from core.standard_response import Response400, Response401, Response403, Response404, Response200

from log.utils import customize_log_input as base_customize_log_input


class StandardApi(APIView):
    def __init__(self, **kwargs: any) -> None:
        self.start_time = time()
        self.__params = None
        self.logger = logging.getLogger(self.__module__)

        super().__init__(**kwargs)

    def __check_params(self) -> None:
        if self.__params is None:
            self.__params = dict()
            if self.request.query_params:
                self.__params.update(self.request.query_params)
            if self.request.data:
                self.__params.update(self.request.data)

    def get_params(self) -> dict:
        self.__check_params()
        return self.__params

    def set_params(self, params) -> None:
        self.__params = params

    def get_param(self, key: str, default=None) -> any:
        self.__check_params()
        return self.__params.get(key, default)

    def response_400(self, error: dict = None, message: str = None, **kwargs) -> Response:
        if error:
            self.log_error(identifier=error.get('code'), msg=error.get('msg'), stacklevel=3)
        return Response400(standard_api=self, error=error, message=message, **kwargs).build_response()

    def response_401(self, error: dict = None, message: str = None, **kwargs) -> Response:
        if error:
            self.log_error(identifier=error.get('code'), msg=error.get('msg'), stacklevel=3)
        return Response401(standard_api=self, error=error, message=message, **kwargs).build_response()

    def response_403(self, error: dict = None, message: str = None, **kwargs) -> Response:
        if error:
            self.log_error(identifier=error.get('code'), msg=error.get('msg'), stacklevel=3)
        return Response403(standard_api=self, error=error, message=message, **kwargs).build_response()

    def response_404(self, error: dict = None, message: str = None, **kwargs) -> Response:
        if error:
            self.log_error(identifier=error.get('code'), msg=error.get('msg'), stacklevel=3)
        return Response404(standard_api=self, error=error, message=message, **kwargs).build_response()

    def response_200(self, query_set: any, serializer: any, paginate: bool = False, sort: bool = False,
                     data_callback_func: any = None, message: str = None, **kwargs) -> Response:
        return Response200(standard_api=self, message=message, query_set=query_set, serializer=serializer,
                           paginate=paginate, sort=sort, data_callback_func=data_callback_func,
                           **kwargs).build_response()

    def response_200_custom(self, data: dict = None, message: str = None, paginate_object: dict = None,
                            **kwargs) -> Response:
        return Response200(standard_api=self, data=data, message=message, paginate_object=paginate_object,
                           **kwargs).build_response()

    def get_user(self):
        return User.get_user(self)

    def is_user_authenticated(self):
        if self.get_user() is not None:
            return True
        return False

    def log_error(self, msg: str = None, identifier=None, namespace=None, stack_info=False, additional_data: dict = {},
                  stacklevel: int = 2):
        self.logger.error(
            **self._customize_log_input(msg=msg, identifier=identifier, namespace=namespace, stack_info=stack_info,
                                        additional_data=additional_data), stacklevel=stacklevel)

    def log_warning(self, msg: str = None, identifier=None, namespace=None, stack_info=False,
                    additional_data: dict = {}, stacklevel: int = 2):
        self.logger.warning(
            **self._customize_log_input(msg=msg, identifier=identifier, namespace=namespace, stack_info=stack_info,
                                        additional_data=additional_data), stacklevel=stacklevel)

    def log_info(self, msg: str = None, identifier=None, namespace=None, stack_info=False,
                 additional_data: dict = {}, stacklevel: int = 2):
        self.logger.info(
            **self._customize_log_input(msg=msg, identifier=identifier, namespace=namespace, stack_info=stack_info,
                                        additional_data=additional_data), stacklevel=stacklevel)

    def _customize_log_input(self, msg: str = None, identifier=None, namespace=None, stack_info=False,
                             additional_data: dict = {}):
        return base_customize_log_input(msg=msg, identifier=identifier, namespace=namespace, request=self.request,
                                        stack_info=stack_info, additional_data=additional_data)
