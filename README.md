# API Agenda de Eventos

API RestFul hecha con Django REST Framework para la aplicación web "Agenda de Eventos" (Evaluación Sumativa 4, Programación Back End TI3041, INACAP). La aplicación web no se modifica: la API cumple el contrato de endpoints que entregó el docente.

URL base: `http://127.0.0.1:8000/api/v1/`

## Cómo levantarla (Windows)

Requiere Python 3.10 o superior.

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py poblar
python manage.py runserver
```

`poblar` carga categorías, etiquetas, 8 eventos y dos usuarios de prueba: `ana` y `beto`, con contraseña `Eventos.2026`. Se puede ejecutar más de una vez sin duplicar datos.

Para entrar al panel de administración (`/admin/`) hay que crear un superusuario con `python manage.py createsuperuser`.

## Probarla con la aplicación web

1. Con la API encendida, en la carpeta del front: `npm install`, copiar `env.local.example` como `.env.local` y ejecutar `npm run dev`.
2. Abrir `http://localhost:3000/diagnostico` y pulsar "Ejecutar verificación".

Por consola, desde la carpeta del front: `npm run verificar -- http://127.0.0.1:8000/api/v1`

Pruebas propias (APITestCase): `python manage.py test`

Documentación Swagger: `http://127.0.0.1:8000/api/v1/docs/`

## Endpoints

| Id | Método | Ruta | Acceso |
|---|---|---|---|
| A1 | POST | `/auth/register/` | Público |
| A2 | POST | `/auth/token/` | Público |
| A3 | POST | `/auth/token/refresh/` | Público |
| A4 | GET | `/auth/profile/` | Token |
| K1, K2 | GET, POST | `/categorias/` | Público / Token |
| K3, K4, K4b, K5 | GET, PUT, PATCH, DELETE | `/categorias/{id}/` | Público / Token |
| T1, T2 | GET, POST | `/etiquetas/` | Público / Token |
| E1, E2 | GET, POST | `/eventos/` | Público / Token |
| E3, E4, E5, E6 | GET, PUT, PATCH, DELETE | `/eventos/{id}/` | Público / Token + organizador |

Parámetros del listado de eventos: `page`, `page_size` (6 por defecto, máximo 50), `search`, `ordering` (`titulo`, `-titulo`, `id`, `-id`), `categoria` y `mios=1`.

## Estructura

```
config/        configuración del proyecto (settings, urls, manejo de errores en JSON)
cuentas/       registro, perfil y rutas de JWT
eventos/       modelos Categoria, Etiqueta y Evento; serializers, vistas, permisos y paginación
  management/commands/poblar.py   datos de ejemplo
```

Dónde está cada regla del contrato:

- JSON en todas las respuestas: `REST_FRAMEWORK` en `config/settings.py` y `config/errores.py` (incluye el 404 de rutas que no existen).
- CORS para `localhost:3000` y `127.0.0.1:3000`: `CORS_ALLOWED_ORIGINS` en `config/settings.py`.
- Duración de los tokens (30 minutos y 1 día): `SIMPLE_JWT` en `config/settings.py`.
- Validaciones del registro: `cuentas/serializers.py`.
- Formato del evento y validaciones: `eventos/serializers.py`.
- Búsqueda, orden, filtros `categoria` y `mios`: `EventoViewSet` en `eventos/views.py`.
- Solo el organizador edita o elimina (403): `eventos/permissions.py`.
- Categoría con eventos no se elimina (409): `CategoriaViewSet.destroy` en `eventos/views.py`.
- Orden 401 → 404 → 403 → 400: lo da el ciclo de DRF. Primero revisa `IsAuthenticatedOrReadOnly`, después `get_object()` busca el evento, luego el permiso de objeto y al final el serializer valida los datos.
