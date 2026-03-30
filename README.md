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
git clone <URL_DEL_REPOSITORIO>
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

## 🧑‍💻 Autor / notas finales

**Desarrollado como proyecto educativo/demostración de Django**

### Consideraciones para producción:
1. **Base de datos**: Migrar de SQLite a PostgreSQL/MySQL
2. **Variables de entorno**: Externalizar `SECRET_KEY` y configuración sensible
3. **Archivos estáticos**: Configurar serving para producción
4. **HTTPS**: Implementar SSL/TLS
5. **Logging**: Configurar sistema de logs
6. **Testing**: Completar suite de pruebas unitarias

### Mejoras futuras sugeridas:
- Implementar API REST con Django REST Framework
- Agregar sistema de notificaciones
- Implementar roles y permisos avanzados
- Agregar funcionalidad de equipos y colaboración
- Integración con calendarios externos

---

**Versión**: 1.0.0  
**Licencia**: MIT (o especificar según corresponda)
