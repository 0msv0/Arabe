from django.urls import path

from .views import repair

app_name = 'repair'

urlpatterns = [
    path('', repair.RepairApi.as_view(), name='service'),
    path('repair-list/', repair.RepairListApi.as_view(), name='repair_list'),
    path('repair-report/', repair.RepairReportApi.as_view(), name='repair_report'),
]
