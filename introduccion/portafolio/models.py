
from django.contrib.auth.models import User
from django.db import models



# Create your models here.
class Proyectos(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField()
    enlace = models.URLField(blank=True)
    imagen = models.ImageField(upload_to='proyectos/', blank=True)

    def __str__(self):
        return self.titulo
    
# core/models.py

class EntradaBlog(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha = models.DateField(auto_now_add=True)
    autor = models.CharField(max_length=100, default='Jorge Chirivi')

    def __str__(self):
        return self.titulo
    
# core/models.py

class Habilidad(models.Model):
    nombre = models.CharField(max_length=100)
    nivel = models.IntegerField(help_text="Nivel de 1 a 100")

    def __str__(self):
        return self.nombre
    
class Testimonio(models.Model):
    nombre = models.CharField(max_length=100)
    mensaje = models.TextField()
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre
    


class Perfil(models.Model):
    nombre = models.CharField(max_length=100)
    biografia = models.TextField()
    ubicacion = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    foto = models.ImageField(upload_to='perfil/', blank=True, null=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)

    def __str__(self):
        return self.nombre