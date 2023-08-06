# import inspect

# def get_caller_module_name():
#     # TODO: this should be a function in standard api ............. or change stack index > 3
#     "get name of the module, which called custom log"
#     frame = inspect.stack()[1]
#     module = inspect.getmodule(frame[0])
#     # filename = module.__file__
#     print('caller module: ', module.__name__)
#     return module.__name__


def get_extra_fields(request, identifier, namespace):
    extra = {
        "identifier": identifier,
        "namespace": namespace,
        "user_id": get_user_id(request),
        "additional_data": {
            "user_ip": get_client_ip(request),
            "user-agent": get_user_agent(request)
        }
    }
    return extra


def get_client_ip(request):
    try:
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    except:
        return None


def get_user_id(request):
    try:
        if request.user.is_authenticated:
            return request.user.pk
        return None
    except:
        return None


def get_user_agent(request):
    try:
        return request.headers.get("User-Agent")
    except:
        return None


def customize_log_input(msg: str = None, identifier=None, namespace=None, request=None, stack_info=False,
                        additional_data: dict = {}):
    extra = get_extra_fields(request, identifier, namespace)
    extra['additional_data'].update(additional_data)
    return {
        'msg': msg,
        'extra': extra,
        'stack_info': stack_info
    }


### for log django requests log to DB
def customize_django_request_log_input(namespace, msg, request, response, additional_data={}):
    extra = get_django_request_log_data(request=request, response=response)
    extra['additional_data'].update(additional_data)
    return {
        'msg': msg,
        'extra': extra
    }


def get_django_request_log_data(request, response, msg=''):
    extra = {
        "url": request.path,
        "user_ip": get_client_ip(request),
        "status_code": response.status_code,
        "response_time": get_response_time(response),
        "additional_data": {}  # if more details was needed, add them in this dictionary...
    }
    return extra


def get_response_time(response):
    try:
        return response.__dict__.get('data', {}).get("responseTime")
    except:
        return None
