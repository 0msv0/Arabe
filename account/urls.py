from django.urls import path
from account.views import register, otp, login,user_manegment
app_name = 'account'

urlpatterns = [
    path('register/', register.Register.as_view(), name="register"),
    path('login/', login.Login.as_view(), name="login"),
    path('logout/', login.Logout.as_view(), name="logout"),
    path('OTP/', otp.OTP.as_view(), name="OTP"),

    path('user-info/', user_manegment.UserInfo.as_view(), name="user_info"),

]
