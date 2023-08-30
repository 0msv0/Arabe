from django.db.models import Sum

from car.models import Car
from common.common import CoreFunctions as cf
from service.models import Service, ServiceType
from service.serializers.service import ServiceSerializer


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
    user.set_services_price(params.get('price'))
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
        service.reminder_mileage = params.get('reminder_mileage')
    if params.get('price') is not None:
        service.user.set_services_price(params.get('price'), service.price)
        service.price = params.get('price')
    service.save()
    return service, top_service


def get_latest_services(user):
    return ServiceSerializer(Service.objects.filter(user=user).order_by('reminder_date', 'reminder_mileage')[:5],
                             many=True).data


def get_service_price(start_date=None, finish_date=None, reminder_price=False):
    total_price = 0
    services = Service.objects.all()
    if start_date is not None:
        services = services.filter(registration_date__gte=start_date)
    if finish_date is not None:
        services = services.filter(registration_date__lte=finish_date)
    registration_price = services.aggregate(Sum('price'))['price__sum']
    if registration_price is not None:
        total_price += registration_price

    if reminder_price is True:
        services = Service.objects.all()
        if start_date is not None:
            services = services.filter(reminder_date__gte=start_date)
        if finish_date is not None:
            services = services.filter(reminder_date__lte=finish_date)
        reminder_price = services.aggregate(Sum('price'))['price__sum']
        if reminder_price is not None:
            total_price += reminder_price

    return total_price


