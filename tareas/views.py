from django.contrib.auth.views import login_required
from django.shortcuts import redirect, render
from django.contrib import messages

from tareas.models import Proyecto, Tarea
from tareas.service import listado_proyectos, obtener_todo_el_usuario

variables = {'titulo': 'Gestion de Tareas'}

@login_required
def dashboard(request):

    if request.method == 'GET':            
        u_id = request.user.id         
        proyectos = obtener_todo_el_usuario(request, u_id)

        return render(request, 'dashboard.html', {'listado': proyectos,**variables})

@login_required
def agregartarea(request):    

    if request.method == 'GET':            
        usuario_actual = request.user
        proyectos = listado_proyectos()

        return render(request, 'agregartarea.html', {'usuario_actual': usuario_actual,'proyectos': proyectos,**variables})

    if request.method == 'POST':

        titulo = request.POST.get('titulo', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        fecha_limite = request.POST.get('fechavencimiento')         
        proyecto_id = request.POST.get('proyecto')
        user = request.user

    
        if not titulo:
            messages.error(request, 'El título es obligatorio')
            return redirect('agregartarea')
        
        if not proyecto_id:
            messages.error(request, 'Debe seleccionar un proyecto')
            return redirect('agregartarea')        
        

        tarea = Tarea.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            completada=False,
            fecha_limite=fecha_limite,            
            proyecto_id=proyecto_id,
            usuario=user
        )
        
        messages.success(request, 'Tarea creada exitosamente')
        return redirect('dashboard')

@login_required
def actualizar_tarea(request, tarea_id):

    tarea = Tarea.objects.get(id=tarea_id)
    
    if request.method == 'GET':        
        proyectos = listado_proyectos()

        return render(request, 'actualizartarea.html', {'tarea': tarea, 'proyectos': proyectos, **variables})
    
    if request.method == 'POST':

        titulo = request.POST.get('titulo', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        fecha_limite = request.POST.get('fechavencimiento')
        proyecto_id = request.POST.get('proyecto')
        completada = request.POST.get('completada', 'false') == 'true'
        
        if not titulo:
            messages.error(request, 'El título es obligatorio')
            return redirect('actualizartarea', tarea_id=tarea_id)
        
        if not proyecto_id:
            messages.error(request, 'Debe seleccionar un proyecto')
            return redirect('actualizartarea', tarea_id=tarea_id)        
        
        tarea.titulo = titulo
        tarea.descripcion = descripcion
        tarea.completada = completada
        tarea.fecha_limite = fecha_limite
        tarea.proyecto_id = proyecto_id
        tarea.save()
        
        messages.success(request, 'Tarea actualizada exitosamente')
        return redirect('dashboard')

@login_required
def eliminar_tarea(request, tarea_id):
    
    tarea = Tarea.objects.get(id=tarea_id)

    if request.method == 'GET':        
        return render(request, 'eliminartarea.html', {'tarea': tarea, **variables})
    
    if request.method == 'POST':    
        tarea.delete()
        messages.success(request, 'Tarea eliminada exitosamente')
        return redirect('dashboard')

@login_required
def crearproyecto(request):    

    if request.method == 'GET':
        return render(request, 'crearproyecto.html', variables)
    
    if request.method == 'POST':
        titulo = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()        
        usuario = request.user
        
        if not titulo:
            messages.error(request, 'El titulo es obligatorio')
            return redirect('crearproyecto')
        
        proyecto = Proyecto.objects.create(
            nombre=titulo,
            descripcion=descripcion,            
            usuario=usuario
        )
        
        messages.success(request, 'Proyecto creado exitosamente')
        return redirect('dashboardproyectos')

     

@login_required
def dashboardproyectos(request):
    
    if request.method == 'GET':
        proyectos = Proyecto.objects.all()    
        return render(request, 'dashboardproyectos.html', {'proyectos': proyectos, **variables})     


@login_required
def eliminar_proyecto(request, proyecto_id):
    
    proyecto = Proyecto.objects.get(id=proyecto_id)

    if request.method == 'GET':        
        return render(request, 'eliminarproyecto.html', {'proyecto': proyecto, **variables})
    
    if request.method == 'POST':    
        proyecto.delete()
        messages.success(request, 'Proyecto eliminado exitosamente')
        return redirect('dashboardproyectos')
   
@login_required
def actualizarproyecto(request, proyecto_id):
    
    proyecto = Proyecto.objects.get(id=proyecto_id)

    if request.method == 'GET':        
        return render(request, 'actualizarproyecto.html', {'proyecto': proyecto, **variables})
    
    if request.method == 'POST':    
        titulo = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()        
        usuario = request.user
        
        if not titulo:
            messages.error(request, 'El titulo es obligatorio')
            return redirect('actualizarproyecto', proyecto_id=proyecto_id)
        
        proyecto.nombre = titulo
        proyecto.descripcion = descripcion
        proyecto.usuario = usuario
        proyecto.save()
        
        messages.success(request, 'Proyecto actualizado exitosamente')
        return redirect('dashboardproyectos')
   
   