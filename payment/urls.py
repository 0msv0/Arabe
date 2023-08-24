from django.urls import path
from payment.views import bank_gateway, payment, wallet

app_name = 'payment'
urlpatterns = [
    path('bank-gateway/', bank_gateway.Gateway.as_view(), name="bank_gateway"),
    path('charge-wallet/', wallet.ChargeWalletGateway.as_view(), name="charge_wallet"),
    path('admin-payment-history/', payment.AdminPaymentHistory.as_view(), name="admin-payment_history"),
    path('payment-history/', payment.PaymentHistoryList.as_view(), name="payment_history"),

    # path('download-excel/', GetTransactionExcel.as_view(), name="download_excel"),
]
