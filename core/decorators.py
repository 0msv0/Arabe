import functools


def validate_data(serializer):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(self, *args, **kwargs):
            data = self.get_params()
            serialized_data = serializer(data=data)
            if not serialized_data.is_valid():
                return self.response_400(error=serialized_data.errors)
            serializer().convert_params(standard_api=self)
            return func(self, *args, **kwargs)

        return wrapper

    return decorator


def login_required(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.is_user_authenticated():
            return self.response_401(message='unauthorized')
        return func(self, *args, **kwargs)

    return wrapper


def is_admin(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if self.is_user_authenticated():
            if self.get_user().is_admin:
                return func(self, *args, **kwargs)
            return self.response_403(message='permission denied')
        return self.response_401(message='unauthorized')

    return wrapper
