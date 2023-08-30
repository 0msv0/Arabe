from django.db.models import Sum

from car.models import Car
from repair.models import Repair
from common.common import CoreFunctions as cf


def create_repair(params, user):
    repair = Repair.objects.create(
        title=params.get('title'),
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        price=params.get('price'),
        user=user
    )
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='repair', type_id=repair.pk)
    user.set_services_price(params.get('price'))
    return repair


def edit_repair(repair, params):
    top_service = False
    if params.get('title') is not None:
        repair.title = params.get('title')
    if params.get('description') is not None:
        repair.description = params.get('description')
    if params.get('registration_date') is not None:
        repair.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('last_mileage') is not None:
        repair.last_mileage = params.get('last_mileage')
        car = Car.objects.get(user=repair.user)
        update_mileage = car.update_mileage(params.get('last_mileage'), 'repair', repair.pk)
        if not update_mileage:
            top_service = car.check_mileage_type(type='repair', type_id=repair.pk)
    if params.get('price') is not None:
        repair.user.set_services_price(params.get('price'), repair.price)
        repair.price = params.get('price')
    repair.save()
    return repair, top_service


def get_repair_price(start_date=None, finish_date=None):
    total_price = 0
    repairs = Repair.objects.all()
    if start_date is not None:
        repairs = repairs.filter(registration_date__gte=start_date)
    if finish_date is not None:
        repairs = repairs.filter(registration_date__lte=finish_date)
    registration_price = repairs.aggregate(Sum('price'))['price__sum']
    if registration_price is not None:
        total_price += registration_price

    return total_price
