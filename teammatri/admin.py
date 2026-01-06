# teammatri/admin.py
from django.contrib import admin
from .models import Propiedad, Agente, Cliente

@admin.register(Propiedad)
class PropiedadAdmin(admin.ModelAdmin):
    list_display = ("titulo", "operacion", "tipo", "precio", "publicada", "creada_en")
    list_filter = ("operacion", "tipo", "publicada", "creada_en")
    search_fields = ("titulo", "direccion", "descripcion")
    ordering = ("-creada_en",)

@admin.register(Agente)
class AgenteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "telefono", "email")
    search_fields = ("nombre", "apellido", "email")

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "apellido", "telefono", "email")
    search_fields = ("nombre", "apellido", "email")
