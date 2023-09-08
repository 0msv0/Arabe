from drf_yasg.utils import swagger_auto_schema

from account.serializers import UserSerializer, PostProfileParam
from account.utils import edit_profile
from car.models import Car
from car.serializer import CarSerializer
from core.decorators import login_required, validate_data
from core.standard_api import StandardApi


class Profile(StandardApi):
    @swagger_auto_schema(
        tags=['profile'],
        responses={200: UserSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @login_required
    def get(self, request, **kwargs):
        """
        مشاهده پروفایل کاربر

        get user profile
        """
        try:
            user = self.get_user()
            user_data = UserSerializer(user).data

            try:
                car = Car.objects.filter(user=user).last()
                car_data = CarSerializer(car).data
            except:
                car_data = None
            self.log_info(identifier='info1200', msg='get profile')
            return self.response_200_custom(data={'user': user_data, 'car': car_data})

        except Exception as e:
            print(e)
            self.log_error(identifier='err1200', msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است")

    @swagger_auto_schema(
        request_body=PostProfileParam(),
        tags=['profile'],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   400: 'درخواست شما با مشکلی رو به رو شده است'}
    )
    @login_required
    @validate_data(PostProfileParam)
    def post(self, request, **kwargs):
        """
        ویرایش پروفایل

        edit profile
        """
        try:
            status, message = edit_profile(self.get_user(), self.get_params(), request)
            if not status:
                return self.response_400(message=message)
            self.log_info(identifier='info1210', msg='edit profile')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد')
        except Exception as e:
            self.log_error(identifier='err1210', msg=str(e), stack_info=True)
            return self.response_400(message="درخواست شما با مشکلی رو به رو شده است")
