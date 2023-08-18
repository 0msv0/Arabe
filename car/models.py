import uuid
from django.db import models

from account.models import User


class Car(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    tag = models.CharField(max_length=255, null=True, blank=True)
    model = models.CharField(max_length=255, null=True, blank=True)
    mileage = models.IntegerField(default=0)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='car_user')
    updated_at = models.DateTimeField(auto_now=True)

    settings = models.JSONField(default=dict, blank=True)
