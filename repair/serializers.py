from rest_framework import serializers

from common.common import CoreFunctions as cf
from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, \
    ListSerializer
from service.models import Service


class RepairSerializer(serializers.ModelSerializer):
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
        model = Service
        fields = ["uuid", "title", "description", "registration_date", "price",
                  "last_mileage", "created_at", "updated_at"]


class PostRepairParam(StandardSerializer):
    title = CustomCharField(required=True, code='7000')

    description = CustomCharField(required=False, code='7001')
    registration_date = CustomIntegerField(required=True, code='7002')
    last_mileage = CustomIntegerField(required=False, code='7003')
    price = CustomIntegerField(required=False, code='7004')


class GetRepairParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='7010')


class PutRepairParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='7020')

    title = CustomCharField(required=False, code='7021')
    description = CustomCharField(required=False, code='7022')
    registration_date = CustomIntegerField(required=False, code='7023')
    last_mileage = CustomIntegerField(required=False, code='7024')
    price = CustomIntegerField(required=False, code='7025')


class GetRepairListParam(ListSerializer):
    pass
