from rest_framework import serializers

from common.common import CoreFunctions as cf
from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, \
    ListSerializer
from repair.models import Repair


class RepairSerializer(serializers.ModelSerializer):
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
        model = Repair
        fields = ["uuid", "title", "description", "registration_date", "cost",
                  "last_mileage", "created_at", "updated_at"]


class PostRepairParam(StandardSerializer):
    title = CustomCharField(required=True, code='7000')

    description = CustomCharField(required=False, code='7001')
    registration_date = CustomIntegerField(required=True, code='7002')
    last_mileage = CustomIntegerField(required=False, code='7003')
    cost = CustomIntegerField(required=False, code='7004')


class GetRepairParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='7010')


class PutRepairParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='7020')

    title = CustomCharField(required=False, code='7021')
    description = CustomCharField(required=False, code='7022')
    registration_date = CustomIntegerField(required=False, code='7023')
    last_mileage = CustomIntegerField(required=False, code='7024')
    cost = CustomIntegerField(required=False, code='7025')


class GetRepairListParam(ListSerializer):
    search = CustomCharField(required=False, code='7030')


class GetRepairReportParam(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='7040')
    finish_date = CustomIntegerField(required=False, code='7041')
    type = CustomCharField(required=False, code='7042')
