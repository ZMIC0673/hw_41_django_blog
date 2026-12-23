from django.contrib import admin
from django.urls import path

from blog import views

urlpatterns = [
    path("", views.index, name="home"),
    path("posts/", views.post_list, name="post_list"),
    path("posts/<slug:post_slug>/", views.post_detail, name="post_detail"),
    path("about/", views.about, name="about"),
]
