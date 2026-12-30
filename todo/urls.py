from django.urls import path
from django.views.generic import TemplateView
from todo import views

urlpatterns = [
    path("home/", TemplateView.as_view(
        template_name="index.html",
        extra_context={"greeting": "Добро пожаловать на главную страницу"},
    ), name="home"),
    path("about/", TemplateView.as_view(template_name="about.html"), name="about"),
    path("contact/", TemplateView.as_view(
        template_name="contact.html",
        extra_context={"phone": "+1234567890"},
    ), name="contact"),
    path("", views.task_list),
    path("create/", views.task_create),
    path("edit/<int:id>/", views.task_edit),
    path("delete/<int:id>/", views.task_delete),
    path("done/<int:id>/", views.task_done),
    path("page/", views.task_page),
    path("form/", views.form_page),
    path("django-form/", views.django_form_page),
    path("registration/", views.registration_page),
    path("validation/", views.validation_page),
]