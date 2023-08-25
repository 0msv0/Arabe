from django.contrib import admin

from notification.models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    search_fields = ('text',)
    list_display = ('service', 'send_sms', 'receiver')
    list_filter = ('send_sms',)
