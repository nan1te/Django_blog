from django import forms
from blog.models import Author, Article

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ["name"]
        labels = {"name": "Ваше имя"}
        widgets = {"name": forms.TextInput(attrs={"class": "form-control"})}

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "text", "published"]
        labels = {"title": "Заголовок", "text": "Содержание", "published": "Дата публикации"}
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "text": forms.Textarea(attrs={"class": "form-control", "rows": 6}),
            "published": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }