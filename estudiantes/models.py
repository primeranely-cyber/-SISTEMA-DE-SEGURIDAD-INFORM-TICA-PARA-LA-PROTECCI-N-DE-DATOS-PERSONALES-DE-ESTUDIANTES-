from django.db import models


class Estudiante(models.Model):

    nombre = models.CharField(max_length=100)

    apellido = models.CharField(max_length=100)

    ci = models.CharField(max_length=20, unique=True)

    carrera = models.CharField(max_length=100)

    telefono = models.CharField(max_length=20)

    correo = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre