import factory
from django.contrib.auth import get_user_model

from .models import Post


class UsuarioFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = get_user_model()

    username = factory.Sequence(lambda n: f"usuario{n}")


class PostFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Post

    titulo = factory.Faker("sentence", nb_words=4)
    conteudo = factory.Faker("paragraph")
    autor = factory.SubFactory(UsuarioFactory)
