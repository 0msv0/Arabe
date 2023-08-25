from drf_yasg.utils import swagger_auto_schema

from core.decorators import validate_data, login_required
from core.standard_api import StandardApi
from notification.models import Notification
from notification.serializers import GetNotificationListParam, NotificationSerializer, GetNotificationParam


class NotificationListApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetNotificationListParam(),
        tags=["notification"],
        responses={200: NotificationSerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    @validate_data(GetNotificationListParam)
    def get(self, request):
        """
        مشاهده لیست نوتیفیکیشن ها

        get notifications list
        """
        try:
            notifications = Notification.objects.filter(receiver=self.get_user())
            return self.response_200(query_set=notifications, serializer=NotificationSerializer, sort=True,
                                     paginate=True)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class NotificationApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetNotificationParam(),
        tags=["notification"],
        responses={200: NotificationSerializer,
                   403: 'شما دسترسی مشاهده این نوتیفیکیشن را ندارید.',
                   404: 'نوتیفیکیشن مورد نظر یافت نشد.'},
    )
    @login_required
    @validate_data(GetNotificationParam)
    def get(self, request):
        """
        مشاهده نوتیفیکیشن

        get notifications
        """
        try:
            notification = Notification.objects.get(uuid=self.get_param('uuid'))
            if notification.receiver != self.get_user():
                return self.response_403(message='شما دسترسی مشاهده این نوتیفیکیشن را ندارید.')
            return self.response_200(query_set=notification, serializer=NotificationSerializer)
        except Exception as e:
            # self.log_error(identifier='err2002', msg=str(e), stack_info=True)
            return self.response_404(message='نوتیفیکیشن مورد نظر یافت نشد.')
