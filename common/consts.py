class RedisKeys:
    CACHED_LOGS = '_cached_logs'

    @staticmethod
    def UNREAD_NOTIFICATION(var):
        return 'unread_notification_' + str(var)

    @staticmethod
    def ARTICLE_VISIT(var):
        return 'article_visits:' + str(var)

    @staticmethod
    def OTP(var):
        return 'otp_code_' + str(var)

    @staticmethod
    def OTP_COUNT(var):
        return 'otp_count_' + str(var)

    @staticmethod
    def REGISTER_COUNT(var):
        return 'register_count_' + str(var)

    @staticmethod
    def LOGIN_COUNT(var):
        return 'login_count_' + str(var)

    @staticmethod
    def RATE_LIMIT_BLACKLIST(var1, var2):
        return str(var1) + '_blacklist_:' + str(var2)

    @staticmethod
    def RATE_LIMIT_COUNT(var1, var2):
        return str(var1) + '_count_:' + str(var2)
