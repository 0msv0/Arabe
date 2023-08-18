from rest_framework import serializers

from config.models import Config
from config.utils import get_config_value


class SystemConfigGetParams(serializers.Serializer):
    TYPE = ["object", "list"]
    type = serializers.ChoiceField(choices=TYPE, required=True,
                                   help_text="get a list of config group or one config."
                                             "if select 'object', should set key field")
    namespace = serializers.CharField(required=True,
                                      help_text='list of namespace like:"exm1,exm2" or one namespace')
    key = serializers.CharField(required=False, help_text="get exact config based on key")


class SystemConfigPostParams(serializers.Serializer):
    namespace = serializers.CharField(required=True)
    key = serializers.CharField(required=False)
    value = serializers.CharField(required=True)
    TYPE = ["object", "number", "string", "boolean"]
    data_type = serializers.ChoiceField(choices=TYPE, required=False)
    is_array = serializers.BooleanField(required=False)
    array_type = serializers.CharField(required=False)
    public = serializers.BooleanField(required=False)


class SystemConfigDeleteParams(serializers.Serializer):
    namespace = serializers.CharField(required=True)
    key = serializers.CharField(required=True)


class ConfigSerializer(serializers.ModelSerializer):
    updated_at = serializers.SerializerMethodField(source="get_updated_at")
    created_at = serializers.SerializerMethodField(source="get_created_at")
    value = serializers.SerializerMethodField(source="get_value")

    def get_updated_at(self, obj):
        if obj.updated_at:
            return obj.updated_at.timestamp() * 1000
        return None

    def get_created_at(self, obj):
        if obj.created_at:
            return obj.created_at.timestamp() * 1000
        return None

    def get_value(self, obj):
        return get_config_value(obj)

    class Meta:
        model = Config
        fields = "__all__"


class PublicConfigSerializer(serializers.ModelSerializer):
    value = serializers.SerializerMethodField(source="get_value")

    def get_value(self, obj):
        return get_config_value(obj)

    class Meta:
        model = Config
        fields = ["namespace", "key", "value", "data_type"]
