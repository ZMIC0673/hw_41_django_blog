from django.shortcuts import render


def index(request):
    context = {
        "title": "ДЗ №41",
        "description": "Запускаем Django-блог: настройки, первые шаблоны и история коммитов.",
        "author": {
            "name": "Зверьков М. В.",
            "role": "автор блога",
        },
        "tags": [
            "чтение настроек через django-environ",
            "вывод двух страниц через render",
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
    }
    return render(request, "blog/about.html", context)
