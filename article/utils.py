import logging
from article.models import Article
from cacheops import invalidate_obj

from article.serializer import ArticleSerializer

logger = logging.getLogger(__name__)


def create_article(user, params):
    try:
        article = Article.objects.create(
            title=params.get('title'),
            created_by=user.pk,
            updated_by=user.pk,
            text=params.get('text'),
            banner=params.get('banner'),
            is_active=params.get('is_active', False),
        )
        return True, article, None
    except Exception as e:
        logger.error(msg=str(e), stack_info=True)
        return False, 'در ساختن خبر مشکلی به وجود آمده است', {'err': 'err2012', 'msg': 'unknown error'}


def update_article(data, user, params):
    fields = ["title", "text", "banner", "is_active"]
    try:
        update_fields = {}
        for key in params.keys():
            if key in fields and params[key] != "":
                update_fields[key] = params.get(key)
        update_fields['updated_by'] = user.pk
        data.update(**update_fields)
        invalidate_obj(data.first())
        return True, None, None
    except Exception as e:
        logger.error(msg=str(e), stack_info=True)
        return False, 'درخواست شما با مشکلی رو به رو شده است', {'err': 'err2033', 'msg': 'unknown error'}


def set_latest_article(user, article):
    if user is not None:
        latest_articles = user.settings.get('latest_articles', [])
        if article.pk not in latest_articles:
            latest_articles = latest_articles[1:] + [article.pk] if len(latest_articles) >= 3 else latest_articles + [
                article.pk]
            user.settings['latest_articles'] = latest_articles
            user.save()


def get_latest_articles(user):
    article = Article.objects.filter(id__in=user.settings.get('latest_articles', []))
    return ArticleSerializer(article, many=True).data
