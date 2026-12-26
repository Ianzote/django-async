import pytest

from blog.factories import PostFactory
from blog.models import Post


@pytest.mark.django_db
def test_criar_post():
    post = PostFactory()
    assert Post.objects.count() == 1
    assert post.titulo
    assert post.conteudo
    assert post.data_criacao is not None
    assert post.autor is not None


@pytest.mark.django_db
def test_str_do_post():
    post = PostFactory(titulo="Meu primeiro post")
    assert str(post) == "Meu primeiro post"


@pytest.mark.django_db
def test_ordenacao_mais_recente_primeiro():
    antigo = PostFactory(titulo="Antigo")
    novo = PostFactory(titulo="Novo")
    assert list(Post.objects.all()) == [novo, antigo]
