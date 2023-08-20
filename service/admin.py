from django.contrib import admin

from service.models import Service, ServiceType


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    search_fields = ('title',)
    list_display = ('uuid', 'title', 'type', 'send_sms', 'user')


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    search_fields = ('name', 'translate')
    list_display = ('id', 'name', 'translate')
