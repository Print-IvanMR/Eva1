from django.db import models
from django.contrib.auth.models import User

class Paciente(models.Model):
    nombre = models.CharField(max_length=150)
    rut = models.CharField(max_length=12, unique=True)
    fecha_nacimiento = models.DateField()
    direccion = models.CharField(max_length=250, blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    antecedentes_medicos = models.TextField(blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Medicamento(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    concentracion = models.CharField(max_length=100, blank=True)
    laboratorio = models.CharField(max_length=120, blank=True)
    via_administracion = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nombre

class Prescripcion(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='prescripciones')
    medicamento = models.ForeignKey(Medicamento, on_delete=models.CASCADE, related_name='prescripciones')
    dosis = models.CharField(max_length=100)
    frecuencia = models.CharField(max_length=100, blank=True)
    duracion_dias = models.PositiveIntegerField()
    fecha_inicio = models.DateField()
    indicaciones = models.TextField(blank=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.paciente} - {self.medicamento} ({self.dosis})"
