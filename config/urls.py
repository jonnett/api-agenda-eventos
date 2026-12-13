from django.contrib import admin
from django.urls import include, path, re_path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from .errores import no_encontrado

urlpatterns = [
    path("admin/", admin.site.urls),
    # URL base del contrato: /api/v1/
    path("api/v1/auth/", include("cuentas.urls")),
    path("api/v1/", include("eventos.urls")),
    # Documentación OpenAPI / Swagger
    path("api/v1/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/v1/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
    # Cualquier otra ruta: 404 en JSON (también con DEBUG=True)
    re_path(r"^.*$", no_encontrado),
]

handler404 = "config.errores.no_encontrado"
handler500 = "config.errores.error_servidor"
