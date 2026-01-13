from django import forms 
from .models import CustomUser
from django.contrib.auth.forms import UserCreationForm


class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(required=True,label='Nome')
    last_name = forms.CharField(required=True,label='Sobre Nome')
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('first_name','last_name','endereco','username','email','cpf','telefone')

class CustomUserFormFrete(UserCreationForm):
    #cadastro completo para o usuario para finalizar compra
    pass

class ChangeEmailForm(forms.Form):
    new_email = forms.EmailField(label='Novo e-mail')