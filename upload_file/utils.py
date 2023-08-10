import logging
import os

import magic
from django.conf import settings
from django.core.cache import cache
from django.db.models import Q
from django.utils import timezone
from django.utils.crypto import get_random_string

from accounts.models import User
from common.common import CoreFunctions
from config.utils import get_config_value
from upload_file.models import FileAccess, UploadFile


def log_debug(msg: str):
    logger = logging.getLogger('upload_file')
    logger.debug(msg=msg, stacklevel=2)


def log_error(msg: str):
    logger = logging.getLogger('upload_file')
    logger.error(msg=msg, stacklevel=2)


def log_info(msg: str):
    logger = logging.getLogger('upload_file')
    logger.info(msg=msg, stacklevel=2)


def get_file_url(pk):
    file = UploadFile.objects.filter(pk=pk)
    if not file.exists():
        return None
    return CoreFunctions.get_absolute_url(file.first().file.url)


def file_uploader(user, file, type: str, model: str):
    try:
        mimetype = magic.from_buffer(file.read(), mime=True)
        name_split = file.name.split(".")
        file.name = get_random_string(30) + "." + name_split[len(name_split) - 1]
        file.seek(0)
        return UploadFile.objects.create(
            owner=user,
            filename=file.name,
            mimetype=mimetype,
            file=file,
            size=file.size,
            settings={
                "type": type,
                "model": model
            }
        )
    except Exception as e:
        log_error(msg=str(e))
        return None


def file_validator(file, content_types=list, max_size=None):
    white_list = get_config_value(namespace="white_list_file", key="white_list_file")
    if max_size is not None and file.size > max_size:
        return False, "max size error", "err16100"
    content_type = magic.from_buffer(file.read(), mime=True)
    file.seek(0)
    # name_split = file.name.split(".")
    # if content_type != white_list.get(name_split[-1]):
    #     return False, "format error"
    if content_types:
        if not (content_type in content_types and content_type in white_list.values()):
            return False, "format error", "err16101"
    else:
        if content_type not in white_list.values():
            return False, "format error", "err16102"
    return True, "ok", None


def convert_to_m3u8(file: UploadFile):
    file_name = file.filename
    file_name_no_suffix = file_name.split('.')[0]

    if file_name.endswith(".mp4"):
        os.system(f"mkdir -p {settings.MEDIA_ROOT}/uploads/files_m3u8/{file_name_no_suffix}")

        os.system(f"ffmpeg -i {settings.MEDIA_ROOT}/uploads/files/{file_name}\
       -c copy\
       -hls_list_size 0\
       -hls_time 60\
       -hls_base_url /media/uploads/files_m3u8/{file_name_no_suffix}/\
       {settings.MEDIA_ROOT}/uploads/files_m3u8/{file_name_no_suffix}/{file_name_no_suffix}.m3u8")

        file.settings['have_m3u8'] = True
        file.save()
        return True

    if file_name.endswith(".mp3"):
        os.system(f"mkdir -p {settings.MEDIA_ROOT}/uploads/files_m3u8/{file_name_no_suffix}")

        os.system(
            f"ffmpeg -i {settings.MEDIA_ROOT}/uploads/files/{file_name}\
              -c:a aac\
              -b:a 64k\
              -vn\
              -hls_list_size 0\
              -hls_time 60\
              -hls_base_url /media/uploads/files_m3u8/{file_name_no_suffix}/\
              {settings.MEDIA_ROOT}/uploads/files_m3u8/{file_name_no_suffix}/{file_name_no_suffix}.m3u8")

        file.settings['have_m3u8'] = True
        file.save()
        log_info(msg="convert to m3u8")
        return True
    log_error(msg="err16110")
    return False


def user_has_media_access(user: User, file: UploadFile):
    # check if user has access to a particular file
    q = FileAccess.objects.filter(Q(user=user) & Q(file=file) & \
                                  (Q(expiration__gte=timezone.now()) | Q(expiration__isnull=True)))
    if q.exists():
        return True
    else:
        log_error(msg="err16110")
        return False


def set_media_access(user, file, expiration=None):
    try:
        FileAccess.objects.create(user=user, file=file, expiration=expiration)
        return True
    except:
        return False
