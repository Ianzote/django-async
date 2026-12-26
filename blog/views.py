import asyncio

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Post


def home(request):
    return HttpResponse("hello world")


def index(request):
    posts = Post.objects.select_related("autor").all()
    return render(request, "blog/index.html", {"posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(Post.objects.select_related("autor"), pk=pk)
    return render(request, "blog/post_detail.html", {"post": post})


async def async_view(request):
    print("Iniciando view assíncrona...")
    await asyncio.sleep(1)
    print("View assíncrona finalizada!")
    return HttpResponse("View assíncrona executada — veja o terminal.")
