from django.test import TestCase
from django.contrib.auth.models import User
from .models import Proyecto, Tarea

class ModelosTaskTest(TestCase):
    def setUp(self):
        # Configuramos datos iniciales para las pruebas
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.proyecto = Proyecto.objects.create(
            nombre="Proyecto de Prueba", 
            usuario=self.user
        )

    def test_creacion_proyecto(self):
        """Verifica que el proyecto se guarde correctamente"""
        self.assertEqual(self.proyecto.nombre, "Proyecto de Prueba")
        self.assertEqual(self.proyecto.usuario.username, "testuser")
        self.assertIsNotNone(self.proyecto.fecha_creacion)

    def test_str_proyecto(self):
        """Verifica que el método __str__ de Proyecto funcione"""
        self.assertEqual(str(self.proyecto), "Proyecto de Prueba")

    def test_creacion_tarea_sin_proyecto(self):
        """Verifica que se puede crear tarea sin proyecto"""
        tarea = Tarea.objects.create(
            titulo="Tarea sin proyecto",
            usuario=self.user
        )
        self.assertEqual(tarea.titulo, "Tarea sin proyecto")
        self.assertIsNone(tarea.proyecto)
        self.assertFalse(tarea.completada)

    def test_creacion_tarea_con_proyecto(self):
        """Verifica que se puede crear tarea con proyecto"""
        tarea = Tarea.objects.create(
            titulo="Tarea con proyecto",
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.assertEqual(tarea.proyecto, self.proyecto)
        self.assertEqual(tarea.usuario, self.user)

    def test_str_tarea(self):
        """Verifica que el método __str__ de Tarea funcione con el emoji"""
        tarea = Tarea.objects.create(
            titulo="Comprar pan", 
            usuario=self.user, 
            proyecto=self.proyecto,
            completada=True
        )
        self.assertEqual(str(tarea), "Comprar pan - ✅")

    def test_str_tarea_pendiente(self):
        """Verifica que el método __str__ de Tarea funcione con emoji pendiente"""
        tarea = Tarea.objects.create(
            titulo="Hacer ejercicio", 
            usuario=self.user, 
            proyecto=self.proyecto,
            completada=False
        )
        self.assertEqual(str(tarea), "Hacer ejercicio - ⏳")

    def test_relacion_usuario_proyectos(self):
        """Verifica la relación entre usuario y proyectos"""
        # Crear otro proyecto para el mismo usuario
        proyecto2 = Proyecto.objects.create(
            nombre="Segundo Proyecto",
            usuario=self.user
        )
        
        # Verificar que el usuario tiene ambos proyectos
        proyectos_usuario = self.user.proyectos.all()
        self.assertEqual(proyectos_usuario.count(), 2)
        self.assertIn(self.proyecto, proyectos_usuario)
        self.assertIn(proyecto2, proyectos_usuario)

    def test_relacion_usuario_tareas(self):
        """Verifica la relación entre usuario y tareas"""
        # Crear tareas para el usuario
        tarea1 = Tarea.objects.create(
            titulo="Tarea 1",
            usuario=self.user,
            proyecto=self.proyecto
        )
        tarea2 = Tarea.objects.create(
            titulo="Tarea 2",
            usuario=self.user
        )
        
        # Verificar que el usuario tiene ambas tareas
        tareas_usuario = self.user.tareas.all()
        self.assertEqual(tareas_usuario.count(), 2)
        self.assertIn(tarea1, tareas_usuario)
        self.assertIn(tarea2, tareas_usuario)

    def test_relacion_proyecto_tareas(self):
        """Verifica la relación entre proyecto y tareas"""
        # Crear tareas para el proyecto
        tarea1 = Tarea.objects.create(
            titulo="Tarea del proyecto",
            usuario=self.user,
            proyecto=self.proyecto
        )
        tarea2 = Tarea.objects.create(
            titulo="Otra tarea del proyecto",
            usuario=self.user,
            proyecto=self.proyecto
        )
        
        # Verificar que el proyecto tiene ambas tareas
        tareas_proyecto = self.proyecto.tareas.all()
        self.assertEqual(tareas_proyecto.count(), 2)
        self.assertIn(tarea1, tareas_proyecto)
        self.assertIn(tarea2, tareas_proyecto)

    def test_ordenamiento_por_defecto(self):
        """Verificar el ordenamiento por defecto de las consultas"""
        # Crear múltiples tareas
        Tarea.objects.create(titulo="Z Tarea", usuario=self.user)
        Tarea.objects.create(titulo="A Tarea", usuario=self.user)
        Tarea.objects.create(titulo="M Tarea", usuario=self.user)
        
        tareas = Tarea.objects.all()
        # Django ordena por ID por defecto
        self.assertEqual(tareas.first().titulo, "Z Tarea")

    def test_campos_opcionales_nulos(self):
        """Verificar que los campos opcionales pueden ser nulos"""
        tarea = Tarea.objects.create(
            titulo="Tarea mínima",
            usuario=self.user
        )
        
        self.assertIsNone(tarea.descripcion)
        self.assertIsNone(tarea.fecha_limite)
        self.assertIsNone(tarea.proyecto)
        self.assertFalse(tarea.completada)

    def test_actualizacion_tarea(self):
        """Verificar la actualización de campos de tarea"""
        tarea = Tarea.objects.create(
            titulo="Tarea original",
            usuario=self.user
        )
        
        # Actualizar campos
        tarea.titulo = "Tarea actualizada"
        tarea.descripcion = "Nueva descripción"
        tarea.completada = True
        tarea.save()
        
        tarea.refresh_from_db()
        self.assertEqual(tarea.titulo, "Tarea actualizada")
        self.assertEqual(tarea.descripcion, "Nueva descripción")
        self.assertTrue(tarea.completada)

    def test_eliminacion_proyecto(self):
        """Verificar eliminación de proyecto y efecto en tareas"""
        # Crear tarea asociada al proyecto
        tarea = Tarea.objects.create(
            titulo="Tarea del proyecto",
            usuario=self.user,
            proyecto=self.proyecto
        )
        
        # Eliminar proyecto
        self.proyecto.delete()
        
        # Verificar que la tarea sigue existiendo pero sin proyecto
        tarea.refresh_from_db()
        self.assertIsNone(tarea.proyecto)
        self.assertEqual(tarea.titulo, "Tarea del proyecto")

    def test_eliminacion_usuario(self):
        """Verificar eliminación de usuario y efecto en proyectos y tareas"""
        # Crear otro usuario y sus datos para comparación
        otro_user = User.objects.create_user(username='otro', password='pass123')
        proyecto_otro = Proyecto.objects.create(
            nombre="Proyecto de otro",
            usuario=otro_user
        )
        tarea_otro = Tarea.objects.create(
            titulo="Tarea de otro",
            usuario=otro_user,
            proyecto=proyecto_otro
        )
        
        # Guardar referencia al ID del usuario original antes de eliminarlo
        user_id = self.user.id
        
        # Verificar estado inicial
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(Proyecto.objects.count(), 2)  # self.proyecto + proyecto_otro
        self.assertEqual(Tarea.objects.count(), 1)    # tarea_otro
        
        # Eliminar usuario original
        self.user.delete()
        
        # Verificar que los proyectos y tareas del usuario eliminado también se eliminaron
        self.assertEqual(Proyecto.objects.filter(usuario_id=user_id).count(), 0)
        self.assertEqual(Tarea.objects.filter(usuario_id=user_id).count(), 0)
        
        # El otro usuario y sus datos deben permanecer
        self.assertEqual(User.objects.filter(username='otro').count(), 1)
        self.assertEqual(Proyecto.objects.filter(usuario=otro_user).count(), 1)
        self.assertEqual(Tarea.objects.filter(usuario=otro_user).count(), 1)
        
        # Verificar que los datos específicos del otro usuario no se afectaron
        self.assertTrue(Proyecto.objects.filter(id=proyecto_otro.id).exists())
        self.assertTrue(Tarea.objects.filter(id=tarea_otro.id).exists())
        self.assertEqual(Proyecto.objects.get(id=proyecto_otro.id).nombre, "Proyecto de otro")
        self.assertEqual(Tarea.objects.get(id=tarea_otro.id).titulo, "Tarea de otro")