from rest_framework import serializers

from common.common import CoreFunctions as cf
from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, \
    ListSerializer
from fuel.models import Fuel


class FuelSerializer(serializers.ModelSerializer):
    registration_date = serializers.SerializerMethodField("get_registration_date")
    created_at = serializers.SerializerMethodField("get_created_at")
    updated_at = serializers.SerializerMethodField("get_updated_at")

    def get_reminder_date(self, obj):
        return cf.get_timestamp(obj.reminder_date)

    def get_registration_date(self, obj):
        return cf.get_timestamp(obj.registration_date)

    def get_created_at(self, obj):
        return cf.get_timestamp(obj.created_at)

    def get_updated_at(self, obj):
        return cf.get_timestamp(obj.updated_at)

    class Meta:
        model = Fuel
        fields = ["uuid", "description", "registration_date", "price", "last_mileage", "created_at", "updated_at"]


class PostFuelParam(StandardSerializer):
    description = CustomCharField(required=False, code='8000')
    registration_date = CustomIntegerField(required=True, code='8001')
    last_mileage = CustomIntegerField(required=False, code='8002')
    price = CustomIntegerField(required=False, code='8003')


class GetFuelParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='8010')


class PutFuelParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='8020')

    description = CustomCharField(required=False, code='8021')
    registration_date = CustomIntegerField(required=False, code='8022')
    last_mileage = CustomIntegerField(required=False, code='8023')
    price = CustomIntegerField(required=False, code='8024')


class GetFuelListParam(ListSerializer):
    pass
