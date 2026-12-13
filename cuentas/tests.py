from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()
CLAVE = "Prueba.Segura.2026"


class AutenticacionTests(APITestCase):
    def test_registro_devuelve_201_sin_contrasenas(self):
        r = self.client.post("/api/v1/auth/register/", {"username": "ana", "email": "ana@mail.cl", "password": CLAVE, "password2": CLAVE}, format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        self.assertEqual(set(r.data), {"id", "username", "email"})
        # la contraseña se guarda cifrada
        self.assertNotEqual(User.objects.get(username="ana").password, CLAVE)

    def test_registro_password2_distinta_400(self):
        r = self.client.post("/api/v1/auth/register/", {"username": "ana", "password": CLAVE, "password2": "otra.Clave.99"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("password2", r.data)

    def test_registro_password_debil_400(self):
        r = self.client.post("/api/v1/auth/register/", {"username": "ana", "password": "123", "password2": "123"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("password", r.data)

    def test_login_refresh_y_perfil(self):
        User.objects.create_user("ana", "ana@mail.cl", CLAVE)
        r = self.client.post("/api/v1/auth/token/", {"username": "ana", "password": CLAVE}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(set(r.data), {"access", "refresh"})

        n = self.client.post("/api/v1/auth/token/refresh/", {"refresh": r.data["refresh"]}, format="json")
        self.assertEqual(n.status_code, 200)
        self.assertEqual(set(n.data), {"access"})

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {n.data['access']}")
        p = self.client.get("/api/v1/auth/profile/")
        self.assertEqual(p.status_code, 200)
        self.assertEqual(p.data["username"], "ana")

    def test_login_incorrecto_401(self):
        r = self.client.post("/api/v1/auth/token/", {"username": "nadie", "password": "x"}, format="json")
        self.assertEqual(r.status_code, 401)
        self.assertIn("detail", r.data)

    def test_perfil_sin_token_401(self):
        r = self.client.get("/api/v1/auth/profile/")
        self.assertEqual(r.status_code, 401)
        self.assertEqual(list(r.json()), ["detail"])
