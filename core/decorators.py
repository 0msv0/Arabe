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
