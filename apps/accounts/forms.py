from django import forms


class LoginForm(forms.Form):
    login = forms.CharField(
        label="Логин",
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Введите логин",
            }
        ),
    )

    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Введите пароль",
            }
        ),
    )