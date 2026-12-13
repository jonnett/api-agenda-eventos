from rest_framework.routers import DefaultRouter

from .views import CategoriaViewSet, EtiquetaViewSet, EventoViewSet

router = DefaultRouter(trailing_slash=True)
router.include_root_view = False
router.register("categorias", CategoriaViewSet, basename="categoria")  # K1-K5
router.register("etiquetas", EtiquetaViewSet, basename="etiqueta")     # T1-T2
router.register("eventos", EventoViewSet, basename="evento")           # E1-E6

urlpatterns = router.urls
