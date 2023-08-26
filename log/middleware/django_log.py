import logging
logger = logging.getLogger('custom_django')

from log.utils import customize_django_request_log_input

class LogRequestMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # One-time configuration and initialization.

    def __call__(self, request):
        response = self.get_response(request)
        logger.info(**customize_django_request_log_input(namespace='django.requests', msg='', request=request, response=response))
        return response
