from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from ..models import Proyecto, Tarea

class VistasTaskTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='pass123')
        self.proyecto = Proyecto.objects.create(nombre="Admin Project", usuario=self.user)

    def test_dashboard_redirect_if_not_logged_in(self):
        """Si no estoy logueado, me debe mandar al login"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302) # Redirección
        self.assertIn('/login/', response.url)

    def test_dashboard_acceso_logueado(self):
        """Si estoy logueado, debo ver el dashboard"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Admin Project") # Verifica que el HTML tenga el nombre

    def test_crear_tarea_post(self):
        """Prueba que el formulario de agregar tarea funcione"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('agregartarea'), {
            'titulo': 'Nueva Tarea Test',
            'proyecto': self.proyecto.id,
            'fechavencimiento': '2026-12-31'
        })
        # Verifica que la tarea se creó en la DB
        self.assertEqual(Tarea.objects.count(), 1)
        self.assertEqual(Tarea.objects.first().titulo, 'Nueva Tarea Test')

    def test_agregartarea_get_logueado(self):
        """Verifica que se muestre el formulario de agregar tarea"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('agregartarea'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'form')

    def test_agregartarea_post_sin_titulo(self):
        """Prueba validación: tarea sin título debe mostrar error"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('agregartarea'), {
            'titulo': '',
            'proyecto': self.proyecto.id
        })
        # No se debe crear la tarea
        self.assertEqual(Tarea.objects.count(), 0)

    def test_dashboard_proyectos_logueado(self):
        """Verifica acceso al dashboard de proyectos"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('dashboardproyectos'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Admin Project")

    def test_crear_proyecto_post(self):
        """Prueba crear un nuevo proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('crearproyecto'), {
            'nombre': 'Nuevo Proyecto Test',
            'descripcion': 'Descripción del proyecto'
        })
        self.assertEqual(Proyecto.objects.count(), 2)
        nuevo_proyecto = Proyecto.objects.get(nombre='Nuevo Proyecto Test')
        self.assertEqual(nuevo_proyecto.usuario, self.user)

    def test_crear_proyecto_get_logueado(self):
        """Verifica formulario de crear proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('crearproyecto'))
        self.assertEqual(response.status_code, 200)

    def test_actualizar_tarea_get(self):
        """Verifica formulario de actualizar tarea"""
        tarea = Tarea.objects.create(
            titulo='Tarea Original',
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('actualizartarea', args=[tarea.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tarea Original')

    def test_actualizar_tarea_post(self):
        """Prueba actualizar una tarea existente"""
        tarea = Tarea.objects.create(
            titulo='Tarea Original',
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('actualizartarea', args=[tarea.id]), {
            'titulo': 'Tarea Actualizada',
            'proyecto': self.proyecto.id,
            'completada': 'true'
        })
        tarea.refresh_from_db()
        self.assertEqual(tarea.titulo, 'Tarea Actualizada')
        self.assertTrue(tarea.completada)

    def test_eliminar_tarea_get(self):
        """Verifica página de confirmación eliminar tarea"""
        tarea = Tarea.objects.create(
            titulo='Tarea a Eliminar',
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('eliminartarea', args=[tarea.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Tarea a Eliminar')

    def test_eliminar_tarea_post(self):
        """Prueba eliminar una tarea"""
        tarea = Tarea.objects.create(
            titulo='Tarea a Eliminar',
            usuario=self.user,
            proyecto=self.proyecto
        )
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('eliminartarea', args=[tarea.id]))
        self.assertEqual(Tarea.objects.count(), 0)

    def test_actualizar_proyecto_get(self):
        """Verifica formulario de actualizar proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('actualizarproyecto', args=[self.proyecto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Admin Project')

    def test_actualizar_proyecto_post(self):
        """Prueba actualizar un proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('actualizarproyecto', args=[self.proyecto.id]), {
            'nombre': 'Proyecto Actualizado',
            'descripcion': 'Nueva descripción'
        })
        self.proyecto.refresh_from_db()
        self.assertEqual(self.proyecto.nombre, 'Proyecto Actualizado')
        self.assertEqual(self.proyecto.descripcion, 'Nueva descripción')

    def test_eliminar_proyecto_get(self):
        """Verifica página de confirmación eliminar proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('eliminarproyecto', args=[self.proyecto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Admin Project')

    def test_eliminar_proyecto_post(self):
        """Prueba eliminar un proyecto"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('eliminarproyecto', args=[self.proyecto.id]))
        self.assertEqual(Proyecto.objects.count(), 0)

    def test_login_view(self):
        """Prueba la vista de login"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'login')

    def test_login_post(self):
        """Prueba autenticación de usuario"""
        response = self.client.post(reverse('login'), {
            'username': 'tester',
            'password': 'pass123'
        })
        self.assertEqual(response.status_code, 302)  # Redirección exitosa

    def test_index_view(self):
        """Prueba la página de inicio"""
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)

    def test_logout(self):
        """Prueba logout de usuario"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)

    def test_proteccion_rutas_sin_login(self):
        """Verifica que todas las rutas protegidas redirijan al login"""
        rutas_protegidas = [
            'dashboard',
            'agregartarea',
            'dashboardproyectos',
            'crearproyecto'
        ]
        for ruta in rutas_protegidas:
            response = self.client.get(reverse(ruta))
            self.assertEqual(response.status_code, 302)
            self.assertIn('/login/', response.url)

    def test_proteccion_rutas_con_parametros(self):
        """Verifica protección de rutas que requieren parámetros"""
        # Crear tarea y proyecto para pruebas
        tarea = Tarea.objects.create(
            titulo="Tarea Test",
            usuario=self.user,
            proyecto=self.proyecto
        )
        
        rutas_con_parametros = [
            ('actualizartarea', [tarea.id]),
            ('eliminartarea', [tarea.id]),
            ('actualizarproyecto', [self.proyecto.id]),
            ('eliminarproyecto', [self.proyecto.id])
        ]
        
        for ruta, params in rutas_con_parametros:
            response = self.client.get(reverse(ruta, args=params))
            self.assertEqual(response.status_code, 302)
            self.assertIn('/login/', response.url)

    def test_agregartarea_post_sin_proyecto(self):
        """Prueba validación: tarea sin proyecto debe mostrar error"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('agregartarea'), {
            'titulo': 'Tarea sin proyecto',
            'proyecto': ''
        })
        # No se debe crear la tarea
        self.assertEqual(Tarea.objects.count(), 0)

    def test_crear_proyecto_post_sin_nombre(self):
        """Prueba validación: proyecto sin nombre debe mostrar error"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('crearproyecto'), {
            'nombre': '',
            'descripcion': 'Descripción sin nombre'
        })
        # No se debe crear el proyecto
        self.assertEqual(Proyecto.objects.count(), 1)  # Solo el del setUp

    def test_actualizar_tarea_no_existente(self):
        """Prueba actualizar tarea que no existe"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('actualizartarea', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_eliminar_tarea_no_existente(self):
        """Prueba eliminar tarea que no existe"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('eliminartarea', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_actualizar_proyecto_no_existente(self):
        """Prueba actualizar proyecto que no existe"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('actualizarproyecto', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_eliminar_proyecto_no_existente(self):
        """Prueba eliminar proyecto que no existe"""
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('eliminarproyecto', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_login_post_credenciales_invalidas(self):
        """Prueba login con credenciales incorrectas"""
        response = self.client.post(reverse('login'), {
            'username': 'tester',
            'password': 'password_incorrecta'
        })
        self.assertEqual(response.status_code, 200)  # Se queda en login
        self.assertContains(response, 'login')  # Muestra formulario de nuevo

    def test_tarea_con_fecha_limite(self):
        """Prueba crear tarea con fecha límite"""
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('agregartarea'), {
            'titulo': 'Tarea con fecha',
            'proyecto': self.proyecto.id,
            'fechavencimiento': '2026-12-31'
        })
        
        tarea = Tarea.objects.first()
        self.assertEqual(tarea.titulo, 'Tarea con fecha')
        self.assertIsNotNone(tarea.fecha_limite)
        self.assertEqual(str(tarea.fecha_limite), '2026-12-31')

    def test_actualizar_tarea_con_fecha(self):
        """Prueba actualizar tarea incluyendo fecha límite"""
        tarea = Tarea.objects.create(
            titulo='Tarea Original',
            usuario=self.user,
            proyecto=self.proyecto
        )
        
        self.client.login(username='tester', password='pass123')
        response = self.client.post(reverse('actualizartarea', args=[tarea.id]), {
            'titulo': 'Tarea Actualizada',
            'proyecto': self.proyecto.id,
            'fechavencimiento': '2026-06-30',
            'completada': 'true'
        })
        
        tarea.refresh_from_db()
        self.assertEqual(tarea.fecha_limite.strftime('%Y-%m-%d'), '2026-06-30')
        self.assertTrue(tarea.completada)

    def test_usuario_solo_ve_sus_proyectos(self):
        """Verificar que un usuario solo ve sus propios proyectos"""
        # Crear otro usuario y su proyecto
        otro_user = User.objects.create_user(username='otro_usuario', password='pass123')
        proyecto_otro = Proyecto.objects.create(
            nombre="Proyecto de otro",
            usuario=otro_user
        )
        
        # Login como usuario original
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('dashboardproyectos'))
        
        # Debe contener solo su propio proyecto
        self.assertContains(response, "Admin Project")
        self.assertNotContains(response, "Proyecto de otro")

    def test_usuario_solo_ve_sus_tareas(self):
        """Verificar que un usuario solo ve sus propias tareas"""
        # Crear otro usuario y su tarea
        otro_user = User.objects.create_user(username='otro_usuario', password='pass123')
        proyecto_otro = Proyecto.objects.create(
            nombre="Proyecto de otro",
            usuario=otro_user
        )
        tarea_otro = Tarea.objects.create(
            titulo="Tarea de otro",
            usuario=otro_user,
            proyecto=proyecto_otro
        )
        
        # Crear tarea del usuario original
        tarea_propia = Tarea.objects.create(
            titulo="Mi Tarea",
            usuario=self.user,
            proyecto=self.proyecto
        )
        
        # Login como usuario original
        self.client.login(username='tester', password='pass123')
        response = self.client.get(reverse('dashboard'))
        
        # Debe contener solo su propia tarea
        self.assertContains(response, "Mi Tarea")
        self.assertNotContains(response, "Tarea de otro")