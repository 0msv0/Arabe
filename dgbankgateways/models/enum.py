from django.utils.translation import gettext_lazy as _

import dgbankgateways.default_settings as settings


class BankType(settings.TEXT_CHOICES):
    BMI = "BMI", _("BMI")
    SEP = "SEP", _("SEP")
    ZARINPAL = "ZARINPAL", _("Zarinpal")
    IDPAY = "IDPAY", _("IDPay")
    ZIBAL = "ZIBAL", _("Zibal")
    BAHAMTA = "BAHAMTA", _("Bahamta")
    MELLAT = "MELLAT", _("Mellat")
    PAYV1 = "PAYV1", _("PayV1")


class CurrencyEnum(settings.TEXT_CHOICES):
    IRR = "IRR", _("Rial")
    IRT = "IRT", _("Toman")

    @classmethod
    def rial_to_toman(cls, amount):
        return amount / 10

    @classmethod
    def toman_to_rial(cls, amount):
        return amount * 10


class PaymentStatus(settings.TEXT_CHOICES):
    WAITING = "1", _("Waiting")
    REDIRECT_TO_BANK = "2", _("Redirect to bank")
    RETURN_FROM_BANK = "3", _("Return from bank")
    CANCEL_BY_USER = "4", _("Cancel by user")
    EXPIRE_GATEWAY_TOKEN = "5", _("Expire gateway token")
    EXPIRE_VERIFY_PAYMENT = "6", _("Expire verify payment")
    COMPLETE = "7", _("Complete")
    ERROR = "8", _("Unknown error acquired")
