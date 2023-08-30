from drf_yasg.utils import swagger_auto_schema

from article.utils import get_latest_articles
from core.decorators import login_required
from core.standard_api import StandardApi
from fuel.utils import get_fuel_price
from repair.utils import get_repair_price
from service.utils import get_latest_services, get_service_price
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
        s_date, f_date = cf.get_month_date(last_month=True)
        last_month_price = (get_fuel_price(s_date, f_date) + get_repair_price(s_date, f_date) +
                            get_service_price(s_date, f_date))

        s_date, f_date = cf.get_month_date()
        this_month_price = (get_fuel_price(s_date, f_date) + get_repair_price(s_date, f_date) +
                            get_service_price(s_date, f_date, reminder_price=True))

        data = {'services': get_latest_services(self.get_user()),
                'articles': get_latest_articles(self.get_user()),
                'total_price': self.get_user().settings.get('services_price', 0),
                'last_month_price': last_month_price,
                'this_month_price': this_month_price}

        return self.response_200_custom(data=data)
