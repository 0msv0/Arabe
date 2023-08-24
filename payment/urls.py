from django.urls import path

from payment.views.bank_gateway import Gateway
from payment.views.payment import PaymentHistoryList, AdminPaymentHistory

app_name = 'payment'
urlpatterns = [
    path('bank-gateway/', Gateway.as_view(), name="bank_gateway"),
    path('admin-payment-history/', AdminPaymentHistory.as_view(), name="admin-payment_history"),
    path('payment-history/', PaymentHistoryList.as_view(), name="payment_history"),

    # path('download-excel/', GetTransactionExcel.as_view(), name="download_excel"),
]
