# import logging
from datetime import timedelta

from account.models import User
from django.db.models import Q
from django.utils import timezone

from common.common import CoreFunctions
from payment.models import Transaction

# logger = logging.getLogger(__name__)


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
            # logger.error(msg=str(e), stack_info=True)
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

#
# def create_transaction_excel(params):
#     response = HttpResponse(content_type='application/ms-excel')
#     response['Content-Disposition'] = 'attachment; filename="Transactions.xls"'
#
#     wb = Workbook()
#     ws = wb.active
#     ws.title = 'transaction'
#     ws.sheet_view.rightToLeft = True
#
#     # Sheet header, first row
#     row_num = 1
#
#     columns = ['شناسه', 'شماره تلفن کاربر', 'نام کاربر', 'نام خانوادگی کاربر', 'مبلغ محصول', 'مبلغ پرداخت شده',
#                'تاریخ تراکنش', 'ساعت تراکنش', 'تاریخ بروزرسانی تراکنش', 'ساعت بروزرسانی تراکنش', 'نوع پرداخت',
#                'کد تخفیف', 'نام بانک', 'شماره کارت کاربر', 'هش شماره کارت کاربر', 'RefId', 'شماره تراکنش',
#                'وضعیت تراکنش', 'محصول خریداری شده', 'نام وکیل', 'تاریخ شروع', 'ساعت شروع']
#
#     for col_num in range(len(columns)):
#         c = ws.cell(row_num, col_num + 1, columns[col_num])
#         c.alignment = Alignment(horizontal='center')
#
#     # Sheet body, remaining rows
#     transactions = filter_transactions(params)
#     transactions = transactions.values_list('id', 'user__phone', 'user__first_name',
#                                             'user__last_name', 'price', 'final_price',
#                                             'created_at', 'updated_at', 'type',
#                                             'coupon__code', 'payment_history__bank_type',
#                                             'payment_history__extra_information',
#                                             'payment_history__tracking_code', 'payment_history__status', 'settings')
#
#     for transaction in transactions:
#         bank = 'Mellat'
#         status = None
#         payment_type = None
#
#         row_num += 1
#         _vars = ['id', 'user_phone', 'user_name', 'user_last_name', 'price', 'final_price', 'created_at',
#                  'updated_at', 'type', 'coupon_code', 'payment_history_bank', 'payment_history_extra_information',
#                  'payment_history_tracking_code', 'payment_history_status', 'settings']
#         col_num = 1
#         for i in range(len(_vars)):
#             if _vars[i] in ['created_at', 'updated_at']:
#                 date, hour = get_date(transaction[i])
#                 write_in_excel(ws, row_num, col_num, date)
#                 col_num += 1
#                 write_in_excel(ws, row_num, col_num, hour)
#             elif _vars[i] == 'type':
#                 TYPE = {
#                     'charge_wallet': 'شارژ کیف پول',
#                     'purchase_products': 'خرید محصول',
#                     'refund': 'بازگشت به کیف پول'
#                 }
#                 payment_type = transaction[i]
#                 write_in_excel(ws, row_num, col_num, TYPE.get(transaction[i]))
#             elif _vars[i] == 'payment_history_bank':
#                 BANK = {
#                     'MELLAT': 'به پرداخت بانک ملت',
#                     'SEP': 'درگاه بانک سامان'}
#                 bank = transaction[i]
#                 if payment_type == 'charge_wallet':
#                     bank_default = 'پرداخت توسط ادمین'
#                 else:
#                     bank_default = 'کیف پول'
#                 write_in_excel(ws, row_num, col_num, BANK.get(transaction[i], bank_default))
#
#             elif _vars[i] == 'payment_history_extra_information':
#                 if bank == 'MELLAT':
#                     if transaction[i] is not None:
#                         tr_temp = json.loads(transaction[i])
#
#                     if transaction[i] and tr_temp.get('CardHolderPan'):
#                         write_in_excel(ws, row_num, col_num, tr_temp.get('CardHolderPan'))
#                     col_num += 1
#                     if transaction[i] and tr_temp.get('CardHolderInfo'):
#                         write_in_excel(ws, row_num, col_num, tr_temp.get('CardHolderInfo'))
#                     col_num += 1
#                     if transaction[i] and tr_temp.get('RefId'):
#                         write_in_excel(ws, row_num, col_num, tr_temp.get('RefId'))
#                 else:
#                     if transaction[i] is not None:
#                         extra_info = transaction[i].split(', ')
#
#                         extra_dict = {}
#                         for info in extra_info:
#                             temp = info.split('=')
#                             extra_dict[temp[0]] = temp[1]
#
#                         col_num += 2
#                         write_in_excel(ws, row_num, col_num, tr_temp.get('RefNum'))
#                     else:
#                         col_num += 2
#             elif _vars[i] == 'payment_history_status':
#                 if transaction[i] is not None:
#                     status = transaction[i]
#                 col_num += -1
#             elif _vars[i] == 'settings':
#                 STATUS = {
#                     '1': 'در انتظار پرداخت',
#                     '2': 'منتقل شده به بانک',
#                     '3': 'برگشت از بانک',
#                     '4': 'لغو شده توسط کاربر',
#                     '5': 'منقضی شدن توکن درگاه',
#                     '6': 'منقضی شدن اعتبارسنجی پرداخت',
#                     '7': 'کامل شده',
#                     '8': 'مشکلی در پرداخت پیش آمده'
#                 }
#                 if status is not None:
#                     write_in_excel(ws, row_num, col_num, STATUS.get(status))
#                 else:
#                     write_in_excel(ws, row_num, col_num, STATUS.get(transaction[i].get('status')))
#                 col_num += 1
#                 PAYMENT_TYPE = {
#                     'offline_consultation': 'مشاوره آفلاین',
#                     'online_consultation': 'مشاوره آنلاین',
#                     'face_to_face_consultation': 'مشاوره حضوری',
#                     'custom_contract': 'قرارداد سفارشی',
#                     'ready_contract': 'قرارداد آماده',
#                     'smart_contract': 'قرارداد هوشمند',
#                     'contract_meeting': 'حضور در جلسه مشاوره',
#                     'contract_expertise': 'کارشناسی قرارداد',
#                     'learning': 'آموزش',
#                     'petition': 'دادخواست',
#                     'extra_question': 'سوال اضافه در مکالمه',
#                     'voip': 'مشاوره تلفنی'
#                 }
#                 if transaction[i].get('payment_data') is not None:
#                     product_type = transaction[i].get('payment_data').get('product_type')
#                     product_uuid = transaction[i].get('payment_data').get('product_uuid')
#
#                     write_in_excel(ws, row_num, col_num, PAYMENT_TYPE.get(product_type))
#
#                     col_num += 1
#
#                     con = None
#                     if 'consultation' in product_type:
#                         con = Consultation.objects.get(uuid=product_uuid)
#
#                     if product_type == 'custom_contract':
#                         con = CustomContractInstance.objects.get(uuid=product_uuid)
#
#                     if product_type == 'contract_meeting':
#                         con = ContractMeeting.objects.get(uuid=product_uuid)
#
#                     if product_type == 'contract_expertise':
#                         con = ContractExpertise.objects.get(uuid=product_uuid)
#
#                     if con:
#                         if con.lawyer:
#                             write_in_excel(ws, row_num, col_num, con.lawyer.user.get_full_name())
#                             col_num += 1
#
#                         if 'consultation' in product_type and con.start:
#                             date, hour = get_date(con.start)
#                             write_in_excel(ws, row_num, col_num, date)
#                             col_num += 1
#                             write_in_excel(ws, row_num, col_num, hour)
#                         else:
#                             date, hour = get_date(con.created_at)
#                             write_in_excel(ws, row_num, col_num, date)
#                             col_num += 1
#                             write_in_excel(ws, row_num, col_num, hour)
#                 else:
#                     col_num += 1
#
#             else:
#                 if transaction[i] is not None:
#                     write_in_excel(ws, row_num, col_num, str(transaction[i]))
#             col_num += 1
#
#     wb.save(response)
#     return response
#
#
# def write_in_excel(ws, row_num, col_num, data):
#     c = ws.cell(row_num, col_num, data)
#     c.alignment = Alignment(horizontal='center')
#
#
# def get_date(data):
#     date = jdatetime.datetime.fromtimestamp(
#         CoreFunctions.get_timestamp(data) / 1000)
#     return str(date.strftime("%Y/%m/%d")), str(date.strftime("%H:%M:%S"))
