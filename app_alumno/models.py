from django.db import models

# Create your models here.
class Alumno(models.Model):
    nombre=models.CharField(max_length=50)
    apellidos=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    telefono=models.CharField(max_length=12)

    def __str__(self):
        return f'Alumno: {self.nombre} {self.apellidos} {self.email} {self.telefono}'