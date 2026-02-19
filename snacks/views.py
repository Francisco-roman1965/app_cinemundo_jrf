from django.shortcuts import render
from django.db.models import F, Q, Avg  # ← CORREGIDO: Agregado Avg
from .models import Snack


# Create your views here.

# ============================================
# PUNTO 7: Filtrar por prefijo (startswith) para snacks
# URL: /snacks/prefijo/
# Template: cine/snacks_prefijo.html
# ============================================
def snacks_prefijo(request):
    """
    Vista que busca snacks cuyo producto comienza con un texto específico.
    Ejemplo: "Co" para "Combo", "Ca" para "Canchita", "Ga" para "Gaseosa"
    """
    # Obtener parámetro GET
    texto = request.GET.get('texto', '')

    snacks = []

    # Solo buscar si hay texto
    if texto:
        # ORM: filtrar por letras iniciales del producto (startswith, ignorando mayúsculas)
        snacks = Snack.objects.filter(
            producto__istartswith=texto.strip()
        ).order_by('producto')

    # Estadísticas para mostrar
    total_snacks = Snack.objects.count()

    context = {
        'snacks': snacks,
        'texto_buscado': texto,
        'total_snacks': total_snacks,
        'cantidad_resultados': len(snacks),
        'titulo': 'Búsqueda de Snacks por Prefijo'
    }

    return render(request, 'snacks/snacks_prefijo.html', context)


# ============================================
# PUNTO 10: Actualización dinámica de precios de snacks con F expressions
# URL: /snacks/actualizar-precios/
# Template: cine/snacks_actualizar_precios.html
# ============================================
def snacks_actualizar_precios(request):
    """
    Vista que aplica un descuento a snacks con precio mayor o igual a un mínimo.
    Usa F expressions para actualizar directamente en la base de datos.
    """
    # Variables según el enunciado
    min_precio = 10  # Precio mínimo para aplicar el filtro (mayor o igual a 10 soles)
    descuento = 2  # Monto que se restará al precio unitario (descuento de 2 soles)

    mensaje = ""
    snacks_actualizados = []
    cantidad_actualizada = 0

    # Verificar si se debe aplicar el descuento (por GET o siempre al cargar)
    aplicar = request.GET.get('aplicar', 'false') == 'true'

    if aplicar:
        # PASO 1: Filtrar snacks con precio_unitario >= min_precio
        snacks_filtrados = Snack.objects.filter(precio_unitario__gte=min_precio)

        # Guardar IDs para consulta posterior
        ids_actualizados = list(snacks_filtrados.values_list('id', flat=True))

        # PASO 2: Actualizar usando F expressions (restar descuento)
        cantidad_actualizada = snacks_filtrados.update(
            precio_unitario=F('precio_unitario') - descuento
        )

        # PASO 3: Volver a consultar los snacks afectados
        snacks_actualizados = Snack.objects.filter(id__in=ids_actualizados)

        if cantidad_actualizada > 0:
            mensaje = f"✅ Se aplicó descuento de S/{descuento} a {cantidad_actualizada} snacks con precio >= S/{min_precio}"
        else:
            mensaje = f"⚠️ No se encontraron snacks con precio >= S/{min_precio}"
    else:
        # Si no se aplica descuento, mostrar los snacks que cumplirían la condición
        snacks_actualizados = Snack.objects.filter(precio_unitario__gte=min_precio)
        cantidad_actualizada = snacks_actualizados.count()
        mensaje = f"📊 Hay {cantidad_actualizada} snacks con precio >= S/{min_precio}. Haz clic en 'Aplicar Descuento' para restar S/{descuento}."

    # Estadísticas generales - CORREGIDO: usando Avg en lugar de models.Avg
    total_snacks = Snack.objects.count()
    precio_promedio = Snack.objects.aggregate(promedio=Avg('precio_unitario'))['promedio']

    context = {
        'snacks': snacks_actualizados,
        'cantidad_actualizada': cantidad_actualizada,
        'mensaje': mensaje,
        'min_precio': min_precio,
        'descuento': descuento,
        'total_snacks': total_snacks,
        'precio_promedio': round(precio_promedio, 2) if precio_promedio else 0,
        'aplicado': aplicar,
        'titulo': 'Actualización Dinámica de Precios de Snacks'
    }

    return render(request, 'snacks/snacks_actualizar_precios.html', context)


# ============================================
# VISTA ADICIONAL: Listado de todos los snacks
# ============================================
def snacks_list(request):
    """
    Vista opcional: Lista todos los snacks
    """
    snacks = Snack.objects.all().order_by('producto')

    # Calcular precio total del inventario
    total_inventario = sum(snack.precio_total for snack in snacks)

    context = {
        'snacks': snacks,
        'total_snacks': snacks.count(),
        'total_inventario': total_inventario,
        'titulo': 'Listado de Snacks'
    }
    return render(request, 'snacks/snacks_list.html', context)