from django.contrib import admin

from config.models import Config


@admin.register(Config)
class ConfigAdmin(admin.ModelAdmin):
    search_fields = ('key',)
    list_display = ('key', 'value', 'namespace', 'data_type', 'public')
    list_filter = ('data_type', 'namespace', 'public')
