from django.urls import path

from .views import CostReportApi, ExcelReportApi

app_name = 'report'

urlpatterns = [
    path('costs-report', CostReportApi.as_view(), name='cost_report'),
    path('excel-report', ExcelReportApi.as_view(), name='excel_report'),
]
