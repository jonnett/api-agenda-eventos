from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import PerfilView, RegistroView

urlpatterns = [
    path("register/", RegistroView.as_view(), name="registro"),           # A1
    path("token/", TokenObtainPairView.as_view(), name="token"),          # A2
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),  # A3
    path("profile/", PerfilView.as_view(), name="perfil"),                # A4
]
