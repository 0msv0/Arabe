from drf_yasg.utils import swagger_auto_schema

from car.models import Car
from car.serializer import PostCarSerializer
from core.decorators import validate_data, login_required
from core.standard_api import StandardApi


class CarApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=PostCarSerializer(),
        tags=["car"],
        responses={200: 'درخواست شما با موفقیت انجام شد'}
    )
    @login_required
    @validate_data(PostCarSerializer)
    def post(self, request):
        """
        ثبت کیلومتر فعلی خودرو

        set car mileage
        """
        try:
            try:
                car = Car.objects.get(user=self.get_user())
            except:
                car = Car.objects.create(user=self.get_user())
            car.mileage = self.get_param('mileage')
            car.save()
            car.update_mileage(self.get_param('mileage'), 'manual')

            self.log_info(identifier='info3000', msg='set car mileage')
            return self.response_200_custom(message='درخواست شما با موفقیت انجام شد')
        except Exception as e:
            self.log_error(identifier='err3000', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')
