from rest_framework import serializers

from article.models import Article
from common.common import CoreFunctions as cf
from core.standard_serializer import CustomCharField, CustomBooleanField, CustomJSONField, CustomIntegerField, \
    StandardSerializer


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
    title = CustomCharField(required=True)
    text = CustomCharField(required=True)
    banner = CustomIntegerField(required=False)
    is_active = CustomBooleanField(required=True)


class UpdateArticleSerializer(StandardSerializer):
    uuid = CustomCharField(required=True)
    title = CustomCharField(required=False)
    text = CustomCharField(required=False)
    banner = CustomIntegerField(required=False)
    is_active = CustomBooleanField(required=False)


class GetArticleParam(StandardSerializer):
    uuid = CustomCharField(required=True)


class DeleteArticleParam(StandardSerializer):
    uuid = CustomCharField(required=True)


class GetArticleListParam(StandardSerializer):
    active = CustomBooleanField(required=False)


class GetArticleSearchParam(StandardSerializer):
    search = CustomCharField(required=False)
