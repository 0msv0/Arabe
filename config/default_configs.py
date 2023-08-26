DEFAULT_CONFIGS = [
    {
        'namespace': 'white_list_file',
        'key': 'white_list_file',
        'value': {
            'pdf': 'application/pdf',
            'png': 'image/png',
            'jpg': 'image/jpeg',
            'mp4': 'video/mp4',
            'webm': 'video/webm',
            'mp3': 'audio/mpeg',
            'ogg': 'audio/ogg',
            'm4a': 'audio/x-m4a',
            'doc': 'application/msword',
            'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        },
        'data_type': 'object',
        'description': 'فرمت های قابل قبول برای سامانه',
        'public': True,
        'editable': True
    },
    {
        'namespace': 'upload_file',
        'key': '/api/v1/upload-file/avatar/',
        'value': {
            'mime_types': ['image/png', 'image/jpeg'],
            'max_size': 200 * 1024,  # bytes
            'count': 1,
            'type': 'public',
            'model': 'user',
        },
        'data_type': 'object',
        'description': 'فرمت قابل قبول برای آواتار',
        'public': True,
        'editable': True
    },
    # limitation
    {
        'namespace': 'rate_limit',
        'key': 'login_limit',
        'value': {
            'count': 5,
            'per_min': 5,
            'ban_min': 5,
        },
        'data_type': 'object',
        'description': 'محدودیت درخواست ورود اشتباه به سامانه',
        'public': False,
        'editable': True
    },
    {
        'namespace': 'rate_limit',
        'key': 'register_limit',
        'value': {
            'count': 5,
            'per_min': 5,
            'ban_min': 5,
        },
        'data_type': 'object',
        'description': 'محدودیت درخواست ثبت نام اشتباه در سامانه',
        'public': False,
        'editable': True
    },
    {
        'namespace': 'rate_limit',
        'key': 'otp_limit',
        'value': {
            'count': 3,
            'per_min': 15,
            'ban_min': 60,
        },
        'data_type': 'object',
        'description': 'محدودیت درخواست کد یکبار مصرف',
        'public': False,
        'editable': True
    },
    {
        'namespace': 'log',
        'key': 'save_cache_log_to_db_interval',
        'value': 15 * 60,  # 15 minutes
        'data_type': 'number',
        'description': 'بازه زمانی برای ذخیره لاگ در دیتابیس',
        'public': False,
        'editable': True
    },
]
