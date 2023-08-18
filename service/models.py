import uuid
from django.db import models

from account.models import User


class Service(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    title = models.CharField(max_length=255)
    type = models.CharField(max_length=255)

    description = models.TextField()
    send_sms = models.BooleanField(default=False)
    registration_date = models.DateField()
    reminder_date = models.DateField(null=True, blank=True)

    last_mileage = models.IntegerField()
    reminder_mileage = models.IntegerField(null=True, blank=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='service_user')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    settings = models.JSONField(default=dict, blank=True)
