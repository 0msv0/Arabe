import datetime

import factory

from core.standard_test import StandardFaker
from .models import Service, ServiceType


class ServiceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Service

    title = 'test title'
    description = StandardFaker().get_text()
    registration_date = datetime.date.today()
    reminder_date = datetime.date.today() + datetime.timedelta(days=2)
    cost = 50000
    last_mileage = 50000
    reminder_mileage = 60000
    send_sms = True
    sent_notif = False


class ServiceTypeFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ServiceType

    name = factory.sequence(lambda n: 'title %d' % n)
    translate = 'تعویض روغن موتور'
