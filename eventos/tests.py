from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import Categoria, Etiqueta, Evento

User = get_user_model()
CAMPOS_EVENTO = {"id", "titulo", "descripcion", "lugar", "categoria", "categoria_detalle", "etiquetas", "etiquetas_detalle", "organizador"}


class EventosTests(APITestCase):
    def setUp(self):
        self.ana = User.objects.create_user("ana", "ana@mail.cl", "Prueba.Segura.2026")
        self.beto = User.objects.create_user("beto", "beto@mail.cl", "Prueba.Segura.2026")
        self.musica = Categoria.objects.create(nombre="Música")
        self.gratis = Etiqueta.objects.create(nombre="Gratis")
        self.evento = Evento.objects.create(titulo="Festival de jazz", descripcion="Tarde de jazz con bandas", lugar="Parque", categoria=self.musica, organizador=self.ana)
        self.evento.etiquetas.set([self.gratis])

    def como(self, usuario):
        self.client.force_authenticate(usuario)

    # --- lectura
    def test_categorias_es_arreglo_ordenado(self):
        Categoria.objects.create(nombre="Arte")
        r = self.client.get("/api/v1/categorias/")
        self.assertEqual(r.status_code, 200)
        self.assertIsInstance(r.data, list)
        self.assertEqual([c["nombre"] for c in r.data], ["Arte", "Música"])

    def test_listado_paginado_con_sobre(self):
        r = self.client.get("/api/v1/eventos/")
        self.assertEqual(set(r.data), {"count", "next", "previous", "results"})
        self.assertEqual(set(r.data["results"][0]), CAMPOS_EVENTO)

    def test_pagina_inexistente_404(self):
        self.assertEqual(self.client.get("/api/v1/eventos/?page=99").status_code, 404)

    def test_evento_sin_categoria_ni_etiquetas(self):
        e = Evento.objects.create(titulo="Simple", descripcion="Descripción simple", lugar="Plaza", organizador=self.ana)
        r = self.client.get(f"/api/v1/eventos/{e.id}/")
        self.assertIsNone(r.data["categoria"])
        self.assertIsNone(r.data["categoria_detalle"])
        self.assertEqual(r.data["etiquetas"], [])
        self.assertEqual(r.data["etiquetas_detalle"], [])

    # --- escritura
    def test_crear_sin_token_401(self):
        r = self.client.post("/api/v1/eventos/", {"titulo": "Nuevo", "descripcion": "Descripción larga", "lugar": "Plaza"}, format="json")
        self.assertEqual(r.status_code, 401)

    def test_organizador_sale_del_token(self):
        self.como(self.ana)
        r = self.client.post("/api/v1/eventos/", {"titulo": "Nuevo", "descripcion": "Descripción larga", "lugar": "Plaza", "organizador": "otro"}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["organizador"], "ana")

    def test_validacion_por_campo(self):
        self.como(self.ana)
        r = self.client.post("/api/v1/eventos/", {"titulo": "  ab  ", "descripcion": "corta"}, format="json")
        self.assertEqual(r.status_code, 400)
        for campo in ["titulo", "descripcion", "lugar"]:
            self.assertIn(campo, r.data)

    def test_otro_usuario_recibe_403(self):
        self.como(self.beto)
        r = self.client.patch(f"/api/v1/eventos/{self.evento.id}/", {"lugar": "Otro"}, format="json")
        self.assertEqual(r.status_code, 403)

    def test_put_reemplaza_etiquetas(self):
        otra = Etiqueta.objects.create(nombre="Familiar")
        self.como(self.ana)
        r = self.client.put(f"/api/v1/eventos/{self.evento.id}/", {"titulo": "Festival", "descripcion": "Descripción nueva", "lugar": "Parque", "etiquetas": [otra.id]}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["etiquetas"], [otra.id])

    def test_borrar_categoria_con_eventos_409(self):
        self.como(self.ana)
        r = self.client.delete(f"/api/v1/categorias/{self.musica.id}/")
        self.assertEqual(r.status_code, 409)
        self.assertTrue(Categoria.objects.filter(id=self.musica.id).exists())

    def test_borrar_evento_204(self):
        self.como(self.ana)
        r = self.client.delete(f"/api/v1/eventos/{self.evento.id}/")
        self.assertEqual(r.status_code, 204)
        self.assertEqual(self.client.get(f"/api/v1/eventos/{self.evento.id}/").status_code, 404)
