from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotFound, JsonResponse

def home(request, adress_id):
    return HttpResponse("Home <br><a href='/adress/about/'>About us</a> <br><a href='/adress/contacts/'>Contacts</a>")
def contacts(request, adress_id):
    return HttpResponse("Here's contacts! <br><a href='/adress/'>Home</a> <br><a href='/adress/about/'>About us</a>")
def about(request, adress_id):
    return HttpResponse("About us <br><a href='/adress/'>Home</a> <br><a href='/adress/contacts/'>Contacts</a>")
def products(request, adress_id):
    return HttpResponse("Список продуктов")
def product(request, adress_id, id):
    return HttpResponse("Страница продукта: " + str(id))

def request_info(request, adress_id):
    text = "Метод: " + request.method + "<br>"
    text += "Путь: " + request.path + "<br>"
    text += "Заголовки:<br>"
    for name, value in request.headers.items():
        text += name + ": " + value + "<br>"
    return HttpResponse(text)

def url_params(request, adress_id):
    name = request.GET.get("name", "не указано")
    age = request.GET.get("age", "не указано")
    return HttpResponse("Имя: " + name + "<br>Возраст: " + age)

def custom_header(request, adress_id):
    response = HttpResponse("Откройте инструменты разработчика и посмотрите заголовки ответа")
    response["X-Author"] = "student"
    response["X-Lesson"] = "http-request"
    return response

def contact_us(request, adress_id):
    return redirect("/adress/contacts/")

def page_not_found(request, exception):
    return HttpResponseNotFound("Страница не найдена")

def products_json(request, adress_id):
    data = [
        {"id": 1, "name": "Телефон", "price": 500},
        {"id": 2, "name": "Наушники", "price": 50},
        {"id": 3, "name": "Чехол", "price": 10},
    ]
    return JsonResponse(data, safe=False)

def set_cookie(request, adress_id):
    response = HttpResponse("Cookie установлена")
    response.set_cookie("username", "Anna")
    response.set_cookie("city", "Aktobe")
    return response

def get_cookie(request, adress_id):
    username = request.COOKIES.get("username", "не найдено")
    city = request.COOKIES.get("city", "не найдено")
    return HttpResponse("Имя: " + username + "<br>Город: " + city)