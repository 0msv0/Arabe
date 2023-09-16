from django.urls import path

from .views.notification import NotificationListApi, NotificationApi

app_name = 'notification'
urlpatterns = [
    path('', NotificationApi.as_view(), name='notification'),
    path('notification-list', NotificationListApi.as_view(), name='notification_list'),
]
