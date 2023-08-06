from rest_framework import serializers

from article.models import Article
from common.common import CoreFunctions as cf
from core.standard_serializer import CustomCharField, StandardSerializer, CustomBooleanField, CustomIntegerField


class ArticleSerializer(serializers.ModelSerializer):
    posted_on = serializers.SerializerMethodField("get_posted_on")
    updated_on = serializers.SerializerMethodField("get_updated_on")

    def get_posted_on(self, obj):
        return cf.get_timestamp(obj.posted_on)

    def get_updated_on(self, obj):
        return cf.get_timestamp(obj.updated_on)

    class Meta:
        model = Article
        fields = ["title", "slug", "content", "posted_on", "updated_on"]


class PostArticleSerializer(StandardSerializer):
    title = CustomBooleanField(required=False, code='1000')
    slug = CustomCharField(required=False, code='1001')
    content = CustomIntegerField(required=False, code='1002')


class GetArticleSerializer(StandardSerializer):
    pk = CustomIntegerField(code='1010')
