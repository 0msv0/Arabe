from django.urls import path

from .views import service

app_name = 'service'

urlpatterns = [
    path('user-services/', service.UserServices.as_view(), name='user_services'),
    path('all-services/', service.AllServices.as_view(), name='all_services'),
]
