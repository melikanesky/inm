from django.shortcuts import render, get_object_or_404
from .models import Propiedad
from .forms import PropiedadForm
from django.shortcuts import redirect


def inicio(request):
    return render(request, "teammatri/inicio.html")

def listado_propiedades(request):
    propiedades = Propiedad.objects.filter(publicada=True).order_by("-creada_en")
    return render(request, "teammatri/propiedades_listado.html", {"propiedades": propiedades})

def detalle_propiedad(request, id):
    propiedad = get_object_or_404(Propiedad, id=id, publicada=True)
    return render(request, "teammatri/propiedad_detalle.html", {"propiedad": propiedad})


def contacto(request):
    return render(request, "teammatri/contacto.html")


def crear_propiedad(request):
    if request.method == "POST":
        form = PropiedadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("propiedades_lista")
    else:
        form = PropiedadForm()

    return render(request, "teammatri/crear_propiedad.html", {"form": form})
