import factory

from .models import Car


class CarFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Car

    tag = factory.Sequence(lambda n: 'iran %d' % n)
    model = 'bla bla bla bla'
    mileage = 10000
