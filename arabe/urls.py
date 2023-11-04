from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenRefreshView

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
    path('api/v1/article/', include('article.urls', namespace='article')),
    path('api/v1/car/', include('car.urls', namespace='car')),
    path('api/v1/service/', include('service.urls', namespace='service')),
    path('api/v1/repair/', include('repair.urls', namespace='repair')),
    path('api/v1/fuel/', include('fuel.urls', namespace='fuel')),
    path('api/v1/payment/', include('payment.urls', namespace='payment')),
    path('api/v1/notification/', include('notification.urls', namespace='notification')),
    path('api/v1/upload-file/', include('upload_file.urls', namespace='upload_file')),
    path('api/v1/report/', include('report.urls', namespace='report')),

    re_path(r'^swagger/$', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

decorated_refresh_token_view = \
    swagger_auto_schema(
        method='post',
        tags=['authentication'],
    )(TokenRefreshView.as_view())

urlpatterns += [
    path('api/v1/token/refresh/', decorated_refresh_token_view, name='token_refresh'),
]
