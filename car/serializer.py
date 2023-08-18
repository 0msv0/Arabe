from rest_framework import serializers

from car.models import Car
from core.standard_serializer import CustomIntegerField, StandardSerializer


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ['tag', 'model', 'mileage']


class PostCarSerializer(StandardSerializer):
    mileage = CustomIntegerField(required=True, code='3000')
