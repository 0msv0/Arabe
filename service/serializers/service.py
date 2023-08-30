from datetime import datetime

from rest_framework import serializers

from car.models import Car
from common.common import CoreFunctions as cf
from core.standard_serializer import StandardSerializer, CustomCharField, CustomIntegerField, \
    CustomBooleanField, ListSerializer, CustomListField
from service.models import Service
from service.serializers.service_type import ServiceTypeSerializer


class ServiceSerializer(serializers.ModelSerializer):
    type = ServiceTypeSerializer()
    reminder_date = serializers.SerializerMethodField("get_reminder_date")
    registration_date = serializers.SerializerMethodField("get_registration_date")
    created_at = serializers.SerializerMethodField("get_created_at")
    updated_at = serializers.SerializerMethodField("get_updated_at")
    remaining_days = serializers.SerializerMethodField("get_remaining_days")
    remaining_mileage = serializers.SerializerMethodField("get_remaining_mileage")

    def get_remaining_days(self, obj):
        if obj.reminder_date:
            now = datetime.now()
            dt = datetime.combine(obj.reminder_date, datetime.min.time())
            diff = dt - now
            if diff.days > 0:
                return diff.days
        return None

    def get_remaining_mileage(self, obj):
        if obj.reminder_mileage:
            mileage = Car.objects.get(user=obj.user).mileage
            if obj.reminder_mileage - mileage > 0:
                return obj.reminder_mileage - mileage
        return None

    def get_reminder_date(self, obj):
        if obj.reminder_date:
            return cf.get_timestamp(obj.reminder_date)
        return None

    def get_registration_date(self, obj):
        if obj.registration_date:
            return cf.get_timestamp(obj.registration_date)
        return None

    def get_created_at(self, obj):
        return cf.get_timestamp(obj.created_at)

    def get_updated_at(self, obj):
        return cf.get_timestamp(obj.updated_at)

    class Meta:
        model = Service
        fields = ["uuid", "title", "type", "description", "send_sms", "registration_date", "reminder_date", "cost",
                  "last_mileage", "reminder_mileage", "created_at", "updated_at", "remaining_days", "remaining_mileage"]


class PostServiceParam(StandardSerializer):
    title = CustomCharField(required=True, code='6000')
    type_id = CustomIntegerField(required=True, code='6001')

    description = CustomCharField(required=False, code='6002')
    send_sms = CustomBooleanField(required=False, code='6003', default=False)
    registration_date = CustomIntegerField(required=True, code='6004')
    reminder_date = CustomIntegerField(required=False, code='6005')
    last_mileage = CustomIntegerField(required=False, code='6006')
    reminder_mileage = CustomIntegerField(required=False, code='6007')
    cost = CustomIntegerField(required=False, code='6008')


class GetServiceParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='6010')


class PutServiceParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='6020')

    title = CustomCharField(required=False, code='6021')
    type_id = CustomIntegerField(required=False, code='6022')
    description = CustomCharField(required=False, code='6023')
    send_sms = CustomBooleanField(required=False, code='6024')
    registration_date = CustomIntegerField(required=False, code='6025')
    reminder_date = CustomIntegerField(required=False, code='6026')
    last_mileage = CustomIntegerField(required=False, code='6027')
    reminder_mileage = CustomIntegerField(required=False, code='6028')
    cost = CustomIntegerField(required=False, code='6029')


class GetServiceListParam(ListSerializer):
    service_type = CustomListField(required=False, code='6030', type='[int]')


class GetServiceReportParam(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='6040')
    finish_date = CustomIntegerField(required=False, code='6041')
    type = CustomCharField(required=False, code='6042')
