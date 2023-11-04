from rest_framework import serializers

from core.standard_serializer import StandardSerializer, CustomIntegerField


class UploadFileGetParam(StandardSerializer):
    pk = CustomIntegerField(required=True, code='10000')
