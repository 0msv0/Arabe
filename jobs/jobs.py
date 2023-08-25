import datetime

from django.conf import settings
from django.utils import timezone


def schedule_api():
    import django

    django.setup()
    from service.models import Service
    from car.models import Car
    from notification.utils import send_notification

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
