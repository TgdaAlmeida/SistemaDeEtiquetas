from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Usuario

class UsuarioCreationForm(UserCreationForm):
    # opcional: você pode customizar os labels dos passwords
    # password1 = forms.CharField(label="Senha", widget=forms.PasswordInput)
    # password2 = forms.CharField(label="Confirmar senha", widget=forms.PasswordInput)

    class Meta:  # <- sem herdar de UserCreationForm.Meta (adeus aviso do Pylance)
        model = Usuario
        fields = ("username", "nome", "matricula", "perfil", "unidade", "turno")

class UsuarioChangeForm(UserChangeForm):
    class Meta:
        model = Usuario
        fields = ("username", "nome", "matricula", "perfil", "unidade", "turno",
                  "is_active", "is_staff", "is_superuser")