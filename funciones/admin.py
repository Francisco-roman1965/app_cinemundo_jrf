from django.contrib import admin
from .models import Funcion


# Register your models here.

@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Funcion
    """
    # Columnas a mostrar en la lista
    list_display = ('id', 'pelicula', 'fecha_hora', 'estado', 'precio')

    # Campos por los que se puede buscar
    search_fields = ('pelicula__titulo', 'estado')

    # Filtros laterales
    list_filter = ('estado', 'fecha_hora')

    # Ordenamiento por defecto
    ordering = ('-fecha_hora',)

    # Cantidad de elementos por página
    list_per_page = 25

    # Campos que se pueden editar directamente en la lista
    list_editable = ('estado', 'precio')

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Película', {
            'fields': ('pelicula',)
        }),
        ('Horario', {
            'fields': ('fecha_hora',)
        }),
        ('Estado y Precio', {
            'fields': ('estado', 'precio')
        }),
    )

    # Fecha jerárquica para navegación por fechas
    date_hierarchy = 'fecha_hora'