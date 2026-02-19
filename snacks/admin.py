from django.contrib import admin
from .models import Snack


# Register your models here.

@admin.register(Snack)
class SnackAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Snack
    """
    # Columnas a mostrar en la lista
    list_display = ('id', 'producto', 'cantidad', 'precio_unitario', 'entrada', 'fecha_registro')

    # Campos por los que se puede buscar
    search_fields = ('producto', 'entrada__codigo')

    # Filtros laterales
    list_filter = ('fecha_registro',)

    # Ordenamiento por defecto
    ordering = ('producto',)

    # Cantidad de elementos por página
    list_per_page = 25

    # Campos que se pueden editar directamente en la lista
    list_editable = ('cantidad', 'precio_unitario')

    # Organización de campos en el formulario de edición
    fieldsets = (
        ('Información del Producto', {
            'fields': ('producto', 'cantidad', 'precio_unitario')
        }),
        ('Asociación', {
            'fields': ('entrada',),
            'classes': ('collapse',)  # Colapsado por defecto
        }),
    )

    # Campos de solo lectura
    readonly_fields = ('fecha_registro',)

    # Acciones personalizadas
    actions = ['aplicar_descuento_2_soles']

    def aplicar_descuento_2_soles(self, request, queryset):
        """Acción para aplicar descuento de 2 soles a snacks seleccionados"""
        from django.db.models import F
        cantidad = queryset.update(precio_unitario=F('precio_unitario') - 2)
        self.message_user(request, f"Se aplicó descuento de S/2 a {cantidad} snacks")

    aplicar_descuento_2_soles.short_description = "Aplicar descuento de S/2 a snacks seleccionados"