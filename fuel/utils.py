from django.db.models import Sum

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
    user.set_services_price(params.get('price'))
    return fuel


def edit_fuel(fuel, params):
    top_service = False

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
        fuel.user.set_services_price(params.get('price'), fuel.price)
        fuel.price = params.get('price')
    fuel.save()
    return fuel, top_service


def get_fuel_price(start_date=None, finish_date=None):
    total_price = 0
    fuels = Fuel.objects.all()
    if start_date is not None:
        fuels = fuels.filter(registration_date__gte=start_date)
    if finish_date is not None:
        fuels = fuels.filter(registration_date__lte=finish_date)
    registration_price = fuels.aggregate(Sum('price'))['price__sum']
    if registration_price is not None:
        total_price += registration_price

    return total_price
