from car.models import Car
from common.common import CoreFunctions as cf
from fuel.models import Fuel


def create_fuel(params, user):
    fuel = Fuel.objects.create(
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        price=params.get('price'),
        user=user
    )
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='fuel', type_id=fuel.pk)
    return fuel


def edit_fuel(fuel, params):
    top_service = False
    print(params)
    if params.get('description'):
        fuel.description = params.get('description')
    if params.get('registration_date'):
        fuel.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('last_mileage') is not None:
        fuel.last_mileage = params.get('last_mileage')
        car = Car.objects.get(user=fuel.user)
        update_mileage = car.update_mileage(params.get('last_mileage'), 'fuel', fuel.pk)
        if not update_mileage:
            top_service = car.check_mileage_type(type='fuel', type_id=fuel.pk)
    if params.get('price'):
        fuel.price = params.get('price')
    fuel.save()
    return fuel, top_service
