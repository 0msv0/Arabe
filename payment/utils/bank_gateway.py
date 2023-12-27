import logging
from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse

from dgbankgateways import bankfactories, models as bank_models
from dgbankgateways.exceptions import AZBankGatewaysException
from payment.models import Transaction


logger = logging.getLogger(__name__)


def go_to_gateway_view(request, price):
    user_mobile_number = request.user.phone

    factory = bankfactories.BankFactory()
    try:
        bank = factory.create(bank_models.BankType.MELLAT)
        bank.set_request(request)
        bank.set_amount(price)
        bank.set_client_callback_url(reverse('payment:bank_gateway'))
        bank.set_mobile_number(user_mobile_number)
        bank_record = bank.ready()

        Transaction.objects.create(
            type='charge_wallet',
            price=price,
            user=request.user,
            payment_history=bank_record,
            settings={'status': '1'}
        )
        return bank.redirect_gateway()
    except AZBankGatewaysException as e:
        logger.error(msg=str(e) + request.user.phone, stack_info=True)
        raise e


def callback_redirect(status: str = 'NOK', transaction_uuid: str = None):
    url = settings.HOST_NAME
    transaction = ''
    if transaction_uuid is not None:
        transaction = f'&transaction_uuid={transaction_uuid}'

    url = f'{url}/payment/payment-callback/?status={str(status)}{transaction}'

    response = redirect(url)
    return response


def fake_charge_wallet(request, price):
    tr = Transaction.objects.create(
        type='charge_wallet',
        price=price,
        user=request.user,
        settings={'status': '1'}
    )

    # after payment
    tr.user.addition(tr.price)
    tr.settings['status'] = '7'
    tr.save()
    # return callback_redirect(status='OK', transaction_uuid=str(tr.uuid))
