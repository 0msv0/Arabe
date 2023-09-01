import uuid
from django.db import models

from account.models import User


class Service(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    title = models.CharField(max_length=255)
    type = models.ForeignKey('ServiceType', on_delete=models.PROTECT, related_name='service_type')

    description = models.TextField(null=True, blank=True)
    send_sms = models.BooleanField(default=False)
    sent_notif = models.BooleanField(default=False, db_index=True)
    registration_date = models.DateField()
    reminder_date = models.DateField(null=True, blank=True)
    cost = models.BigIntegerField()

    last_mileage = models.IntegerField()
    reminder_mileage = models.IntegerField(null=True, blank=True)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='service_user')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    settings = models.JSONField(default=dict, blank=True)


class ServiceType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    translate = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    settings = models.JSONField(default=dict, blank=True)
