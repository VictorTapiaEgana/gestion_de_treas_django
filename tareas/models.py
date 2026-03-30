from django.db import models
from django.contrib.auth.models import User

class Proyecto(models.Model):
    
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proyectos')

    def __str__(self):
        return self.nombre

class Tarea(models.Model):

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    completada = models.BooleanField(default=False)
    fecha_limite = models.DateField(null=True, blank=True)    
    
    proyecto = models.ForeignKey(
        Proyecto, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='tareas'
    )    
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tareas')

    def __str__(self):
        return f"{self.titulo} - {'✅' if self.completada else '⏳'}"