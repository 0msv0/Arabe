from django.db.models import Sum, Avg

from car.models import Car
from repair.models import Repair
from common.common import CoreFunctions as cf
from service.utils import average_difference


def create_repair(params, user):
    repair = Repair.objects.create(
        title=params.get('title'),
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        cost=params.get('cost'),
        user=user
    )
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='repair', type_id=repair.pk)
    user.set_services_cost(params.get('cost'))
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
    if params.get('cost') is not None:
        repair.user.set_services_cost(params.get('cost'), repair.cost)
        repair.cost = params.get('cost')
    repair.save()
    return repair, top_service


def get_repair_cost(user, start_date=None, finish_date=None, filter_name=None):
    total_cost = 0
    repairs = Repair.objects.filter(user=user)
    if start_date is not None:
        repairs = repairs.filter(registration_date__gte=start_date)
    if finish_date is not None:
        repairs = repairs.filter(registration_date__lte=finish_date)
    if filter_name is not None:
        repairs = repairs.filter(title__contains=filter_name)
    registration_cost = repairs.aggregate(Sum('cost'))['cost__sum']
    if registration_cost is not None:
        total_cost += registration_cost

    return total_cost


def get_repair_report(user, start_date=None, finish_date=None, filter_name=None):
    repairs = Repair.objects.filter(user=user)
    if start_date is not None:
        repairs = repairs.filter(registration_date__gte=start_date)
    if finish_date is not None:
        repairs = repairs.filter(registration_date__lte=finish_date)
    if filter_name is not None:
        repairs = repairs.filter(title__contains=filter_name)

    if repairs.count() == 0:
        return {
            'count': 0,
            'average_difference': 0,
            'average_cost': 0,
            'total_cost': 0,
        }

    report = {
        'count': repairs.count(),
        'average_difference': average_difference(repairs),
        'average_cost': round(repairs.aggregate(Avg('cost'))['cost__avg']),
        'total_cost': repairs.aggregate(Sum('cost'))['cost__sum'],
    }
    return report
