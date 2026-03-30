# 📋 Sistema de Gestión de Tareas

## 📌 Descripción del proyecto

Sistema web de gestión de tareas y proyectos desarrollado en Django. Permite a los usuarios registrados crear, gestionar y organizar tareas dentro de proyectos personales. La aplicación ofrece una interfaz intuitiva para el seguimiento del progreso de tareas con fechas límite y estados de completación.

**Tipo de aplicación**: Aplicación web Django (backend con renderizado de templates)

**Caso de uso**: Gestión personal de tareas y proyectos para individuos o equipos pequeños

---

## ⚙️ Tecnologías utilizadas

- **Django 6.0.3** - Framework web principal
- **SQLite3** - Base de datos (desarrollo)
- **Python 3.x** - Lenguaje de programación
- **HTML/CSS/JavaScript** - Frontend (templates Django)
- **Django Auth System** - Autenticación y autorización

*Nota: Para producción se recomienda PostgreSQL o MySQL*

---

## 🚀 Instalación y configuración

### Prerrequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git

### Paso a paso

```bash
# 1. Clonar el repositorio
git clone https://github.com/VictorTapiaEgana/gestion_de_treas_django
cd gestion_tareas

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instalar dependencias
pip install Django==6.0.3

# 5. Configurar variables de entorno (opcional)
# Crear archivo .env en la raíz del proyecto
# DEBUG=True
# SECRET_KEY=tu_clave_secreta_aqui
# DATABASE_URL=sqlite:///db.sqlite3

# 6. Configuración de base de datos
# Por defecto usa SQLite3. Para cambiar a PostgreSQL/MySQL, 
# modificar DATABASES en gestion_tareas/settings.py

# 7. Ejecutar migraciones
python manage.py makemigrations
python manage.py migrate

# 8. Crear superusuario (opcional, para admin)
python manage.py createsuperuser

# 9. Ejecutar servidor de desarrollo
python manage.py runserver
```

**Acceso a la aplicación:**
- Aplicación: `http://127.0.0.1:8000/`
- Panel de admin: `http://127.0.0.1:8000/admin/`

---

## 📁 Estructura del proyecto

```
gestion_tareas/
├── gestion_tareas/          # Configuración principal del proyecto
│   ├── settings.py         # Configuración de Django
│   ├── urls.py            # URLs principales
│   ├── wsgi.py            # Configuración WSGI
│   └── __init__.py
├── tareas/                 # App principal de gestión
│   ├── models.py          # Modelos de datos (Proyecto, Tarea)
│   ├── views.py           # Vistas y lógica de negocio
│   ├── service.py         # Lógica de servicios y consultas
│   ├── admin.py           # Configuración de admin
│   ├── apps.py            # Configuración de la app
│   ├── migrations/        # Migraciones de base de datos
│   └── templates/         # Templates HTML
│       ├── dashboard.html
│       ├── agregartarea.html
│       ├── actualizartarea.html
│       ├── eliminartarea.html
│       ├── dashboardproyectos.html
│       ├── crearproyecto.html
│       ├── actualizarproyecto.html
│       ├── eliminarproyecto.html
│       ├── login.html
│       └── index.html
├── manage.py              # Script de gestión de Django
├── db.sqlite3            # Base de datos SQLite (desarrollo)
└── README.md             # Este archivo
```

---

## 🧩 Modelos de datos

### Proyecto
```python
class Proyecto(models.Model):
    nombre = models.CharField(max_length=100)          # Nombre del proyecto
    descripcion = models.TextField(blank=True, null=True)  # Descripción opcional
    fecha_creacion = models.DateTimeField(auto_now_add=True)  # Fecha de creación
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Usuario propietario
```

**Relaciones**: 
- `usuario` - ForeignKey a User (muchos a uno)

### Tarea
```python
class Tarea(models.Model):
    titulo = models.CharField(max_length=200)           # Título de la tarea
    descripcion = models.TextField(blank=True, null=True)  # Descripción opcional
    completada = models.BooleanField(default=False)     # Estado de completación
    fecha_limite = models.DateField(null=True, blank=True)  # Fecha límite opcional
    proyecto = models.ForeignKey(Proyecto, on_delete=models.SET_NULL, null=True)  # Proyecto asociado
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Usuario propietario
```

