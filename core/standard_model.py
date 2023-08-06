from django.db import models


class StandardModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.BigIntegerField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.BigIntegerField(null=True, blank=True)
    settings = models.JSONField(default=dict)

    class Meta:
        abstract = True
        ordering = ['-created_at']
