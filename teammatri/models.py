from django.db import models
from django.contrib.auth.models import User


# -------------------------
# PERFIL DE AGENTE (para avatar, teléfono, etc.)
# -------------------------
class AgenteProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="agente_profile")
    avatar = models.ImageField(upload_to="avatares/", null=True, blank=True)  # para después
    telefono = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return self.user.username


class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Propiedad(models.Model):
    OPERACION_CHOICES = [
        ("VENTA", "Venta"),
        ("ALQUILER", "Alquiler"),
    ]

    TIPO_CHOICES = [
        ("DEPTO", "Departamento"),
        ("CASA", "Casa"),
        ("PH", "PH"),
        ("TERRENO", "Terreno"),
    ]

    titulo = models.CharField(max_length=120)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    operacion = models.CharField(max_length=10, choices=OPERACION_CHOICES)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    direccion = models.CharField(max_length=200, blank=True)
    ambientes = models.PositiveSmallIntegerField(default=1)
    metros_cuadrados = models.PositiveIntegerField(default=0)
    descripcion = models.TextField(blank=True)
    publicada = models.BooleanField(default=True)
    creada_en = models.DateTimeField(auto_now_add=True)

    # Relaciones
cliente = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="visitas_cliente")
lead = models.ForeignKey("Lead", on_delete=models.SET_NULL, null=True, blank=True, related_name="visitas_lead")

def __str__(self):
        return f"{self.titulo} - {self.operacion} - ${self.precio}"


# -------------------------
# CRM
# -------------------------
class Lead(models.Model):
    nombre = models.CharField(max_length=80)
    apellido = models.CharField(max_length=80)
    email = models.EmailField()
    telefono = models.CharField(max_length=30)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.email})"

class Interes(models.Model):
    ESTADOS = (
        ("NUEVO", "Nuevo"),
        ("CONTACTADO", "Contactado"),
        ("VISITA", "Visita agendada"),
        ("OFERTA", "Oferta"),
        ("CERRADO", "Cerrado"),
        ("PERDIDO", "Perdido"),
    )

    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="intereses")
    propiedad = models.ForeignKey(Propiedad, on_delete=models.CASCADE, related_name="intereses")
    agente = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="intereses_asignados")

    estado = models.CharField(max_length=15, choices=ESTADOS, default="NUEVO")
    mensaje = models.TextField(blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.lead} -> {self.propiedad}"

class Visita(models.Model):
    TIPOS = (
        ("PRESENCIAL", "Presencial"),
        ("VIDEO", "Videollamada"),
    )

    ESTADOS = (
        ("PENDIENTE", "Pendiente"),
        ("CONFIRMADA", "Confirmada"),
        ("CANCELADA", "Cancelada"),
    )

    propiedad = models.ForeignKey(Propiedad, on_delete=models.CASCADE, related_name="visitas")

    cliente = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="visitas_cliente")

    lead = models.ForeignKey("Lead", on_delete=models.SET_NULL, null=True, blank=True, related_name="visitas_lead")

    agente = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="agenda_visitas")

    fecha = models.DateField()
    hora = models.TimeField()
    tipo = models.CharField(max_length=15, choices=TIPOS, default="PRESENCIAL")
    estado = models.CharField(max_length=12, choices=ESTADOS, default="PENDIENTE")

    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("agente", "fecha", "hora")

    def __str__(self):
        return f"{self.propiedad} {self.fecha} {self.hora}"