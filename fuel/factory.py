import datetime

import factory

from core.standard_test import StandardFaker
from .models import Fuel


class FuelFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Fuel

    description = StandardFaker().get_text()
    registration_date = datetime.date.today()
    cost = 50000
    last_mileage = 50000
    fuel_liter = 10
