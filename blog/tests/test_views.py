import pytest
from django.test import AsyncClient, Client

from blog.factories import PostFactory


@pytest.mark.django_db
def test_home_retorna_hello_world():
    resposta = Client().get("/home/")
    assert resposta.status_code == 200
    assert resposta.content.decode() == "hello world"


@pytest.mark.django_db
def test_rota_inexistente_retorna_404():
    assert Client().get("/rota-que-nao-existe/").status_code == 404


@pytest.mark.django_db
def test_index_lista_posts():
    PostFactory(titulo="Meu primeiro post")
    resposta = Client().get("/")
    assert resposta.status_code == 200
    assert "Meu primeiro post" in resposta.content.decode()


@pytest.mark.django_db
def test_post_detail():
    post = PostFactory(titulo="Detalhe do post")
    resposta = Client().get(f"/post/{post.pk}/")
    assert resposta.status_code == 200
    assert "Detalhe do post" in resposta.content.decode()


@pytest.mark.django_db
@pytest.mark.asyncio
async def test_async_view():
    resposta = await AsyncClient().get("/async/")
    assert resposta.status_code == 200
