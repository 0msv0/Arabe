from rest_framework import serializers

from core.standard_serializer import ListSerializer, StandardSerializer, CustomCharField, CustomIntegerField, \
    CustomListField
from service.models import ServiceType


class ServiceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceType
        fields = ["id", "name", "translate"]


class GetServiceTypeListParam(ListSerializer):
    pass


class PostServiceTypeParam(StandardSerializer):
    name = CustomCharField(required=True, code='6100')
    translate = CustomCharField(required=True, code='6101')


class DeleteServiceTypeParam(StandardSerializer):
    id = CustomIntegerField(required=True, code='6110')


class PutServiceTypeParam(StandardSerializer):
    id = CustomIntegerField(required=True, code='6120')
    name = CustomCharField(required=False, code='6121')
    translate = CustomCharField(required=False, code='6122')


class PostUserServicesParam(StandardSerializer):
    services = CustomListField(required=True, code='6130', type='[int]')
