import datetime

import factory

from core.standard_test import StandardFaker
from .models import Repair


class RepairFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Repair

    title = 'test title'
    description = StandardFaker().get_text()
    registration_date = datetime.date.today()
    cost = 50000
    last_mileage = 50000
