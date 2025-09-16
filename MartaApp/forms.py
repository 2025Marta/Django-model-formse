from django import forms

class RegistrationForm(forms.Form):
    username = forms.CharField(
        label = 'Имя пользователя',
        max_length=150,
        widget=forms.TextInput('Введите имя пользователя')
    )
    email = forms.EmailField(
        label ='Email',
        widget=forms.EmailInput('Введите email'),
    )
    password = forms.CharField(
        label = 'Пароль',
        widget=forms.PasswordInput('Введите пароль',)
    )
    confirm_password = forms.CharField(
        label='Подтверждение пароля',
        widget=forms.PasswordInput('Повторите пароль')
    )