from todo.forms import UserForm, RegistrationForm, ValidationForm
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render, redirect
from todo.models import Task
def task_list(request):
    sort = request.GET.get("sort", "new")
    page = request.GET.get("page", 1)
    if sort == "old":
        tasks = Task.objects.order_by("created")
    else:
        tasks = Task.objects.order_by("-created")
    paginator = Paginator(tasks, 5)
    page_obj = paginator.get_page(page)

    text = "Задачи:<br>"
    text += "<a href='/todo/?sort=new'>Сначала новые</a> "
    text += "<a href='/todo/?sort=old'>Сначала старые</a><br><br>"
    for task in page_obj:
        if task.done:
            mark = "[выполнена] "
        else:
            mark = "[не выполнена] "
        text += str(task.id) + ". " + task.title + " " + mark
        text += "<a href='/todo/done/" + str(task.id) + "/'>Отметить</a> "
        text += "<a href='/todo/edit/" + str(task.id) + "/?title=New+title'>Изменить</a> "
        text += "<a href='/todo/delete/" + str(task.id) + "/'>Удалить</a><br>"

    text += "<br>"
    if page_obj.has_previous():
        text += "<a href='/todo/?sort=" + sort + "&page=" + str(page_obj.previous_page_number()) + "'>Назад</a> "
    text += "Страница " + str(page_obj.number) + " из " + str(paginator.num_pages)
    if page_obj.has_next():
        text += " <a href='/todo/?sort=" + sort + "&page=" + str(page_obj.next_page_number()) + "'>Вперёд</a>"
    text += "<br><br><a href='/todo/create/?title=New+task'>Добавить задачу</a>"
    return HttpResponse(text)

def task_done(request, id):
    task = Task.objects.get(id=id)
    task.done = not task.done
    task.save()
    return redirect("/todo/")

def task_create(request):
    title = request.GET.get("title", "Без названия")
    Task.objects.create(title=title)
    return redirect("/todo/")

def task_edit(request, id):
    title = request.GET.get("title", "Без названия")
    Task.objects.filter(id=id).update(title=title)
    return redirect("/todo/")

def task_delete(request, id):
    Task.objects.filter(id=id).delete()
    return redirect("/todo/")

def task_page(request):
    tasks = []
    return render(request, "todo_tasks.html", {"tasks": tasks})

def form_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        languages = request.POST.getlist("languages")
        return render(request, "form.html", {"name": name, "age": age, "languages": languages})
    return render(request, "form.html")

def django_form_page(request):
    data = None
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = UserForm()
    return render(request, "django_form.html", {"form": form, "data": data})

def registration_page(request):
    data = None
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = RegistrationForm()
    return render(request, "registration.html", {"form": form, "data": data})

def validation_page(request):
    data = None
    if request.method == "POST":
        form = ValidationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
    else:
        form = ValidationForm()
    return render(request, "validation.html", {"form": form, "data": data})