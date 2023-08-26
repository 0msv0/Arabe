from logging import Handler


# from django.utils import timezone
# import json, datetime, random


class AppLogDBHandler(Handler, object):
    """
    This handler will add logs to a database model defined in settings.py
    If log message (pre-format) is a json string, it will try to apply the array onto the log event object
    """

    model_name = None
    expiry = None

    def __init__(self, model="", expiry=0):
        super(AppLogDBHandler, self).__init__()
        self.model_name = model
        self.expiry = int(expiry)

    def emit(self, record):
        # big try block here to exit silently if exception occurred
        try:
            # instantiate the model
            try:
                model = self.get_model(self.model_name)
            except:
                from log.models import Log as model

            dict_log = self.get_log_entry_structured_data(record=record)
            # print(dict_log)
            log_entry = model(**dict_log)
            log_entry.save()

            # # TODO: if needed to delete old logs, add `expiry` in settings, and uncomment this part
            # # in 20% of time, check and delete expired logs
            # if self.expiry and random.randint(1,5) == 1:
            #     model.objects.filter(created_at__lt = timezone.now() - datetime.timedelta(seconds=self.expiry)).delete()
        except Exception as e:
            # try:
                # print(e)
                # print("could'nt log to log_db")
                # print(dict_log)
            # except:
            pass

    def get_model(self, name):
        names = name.split('.')
        mod = __import__('.'.join(names[:-1]), fromlist=names[-1:])
        return getattr(mod, names[-1])

    # app specific functions...
    def get_log_entry_structured_data(self, record):
        entry = {
            'exception_message': self.formatter.formatException(
                record.exc_info) if record.exc_info is not None else None,
            'stack_trace': record.stack_info,

        }
        # stop exception_message and stack_info, to format again in `message` field
        record.exc_info = None
        record.stack_info = None
        entry.update({
            'namespace': self.get_namespace(record),
            'level_name': record.levelname,
            'level_number': record.levelno,
            'message': self.format(record) if record.exc_info is None else None,
            'dev_info': self.get_dev_info(record),
            'user_id': self.get_field_or_default(record=record, field_name='user_id', default=None),
            'identifier': self.get_field_or_default(record, field_name='identifier', default=None),
            'extra': self.get_extra_variables(record),
        })
        return entry

    def get_namespace(self, record):
        namespace = getattr(record, 'namespace', None)
        if namespace is None:
            namespace = record.name.split('.')[0]
        return namespace

    def get_dev_info(self, record):
        return f'module: {record.module}\n' \
               f'file_path: {record.pathname}\n' \
               f'func_name: {record.funcName}\n' \
               f'line_number: {record.lineno}\n'

    def get_extra_variables(self, record):
        # in original `extra` field, we may have a dict, called `additional_data`.
        return self.get_field_or_default(record=record, field_name='additional_data', default={})

    def get_field_or_default(self, record, field_name, default=None):
        return getattr(record, field_name, default)