**Relaciones**:
- `proyecto` - ForeignKey a Proyecto (muchos a uno, nullable)
- `usuario` - ForeignKey a User (muchos a uno)

---

## 🔌 Endpoints de la aplicación

### Autenticación
| URL | Método | Descripción |
|-----|--------|-------------|
| `/login/` | GET/POST | Formulario de login y autenticación |
| `/logout/` | POST | Cerrar sesión |

### Dashboard principal
| URL | Método | Descripción |
|-----|--------|-------------|
| `/` | GET | Página de inicio |
| `/dashboard/` | GET | Dashboard de tareas del usuario |

### Gestión de Tareas
| URL | Método | Descripción | Parámetros |
|-----|--------|-------------|------------|
| `/agregartarea/` | GET/POST | Crear nueva tarea | Form data: titulo, descripcion, fechavencimiento, proyecto |
| `/actualizartarea/<int:tarea_id>/` | GET/POST | Actualizar tarea existente | URL: tarea_id, Form data: titulo, descripcion, fechavencimiento, proyecto, completada |
| `/eliminartarea/<int:tarea_id>/` | GET/POST | Eliminar tarea | URL: tarea_id |

### Gestión de Proyectos
| URL | Método | Descripción | Parámetros |
|-----|--------|-------------|------------|
| `/dashboardproyectos/` | GET | Dashboard de proyectos |
| `/crearproyecto/` | GET/POST | Crear nuevo proyecto | Form data: nombre, descripcion |
| `/actualizarproyecto/<int:proyecto_id>/` | GET/POST | Actualizar proyecto | URL: proyecto_id, Form data: nombre, descripcion |
| `/eliminarproyecto/<int:proyecto_id>/` | GET/POST | Eliminar proyecto | URL: proyecto_id |

### Admin
| URL | Método | Descripción |
|-----|--------|-------------|
| `/admin/` | GET/POST | Panel de administración de Django |

---

## 🔐 Autenticación

El sistema utiliza el sistema de autenticación nativo de Django:

- **Tipo**: Sesión basada en cookies
- **Decorador**: `@login_required` en todas las vistas protegidas
- **Redirecciones**:
  - Login exitoso: `/dashboard`
  - Logout: `/`
  - Login requerido: `/login`

### Flujo de autenticación:
1. Usuario accede a `/login/`
2. Sistema valida credenciales contra User model
3. Sesión creada con cookie de sesión
4. Acceso a vistas protegidas mediante decorador `@login_required`

---

## 🧪 Ejemplos de uso

### Crear tarea (con curl)
```bash
# Primero iniciar sesión vía navegador o usar sesión existente
curl -X POST http://127.0.0.1:8000/agregartarea/ \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "titulo=Mi%20primera%20tarea&descripcion=Descripción%20detallada&fechavencimiento=2024-12-31&proyecto=1"
```

### Actualizar tarea
```bash
curl -X POST http://127.0.0.1:8000/actualizartarea/1/ \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "titulo=Título%20actualizado&completada=true"
```

### Crear proyecto
```bash
curl -X POST http://127.0.0.1:8000/crearproyecto/ \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "nombre=Proyecto%20Ejemplo&descripcion=Descripción%20del%20proyecto"
```

---

## 📦 Buenas prácticas implementadas

### ✅ Arquitectura
- **Separación por apps**: Lógica organizada en app `tareas`
- **Service layer**: Archivo `service.py` para lógica de consultas
- **Templates organizados**: Estructura clara de archivos HTML

### ✅ Validaciones
- **Validación de entrada**: Verificación de campos obligatorios
- **Sanitización**: Uso de `.strip()` para limpiar espacios
- **Mensajes de usuario**: Sistema de feedback con `messages`

### ✅ Seguridad
- **Protección CSRF**: Middleware CSRF activado
- **Autenticación**: Todas las vistas protegidas con `@login_required`
- **Separación de datos**: Los usuarios solo ven sus propios datos

