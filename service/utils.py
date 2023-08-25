from car.models import Car
from notification.utils import send_notification
from service.models import Service, ServiceType
from common.common import CoreFunctions as cf


def create_service(params, user, service_type):
    service = Service.objects.create(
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
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='service', type_id=service.pk)
    return service


def edit_service(service, params):
    top_service = False
    if params.get('title') is not None:
        service.title = params.get('title')
    if params.get('type_id') is not None:
        try:
            service_type = ServiceType.objects.get(id=params.get('type_id'))
        except:
            return False, False
        service.type = service_type
    if params.get('description') is not None:
        service.description = params.get('description')
    if params.get('send_sms') is not None:
        service.send_sms = params.get('send_sms')
    if params.get('registration_date') is not None:
        service.registration_date = cf.get_date(params.get('registration_date'))
    if params.get('reminder_date') is not None:
        service.reminder_date = cf.get_date(params.get('reminder_date'))
    if params.get('last_mileage') is not None:
        service.last_mileage = params.get('last_mileage')
        car = Car.objects.get(user=service.user)
        update_mileage = car.update_mileage(params.get('last_mileage'), 'service', service.pk)
        if not update_mileage:
            top_service = car.check_mileage_type(type='service', type_id=service.pk)
    if params.get('reminder_mileage') is not None:
        service.last_mileage = params.get('reminder_mileage')
    if params.get('price') is not None:
        service.price = params.get('price')
    service.save()
    return service, top_service
