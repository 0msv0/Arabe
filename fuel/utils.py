from common.common import CoreFunctions as cf
from fuel.models import Fuel


def create_fuel(params, user):
    return Fuel.objects.create(
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        price=params.get('price'),
        user=user
    )


def edit_fuel(fuel, params):
    if params.get('description'):
        fuel.description = params.get('description')
    if params.get('registration_date'):
        fuel.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('last_mileage'):
        fuel.last_mileage = params.get('last_mileage')
    if params.get('price'):
        fuel.price = params.get('price')
    fuel.save()
    return fuel
