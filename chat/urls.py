from django.urls import path
from chat import views

urlpatterns = [
    path("", views.chat),
    path("register/", views.register),
    path("logout/", views.logout),
    path("edit/<int:id>/", views.message_edit),
    path("delete/<int:id>/", views.message_delete),
    path("restore/", views.restore_list),
    path("restore/<int:id>/", views.message_restore),
]