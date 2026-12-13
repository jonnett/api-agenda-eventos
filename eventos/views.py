from django.db.models.functions import Lower
from rest_framework import mixins, status, viewsets
from rest_framework.response import Response

from .models import Categoria, Etiqueta
from .serializers import CategoriaSerializer, EtiquetaSerializer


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
