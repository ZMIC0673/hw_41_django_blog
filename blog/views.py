from django.shortcuts import render
from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "ДЗ №41",
        "description": "Запускаем Django-блог: настройки, первые шаблоны и история коммитов.",
        "title_42": "ДЗ №42",
        "description_42": "Лента публикаций блога: циклы, условия, единый CSS и ссылки через {% url %}.",
        "author": {
            "name": "Зверьков М. В.",
            "role": "автор блога",
        },
        "tags": [
            "чтение настроек через django-environ",
            "вывод трёх страниц через render",
            "размещение проекта на GitHub",
        ],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "title": "О проекте",
        "author": {
            "name": "Зверьков М. В.",
        },
        "technologies": ["Python", "Django", "django-environ"],
        "status": "draft",
    }
    return render(request, "blog/about.html", context)


def post_list(request):
    posts = [post for post in POSTS if post["is_published"]]
    context = {
        "title": "Публикации",
        "categories": CATEGORIES,
        "posts": posts,
    }
    return render(request, "blog/post_list.html", context)
