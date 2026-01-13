from django import forms
from django.contrib.auth.models import User
from .models import Propiedad, Lead

class RegistroForm(forms.ModelForm):
    password1 = forms.CharField(label="Contraseña", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Repetir contraseña", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

        # Para que no muestre los help_text default del User
        help_texts = {
            "username": "",
            "email": "",
        }

    # -------------------------
    # VALIDACIONES "PROFE"
    # -------------------------

    def clean_username(self):
        username = self.cleaned_data.get("username")

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Ese nombre de usuario ya existe.")

        return username

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Ese email ya está registrado.")

        return email

    def clean(self):
        cleaned_data = super().clean()

        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")

        if p1 and p2 and p1 != p2:
            self.add_error("password2", "Las contraseñas no coinciden.")

        return cleaned_data
class ConsultaForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ["nombre", "email", "telefono"]