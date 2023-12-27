from django.conf import settings
from drf_yasg.utils import swagger_auto_schema
from payment.serializers import *

from core.decorators import login_required
from core.standard_api import StandardApi
from payment.utils.bank_gateway import go_to_gateway_view, fake_charge_wallet


class ChargeWalletGateway(StandardApi):
    @swagger_auto_schema(
        request_body=PaymentPostParam(),
        tags=["payment"],
        responses={
            200: 'پرداخت با موفقیت انجام شد',
            400: 'درخواست شما با مشکلی رو به رو شده است,\n'
                 'پرداخت با شکست مواجه شده است. اگر پول کم شده است ظرف مدت ۴۸ ساعت پول به حساب شما بازخواهد گشت'},
    )
    @login_required
    def post(self, request):
        """
        درگاه بانک

        don't call from swagger
        api to redirect to gateway and create payment history
        """
        try:
            amount = int(self.get_param('amount'))

            if settings.SERVER_MODE == 'local':
                self.log_info(identifier='info6200', msg='fake charge',
                              additional_data={'user_phone': self.get_user().phone})
                fake_charge_wallet(request, amount)
                return self.response_200_custom(message='درخواست شما با موفقیت انجام شد')
            self.log_info(identifier='info6201', msg='go to gateway',
                          additional_data={'user_phone': self.get_user().phone})
            return go_to_gateway_view(request, amount)
        except Exception as e:
            raise
            self.log_error(identifier='err6200', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')


class WalletApi(StandardApi):
    @swagger_auto_schema(
        tags=["payment"],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   400: 'درخواست شما با مشکلی رو به رو شده است'},
    )
    @login_required
    def get(self, request):
        """
        مشاهده موجودی کیف پول

        get wallet inventory
        """
        try:
            self.log_info(identifier='info6210', msg='get wallet inventory')
            return self.response_200_custom(data=self.get_user().wallet)
        except Exception as e:
            self.log_error(identifier='err6210', msg=str(e), stack_info=True)
            return self.response_400(message='درخواست شما با مشکلی رو به رو شده است')
