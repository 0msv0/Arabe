from django.contrib import admin
from django.urls import include, path, re_path
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenRefreshView

from account.views import jwt_authenticate

schema_view = get_schema_view(
    openapi.Info(
        title="Arabe",
        default_version='v1.00',
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('account.urls', namespace='account')),
    re_path(r'^swagger/$', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]

decorated_refresh_token_view = \
    swagger_auto_schema(
        method='post',
        tags=['authentication'],
    )(TokenRefreshView.as_view())

urlpatterns += [
    path('api/v1/token/', jwt_authenticate.JWTAuthentication.as_view(), name='token_obtain_pair'),
    path('api/v1/token/refresh/', decorated_refresh_token_view, name='token_refresh'),
]