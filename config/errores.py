"""Manejo de errores en JSON.

El contrato pide que todas las respuestas, incluidos los errores, sean JSON:
- 400: una clave por campo con su lista de mensajes (lo hace DRF por defecto).
- 401, 403, 404, 409: solo la clave "detail" con un mensaje de texto.
"""
from django.db.models import ProtectedError
from django.http import JsonResponse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


def manejador_excepciones(exc, context):
    # Borrar algo protegido (on_delete=PROTECT) choca con el estado de los datos: 409
    if isinstance(exc, ProtectedError):
        return Response(
            {"detail": "No se puede eliminar porque tiene registros asociados."},
            status=status.HTTP_409_CONFLICT,
        )

    respuesta = exception_handler(exc, context)
    if respuesta is None:
        return None  # error no controlado: lo atiende handler500

    # Para los códigos distintos de 400 se deja exactamente {"detail": "..."}.
    # (simplejwt agrega "code" y "messages" en los 401; aquí se quitan)
    if respuesta.status_code != status.HTTP_400_BAD_REQUEST:
        datos = respuesta.data
        detalle = datos.get("detail") if isinstance(datos, dict) else datos
        if isinstance(detalle, list):
            detalle = " ".join(str(d) for d in detalle)
        respuesta.data = {"detail": str(detalle)}
    return respuesta


def no_encontrado(request, exception=None, *args, **kwargs):
    """404 en JSON para rutas que no existen (en vez de la página HTML de Django)."""
    return JsonResponse({"detail": "No encontrado."}, status=404)


def error_servidor(request, *args, **kwargs):
    """500 en JSON."""
    return JsonResponse({"detail": "Error interno del servidor."}, status=500)
