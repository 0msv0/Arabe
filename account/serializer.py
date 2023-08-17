from rest_framework import serializers

from account.models import User
from core.standard_serializer import StandardSerializer, CustomCharField, CustomChoiceField, CustomIntegerField


class BaseUserSerializer(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField('get_avatar')

    def get_avatar(self, obj):
        return obj.get_avatar()

    class Meta:
        model = User
        fields = ['pk', 'email', 'phone', 'first_name', 'last_name', 'avatar', 'is_active']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['pk', 'email', 'phone', 'first_name', 'last_name', 'avatar', 'is_active', 'wallet', 'is_admin']


class RegisterGetParam(StandardSerializer):
    phone = CustomCharField(required=True, help_text="phone number", code='1000')
    password = CustomCharField(required=True, help_text="password", code='1001')
    otp = CustomCharField(required=True, code='1002')


class LoginGetParam(StandardSerializer):
    phone = CustomCharField(required=True, help_text="phone number", code='1010')
    password = CustomCharField(required=True, help_text="password", code='1011')
    method = CustomChoiceField(required=True, choices=["otp", "normal"], code='1012')


class OTPParam(StandardSerializer):
    phone = CustomCharField(required=True, code='1020')


class GetUserListParam(StandardSerializer):
    pk = CustomIntegerField(required=False, code='1030')
    search_text = CustomCharField(required=False, code='1031')
    order_by = CustomCharField(required=False, code='1031')
