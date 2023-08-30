from django.urls import path

from .views import service, service_type

app_name = 'service'

urlpatterns = [
    path('', service.ServiceApi.as_view(), name='service'),
    path('service-list/', service.ServiceListApi.as_view(), name='service_list'),
    path('service-report/', service.ServiceReportApi.as_view(), name='service_report'),
    path('user-service-types/', service_type.UserServices.as_view(), name='user_service_types'),
    path('service-type/', service_type.ServiceTypes.as_view(), name='service_type'),
]
