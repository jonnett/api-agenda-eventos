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
