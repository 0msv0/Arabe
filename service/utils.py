from notification.utils import send_notification
from service.models import Service, ServiceType
from common.common import CoreFunctions as cf


def create_service(params, user, service_type):
    return Service.objects.create(
        title=params.get('title'),
        type=service_type,
        description=params.get('description'),
        send_sms=params.get('send_sms', False),
        registration_date=cf.get_date(params.get('registration_date')),
        reminder_date=cf.get_date(params.get('reminder_date')),
        last_mileage=params.get('last_mileage'),
        reminder_mileage=params.get('reminder_mileage'),
        price=params.get('price'),
        user=user
    )


def edit_service(service, params):
    if params.get('title'):
        service.title = params.get('title')
    if params.get('type_id'):
        try:
            service_type = ServiceType.objects.get(id=params.get('type_id'))
        except:
            return False
        service.type = service_type
    if params.get('description'):
        service.description = params.get('description')
    if params.get('send_sms'):
        service.send_sms = params.get('send_sms')
    if params.get('registration_date'):
        service.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('reminder_date'):
        service.reminder_date = cf.get_date(params.get('reminder_date'))
    if params.get('last_mileage'):
        service.last_mileage = params.get('last_mileage')
    if params.get('reminder_mileage'):
        service.last_mileage = params.get('reminder_mileage')
    if params.get('price'):
        service.price = params.get('price')
    service.save()
    return Service
