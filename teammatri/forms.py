from django import forms
from django.contrib.auth.models import User
from .models import Propiedad
from .models import Lead


class PropiedadForm(forms.ModelForm):
    class Meta:
        model = Propiedad
        fields = [
            "titulo", "precio", "operacion", "tipo", "direccion",
            "ambientes", "metros_cuadrados", "descripcion", "publicada",
        ]
        widgets = {
            "titulo": forms.TextInput(attrs={"required": True, "placeholder": "Ej: Depto 2 amb en Palermo"}),
            "precio": forms.NumberInput(attrs={"required": True, "step": "0.01", "min": "0"}),
            "direccion": forms.TextInput(attrs={"placeholder": "Calle y número"}),
            "ambientes": forms.NumberInput(attrs={"min": "1"}),
            "metros_cuadrados": forms.NumberInput(attrs={"min": "0"}),
            "descripcion": forms.Textarea(attrs={"rows": 4, "placeholder": "Descripción..."}),
        }


# -------------------------
# REGISTRO DE USUARIOS
# -------------------------

class RegistroForm(forms.ModelForm):
    password1 = forms.CharField(label="Contraseña", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Repetir contraseña", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        help_texts = {
            "username": "",
            "email": "",
        }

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

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])

        if commit:
            user.save()

        return user
class ConsultaForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = ["nombre", "email", "telefono"]
        widgets = {
            "nombre": forms.TextInput(attrs={"required": True, "placeholder": "Tu nombre"}),
            "email": forms.EmailInput(attrs={"required": True, "placeholder": "tu@email.com"}),
            "telefono": forms.TextInput(attrs={"placeholder": "Teléfono (opcional)"}),
        }
      
      
        class ReservaVisitaForm(forms.Form):
         nombre = forms.CharField(max_length=80)
    apellido = forms.CharField(max_length=80)
    email = forms.EmailField()
    telefono = forms.CharField(max_length=30, required=True)
    hora = forms.CharField()  # viene del radio button
    tipo = forms.ChoiceField(choices=[("PRESENCIAL", "Presencial"), ("VIDEO", "Videollamada")])
