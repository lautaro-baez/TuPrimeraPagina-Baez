from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    email = models.EmailField()

class Seccion(models.Model):
    nombre = models.CharField(max_length=30)

class Articulo(models.Model):
    titulo = models.CharField(max_length=60)
    contenido = models.TextField()
    fecha = models.DateField()