import uuid

from django.db import models

from dgbankgateways.models import Bank


class Transaction(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    price = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey('account.User', on_delete=models.PROTECT)
    payment_history = models.ForeignKey(Bank, on_delete=models.PROTECT, null=True, blank=True)

    settings = models.JSONField(default=dict, blank=True)

    def change_status_to(self, status: str):
        try:
            self.settings['status'] = status
            self.save()
            return True
        except Exception as e:
            return False
