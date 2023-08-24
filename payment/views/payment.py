from core.decorators import is_admin, login_required
from core.standard_api import StandardApi
from drf_yasg.utils import swagger_auto_schema
from payment.serializers import *

from payment.models import Transaction
from payment.utils.transaction import filter_transaction_list, get_admin_transaction_list


class AdminPaymentHistory(StandardApi):
    @swagger_auto_schema(
        query_serializer=AdminTransactionListGetParam(),
        tags=["payment"],
        responses={200: PaymentHistorySerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.',
                   404: 'پرداخت موردنظر یافت نشد.'},
    )
    @is_admin
    def get(self, request):
        """
        مشاهده اطلاعات پرداخت

        get transaction for admins
        """
        try:
            transaction_uuid = self.get_param('transaction_uuid')

            if transaction_uuid is not None:
                try:
                    transaction_list = Transaction.objects.get(uuid=transaction_uuid)
                except:
                    return self.response_404(message='پرداخت موردنظر یافت نشد.',
                                             error={'code': 'err4230',
                                                    'msg': f'transaction not found - {transaction_uuid}'})

                # self.log_info(identifier='info4230', msg='get admin transaction list')
                return self.response_200(query_set=transaction_list, serializer=TransactionSerializer)

            else:
                status, transaction_list = get_admin_transaction_list(self.get_params())
                if not status:
                    return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.',
                                             error={'code': 'err4231', 'msg': 'unknown err in get admin list'})
                # self.log_info(identifier='info4231', msg='get admin transaction')
                return self.response_200(query_set=transaction_list, serializer=TransactionSerializer, paginate=True,
                                         sort=True)
        except Exception as e:
            # self.log_error(identifier='err4232', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')


class PaymentHistoryList(StandardApi):
    @swagger_auto_schema(
        query_serializer=TransactionListGetParam(),
        tags=["payment"],
        responses={200: PaymentHistorySerializer,
                   400: 'درخواست شما با مشکلی رو به رو شده است.'},
    )
    @login_required
    def get(self, request):
        """
        مشاهده لیست پرداخت ها

        get transaction list
        """
        try:
            if self.get_param('transaction_uuid') is not None:
                try:
                    transaction_list = Transaction.objects.get(uuid=self.get_param('transaction_uuid'))
                except:
                    return self.response_404(message='پرداخت موردنظر یافت نشد.',
                                             error={'code': 'err4240', 'msg': 'transaction not found'})

                # self.log_info(identifier='info4240', msg='get admin transaction list')
                return self.response_200(query_set=transaction_list, serializer=TransactionSerializer)
            else:
                transaction_list = filter_transaction_list(params=self.get_params(), user=self.get_user())

                # self.log_info(identifier='info4241', msg='get transaction list')
                return self.response_200(query_set=transaction_list, serializer=TransactionSerializer, paginate=True,
                                         sort=True)
        except Exception as e:
            # self.log_error(identifier='err4241', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')

# class GetTransactionExcel(StandardApi):
#     @swagger_auto_schema(
#         query_serializer=GetTransactionExcelSerializer(),
#         tags=["payment"],
#         responses={200: PaymentHistorySerializer,
#                    400: 'درخواست شما با مشکلی رو به رو شده است.'},
#     )
#     @is_admin
#     def get(self, request):
#         """
#         دانلود فایل اکسل تراکنش ها
#
#         Download transactions Excel file
#         """
#         try:
#             return create_transaction_excel(self.get_params())
#         except Exception as e:
#             # self.log_error(identifier='err4250', msg=str(e), stack_info=True)
#             return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')
