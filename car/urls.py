from django.urls import path

from car.views import car

app_name = 'car'

urlpatterns = [
    path('set-mileage/', car.CarApi.as_view(), name='set_mileage'),
]
