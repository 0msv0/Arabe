import uuid

from django.db import models

from account.models import User
from service.models import Service


class Notification(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="notification_service")
    text = models.TextField()
    receiver = models.ForeignKey(User, on_delete=models.PROTECT, related_name="notification_receiver")
    send_sms = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    sms_response = models.JSONField(default=dict)
    settings = models.JSONField(default=dict)
