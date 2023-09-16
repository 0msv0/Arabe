from core.standard_serializer import ListSerializer, StandardSerializer, CustomCharField
from rest_framework import serializers
from common.common import CoreFunctions as cf
from notification.models import Notification
from service.serializers.service import ServiceSerializer


class NotificationSerializer(serializers.ModelSerializer):
    created_at = serializers.SerializerMethodField("get_created_at")
    html_text = serializers.SerializerMethodField("get_html_text")
    service = ServiceSerializer()

    def get_created_at(self, obj):
        return cf.get_timestamp(obj.created_at)

    def get_html_text(self, obj):
        return obj.settings.get('html_text')

    class Meta:
        model = Notification
        fields = ["uuid", "service", "html_text", "receiver", "send_sms", "created_at"]


class GetNotificationListParam(ListSerializer):
    pass


class GetNotificationParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='10000')
