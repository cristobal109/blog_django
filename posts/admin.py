from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Configuración del modelo Post dentro del panel /admin/."""

    # Columnas que se ven en el listado de posts
    list_display = ("titulo", "autor", "estado", "fecha_creacion")
    # Filtros en la barra lateral
    list_filter = ("estado", "fecha_creacion")
    # Buscador por título, contenido y autor
    search_fields = ("titulo", "contenido", "autor")
    # Permite cambiar el estado directamente desde el listado
    list_editable = ("estado",)
    # Orden por defecto: los más nuevos primero
    ordering = ("-fecha_creacion",)
