from django import forms
from .models import Propiedad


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
