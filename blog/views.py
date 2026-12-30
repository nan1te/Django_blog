from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from blog.forms import AuthorForm, ArticleForm
from blog.models import Author, Article

def get_current_author(request):
    author_id = request.session.get("author_id")
    return Author.objects.filter(id=author_id).first()

def register(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            author = form.save()
            request.session["author_id"] = author.id
            request.session["notice"] = "Вы зарегистрированы"
            return redirect("/blog/")
    else:
        form = AuthorForm()
    return render(request, "blog_register.html", {"form": form})

def login(request):
    error = None
    if request.method == "POST":
        name = request.POST.get("name")
        author = Author.objects.filter(name=name).first()
        if author is not None:
            request.session["author_id"] = author.id
            request.session["notice"] = "Вы вошли в систему"
            return redirect("/blog/")
        error = "Пользователь с таким именем не найден"
    return render(request, "blog_login.html", {"error": error})

def logout(request):
    request.session.flush()
    return redirect("/blog/")

def article_list(request):
    current_author = get_current_author(request)
    page = request.GET.get("page", 1)
    paginator = Paginator(Article.objects.order_by("-created"), 5)
    page_obj = paginator.get_page(page)
    notice = request.session.pop("notice", None)
    return render(request, "article_list.html", {
        "page_obj": page_obj,
        "paginator": paginator,
        "current_author": current_author,
        "notice": notice,
    })

def article_detail(request, id):
    current_author = get_current_author(request)
    article = Article.objects.filter(id=id).first()
    if article is None:
        request.session["notice"] = "Статья не найдена"
        return redirect("/blog/")
    return render(request, "article_detail.html", {
        "article": article,
        "current_author": current_author,
    })

def article_create(request):
    current_author = get_current_author(request)
    if current_author is None:
        request.session["notice"] = "Чтобы создать статью, войдите в систему"
        return redirect("/blog/login/")

    if request.method == "POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = current_author
            article.save()
            request.session["notice"] = "Статья опубликована"
            return redirect("/blog/")
    else:
        form = ArticleForm()
    return render(request, "article_form.html", {"form": form, "title": "Новая статья"})

def article_edit(request, id):
    current_author = get_current_author(request)
    if current_author is None:
        request.session["notice"] = "Чтобы редактировать статью, войдите в систему"
        return redirect("/blog/login/")

    article = Article.objects.filter(id=id, author=current_author).first()
    if article is None:
        request.session["notice"] = "Вы можете редактировать только свои статьи"
        return redirect("/blog/")

    if request.method == "POST":
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            request.session["notice"] = "Статья отредактирована"
            return redirect("/blog/article/" + str(article.id) + "/")
    else:
        form = ArticleForm(instance=article)
    return render(request, "article_form.html", {"form": form, "title": "Редактирование статьи"})

def article_delete(request, id):
    current_author = get_current_author(request)
    if current_author is None:
        request.session["notice"] = "Чтобы удалить статью, войдите в систему"
        return redirect("/blog/login/")

    article = Article.objects.filter(id=id, author=current_author).first()
    if article is None:
        request.session["notice"] = "Вы можете удалять только свои статьи"
        return redirect("/blog/")

    if request.method == "POST":
        article.delete()
        request.session["notice"] = "Статья удалена"
        return redirect("/blog/")
    return render(request, "article_delete.html", {"article": article})