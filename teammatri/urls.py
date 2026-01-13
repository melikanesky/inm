from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),

    path("propiedades/", views.listado_propiedades, name="propiedades_lista"),
    path("propiedades/<int:id>/", views.detalle_propiedad, name="propiedad_detalle"),

    path("crear/", views.crear_propiedad, name="crear_propiedad"),
    path("api/propiedad/nueva/", views.crear_propiedad_api, name="crear_propiedad_api"),
    path("contacto/", views.contacto, name="contacto"),

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("registro/", views.registro_view, name="registro"),
    path("propiedades/<int:id>/reservar/", views.reservar_visita, name="reservar_visita"),
path("mis-visitas/", views.mis_visitas, name="mis_visitas"),
path("visitas/<int:id>/cancelar/", views.cancelar_visita, name="cancelar_visita"),

]
