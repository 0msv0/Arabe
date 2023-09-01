import uuid
from django.db import models

from account.models import User


class Repair(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    title = models.CharField(max_length=255)

    description = models.TextField(null=True, blank=True)
    registration_date = models.DateField()
    cost = models.BigIntegerField()
    last_mileage = models.IntegerField()

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='repair_user')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    settings = models.JSONField(default=dict, blank=True)
