import datetime

from django.conf import settings
from django.utils import timezone

from car.models import Car
from common.common import CoreFunctions as cf
from notification.models import Notification
from payment.models import Transaction
from service.models import Service


def set_text_variables(service):
    text = ("سلام "
            f"{service.user.get_full_name()} "
            f"گرامی \n"
            f"موعد سرویس شما فرا رسیده است. \n")

    if service.title:
        text += (f"نام سرویس: "
                 f"{service.title}\n")

    text += (f"دسته بندی سرویس: "
             f"{service.type.translate}\n")

    text += (f"تاریخ سرویس: "
             f"{cf.get_persian_date(service.registration_date, string=True)}\n")

    if service.reminder_date:
        text += (f"تاریخ بادآوری سرویس: "
                 f"{cf.get_persian_date(service.reminder_date, string=True)}\n")

    if service.reminder_mileage:
        text += (f"کیلومتر یادآوری سرویس: "
                 f"{service.reminder_mileage}")

    return text


def set_html_text_variables(service):
    text = ("<p>"
            "سلام "
            f"{service.user.get_full_name()} "
            "گرامی"
            "</p>"
            "<p>"
            "موعد سرویس شما فرا رسیده است."
            "</p>")

    if service.title:
        text += ("<p>"
                 "نام سرویس: "
                 f"{service.title}</p>")

    text += ("<p>"
             "دسته بندی سرویس: "
             f"{service.type.translate}</p>")

    text += ("<p>"
             "تاریخ سرویس: "
             f"{cf.get_persian_date(service.registration_date, string=True)}</p>")

    if service.reminder_date:
        text += ("<p>"
                 "تاریخ بادآوری سرویس: "
                 f"{cf.get_persian_date(service.reminder_date, string=True)}</p>")

    if service.reminder_mileage:
        text += ("<p>"
                 "کیلومتر یادآوری سرویس: "
                 f"{service.reminder_mileage}</p>")

    return text


def send_notification(service):
    notif = Notification.objects.create(
        service=service,
        text=set_text_variables(service),
        receiver=service.user,
        send_sms=service.send_sms,
    )
    notif.settings['html_text'] = set_html_text_variables(service)
    notif.save()

    service.sent_notif = True
    service.save()

    if service.send_sms is True:
        if service.user.wallet > settings.SMS_PRICE:
            # TODO: Send SMS
            service.user.deduction(settings.SMS_PRICE)
            Transaction.objects.create(
                type='send_sms',
                price=settings.SMS_PRICE,
                user=service.user,
                settings={'status': '7'}
            )


#
# def call_panel_sms_api(receiver: dict, message: str = None):
#     api = KavenegarAPI("4E6F484F5A63747455576C612F4667665843634E70556E7630683336514B2F4465594B6864514D6D4843453D")
#
#     params = {
#         'sender': '90002131',
#         'receptor': ",".join(receiver),
#         'message': message + '\nلغو=11'
#     }
#     try:
#         response = api.sms_send(params)
#         # log_info(msg=response)
#     except Exception as e:
#         pass


def test_only_check_notifications():
    target_date = timezone.now() + datetime.timedelta(days=settings.DATE_REMINDER)

    date_services = Service.objects.filter(sent_notif=False, reminder_date__lte=target_date)
    mileage_services = Service.objects.filter(sent_notif=False, reminder_mileage__isnull=False)

    reminder = set()
    for mileage_service in mileage_services:
        last_mileage = Car.objects.get(user=mileage_service.user).mileage
        if mileage_service.reminder_mileage < last_mileage + settings.MILEAGE_REMINDER:
            reminder.add(mileage_service)
    reminder.update(date_services)

    for rem in reminder:
        send_notification(rem)
