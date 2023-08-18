from drf_yasg.utils import swagger_auto_schema

from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from service.serializer import PostUserServicesParam
from service.services import services


class UserServices(StandardApi):
    @swagger_auto_schema(
        request_body=PostUserServicesParam(),
        tags=["service"],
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
            user.settings['services'] = self.get_param('services')
            user.save()
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد.')
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class AllServices(StandardApi):
    @swagger_auto_schema(
        tags=["service"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    def get(self, request):
        """
        مشاهده عناوین سرویس ها

        get services
        """
        try:
            return self.response_200_custom(data=services)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
