from django.urls import path

from .views import ArticleApi

app_name = 'article'

urlpatterns = [
    path('', ArticleApi.as_view(), name='article'),
]
