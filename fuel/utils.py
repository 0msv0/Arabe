from django.db.models import Sum, Avg

from car.models import Car
from common.common import CoreFunctions as cf
from fuel.models import Fuel
from service.utils import average_difference


def create_fuel(params, user):
    fuel = Fuel.objects.create(
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        cost=params.get('cost'),
        fuel_liter=params.get('fuel_liter'),
        user=user
    )
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='fuel', type_id=fuel.pk)
    user.set_services_cost(params.get('cost'))
    return fuel


def edit_fuel(fuel, params):
    top_service = False

    if params.get('description'):
        fuel.description = params.get('description')
    if params.get('fuel_liter'):
        fuel.fuel_liter = params.get('fuel_liter')
    if params.get('registration_date'):
        fuel.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('last_mileage') is not None:
        fuel.last_mileage = params.get('last_mileage')
        car = Car.objects.get(user=fuel.user)
        update_mileage = car.update_mileage(params.get('last_mileage'), 'fuel', fuel.pk)
        if not update_mileage:
            top_service = car.check_mileage_type(type='fuel', type_id=fuel.pk)
    if params.get('cost'):
        fuel.user.set_services_cost(params.get('cost'), fuel.cost)
        fuel.cost = params.get('cost')
    fuel.save()
    return fuel, top_service


def get_fuel_cost(user, start_date=None, finish_date=None):
    total_cost = 0
    fuels = Fuel.objects.filter(user=user)
    if start_date is not None:
        fuels = fuels.filter(registration_date__gte=start_date)
    if finish_date is not None:
        fuels = fuels.filter(registration_date__lte=finish_date)
    registration_cost = fuels.aggregate(Sum('cost'))['cost__sum']
    if registration_cost is not None:
        total_cost += registration_cost

    return total_cost


def get_fuel_report(user, start_date=None, finish_date=None):
    fuels = Fuel.objects.filter(user=user).order_by('registration_date')
    if start_date is not None:
        fuels = fuels.filter(registration_date__gte=start_date)
    if finish_date is not None:
        fuels = fuels.filter(registration_date__lte=finish_date)

    if fuels.count() == 0:
        return {
            'count': 0,
            'average_difference': 0,
            'average_cost': 0,
            'total_cost': 0,
            'total_mileage': 0,
            'avg_liter': 0
        }

    last_mileage = fuels.last().last_mileage
    sum = None
    try:
        fuels_list = list(fuels)
        if len(fuels_list) != 1:
            last_fuel = fuels_list.pop()
            first_mileage = fuels_list[0].last_mileage
            sum_fuel = 0
            for fuel in fuels_list:
                sum_fuel += fuel.fuel_liter
            sum = (last_fuel.last_mileage - first_mileage) / sum_fuel
    except:
        pass

    report = {
        'count': fuels.count(),
        'average_difference': average_difference(fuels),
        'average_cost': round(fuels.aggregate(Avg('cost'))['cost__avg']),
        'total_cost': fuels.aggregate(Sum('cost'))['cost__sum'],
        'total_mileage': last_mileage,
        'avg_liter': sum
    }
    return report
