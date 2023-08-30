from django.urls import path

from fuel.views import fuel

app_name = 'fuel'

urlpatterns = [
    path('', fuel.FuelApi.as_view(), name='service'),
    path('fuel-list/', fuel.FuelListApi.as_view(), name='fuel_list'),
    path('fuel-report/', fuel.FuelReportApi.as_view(), name='fuel_report'),
]
