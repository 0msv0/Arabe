from django.db.models import Sum
from drf_yasg.utils import swagger_auto_schema

from account.models import User
from article.models import Article
from article.utils import get_latest_articles
from common.common import CoreFunctions as cf
from core.decorators import login_required, is_admin
from core.standard_api import StandardApi
from fuel.utils import get_fuel_cost
from payment.models import Transaction
from repair.utils import get_repair_cost
from service.models import Service
from service.utils import get_latest_services, get_service_cost


class Dashboard(StandardApi):
    @swagger_auto_schema(
        tags=['profile'],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   400: 'درخواست شما با مشکلی رو به رو شده است'}
    )
    @login_required
    def get(self, request, **kwargs):
        """
        مشاهده داشبورذ

        get user dashboard
        """
        user = self.get_user()
        graph_data = []
        month, s_date, f_date = cf.get_month_date(dif_month=-2)
        two_last_month_cost = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                               get_service_cost(user, s_date, f_date))
        graph_data.append({'category': cf.j_months_fa[month - 1], 'value': two_last_month_cost})

        month, s_date, f_date = cf.get_month_date(dif_month=-1)
        last_month_cost = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                           get_service_cost(user, s_date, f_date))
        graph_data.append({'category': cf.j_months_fa[month - 1], 'value': last_month_cost})

        month, s_date, f_date = cf.get_month_date()
        this_month_cost = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                           get_service_cost(user, s_date, f_date, reminder_cost=True))
        graph_data.append({'category': cf.j_months_fa[month - 1], 'value': this_month_cost})

        data = {'services': get_latest_services(self.get_user()),
                'articles': get_latest_articles(self.get_user()),
                'total_cost': self.get_user().settings.get('services_cost', 0),
                'last_month_cost': last_month_cost,
                'this_month_cost': this_month_cost,
                'graph_data': graph_data}

        return self.response_200_custom(data=data)


class AdminDashboard(StandardApi):
    @swagger_auto_schema(
        tags=['profile'],
        responses={200: 'درخواست شما با موفقیت انجام شد',
                   400: 'درخواست شما با مشکلی رو به رو شده است'}
    )
    @is_admin
    def get(self, request, **kwargs):
        """
        مشاهده داشبورذ ادمین

        get admin dashboard
        """
        transactions = Transaction.objects.filter(settings__status='7')
        total = transactions.aggregate(Sum('price'))['price__sum']
        if total is None:
            total = 0
        data = {'services_count': Service.objects.all().count(),
                'user_count': User.objects.all().count(),
                'article_count': Article.objects.all().count(),
                'total_transaction':  total
                }
        return self.response_200_custom(data=data)
