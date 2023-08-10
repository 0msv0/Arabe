from django.urls import path
from account.views import register, otp
app_name = 'account'

urlpatterns = [
    path('register/', register.Register.as_view(), name="register"),
    path('OTP/', otp.OTP.as_view(), name="OTP"),
]
