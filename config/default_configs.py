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
]
