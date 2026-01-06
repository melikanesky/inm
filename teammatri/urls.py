from django.urls import path
from .views import inicio, listado_propiedades, detalle_propiedad, contacto, crear_propiedad


urlpatterns = [
    path("", inicio, name="inicio"),
    path("propiedades/", listado_propiedades, name="propiedades_lista"),
    path("propiedad/<int:id>/", detalle_propiedad, name="propiedad_detalle"),
    path("contacto/", contacto, name="contacto"),
    path("propiedad/nueva/", crear_propiedad, name="crear_propiedad"),


]
