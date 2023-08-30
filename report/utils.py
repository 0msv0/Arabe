from fuel.utils import get_fuel_cost
from repair.utils import get_repair_cost
from service.utils import get_service_cost


def get_costs(user, start_date=None, finist_date=None, filter_type=None, filter_name=None):
    if filter_type == 'repair':
        repair_cost = get_repair_cost(user, start_date, finist_date, filter_name)
        return {'repair_cost': repair_cost}
    elif filter_type == 'service':
        service_cost = get_service_cost(user, start_date, finist_date, filter_name)
        return {'service_cost': service_cost}
    else:
        service_cost = get_service_cost(user, start_date, finist_date)
        repair_cost = get_repair_cost(user, start_date, finist_date)
        fuel_cost = get_fuel_cost(user, start_date, finist_date)
        all_cost = service_cost + repair_cost + fuel_cost
        return {'service_cost': service_cost, 'repair_cost': repair_cost, 'fuel_cost': fuel_cost, 'all_cost': all_cost}


