from django.db import models


class UploadFile(models.Model):
    owner = models.ForeignKey("account.User", on_delete=models.PROTECT)
    filename = models.CharField(max_length=50, null=True)
    mimetype = models.CharField(max_length=100, null=True)
    file = models.FileField(upload_to='uploads/files', null=True, blank=True)
    size = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    settings = models.JSONField(default=dict)
