from rest_framework import serializers

from article.models import Article
from common.common import CoreFunctions as cf
from core.standard_serializer import CustomCharField, CustomBooleanField, CustomJSONField, CustomIntegerField, \
    StandardSerializer, ListSerializer


class ArticleSerializer(serializers.ModelSerializer):
    created_at = serializers.SerializerMethodField("get_created_at")
    updated_at = serializers.SerializerMethodField("get_updated_at")
    banner = serializers.SerializerMethodField("get_banner")
    visits = serializers.SerializerMethodField("get_visits")

    def get_created_at(self, obj):
        return cf.get_timestamp(obj.created_at)

    def get_updated_at(self, obj):
        return cf.get_timestamp(obj.updated_at)

    def get_banner(self, obj):
        return obj.get_banner()

    def get_visits(self, obj):
        return obj.get_visits()

    class Meta:
        model = Article
        fields = ["uuid", "created_at", "updated_at", "title", "text", "banner", "is_active", "visits"]


class PostArticleSerializer(StandardSerializer):
    title = CustomCharField(required=True, code='2000')
    text = CustomCharField(required=True, code='2001')
    banner = CustomIntegerField(required=False, code='2002')
    is_active = CustomBooleanField(required=True, code='2003')


class UpdateArticleSerializer(StandardSerializer):
    uuid = CustomCharField(required=True, code='2010')
    title = CustomCharField(required=False, code='2011')
    text = CustomCharField(required=False, code='2012')
    banner = CustomIntegerField(required=False, code='2013')
    is_active = CustomBooleanField(required=False, code='2014')


class GetArticleParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='2020')


class DeleteArticleParam(StandardSerializer):
    uuid = CustomCharField(required=True, code='2030')


class GetArticleListParam(ListSerializer):
    active = CustomBooleanField(required=False, code='2040')


class GetArticleSearchParam(ListSerializer):
    search = CustomCharField(required=False, code='2050')
