from django.urls import path
from blog import views

urlpatterns = [
    path("", views.article_list),
    path("article/<int:id>/", views.article_detail),
    path("create/", views.article_create),
    path("edit/<int:id>/", views.article_edit),
    path("delete/<int:id>/", views.article_delete),
    path("register/", views.register),
    path("login/", views.login),
    path("logout/", views.logout),
]