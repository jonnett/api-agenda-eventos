from django.conf import settings
from django.core.validators import MinLengthValidator
from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        ordering = ["nombre"]
        verbose_name = "categoría"
        verbose_name_plural = "categorías"

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    titulo = models.CharField(max_length=200, validators=[MinLengthValidator(3)])
    descripcion = models.TextField(validators=[MinLengthValidator(10)])
    lugar = models.CharField(max_length=150)
    # PROTECT: una categoría con eventos no se puede borrar (el contrato pide 409)
    categoria = models.ForeignKey(
        Categoria, on_delete=models.PROTECT, null=True, blank=True, related_name="eventos"
    )
    etiquetas = models.ManyToManyField(Etiqueta, blank=True, related_name="eventos")
    # El organizador sale siempre del token, nunca del cliente
    organizador = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="eventos"
    )

    class Meta:
        ordering = ["titulo"]

    def __str__(self):
        return self.titulo
