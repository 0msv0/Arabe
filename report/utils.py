from django.db.models import Value, CharField
from django.http import HttpResponse
from openpyxl.styles import Alignment
from openpyxl.workbook import Workbook

from common.common import CoreFunctions as cf
from fuel.models import Fuel
from fuel.utils import get_fuel_cost
from repair.models import Repair
from repair.utils import get_repair_cost
from service.models import Service
from service.utils import get_service_cost


def get_costs(user, start_date=None, finish_date=None, filter_type=None, filter_name=None):
    if filter_type == 'repair':
        repair_cost = get_repair_cost(user, start_date, finish_date, filter_name)
        return {'repair_cost': repair_cost}
    elif filter_type == 'service':
        service_cost = get_service_cost(user, start_date, finish_date, filter_name)
        return {'service_cost': service_cost}
    elif filter_type == 'fuel':
        fuel_cost = get_fuel_cost(user, start_date, finish_date)
        return {'fuel_cost': fuel_cost}
    else:
        service_cost = get_service_cost(user, start_date, finish_date)
        repair_cost = get_repair_cost(user, start_date, finish_date)
        fuel_cost = get_fuel_cost(user, start_date, finish_date)
        all_cost = service_cost + repair_cost + fuel_cost
        return {'service_cost': service_cost, 'repair_cost': repair_cost, 'fuel_cost': fuel_cost, 'all_cost': all_cost}


def get_queries(user, start_date=None, finish_date=None, type=None):
    services = Service.objects.filter(user=user)
    repairs = Repair.objects.filter(user=user)
    fuels = Fuel.objects.filter(user=user)

    if start_date is not None:
        services = services.filter(registration_date__gte=start_date)
        repairs = repairs.filter(registration_date__gte=start_date)
        fuels = fuels.filter(registration_date__gte=start_date)

    if finish_date is not None:
        services = services.filter(registration_date__lte=finish_date)
        repairs = repairs.filter(registration_date__lte=finish_date)
        fuels = fuels.filter(registration_date__lte=finish_date)

    services = (services.annotate(_type=Value('service', output_field=CharField()))
                .values_list('registration_date', 'cost', 'last_mileage', 'created_at', '_type', 'title'))
    repairs = (repairs.annotate(_type=Value('repair', output_field=CharField()))
               .values_list('registration_date', 'cost', 'last_mileage', 'created_at', '_type', 'title'))
    fuels = (fuels.annotate(title=Value('سوخت خودرو', output_field=CharField()),
                            _type=Value('fuel', output_field=CharField()))
             .values_list('registration_date', 'cost', 'last_mileage', 'created_at', '_type', 'title'))

    queries = None
    if type is None or type == []:
        queries = services.union(fuels).union(repairs)
    else:
        if 'service' in type:
            queries = services
        if 'fuel' in type:
            if queries is None:
                queries = fuels
            else:
                queries = queries.union(fuels)
        if 'repair' in type:
            if queries is None:
                queries = repairs
            else:
                queries = queries.union(repairs)

    queries = queries.order_by('-registration_date')
    return queries


def write_in_excel(ws, row_num, col_num, data):
    c = ws.cell(row_num, col_num, data)
    c.alignment = Alignment(horizontal='center')
    return col_num + 1


def create_report_excel(user, start_date, finish_date, type):
    TYPES = {
        'service': 'سرویس',
        'fuel': 'سوخت',
        'repair': 'تعمیر'
    }

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="report.xls"'

    wb = Workbook()
    ws = wb.active
    ws.title = 'Report'
    ws.sheet_view.rightToLeft = True

    # Sheet header, first row
    row_num = 1

    columns = ['ردیف', 'نوع', 'عنوان', 'هزینه', 'آخرین کیلومتر خودرو', 'تاریخ سرویس', 'تاریخ ثبت در سیستم']

    for col_num in range(len(columns)):
        c = ws.cell(row_num, col_num + 1, columns[col_num])
        c.alignment = Alignment(horizontal='center')

    # Sheet body, remaining rows
    queries = get_queries(user, start_date, finish_date, type)

    for query in queries:
        row_num += 1
        col_num = 1
        _vars = ['num', '_type', 'title', 'cost', 'last_mileage', 'registration_date', 'created_at']

        # num
        col_num = write_in_excel(ws, row_num, col_num, row_num - 1)

        # _type
        col_num = write_in_excel(ws, row_num, col_num, TYPES.get(query[4]))

        # title
        col_num = write_in_excel(ws, row_num, col_num, query[5])

        # cost
        col_num = write_in_excel(ws, row_num, col_num, query[1])

        # last_mileage
        col_num = write_in_excel(ws, row_num, col_num, query[2])

        # registration_date
        date = cf.get_persian_date(cf.get_timestamp(query[0]) / 1000, string=True)
        col_num = write_in_excel(ws, row_num, col_num, date)

        # created at
        date = cf.get_persian_date(cf.get_timestamp(query[3]) / 1000, string=True)
        write_in_excel(ws, row_num, col_num, date)

    wb.save(response)
    return response


def get_graph_data(user, start_data=None):
    graph_data = []
    if start_data is None:
        for i in range(-6, 6):
            month, s_date, f_date = cf.get_month_date(dif_month=i, start_date=start_data)
            costs = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                     get_service_cost(user, s_date, f_date))
            graph_data.append({'category': cf.j_months_fa[month - 1], 'value': costs})
    else:
        for i in range(0, 12):
            month, s_date, f_date = cf.get_month_date(dif_month=i, start_date=start_data)
            costs = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                     get_service_cost(user, s_date, f_date))
            graph_data.append({'category': cf.j_months_fa[month - 1], 'value': costs})
    return graph_data
