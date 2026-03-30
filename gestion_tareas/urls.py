from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views

from tareas.views import agregartarea, dashboard,actualizar_tarea, dashboardproyectos, eliminar_tarea, crearproyecto, eliminar_proyecto, actualizarproyecto

variables = {'titulo': 'Gestion de Tareas'}

urlpatterns = [
    path('', TemplateView.as_view(template_name='index.html', extra_context=variables), name='index'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),    
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),       
    path('admin/', admin.site.urls),
    # Rutas protegidas
    path('dashboard/', dashboard, name='dashboard'),    
    path('agregartarea/', agregartarea, name='agregartarea'),
    path('actualizartarea/<int:tarea_id>/', actualizar_tarea, name='actualizartarea'),
    path('eliminartarea/<int:tarea_id>/', eliminar_tarea, name='eliminartarea'),
    path('dashboardproyectos/', dashboardproyectos, name='dashboardproyectos'),
    path('crearproyecto/', crearproyecto, name='crearproyecto'),
    path('eliminarproyecto/<int:proyecto_id>/', eliminar_proyecto, name='eliminarproyecto'),
    path('actualizarproyecto/<int:proyecto_id>/', actualizarproyecto, name='actualizarproyecto')
    
    
]

