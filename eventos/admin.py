from django.contrib import admin

from .models import Categoria, Etiqueta, Evento


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["id", "nombre"]
    search_fields = ["nombre"]


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ["id", "nombre"]
    search_fields = ["nombre"]


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ["id", "titulo", "lugar", "categoria", "organizador"]
    list_filter = ["categoria"]
    search_fields = ["titulo", "descripcion", "lugar"]
    filter_horizontal = ["etiquetas"]
