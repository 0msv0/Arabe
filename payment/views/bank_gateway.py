from django.conf import settings
from django.shortcuts import redirect
from drf_yasg.utils import swagger_auto_schema

from core.standard_api import StandardApi
from dgbankgateways import models as bank_models
from payment.models import Transaction


class Gateway(StandardApi):
    def callback_redirect(self, status: str = 'NOK', transaction_uuid: str = None):
        url = settings.HOST_NAME
        transaction = ''
        if transaction_uuid is not None:
            transaction = f'&transaction_uuid={transaction_uuid}'

        url = f'{url}/payment/payment-callback/?status={str(status)}{transaction}'

        response = redirect(url)
        return response

    @swagger_auto_schema(auto_schema=None)
    def get(self, request):
        try:
            tracking_code = self.get_param('tc')
            if not tracking_code:
                # self.log_error(identifier='err4006', msg=f'wrong tracking code - {tracking_code}')
                return self.callback_redirect()

            try:
                bank_record = bank_models.Bank.objects.get(tracking_code=tracking_code)
            except bank_models.Bank.DoesNotExist:
                # self.log_error(identifier='err4000', msg=f'bank_record not found - {tracking_code}')
                return self.callback_redirect()

            try:
                transaction = Transaction.objects.get(payment_history=bank_record)
            except:
                # self.log_error(identifier='err4001', msg=f'transaction not found - {tracking_code}')
                return self.callback_redirect()

            if transaction.settings.get('status') == '7':
                # self.log_error(identifier='err4007', msg='completed transaction',
                #                additional_data={'transaction_uuid': str(transaction.uuid)})
                return self.callback_redirect(status='OK', transaction_uuid=str(transaction.uuid))

            if bank_record.is_success:
                transaction.user.addition(transaction.price)
                transaction.settings['status'] = '7'
                transaction.save()
                # token = {
                #     "%token1": transaction.user.get_full_name(),
                #     "%token2": str(transaction.final_price),
                #
                # }
                # notification_type = 'inventory_increase'
                # send_system_notification(notification_type, receiver=[transaction.user], tokens=token)

                # self.log_info(identifier='info4001', msg='charge wallet',
                #               additional_data={'transaction_uuid': str(transaction.uuid)})
                return self.callback_redirect(status='OK', transaction_uuid=str(transaction.uuid))

            if bank_record.status == '4':
                transaction.settings[
                    'message'] = 'پرداخت شما لغو شد.'
                transaction.save()
                # self.log_info(identifier='info4002', msg='user cancel payment',
                #               additional_data={'transaction_uuid': str(transaction.uuid)})
            else:
                transaction.settings[
                    'message'] = 'پرداخت با شکست مواجه شده است. درصورتیکه مبلغی از حساب شما کسر شده است، ظرف مدت ۴۸ ساعت به حساب شما بازخواهد گشت.'
                transaction.save()
                # self.log_error(identifier='err4004', msg='gateway problem',
                #                additional_data={'transaction_uuid': str(transaction.uuid)})
            return self.callback_redirect(transaction_uuid=str(transaction.uuid))

        except Exception as e:
            # self.log_error(identifier='err4005', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است.')