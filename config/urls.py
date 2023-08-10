from django.urls import include, path

from config.views import config

app_name = 'config'
urlpatterns = [
    path('system-config/', config.SystemConfig.as_view(), name="system_config_api"),
    path('clear-config-cache/', config.ClearConfigCache.as_view(), name="clear_config_cache_api"),

]
