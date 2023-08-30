from rest_framework import serializers

from common.common import CoreFunctions as cf
from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, \
    ListSerializer
from fuel.models import Fuel


class FuelSerializer(serializers.ModelSerializer):
    registration_date = serializers.SerializerMethodField("get_registration_date")
    created_at = serializers.SerializerMethodField("get_created_at")
    updated_at = serializers.SerializerMethodField("get_updated_at")

    def get_registration_date(self, obj):
        if obj.registration_date:
            return cf.get_timestamp(obj.registration_date)
        return None

    def get_created_at(self, obj):
        return cf.get_timestamp(obj.created_at)

    def get_updated_at(self, obj):
        return cf.get_timestamp(obj.updated_at)

    class Meta:
        model = Fuel
        fields = ["uuid", "description", "registration_date", "cost", "last_mileage", "fuel_liter", "created_at",
                  "updated_at"]


class PostFuelParam(StandardSerializer):
    description = CustomCharField(required=False, code='8000')
    registration_date = CustomIntegerField(required=True, code='8001')
    last_mileage = CustomIntegerField(required=True, code='8002')
    cost = CustomIntegerField(required=True, code='8003')
    fuel_liter = CustomIntegerField(required=True, code='8004')


class GetFuelParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='8010')


class PutFuelParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='8020')

    description = CustomCharField(required=False, code='8021')
    registration_date = CustomIntegerField(required=False, code='8022')
    last_mileage = CustomIntegerField(required=False, code='8023')
    cost = CustomIntegerField(required=False, code='8024')
    fuel_liter = CustomIntegerField(required=False, code='8025')


class GetFuelListParam(ListSerializer):
    pass


class GetFuelReportParam(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='8030')
    finish_date = CustomIntegerField(required=False, code='8031')
