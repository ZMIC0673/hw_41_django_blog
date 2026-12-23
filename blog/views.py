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
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    filtered_posts = [post for post in POSTS if post["is_published"]]

    if cat:
        filtered_posts = [
            post for post in filtered_posts if post["category"]["slug"] == cat
        ]

    if q:
        q_lower = q.lower()
        filtered_posts = [
            post
            for post in filtered_posts
            if q_lower in post["title"].lower()
            or q_lower in post["description"].lower()
        ]

    context = {
        "title": "Лента публикаций",
        "categories": CATEGORIES,
        "posts": filtered_posts,
        "q": q,
        "cat": cat,
        "total_count": len(filtered_posts),
    }
    return render(request, "blog/post_list.html", context)


def post_detail(request, post_slug):
    post = next(
        (p for p in POSTS if p["is_published"] and p["slug"] == post_slug),
        None,
    )
    if post is None:
        raise Http404("Публикация не найдена")
    return render(request, "blog/post_detail.html", {"post": post})
