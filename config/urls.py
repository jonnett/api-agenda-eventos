from django.contrib import admin
from django.urls import include, path, re_path

from .errores import no_encontrado

urlpatterns = [
    path("admin/", admin.site.urls),
    # URL base del contrato: /api/v1/
    path("api/v1/auth/", include("cuentas.urls")),
    path("api/v1/", include("eventos.urls")),
    # Cualquier otra ruta: 404 en JSON (también con DEBUG=True)
    re_path(r"^.*$", no_encontrado),
]

handler404 = "config.errores.no_encontrado"
handler500 = "config.errores.error_servidor"
