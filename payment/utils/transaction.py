import logging
from datetime import timedelta

from account.models import User
from django.db.models import Q
from django.utils import timezone

from common.common import CoreFunctions
from payment.models import Transaction

logger = logging.getLogger(__name__)


def filter_transaction_list(params, user=None):
    transaction_list = Transaction.objects.all().order_by('-created_at')

    if user is not None:
        transaction_list = transaction_list.filter(Q(user=user))

    if params.get('status') is not None:
        if params.get('status') == 'complete':
            transaction_list = transaction_list.filter(Q(payment_history__status='Complete'))
        else:
            transaction_list = transaction_list.filter(~Q(payment_history__status='Complete'))

    if params.get('tracking_code') is not None:
        transaction_list = transaction_list.filter(
            Q(payment_history__tracking_code__contains=params.get('tracking_code')))

    if params.get('order_by') is not None:
        transaction_list = transaction_list.order_by(params.get('order_by'))

    return transaction_list


def get_admin_transaction_list(params):
    if params.get('user_uuid') is not None:
        try:
            user = User.objects.get(uuid=params.get('user_uuid'))
        except Exception as e:
            logger.error(msg=str(e), stack_info=True)
            return False, None
    else:
        user = None

    return True, filter_transaction_list(params, user)


def get_one_month_ago():
    current_date = timezone.now().date()
    one_month_ago = current_date - timedelta(days=30)
    return one_month_ago


def filter_transactions(params):
    start_date = params.get('start_date')
    end_date = params.get('end_date')

    transactions = Transaction.objects.all()
    if start_date is not None:
        transactions = transactions.filter(created_at__gte=CoreFunctions.get_date(int(start_date)))
    else:
        transactions = transactions.filter(created_at__gte=get_one_month_ago())
    if end_date is not None:
        transactions = transactions.filter(created_at__lte=CoreFunctions.get_date(int(end_date)))

    return transactions

