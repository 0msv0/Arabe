from time import time

from rest_framework import status
from rest_framework.response import Response


class StandardResponse:
    def __init__(self, success: bool, status_code: int, standard_api: any, error: dict = None,
                 data: dict = None, message: str = None, paginate_object: dict = None, **kwargs) -> None:
        self.response = dict()
        self.standard_api = standard_api
        self.success = success
        self.status_code = status_code
        self.error = error
        self.data = data
        self.message = message
        self.paginate_object = paginate_object
        self.kwargs = kwargs

    def build_response(self) -> Response:
        self.response['success'] = self.success
        self.response['statusCode'] = self.status_code
        self.response['data'] = self.data

        if self.message is not None:
            self.response['message'] = self.message

        if self.error is not None:
            self.response['error'] = self.error

        if self.paginate_object is not None:
            self.response['paginate'] = self.paginate_object

        self.response['responseTime'] = int((time() - self.standard_api.start_time) * 1000)  # in milliseconds

        # add custom fields to response
        self.response.update(self.kwargs)
        return Response(self.response, status=self.status_code)


class Response400(StandardResponse):
    def __init__(self, standard_api: any, error: dict, message: str, **kwargs) -> None:
        super().__init__(success=False, status_code=status.HTTP_400_BAD_REQUEST, standard_api=standard_api,
                         error=self.get_error(error), message=message, **kwargs)

    def get_error(self, error):
        if error is not None:
            error = {
                k: v[0] if isinstance(v, list) and len(v) == 1
                else v for k, v in error.items()
            }
            try:
                error = {k: str(v) for k, v in error.items()}
            except:
                pass
        return error


class Response401(StandardResponse):
    def __init__(self, standard_api: any, error: dict, message: str, **kwargs) -> None:
        super().__init__(success=False, status_code=status.HTTP_401_UNAUTHORIZED, standard_api=standard_api,
                         error=error, message=message, **kwargs)


class Response403(StandardResponse):
    def __init__(self, standard_api: any, error: dict, message: str, **kwargs) -> None:
        super().__init__(success=False, status_code=status.HTTP_403_FORBIDDEN, standard_api=standard_api,
                         error=error, message=message, **kwargs)


class Response404(StandardResponse):
    def __init__(self, standard_api: any, error: dict, message: str, **kwargs) -> None:
        super().__init__(success=False, status_code=status.HTTP_404_NOT_FOUND, standard_api=standard_api,
                         error=error, message=message, **kwargs)


class Response200(StandardResponse):
    def __init__(self, standard_api, data: dict = None, message: str = None, paginate_object: dict = None,
                 query_set: any = None, serializer: any = None, paginate: bool = False, sort: bool = False,
                 data_callback_func=None, **kwargs) -> None:

        super().__init__(success=True, status_code=status.HTTP_200_OK, standard_api=standard_api,
                         data=data, paginate_object=paginate_object, message=message, **kwargs)

        if query_set is not None and serializer is not None:
            data, paginate_object = self.serialize_data(query_set, serializer, paginate, sort, data_callback_func)
        self.data = data
        self.paginate_object = paginate_object

    def serialize_data(self, query_set, serializer, paginate, sort, data_callback_func):
        if sort:
            query_set = self.__manage_sort(query_set)

        if paginate:
            page_data, paginate_object = self.__manage_pagination(query_set=query_set)
            serialized_data = serializer(page_data, many=True).data
        else:
            page_data = query_set
            serialized_data = serializer(query_set).data

        if data_callback_func is not None:
            res_data = []
            for i in range(len(page_data)):
                res_data.append(data_callback_func(serialized_data=serialized_data[i], db_instance=page_data[i],
                                                   self_object=self.standard_api))
        else:
            res_data = serialized_data

        return res_data, paginate_object if paginate else None

    def __manage_sort(self, query_set):
        sort_field = self.standard_api.get_param('sort_field')
        sort_mode = self.standard_api.get_param('sort_mode')

        if sort_field and sort_mode in ('asc', 'desc'):
            order_by = sort_field if sort_mode == 'asc' else f'-{sort_field}'
            return query_set.order_by(order_by)
        return query_set

    def __manage_pagination(self, query_set):
        MAXIMUM_PAGE_SIZE = 100
        DEFAULT_PAGE_SIZE = 10
        page_index = int(self.standard_api.get_param('page_index', 1))
        page_size = min(int(self.standard_api.get_param('page_size', DEFAULT_PAGE_SIZE)), MAXIMUM_PAGE_SIZE)

        start_list_index = (page_index - 1) * page_size
        end_list_index = start_list_index + page_size

        data = query_set[start_list_index:end_list_index]
        total_records = query_set.count()

        total_pages = (total_records + page_size - 1) // page_size

        paginate_obj = {
            'page_index': page_index,
            'page_size': page_size,
            'total_pages': total_pages,
            'total_records': total_records
        }
        return data, paginate_obj
