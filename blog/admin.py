from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "data_criacao")
    list_filter = ("autor", "data_criacao")
    search_fields = ("titulo", "conteudo")
    ordering = ("-data_criacao",)
    readonly_fields = ("data_criacao",)
