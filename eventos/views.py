from django.db.models.functions import Lower
from rest_framework import filters, mixins, status, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Categoria, Etiqueta, Evento
from .pagination import PaginacionEventos
from .permissions import EsOrganizadorOSoloLectura
from .serializers import CategoriaSerializer, EtiquetaSerializer, EventoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    """K1-K5: listar, crear, ver, modificar (PUT/PATCH) y eliminar categorías."""

    serializer_class = CategoriaSerializer
    pagination_class = None  # arreglo simple en la raíz
    # Orden alfabético de la A a la Z sin importar mayúsculas
    queryset = Categoria.objects.order_by(Lower("nombre"), "id")

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()  # 404 si no existe
        if categoria.eventos.exists():
            return Response(
                {"detail": "La categoría tiene eventos asociados y no se puede eliminar."},
                status=status.HTTP_409_CONFLICT,
            )
        categoria.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class EtiquetaViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    """T1-T2: listar y crear etiquetas. No hay rutas para una etiqueta individual."""

    serializer_class = EtiquetaSerializer
    pagination_class = None
    queryset = Etiqueta.objects.order_by(Lower("nombre"), "id")


class EventoViewSet(viewsets.ModelViewSet):
    """E1-E6: listado paginado con búsqueda, orden y filtros; detalle; crear, modificar y eliminar."""

    serializer_class = EventoSerializer
    pagination_class = PaginacionEventos
    # Orden de las verificaciones: 401 (IsAuthenticatedOrReadOnly) -> 404 (get_object)
    # -> 403 (permiso de objeto) -> 400 (serializer)
    permission_classes = [IsAuthenticatedOrReadOnly, EsOrganizadorOSoloLectura]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["titulo", "descripcion", "lugar"]  # icontains: no distingue mayúsculas
    ordering_fields = ["titulo", "id"]
    ordering = ["titulo", "id"]  # por defecto, título ascendente

    def get_queryset(self):
        qs = Evento.objects.select_related("categoria", "organizador").prefetch_related("etiquetas")
        if self.action != "list":
            return qs

        params = self.request.query_params
        # ?categoria=<id>; un valor no numérico se ignora
        categoria = params.get("categoria", "")
        if categoria.isdigit():
            qs = qs.filter(categoria_id=int(categoria))
        # ?mios=1 con token: solo los eventos del usuario; sin token se ignora
        if params.get("mios") == "1" and self.request.user.is_authenticated:
            qs = qs.filter(organizador=self.request.user)
        return qs

    def perform_create(self, serializer):
        # El organizador sale del token; si el cliente lo envía, se ignora
        serializer.save(organizador=self.request.user)
