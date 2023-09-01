from drf_yasg.utils import swagger_auto_schema

from common.common import CoreFunctions as cf
from core.decorators import login_required, validate_data
from core.standard_api import StandardApi
from report.serializers import GetCostsReportParam, PostExcelReportParam
from report.utils import get_costs, create_report_excel


class CostReportApi(StandardApi):
    @swagger_auto_schema(
        query_serializer=GetCostsReportParam(),
        tags=["report"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'نوع تعمیر موردنظر یافت نشد.'},
    )
    @login_required
    @validate_data(GetCostsReportParam)
    def get(self, request):
        """
        دریافت گزارش مالی

        get costs report
        """
        try:
            start_date = self.get_param('start_date')
            if start_date is not None:
                start_date = cf.get_date(start_date)
            finish_date = self.get_param('finish_date')
            if finish_date is not None:
                finish_date = cf.get_date(finish_date)

            costs = get_costs(self.get_user(),
                              start_date,
                              finish_date,
                              self.get_param('filter_type'),
                              self.get_param('filter_name'))
            self.log_info(identifier='info9000', msg='get costs')
            return self.response_200_custom(data=costs)
        except Exception as e:
            self.log_error(identifier='err9000', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class ExcelReportApi(StandardApi):
    @swagger_auto_schema(
        request_body=PostExcelReportParam(),
        tags=["report"],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'نوع تعمیر موردنظر یافت نشد.'},
    )
    @login_required
    @validate_data(PostExcelReportParam)
    def post(self, request):
        """
        دریافت گزارش اکسل

        get excel report
        """
        try:
            start_date = self.get_param('start_date')
            if start_date is not None:
                start_date = cf.get_date(start_date)
            finish_date = self.get_param('finish_date')
            if finish_date is not None:
                finish_date = cf.get_date(finish_date)
            self.log_info(identifier='info9010', msg='get excel report')
            return create_report_excel(self.get_user(), start_date, finish_date, self.get_param('type'))
        except Exception as e:
            self.log_error(identifier='err9010', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
