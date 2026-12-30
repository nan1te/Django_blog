from django import forms
from chat.models import User, Message

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["name"]
        labels = {"name": "Ваше имя"}
        widgets = {"name": forms.TextInput(attrs={"class": "form-control"})}

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["text"]
        labels = {"text": "Сообщение"}
        widgets = {"text": forms.Textarea(attrs={"class": "form-control", "rows": 3})}

class MessageEditForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["text"]
        labels = {"text": "Текст сообщения"}
        widgets = {"text": forms.Textarea(attrs={"class": "form-control", "rows": 3})}