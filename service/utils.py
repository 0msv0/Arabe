from django.db.models import Sum, Avg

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
        cost=params.get('cost'),
        user=user
    )
    Car.objects.get(user=user).update_mileage(params.get('last_mileage'), type='service', type_id=service.pk)
    user.set_services_cost(params.get('cost'))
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
    if params.get('cost') is not None:
        service.user.set_services_cost(params.get('cost'), service.cost)
        service.cost = params.get('cost')
    service.save()
    return service, top_service


def get_latest_services(user):
    return ServiceSerializer(Service.objects.filter(user=user).order_by('reminder_date', 'reminder_mileage')[:5],
                             many=True).data


def get_service_cost(user, start_date=None, finish_date=None, filter_name=None, reminder_cost=False):
    total_cost = 0
    services = Service.objects.filter(user=user)
    if start_date is not None:
        services = services.filter(registration_date__gte=start_date)
    if finish_date is not None:
        services = services.filter(registration_date__lte=finish_date)
    if filter_name is not None:
        services = services.filter(type=ServiceType.objects.get(id=filter_name))
    registration_cost = services.aggregate(Sum('cost'))['cost__sum']
    if registration_cost is not None:
        total_cost += registration_cost

    if reminder_cost is True:
        services = Service.objects.filter(user=user)
        if start_date is not None:
            services = services.filter(reminder_date__gte=start_date)
        if finish_date is not None:
            services = services.filter(reminder_date__lte=finish_date)
        if filter_name is not None:
            services = services.filter(type=ServiceType.objects.get(name=filter_name))
        reminder_cost = services.aggregate(Sum('cost'))['cost__sum']
        if reminder_cost is not None:
            total_cost += reminder_cost

    return total_cost


def get_service_report(user, start_date=None, finish_date=None, filter_name=None):
    services = Service.objects.filter(user=user)
    if start_date is not None:
        services = services.filter(registration_date__gte=start_date)
    if finish_date is not None:
        services = services.filter(registration_date__lte=finish_date)
    if filter_name is not None:
        services = services.filter(type=ServiceType.objects.get(id=filter_name))

    if services.count() == 0:
        return {'count': 0,
                'average_difference': 0,
                'average_cost': 0,
                'total_cost': 0,
                'total_remaining_services': 0
                }

    report = {
        'count': services.count(),
        'average_difference': average_difference(services),
        'average_cost': round(services.aggregate(Avg('cost'))['cost__avg']),
        'total_cost': services.aggregate(Sum('cost'))['cost__sum'],
        'total_remaining_services': services.filter(sent_notif=False).count(),
    }
    return report


def average_difference(obj):
    obj = obj.order_by('registration_date')
    difference_list = []

    for i in range(1, len(obj)):
        difference = obj[i].registration_date - obj[i - 1].registration_date
        difference_list.append(difference.days)
    if len(difference_list) == 0:
        return 0
    return round(sum(difference_list) / len(difference_list))
