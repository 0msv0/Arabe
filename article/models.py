import uuid

from django.conf import settings
from django.core.cache import cache
from django.db import models

from common.common import CoreFunctions as cf
from common.consts import RedisKeys
from upload_file.models import UploadFile


class Article(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False, db_index=True)
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.BigIntegerField()
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.BigIntegerField()
    text = models.TextField()
    banner = models.BigIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    visits = models.IntegerField(default=0, null=True, blank=True)

    def get_banner(self):
        if self.banner is not None:
            banner = UploadFile.objects.filter(pk=self.banner)
            if banner:
                return cf.get_absolute_url(banner.first().file.url)

        url = f'{settings.STATIC_URL}base/img/default-news.gif'
        return cf.get_absolute_url(url)

    def get_visits(self):
        try:
            visits = cache.get(RedisKeys.ARTICLE_VISIT(self.id))
            if visits is None:
                cache.set(RedisKeys.ARTICLE_VISIT(self.id), self.visits, 300)
                visits = self.visits
            return visits
        except:
            return self.visits
