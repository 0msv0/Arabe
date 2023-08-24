"""Default settings for messaging."""

import django
from django.conf import settings

from dgbankgateways.apps import DgbankgatewaysConfig

if django.__version__ >= "3.0":
    from django.db import models

    TEXT_CHOICES = models.TextChoices
else:
    from .models.enum_django import TextChoices

    TEXT_CHOICES = TextChoices
BANK_CLASS = getattr(
    settings,
    "CLASS",
    {
        "BMI": "dgbankgateways.banks.BMI",
        "SEP": "dgbankgateways.banks.SEP",
        "ZARINPAL": "dgbankgateways.banks.Zarinpal",
        "IDPAY": "dgbankgateways.banks.IDPay",
        "ZIBAL": "dgbankgateways.banks.Zibal",
        "BAHAMTA": "dgbankgateways.banks.Bahamta",
        "MELLAT": "dgbankgateways.banks.Mellat",
	"PAYV1": "dgbankgateways.banks.PayV1",
    },
)
_AZ_IRANIAN_BANK_GATEWAYS = getattr(settings, "AZ_IRANIAN_BANK_GATEWAYS", {})
BANK_PRIORITIES = _AZ_IRANIAN_BANK_GATEWAYS.get("BANK_PRIORITIES", [])
BANK_GATEWAYS = _AZ_IRANIAN_BANK_GATEWAYS.get("GATEWAYS", {})
BANK_DEFAULT = _AZ_IRANIAN_BANK_GATEWAYS.get("DEFAULT", "BMI")
SETTING_VALUE_READER_CLASS = _AZ_IRANIAN_BANK_GATEWAYS.get(
    "SETTING_VALUE_READER_CLASS", "dgbankgateways.readers.DefaultReader"
)
CURRENCY = _AZ_IRANIAN_BANK_GATEWAYS.get("CURRENCY", "IRR")
TRACKING_CODE_QUERY_PARAM = _AZ_IRANIAN_BANK_GATEWAYS.get("TRACKING_CODE_QUERY_PARAM", "tc")
TRACKING_CODE_LENGTH = _AZ_IRANIAN_BANK_GATEWAYS.get("TRACKING_CODE_LENGTH", 16)
CALLBACK_NAMESPACE = f"{DgbankgatewaysConfig.name}:callback"
GO_TO_BANK_GATEWAY_NAMESPACE = f"{DgbankgatewaysConfig.name}:go-to-bank-gateway"
IS_SAMPLE_FORM_ENABLE = _AZ_IRANIAN_BANK_GATEWAYS.get("IS_SAMPLE_FORM_ENABLE", False)
