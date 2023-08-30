from drf_yasg.utils import swagger_auto_schema

from article.utils import get_latest_articles
from core.decorators import login_required
from core.standard_api import StandardApi
from fuel.utils import get_fuel_cost
from repair.utils import get_repair_cost
from service.utils import get_latest_services, get_service_cost
from common.common import CoreFunctions as cf


class Dashboard(StandardApi):
    @swagger_auto_schema(
        tags=['profile'],
        responses={200: 'درخواست شما با موفقیت انجام شد.',
                   400: 'درخواست شما با مشکلی رو به رو شده است.'}
    )
    @login_required
    def get(self, request, **kwargs):
        """
        مشاهده داشبورذ

        get user dashboard
        """
        user = self.get_user()
        s_date, f_date = cf.get_month_date(last_month=True)
        last_month_cost = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                           get_service_cost(user, s_date, f_date))

        s_date, f_date = cf.get_month_date()
        this_month_cost = (get_fuel_cost(user, s_date, f_date) + get_repair_cost(user, s_date, f_date) +
                           get_service_cost(user, s_date, f_date, reminder_cost=True))

        data = {'services': get_latest_services(self.get_user()),
                'articles': get_latest_articles(self.get_user()),
                'total_cost': self.get_user().settings.get('services_cost', 0),
                'last_month_cost': last_month_cost,
                'this_month_cost': this_month_cost}

        return self.response_200_custom(data=data)
