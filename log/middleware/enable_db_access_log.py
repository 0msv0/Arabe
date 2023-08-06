from datetime import datetime
from random import randint
from threading import Thread

from django.core.cache import cache
from django.db import connections

from alarm.utils import check_system_alarm
from config.utils import get_config_value
from log.jobs import save_cached_logs_to_DB


class EnableDBAccessLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        Thread(target=check_system_alarm).start()

        # with probability 1 / 5
        if randint(1, 10) < 3:
            # first save db-access logs from cache if it's interval has arrived
            interval = get_config_value(namespace='log', key='save_cache_log_to_db_interval')
            last_save_timestamp = cache.get('last_log_db_update_time', None)
            current_timestamp = int(datetime.now().timestamp())
            if last_save_timestamp is None or last_save_timestamp + interval < current_timestamp:
                # save logs to db in another Thread
                Thread(target=save_cached_logs_to_DB).start()
                # update last update time...
                cache.set('last_log_db_update_time', current_timestamp, timeout=8 * 24 * 60 * 60)

        # Enable database logging
        connections['default'].force_debug_cursor = True
        response = self.get_response(request)
        # Disable it again to prevent from unused logs(of other middlewares)
        connections['default'].force_debug_cursor = False
        return response
