from rest_framework import serializers


class UploadFileGetParam(serializers.Serializer):
    pk = serializers.IntegerField(required=True)
