import factory

from .models import Article


class ArticleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Article

    title = factory.sequence(lambda n: 'title %d' % n)
    text = 'bla bla bla bla'
    is_active = True
