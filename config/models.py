from django.db import models

from account.models import User


class Config(models.Model):
    namespace = models.CharField(max_length=255)
    key = models.CharField(max_length=255)
    value = models.TextField(null=True)
    data_type = models.CharField(max_length=255, default='string')
    description = models.CharField(max_length=255, null=True, blank=True)
    is_array = models.BooleanField(default=False)
    array_type = models.CharField(max_length=255, default='string')
    public = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_by', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='updated_by', null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
