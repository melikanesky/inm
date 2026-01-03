from django.db import models


class Agente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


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
    agente = models.ForeignKey(Agente, on_delete=models.SET_NULL, null=True, blank=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} - {self.operacion} - ${self.precio}"