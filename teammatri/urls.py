from django.urls import path
from .views import inicio, listado_propiedades, detalle_propiedad, contacto

urlpatterns = [
    path("", inicio),
    path("propiedades/", listado_propiedades),
    path("propiedad/<int:id>/", detalle_propiedad),
    path("contacto/", contacto),
]
