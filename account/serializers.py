from django.conf import settings
from rest_framework import serializers

from account.models import User
from core.standard_serializer import StandardSerializer, CustomCharField, CustomChoiceField, CustomIntegerField, \
    ListSerializer, CustomBooleanField


class BaseUserSerializer(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField('get_avatar')

    def get_avatar(self, obj):
        return obj.get_avatar()

    class Meta:
        model = User
        fields = ['pk', 'phone', 'first_name', 'last_name', 'avatar']


class UserSerializer(BaseUserSerializer):
    user_services = serializers.SerializerMethodField('get_user_services')
    sms_count = serializers.SerializerMethodField('get_sms_count')

    def get_sms_count(self, obj):
        return int(obj.wallet / settings.SMS_PRICE)

    def get_user_services(self, obj):
        return obj.settings.get('services')

    class Meta:
        model = User
        fields = ['pk', 'phone', 'first_name', 'last_name', 'avatar', 'wallet', 'is_admin', 'location', 'user_services',
                  'sms_count']


class RegisterGetParam(StandardSerializer):
    phone = CustomCharField(required=True, help_text="phone number", code='1000')
    password = CustomCharField(required=True, help_text="password", code='1001')
    otp = CustomCharField(required=True, code='1002')


class LoginGetParam(StandardSerializer):
    phone = CustomCharField(required=True, help_text="phone number", code='1010')
    password = CustomCharField(required=True, help_text="password", code='1011')
    method = CustomChoiceField(required=False, choices=["otp", "normal"], code='1012')


class OTPParam(StandardSerializer):
    phone = CustomCharField(required=True, code='1020')
    is_unique_phone = CustomBooleanField(required=False, code='1021')


class GetUserListParam(ListSerializer):
    pk = CustomIntegerField(required=False, code='1030')
    search_text = CustomCharField(required=False, code='1031')
    order_by = CustomCharField(required=False, code='1031')


class PostProfileParam(StandardSerializer):
    first_name = CustomCharField(required=False, code='1040')
    last_name = CustomCharField(required=False, code='1041')
    avatar = CustomIntegerField(required=False, code='1042')
    location = CustomCharField(required=False, code='1043')

    tag = CustomCharField(required=False, code='1044')
    model = CustomCharField(required=False, code='1045')

    previous_password = CustomCharField(required=False, code='1046')
    new_password = CustomCharField(required=False, code='1047')
