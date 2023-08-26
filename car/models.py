import uuid
from django.db import models


class Car(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    tag = models.CharField(max_length=255, null=True, blank=True)
    model = models.CharField(max_length=255, null=True, blank=True)
    mileage = models.IntegerField(default=0)
    user = models.ForeignKey('account.User', on_delete=models.CASCADE, related_name='car_user')
    updated_at = models.DateTimeField(auto_now=True)

    settings = models.JSONField(default=dict, blank=True)

    def update_mileage(self, new_mileage, type, type_id=0):
        if type == 'manual' or new_mileage > self.mileage:
            self.mileage = new_mileage

            self.settings['service'] = {'type': type, 'type_id': type_id}
            self.save()
            return True
        return False

    def check_mileage_type(self, type, type_id):
        service = self.settings.get('service')
        if service is not None:
            if service.get('type') == type and service.get('type_id') == type_id:
                return True
        return False
