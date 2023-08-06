import factory
from faker import Faker
from article.models import Article


class ArticleFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Article

    title = factory.Sequence(lambda n: 'test %d' % n)
    slug = factory.LazyAttribute(
        lambda obj: '%s - %s' % (obj.title, obj.title))
    content = 'bla bla bla bla'
    mode = Faker().random_element(elements=('published', 'unpublished'))
