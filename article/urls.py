from django.urls import path

from .views import article

app_name = 'article'

urlpatterns = [
    path('article/', article.ArticleApi.as_view(), name='article'),
    path('articles-list/', article.ArticleList.as_view(), name='articles_list'),
    path('active-articles-list/', article.ActiveArticleList.as_view(), name='active_articles_list'),
]