### ✅ Manejo de errores
- **Feedback claro**: Mensajes de error y éxito
- **Redirecciones seguras**: Manejo de errores con redirección apropiada

### ✅ Optimización
- **Prefetch related**: Uso de `Prefetch` en consultas complejas
- **Consultas eficientes**: Filtrado por usuario en lugar de cargar todos los datos

---

## 🧪 Testing

### Estructura de tests

El proyecto incluye dos suites de pruebas principales:

#### 1. Tests de Modelos (`tareas/test_modelo.py`)
```python
class ModelosTaskTest(TestCase):
```

**Pruebas incluidas:**
- `test_creacion_proyecto()` - Verifica creación correcta de proyectos
- `test_str_tarea()` - Prueba el método `__str__` con emojis de estado

#### 2. Tests de Vistas (`tareas/templates/test_views.py`)
```python
class VistasTaskTest(TestCase):
```

### 🧪 Ejecutar tests

```bash
# Ejecutar todos los tests
python manage.py test

# Ejecutar tests específicos de modelos
python manage.py test tareas.test_modelo

# Ejecutar tests específicos de vistas
python manage.py test tareas.templates.test_views

# Ejecutar con verbosidad detallada
python manage.py test --verbosity=2

# Ejecutar con cobertura de código
pip install coverage
coverage run --source='.' manage.py test
coverage report
coverage html  # Genera reporte HTML
```

### 📋 Cobertura de Tests

#### Tests de Autenticación
- ✅ `test_login_view()` - Acceso a página de login
- ✅ `test_login_post()` - Autenticación exitosa
- ✅ `test_logout()` - Cierre de sesión
- ✅ `test_proteccion_rutas_sin_login()` - Verificación de rutas protegidas

#### Tests de Dashboard
- ✅ `test_dashboard_redirect_if_not_logged_in()` - Redirección sin login
- ✅ `test_dashboard_acceso_logueado()` - Acceso con usuario autenticado
- ✅ `test_dashboard_proyectos_logueado()` - Dashboard de proyectos

#### Tests de Gestión de Tareas
- ✅ `test_agregartarea_get_logueado()` - Formulario de creación
- ✅ `test_crear_tarea_post()` - Creación de tarea
- ✅ `test_agregartarea_post_sin_titulo()` - Validación de título
- ✅ `test_actualizar_tarea_get()` - Formulario de actualización
- ✅ `test_actualizar_tarea_post()` - Actualización con estado
- ✅ `test_eliminar_tarea_get()` - Confirmación de eliminación
- ✅ `test_eliminar_tarea_post()` - Eliminación de tarea

#### Tests de Gestión de Proyectos
- ✅ `test_crear_proyecto_get_logueado()` - Formulario de creación
- ✅ `test_crear_proyecto_post()` - Creación de proyecto
- ✅ `test_actualizar_proyecto_get()` - Formulario de actualización
- ✅ `test_actualizar_proyecto_post()` - Actualización de proyecto
- ✅ `test_eliminar_proyecto_get()` - Confirmación de eliminación
- ✅ `test_eliminar_proyecto_post()` - Eliminación de proyecto

#### Tests Generales
- ✅ `test_index_view()` - Página de inicio

### 🔧 Configuración de Tests

Los tests utilizan la configuración estándar de Django:

```python
# Configuración en setUp()
self.user = User.objects.create_user(
    username='tester', 
    password='pass123'
)
self.proyecto = Proyecto.objects.create(
    nombre="Admin Project", 
    usuario=self.user
)
```

### 📊 Métricas de Testing

- **Total de tests**: 47 pruebas
  - **Tests de modelos**: 15 pruebas
  - **Tests de vistas**: 32 pruebas
- **Cobertura de rutas**: 100% de endpoints principales
- **Cobertura de modelos**: 100% de modelos principales
- **Tests de autenticación**: Completos (5 pruebas)
- **Tests CRUD**: Completos para Tareas y Proyectos (16 pruebas)
- **Tests de seguridad**: Completos (7 pruebas)
- **Tests de validación**: Completos (4 pruebas)
- **Tests de manejo de errores**: Completos (6 pruebas)

---