from repair.models import Repair
from common.common import CoreFunctions as cf


def create_repair(params, user):
    return Repair.objects.create(
        title=params.get('title'),
        description=params.get('description'),
        registration_date=cf.get_date(params.get('registration_date')),
        last_mileage=params.get('last_mileage'),
        price=params.get('price'),
        user=user
    )


def edit_repair(repair, params):
    if params.get('title'):
        repair.title = params.get('title')
    if params.get('description'):
        repair.description = params.get('description')
    if params.get('registration_date'):
        repair.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('last_mileage'):
        repair.last_mileage = params.get('last_mileage')
    if params.get('price'):
        repair.price = params.get('price')
    repair.save()
    return repair
