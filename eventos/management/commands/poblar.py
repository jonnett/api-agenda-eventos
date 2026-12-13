"""Carga datos de ejemplo: python manage.py poblar

Crea dos usuarios (ana y beto, contraseña Eventos.2026), categorías, etiquetas y eventos.
Se puede ejecutar varias veces: no duplica lo que ya existe.
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from eventos.models import Categoria, Etiqueta, Evento

User = get_user_model()
CLAVE = "Eventos.2026"


class Command(BaseCommand):
    help = "Carga datos de ejemplo para la Agenda de Eventos"

    def handle(self, *args, **options):
        usuarios = {}
        for nombre in ["ana", "beto"]:
            u, creado = User.objects.get_or_create(username=nombre, defaults={"email": f"{nombre}@mail.cl"})
            if creado:
                u.set_password(CLAVE)
                u.save()
            usuarios[nombre] = u

        cats = {n: Categoria.objects.get_or_create(nombre=n)[0] for n in ["Feria", "Música", "Taller", "Charla"]}
        tags = {n: Etiqueta.objects.get_or_create(nombre=n)[0] for n in ["Gratis", "Al aire libre", "Familiar", "Con inscripción"]}

        eventos = [
            ("Festival de jazz", "Tarde de jazz con bandas locales", "Parque Central", "Música", ["Gratis", "Al aire libre"], "beto"),
            ("Feria de emprendedores", "Productos locales, comida y artesanía de la comuna", "Plaza de Armas", "Feria", ["Gratis", "Familiar"], "ana"),
            ("Taller de huerto urbano", "Aprende a armar tu huerto en espacios pequeños", "Centro Comunitario", "Taller", ["Con inscripción"], "ana"),
            ("Charla de reciclaje", "Cómo separar residuos en casa y dónde llevarlos", "Biblioteca Municipal", "Charla", ["Gratis"], "beto"),
            ("Concierto coral", "Coros de la región presentan su repertorio de invierno", "Teatro Municipal", "Música", [], "ana"),
            ("Encuentro de lectura", "Conversación abierta sobre libros del mes", "Café Literario", None, [], "beto"),
            ("Taller de fotografía", "Fotografía con el celular para principiantes", "Sala Multiuso", "Taller", ["Con inscripción"], "beto"),
            ("Feria del libro usado", "Intercambio y venta de libros de segunda mano", "Paseo Peatonal", "Feria", ["Al aire libre", "Familiar"], "ana"),
        ]
        creados = 0
        for titulo, desc, lugar, cat, etiquetas, org in eventos:
            ev, creado = Evento.objects.get_or_create(
                titulo=titulo,
                defaults={"descripcion": desc, "lugar": lugar, "categoria": cats.get(cat), "organizador": usuarios[org]},
            )
            if creado:
                ev.etiquetas.set([tags[t] for t in etiquetas])
                creados += 1

        self.stdout.write(self.style.SUCCESS(
            f"Listo: {creados} eventos nuevos. Usuarios de prueba: ana y beto (contraseña {CLAVE})."
        ))
