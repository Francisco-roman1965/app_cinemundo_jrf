from django.contrib import admin
from .models import Entrada


# Register your models here.

@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Entrada
    """
    # Columnas a mostrar en la lista
    list_display = ('codigo', 'funcion', 'asiento', 'vendido', 'fecha_venta')

    # Campos por los que se puede buscar
    search_fields = ('codigo', 'asiento', 'funcion__pelicula__titulo')

    # Filtros laterales
    list_filter = ('vendido', 'funcion__fecha_hora')

    # Ordenamiento por defecto
    ordering = ('-funcion__fecha_hora', 'asiento')

    # Cantidad de elementos por página
    list_per_page = 25

    # Campos que se pueden editar directamente en la lista
    list_editable = ('vendido',)

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información de la Entrada', {
            'fields': ('codigo', 'funcion', 'asiento')
        }),
        ('Estado de Venta', {
            'fields': ('vendido', 'fecha_venta')
        }),
    )

    # Campos de solo lectura
    readonly_fields = ('fecha_venta',)

    # Acciones personalizadas
    actions = ['marcar_como_vendido', 'marcar_como_disponible']

    def marcar_como_vendido(self, request, queryset):
        """Acción para marcar entradas como vendidas"""
        from django.utils import timezone
        queryset.update(vendido=True, fecha_venta=timezone.now())

    marcar_como_vendido.short_description = "Marcar entradas seleccionadas como VENDIDAS"

    def marcar_como_disponible(self, request, queryset):
        """Acción para marcar entradas como disponibles"""
        queryset.update(vendido=False, fecha_venta=None)

    marcar_como_disponible.short_description = "Marcar entradas seleccionadas como DISPONIBLES"