from django.shortcuts import render, get_object_or_404
from .models import Propiedad

def inicio(request):
    return render(request, "teammatri/inicio.html")

def listado_propiedades(request):
    propiedades = Propiedad.objects.filter(publicada=True)
    return render(request, "teammatri/propiedades_listado.html", {"propiedades": propiedades})

def detalle_propiedad(request, id):
    propiedad = get_object_or_404(Propiedad, id=id)
    return render(request, "teammatri/propiedad_detalle.html", {"propiedad": propiedad})

def contacto(request):
    return render(request, "teammatri/contacto.html")
