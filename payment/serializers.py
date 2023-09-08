from rest_framework import serializers

from account.serializers import BaseUserSerializer
from common.common import CoreFunctions
from core.standard_serializer import CustomIntegerField, CustomCharField, CustomChoiceField, StandardSerializer, \
    ListSerializer
from dgbankgateways.models import Bank
from payment.models import Transaction


class PaymentHistorySerializer(serializers.ModelSerializer):
    created_at = serializers.SerializerMethodField(source="get_created_at")

    def get_created_at(self, obj):
        if obj.created_at:
            return CoreFunctions.get_timestamp(obj.created_at)
        return None

    class Meta:
        model = Bank
        fields = ['status', 'tracking_code', 'amount', 'created_at']


class TransactionSerializer(serializers.ModelSerializer):
    user = BaseUserSerializer()
    payment_history = PaymentHistorySerializer()

    created_at = serializers.SerializerMethodField(source="get_created_at")
    status = serializers.SerializerMethodField(source="get_status")
    message = serializers.SerializerMethodField(source="get_message")

    def get_created_at(self, obj):
        if obj.created_at:
            return CoreFunctions.get_timestamp(obj.created_at)
        return None

    def get_status(self, obj):
        if obj.payment_history:
            return obj.payment_history.status
        elif obj.settings:
            return obj.settings.get('status')
        return None

    def get_message(self, obj):
        if obj.settings:
            return obj.settings.get('message')
        return None

    class Meta:
        model = Transaction
        fields = ['uuid', 'price', 'created_at', 'user', 'payment_history', 'status', 'message', 'type']


class PaymentPostParam(StandardSerializer):
    amount = CustomIntegerField(required=True, code='9000')


class TransactionListGetParam(ListSerializer):
    tracking_code = CustomCharField(required=False, code='9010')
    transaction_uuid = CustomCharField(required=False, code='9011')

    STATUS = ['complete', 'not_complete']
    status = CustomChoiceField(required=False, choices=STATUS, code='9012')

    order_by_choices = ['created_at', '-created_at',
                        'price', '-price']
    order_by = CustomChoiceField(required=False, choices=order_by_choices, code='9013')


class AdminTransactionListGetParam(ListSerializer):
    user_uuid = CustomCharField(required=False, code='9020')
    transaction_uuid = CustomCharField(required=False, code='9021')


class GetTransactionExcelSerializer(StandardSerializer):
    start_date = CustomIntegerField(required=False, code='9030')
    end_date = CustomIntegerField(required=False, code='9031')
