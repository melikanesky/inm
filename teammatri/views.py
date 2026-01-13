from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .models import Propiedad
from .forms import PropiedadForm, RegistroForm, ConsultaForm
from .models import Interes
from datetime import date, datetime, time, timedelta
from .models import Visita


def inicio(request):
    return render(request, "teammatri/inicio.html")


def listado_propiedades(request):
    propiedades = Propiedad.objects.filter(publicada=True).order_by("-creada_en")
    return render(request, "teammatri/propiedades_listado.html", {"propiedades": propiedades})


def detalle_propiedad(request, id):
    propiedad = get_object_or_404(Propiedad, id=id, publicada=True)

    if request.method == "POST":
        form = ConsultaForm(request.POST)

        if form.is_valid():
            lead = form.save()

            Interes.objects.create(
                lead=lead,
                propiedad=propiedad,
                agente=getattr(propiedad, "agente", None),
                mensaje=request.POST.get("mensaje", "")
            )

            messages.success(request, "¡Gracias! Te contactaremos a la brevedad.")
            return redirect("detalle_propiedad", id=propiedad.id)

    else:
        form = ConsultaForm()

    return render(request, "teammatri/propiedad_detalle.html", {
        "propiedad": propiedad,
        "form": form
    })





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


def crear_propiedad_api(request):
    if request.method == "POST":
        form = PropiedadForm(request.POST)

        if form.is_valid():
            propiedad = form.save()
            return JsonResponse(
                {"id": propiedad.id, "mensaje": "Propiedad creada correctamente"},
                status=201
            )

        return JsonResponse({"errores": form.errors}, status=400)

    form = PropiedadForm()
    return render(request, "teammatri/crear_api_prop.html", {"form": form})


# -------------------------
# REGISTRO
# -------------------------

def registro_view(request):
    if request.method == "POST":
        return _procesar_registro(request)

    return _mostrar_registro(request)


def _mostrar_registro(request):
    form = RegistroForm()
    return render(request, "teammatri/registro.html", {"form": form})


def _procesar_registro(request):
    form = RegistroForm(request.POST)

    if form.is_valid():
        form.save()  # IMPORTANTE: en forms.py, RegistroForm debe tener un save() que setee la contraseña
        messages.success(request, "Usuario creado correctamente. Ahora podés iniciar sesión.")
        return redirect("login")

    return render(request, "teammatri/registro.html", {"form": form})


# -------------------------
# LOGIN / LOGOUT
# -------------------------

def login_view(request):
    if request.method == "POST":
        return _procesar_login(request)

    return _mostrar_login(request)


def _mostrar_login(request):
    return render(request, "teammatri/login.html")


def _procesar_login(request):
    username = request.POST.get("username")
    password = request.POST.get("password")

    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        return redirect("inicio")  # <- tu "home" real
    else:
        messages.error(request, "Usuario o contraseña incorrectos.")
        return redirect("login")


def logout_view(request):
    logout(request)
    return redirect("login")

def reservar_visita(request, id):
    propiedad = get_object_or_404(Propiedad, id=id, publicada=True)

    # día seleccionado (si no viene, hoy)
    fecha_str = request.GET.get("fecha")
    if fecha_str:
        fecha_sel = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    else:
        fecha_sel = date.today()

    # horarios base (después lo hacemos por disponibilidad real del agente)
    horas_posibles = [time(h, 0) for h in range(10, 19)]  # 10:00 a 18:00

    agente = getattr(propiedad, "agente", None)
    horas_ocupadas = set()

    if agente:
        ocupadas = Visita.objects.filter(
            agente=agente,
            fecha=fecha_sel,
        ).exclude(estado="CANCELADA")
        horas_ocupadas = {v.hora for v in ocupadas}

    horas_disponibles = [h for h in horas_posibles if h not in horas_ocupadas]

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.error(request, "Tenés que iniciar sesión para reservar una visita.")
            return redirect("login")

        hora_str = request.POST.get("hora")
        tipo = request.POST.get("tipo", "PRESENCIAL")

        if not hora_str:
            messages.error(request, "Seleccioná un horario.")
            return redirect("reservar_visita", id=propiedad.id)

        hora_sel = datetime.strptime(hora_str, "%H:%M").time()

        if agente and Visita.objects.filter(agente=agente, fecha=fecha_sel, hora=hora_sel).exclude(estado="CANCELADA").exists():
            messages.error(request, "Ese horario ya no está disponible. Elegí otro.")
            return redirect(f"{request.path}?fecha={fecha_sel.isoformat()}")

        Visita.objects.create(
            propiedad=propiedad,
            cliente=request.user,
            agente=agente,
            fecha=fecha_sel,
            hora=hora_sel,
            tipo=tipo,
            estado="CONFIRMADA",
        )

        messages.success(request, "¡Visita reservada!")
        return redirect("mis_visitas")

    return render(request, "teammatri/reservar_visita.html", {
        "propiedad": propiedad,
        "fecha_sel": fecha_sel,
        "horas_disponibles": horas_disponibles,
    })


def mis_visitas(request):
    if not request.user.is_authenticated:
        return redirect("login")

    visitas = Visita.objects.filter(cliente=request.user).order_by("-fecha", "-hora")
    return render(request, "teammatri/mis_visitas.html", {"visitas": visitas})


def cancelar_visita(request, id):
    if not request.user.is_authenticated:
        return redirect("login")

    visita = get_object_or_404(Visita, id=id, cliente=request.user)
    visita.estado = "CANCELADA"
    visita.save()

    messages.success(request, "Visita cancelada.")
    return redirect("mis_visitas")
