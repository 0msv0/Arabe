from django.db import models


# Create your models here.
class Log(models.Model):
    identifier = models.CharField(db_index=True, max_length=255, null=True)
    namespace = models.CharField(db_index=True, max_length=255)
    level_name = models.CharField(db_index=True, max_length=255)
    level_number = models.SmallIntegerField(db_index=True)

    message = models.TextField(null=True)
    # dev_info will include: module, file_name, func_name, line_number, ...
    dev_info = models.TextField(null=True)
    exception_message = models.TextField(null=True)
    stack_trace = models.TextField(null=True)

    user_id = models.BigIntegerField(db_index=True, null=True)
    # extra will include: user_ip, userAgent, ....
    extra = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(db_index=True, auto_now_add=True)

    class Meta:
        app_label = 'log'


class DjangoRequestLog(models.Model):
    namespace = models.CharField(db_index=True, max_length=255)
    level_name = models.CharField(db_index=True, max_length=255)
    level_number = models.SmallIntegerField(db_index=True)

    url = models.TextField(null=True)
    user_ip = models.CharField(max_length=255, db_index=True, null=True)
    status_code = models.IntegerField(null=True, db_index=True)
    response_time = models.IntegerField(null=True)

    message = models.TextField(null=True)
    extra = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(db_index=True, auto_now_add=True)

    class Meta:
        app_label = 'log'


class DjangoDBAccessLog(models.Model):
    select_count = models.IntegerField(default=0)
    select_exec_time = models.FloatField(default=0)

    insert_count = models.IntegerField(default=0)
    insert_exec_time = models.FloatField(default=0)

    update_count = models.IntegerField(default=0)
    update_exec_time = models.FloatField(default=0)

    delete_count = models.IntegerField(default=0)
    delete_exec_time = models.FloatField(default=0)

    created_at = models.DateTimeField(db_index=True, auto_now_add=True)

    class Meta:
        app_label = 'log'
