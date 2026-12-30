from django.urls import path, re_path
from adress import views

urlpatterns = [
    path("", views.home),
    path("contacts/", views.contacts),
    path("about/", views.about),
    path("products/", views.products),
    path("products/<int:id>/", views.product),
    re_path(r"^code/(?P<id>[a-zA-Z0-9]+)/$", views.product),
    path("info/", views.request_info),
    path("params/", views.url_params),
    path("header/", views.custom_header),
    path("contact-us/", views.contact_us),
    path("products-json/", views.products_json),
    path("set-cookie/", views.set_cookie),
    path("get-cookie/", views.get_cookie),
]