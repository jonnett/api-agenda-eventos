from rest_framework import serializers

from .models import Categoria, Etiqueta, Evento


class CategoriaSerializer(serializers.ModelSerializer):
    # CharField de DRF: obligatorio, no admite "" y recorta espacios de los extremos
    nombre = serializers.CharField(min_length=1, max_length=100)

    class Meta:
        model = Categoria
        fields = ["id", "nombre"]


class EtiquetaSerializer(serializers.ModelSerializer):
    nombre = serializers.CharField(min_length=1, max_length=50)

    class Meta:
        model = Etiqueta
        fields = ["id", "nombre"]


class EventoSerializer(serializers.ModelSerializer):
    # Entrada y salida
    titulo = serializers.CharField(min_length=3, max_length=200)  # trim_whitespace=True por defecto
    descripcion = serializers.CharField(min_length=10)
    lugar = serializers.CharField(min_length=1, max_length=150)
    categoria = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(), allow_null=True, required=False
    )
    etiquetas = serializers.PrimaryKeyRelatedField(
        queryset=Etiqueta.objects.all(), many=True, required=False
    )
    # Solo salida
    categoria_detalle = CategoriaSerializer(source="categoria", read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source="etiquetas", many=True, read_only=True)
    organizador = serializers.CharField(source="organizador.username", read_only=True)

    class Meta:
        model = Evento
        fields = [
            "id",
            "titulo",
            "descripcion",
            "lugar",
            "categoria",
            "categoria_detalle",
            "etiquetas",
            "etiquetas_detalle",
            "organizador",
        ]

    def validate(self, attrs):
        # En POST y PUT los campos opcionales que no vienen toman su valor por defecto
        # (sin categoría y sin etiquetas). En PATCH solo cambia lo enviado.
        if not self.partial:
            attrs.setdefault("categoria", None)
            attrs.setdefault("etiquetas", [])
        return attrs

    def to_representation(self, instance):
        datos = super().to_representation(instance)
        # "etiquetas" y "etiquetas_detalle" salen de la misma lista para asegurar
        # la misma cantidad y el mismo orden
        etiquetas = list(instance.etiquetas.all())
        datos["etiquetas"] = [e.id for e in etiquetas]
        datos["etiquetas_detalle"] = EtiquetaSerializer(etiquetas, many=True).data
        return datos
