class LogRouter:
    """
    A router to dedicate the database for each record read/write
    """
    app_labels_for_log_db = {'log'}
    LOG_DATABASE_NAME = 'log'
    DEFAULT_DATABASE_NAME = 'default'

    def db_for_read(self, model, **hints):
        """
        If attempts to read log models, go to log database.
        """
        if model._meta.app_label in self.app_labels_for_log_db:
            return self.LOG_DATABASE_NAME
        return self.DEFAULT_DATABASE_NAME

    def db_for_write(self, model, **hints):
        """
        If Attempts to write log models go to log database.
        """
        if model._meta.app_label in self.app_labels_for_log_db:
            return self.LOG_DATABASE_NAME
        return self.DEFAULT_DATABASE_NAME

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if both models are in the same database
        """
        # if (
        #     obj1._meta.app_label in self.app_labels_for_log_db or
        #     obj2._meta.app_label in self.app_labels_for_log_db
        # ):
        #     return True

        # if all routers return None, only relations within the same database are allowed.
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the log app only appear in the
        log database.
        """
        if app_label in self.app_labels_for_log_db:
            return db == self.LOG_DATABASE_NAME
        else:
            return db == self.DEFAULT_DATABASE_NAME
