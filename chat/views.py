from django.shortcuts import render, redirect
from chat.forms import UserForm, MessageForm, MessageEditForm
from chat.models import User, Message

def get_current_user(request):
    user_id = request.session.get("user_id")
    return User.objects.filter(id=user_id).first()

def register(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            request.session["user_id"] = user.id
            return redirect("/chat/")
    else:
        form = UserForm()
    return render(request, "register.html", {"form": form})

def chat(request):
    current_user = get_current_user(request)
    if current_user is None:
        return redirect("/chat/register/")

    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.user = current_user
            message.save()
            return redirect("/chat/")
    else:
        form = MessageForm()

    date = request.GET.get("date")
    messages = Message.objects.filter(deleted=False).order_by("created")
    if date:
        messages = messages.filter(created__date=date)

    notice = request.session.pop("notice", None)
    return render(request, "chat.html", {
        "form": form,
        "messages": messages,
        "current_user": current_user,
        "date": date,
        "notice": notice,
    })

def message_edit(request, id):
    current_user = get_current_user(request)
    if current_user is None:
        return redirect("/chat/register/")

    message = Message.objects.filter(id=id, user=current_user, deleted=False).first()
    if message is None:
        request.session["notice"] = "Вы можете редактировать только свои сообщения"
        return redirect("/chat/")

    if request.method == "POST":
        form = MessageEditForm(request.POST, instance=message)
        if form.is_valid():
            form.save()
            request.session["notice"] = "Сообщение отредактировано"
            return redirect("/chat/")
    else:
        form = MessageEditForm(instance=message)
    return render(request, "message_edit.html", {"form": form})

def message_delete(request, id):
    current_user = get_current_user(request)
    if current_user is None:
        return redirect("/chat/register/")

    message = Message.objects.filter(id=id, user=current_user, deleted=False).first()
    if message is None:
        request.session["notice"] = "Вы можете удалять только свои сообщения"
        return redirect("/chat/")

    if request.method == "POST":
        message.deleted = True
        message.save()
        request.session["notice"] = "Сообщение удалено. Его можно восстановить в архиве"
        return redirect("/chat/")
    return render(request, "message_delete.html", {"message": message})

def restore_list(request):
    current_user = get_current_user(request)
    if current_user is None:
        return redirect("/chat/register/")

    messages = Message.objects.filter(user=current_user, deleted=True).order_by("created")
    return render(request, "restore.html", {"messages": messages})

def message_restore(request, id):
    current_user = get_current_user(request)
    if current_user is None:
        return redirect("/chat/register/")

    message = Message.objects.filter(id=id, user=current_user, deleted=True).first()
    if message is not None and request.method == "POST":
        message.deleted = False
        message.save()
        request.session["notice"] = "Сообщение восстановлено"
    return redirect("/chat/")

def logout(request):
    request.session.flush()
    return redirect("/chat/register/")