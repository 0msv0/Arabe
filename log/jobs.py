from log.models import DjangoDBAccessLog
from django.core.cache import cache


def save_cached_logs_to_DB():
    cache_keys = [
        'select_count',
        'select_exec_time',
        'insert_count',
        'insert_exec_time',
        'update_count',
        'update_exec_time',
        'delete_count',
        'delete_exec_time'
    ]
    # read log's data from cache
    log_data = cache.get_many(cache_keys)
    # delete old logs from cache
    cache.delete_many(cache_keys)
    # save logs to db
    DjangoDBAccessLog.objects.create(**log_data).save()
