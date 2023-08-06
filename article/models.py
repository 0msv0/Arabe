from django.contrib.auth.models import User
from django.db import models

from core.standard_model import StandardModel


class Article(StandardModel):
    user = models.ForeignKey(
        User, related_name='article', on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=128)
    slug = models.SlugField(blank=True)
    content = models.TextField(default='', blank=True)
    MODE = (
        ('published', 'published'),
        ('unpublished', 'unpublished')
    )
    mode = models.CharField(choices=MODE, max_length=12, null=True, blank=True)
    posted_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta(object):
        ordering = ['-posted_on', 'title']

    def __str__(self):
        return self.title
