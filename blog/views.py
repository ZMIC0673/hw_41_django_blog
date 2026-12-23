from django.shortcuts import render
from .data import CATEGORIES, POSTS
from django.http import Http404


def index(request):
    context = {
        "title": "ДЗ №41",
        "description": "Запускаем Django-блог: настройки, первые шаблоны и история коммитов.",
        "title_42": "ДЗ №42",
        "description_42": "Лента публикаций блога: циклы, условия, единый CSS и ссылки через {% url %}.",
        "title_43": "ДЗ №43",
        "description_43": "Архитектура шаблонов, детальная страница по slug, GET-поиск, категории и пагинация.",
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


def post_detail(request, post_slug):
    post = None
    for item in POSTS:
        if item["slug"] == post_slug and item["is_published"]:
            post = item
            break

    if post is None:
        raise Http404("Публикация не найдена")

    context = {
        "title": post["title"],
        "post": post,
    }
    return render(request, "blog/post_detail.html", context)
