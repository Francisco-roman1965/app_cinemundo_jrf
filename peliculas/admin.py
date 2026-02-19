from django.contrib import admin
from .models import Pelicula


# Register your models here.

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Pelicula
    """
    # Columnas a mostrar en la lista
    list_display = ('id', 'titulo', 'genero', 'clasificacion', 'duracion_min')

    # Campos por los que se puede buscar
    search_fields = ('titulo', 'genero', 'clasificacion')

    # Filtros laterales
    list_filter = ('genero', 'clasificacion')

    # Ordenamiento por defecto
    ordering = ('titulo',)

    # Cantidad de elementos por página
    list_per_page = 25

    # Campos que se pueden editar directamente en la lista
    list_editable = ('clasificacion',)

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información Básica', {
            'fields': ('titulo', 'genero')
        }),
        ('Detalles', {
            'fields': ('clasificacion', 'duracion_min')
        }),
    )