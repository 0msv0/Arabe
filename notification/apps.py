from django.apps import AppConfig
from jobs import updater


class NotificationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'notification'

    def ready(self):
        updater.start()
