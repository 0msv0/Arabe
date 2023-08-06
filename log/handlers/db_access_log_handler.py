from logging import Handler
from django.core.cache import cache
# from django.utils import timezone
# import json, datetime, random


class DBAccessLogDBHandler(Handler, object):
    """
    This handler will add logs to cache.
    """

    model_name = None
    expiry = None

    def __init__(self, model="", expiry=0):
        super(DBAccessLogDBHandler, self).__init__()
        self.model_name = model
        self.expiry = int(expiry)

    def emit(self, record):
        # big try block here to exit silently if exception occurred
        try:
            # don't record logs related to `log` database
            if record.alias == 'log':
                return

            self.update_cache_data(record)
        except AttributeError:
            pass
        except Exception as e:
            try:
                print(e)
            except:
                pass


    # get specific data related to DB access
    def update_cache_data(self ,record):
        action = self.get_action(record)
        exec_time = record.duration

        cache_ttl = 7 * 24 * 60 * 60 # 7 days
        count_key = f'{action}_count'
        time_key = f'{action}_exec_time'
        cache.set(count_key, cache.get(count_key, 0) + 1, cache_ttl)
        cache.set(time_key, cache.get(time_key, 0) + exec_time, cache_ttl)


    def get_action(self, record):
        return record.sql.split()[0].lower()