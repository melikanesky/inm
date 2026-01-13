from django.contrib import admin
from .models import Propiedad, Cliente, AgenteProfile, Lead, Interes

admin.site.register(Propiedad)
admin.site.register(Cliente)
admin.site.register(AgenteProfile)
admin.site.register(Lead)
admin.site.register(Interes)
