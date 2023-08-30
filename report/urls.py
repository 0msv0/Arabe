from django.urls import path

from .views import CostReportApi

app_name = 'report'

urlpatterns = [
    path('costs-report', CostReportApi.as_view(), name='cost_report'),
]
