from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import RegistroSerializer, UsuarioSerializer


class RegistroView(generics.CreateAPIView):
    """A1: POST /auth/register/ -> 201 con id, username y email."""

    serializer_class = RegistroSerializer
    permission_classes = [AllowAny]
    authentication_classes = []  # un token viejo o malo no debe impedir registrarse


class PerfilView(generics.RetrieveAPIView):
    """A4: GET /auth/profile/ -> datos del dueño del token (sin id en la ruta)."""

    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
