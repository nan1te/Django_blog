from django import forms

class UserForm(forms.Form):
    name = forms.CharField(label="Имя", min_length=2, max_length=50)
    age = forms.IntegerField(label="Возраст", min_value=1, max_value=120)
    languages = forms.MultipleChoiceField(
        label="Языки программирования",
        choices=[
            ("Python", "Python"),
            ("JavaScript", "JavaScript"),
            ("Java", "Java"),
            ("C++", "C++"),
        ],
        widget=forms.CheckboxSelectMultiple,
    )

class RegistrationForm(forms.Form):
    name = forms.CharField(
        label="Ваше имя",
        max_length=50,
        initial="Иван Иванов",
        help_text="Введите имя и фамилию",
    )
    email = forms.EmailField(
        label="Ваш Email",
        help_text="Введите ваш действующий адрес электронной почты",
    )
    birth_date = forms.DateField(
        label="Дата рождения",
        help_text="Выберите дату рождения в календаре",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    resume = forms.FileField(
        label="Резюме",
        help_text="Прикрепите файл с вашим резюме",
    )

class ValidationForm(forms.Form):
    name = forms.CharField(label="Имя", max_length=100, required=True)
    email = forms.EmailField(label="Электронная почта", required=False)
    password = forms.CharField(label="Пароль", min_length=8, widget=forms.PasswordInput)