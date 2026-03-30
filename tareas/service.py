from django.db.models import Prefetch
from .models import Proyecto, Tarea
from django.contrib.auth.models import User

from django.db.models import Q, Prefetch
from .models import Proyecto, Tarea

def obtener_todo_el_usuario(request, id_usuario):
  
    proyectos = Proyecto.objects.filter(
        Q(usuario_id=id_usuario) | Q(tareas__usuario_id=id_usuario)
    ).distinct() 
    
    prefetch_tareas = Prefetch(
        'tareas', 
        queryset=Tarea.objects.filter(usuario_id=id_usuario),
        to_attr='tareas_list'
    )
    
    proyectos = proyectos.prefetch_related(prefetch_tareas)
    
    data = [
        {
            "id": p.id,
            "nombre": p.nombre,
            "tareas": [
                {
                    "id": t.id, 
                    "titulo": t.titulo, 
                    "completada": t.completada
                } 
                for t in p.tareas_list
            ]
        } 
        for p in proyectos
    ]

    return data

def listado_usuario():
    return User.objects.all()

def listado_proyectos():
    return Proyecto.objects.all()
