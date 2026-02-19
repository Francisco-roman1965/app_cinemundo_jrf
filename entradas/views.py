from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Entrada


# Create your views here.

# ============================================
# PUNTO 6: Slicing: mostrar solo un rango de entradas
# URL: /entradas/rango/
# Template: cine/entradas_rango.html
# ============================================
def entradas_rango(request):
    """
    Vista que obtiene todas las entradas y muestra solo
    un rango específico (índices 4 al 6, es decir [4:7])
    """
    # ORM: Obtener todas las entradas ordenadas (para tener consistencia)
    todas_entradas = Entrada.objects.all().order_by('id')

    # Slicing: mostrar solo del índice 4 al 6 (posiciones 5, 6 y 7 en lenguaje humano)
    # [4:7] significa: desde el índice 4 (incluido) hasta el 7 (excluido)
    entradas_rango = todas_entradas[4:7]

    # Contar total para mostrar información
    total_entradas = todas_entradas.count()

    # Verificar si hay suficientes entradas para mostrar el rango
    rango_valido = total_entradas >= 7

    context = {
        'entradas': entradas_rango,
        'total_entradas': total_entradas,
        'rango_valido': rango_valido,
        'inicio_rango': 5,  # Para mostrar al usuario (índice 4 + 1)
        'fin_rango': min(7, total_entradas),  # Ajustar si no hay suficientes
        'titulo': 'Entradas (Mostrando índices 5 a 7)'
    }

    return render(request, 'entradas/entradas_rango.html', context)


# ============================================
# PUNTO 9: Eliminar una entrada por ID (get + delete + manejo de error)
# URL: /entradas/<id>/eliminar/
# Template: cine/entrada_eliminar.html
# ============================================
def entrada_eliminar(request, id):
    """
    Vista que elimina una entrada por su ID.
    Maneja el caso de éxito y error.
    """
    context = {
        'titulo': 'Eliminar Entrada',
        'id_buscado': id
    }

    try:
        # Intentar obtener la entrada por ID
        entrada = Entrada.objects.get(id=id)

        # Guardar información antes de eliminar
        codigo_eliminado = entrada.codigo
        pelicula_titulo = entrada.funcion.pelicula.titulo if entrada.funcion else "N/A"
        asiento = entrada.asiento

        # Ejecutar eliminación
        entrada.delete()

        # Mensaje de éxito
        context['exito'] = True
        context['mensaje'] = f"Entrada eliminada correctamente"
        context['detalle'] = {
            'codigo': codigo_eliminado,
            'pelicula': pelicula_titulo,
            'asiento': asiento
        }

    except Entrada.DoesNotExist:
        # Manejar el caso cuando no existe la entrada
        context['exito'] = False
        context['mensaje'] = f"No existe una entrada con ID {id} en la base de datos"
        context['detalle'] = None

    except Exception as e:
        # Manejar cualquier otro error inesperado
        context['exito'] = False
        context['mensaje'] = f"Error inesperado al eliminar: {str(e)}"
        context['detalle'] = None

    return render(request, 'entradas/entrada_eliminar.html', context)


# ============================================
# VISTA ADICIONAL: Listado de todas las entradas (útil para navegación)
# ============================================
def entradas_list(request):
    """
    Vista opcional: Lista todas las entradas (para poder navegar a la eliminación)
    """
    entradas = Entrada.objects.all().order_by('-id')  # Más recientes primero

    context = {
        'entradas': entradas,
        'titulo': 'Listado de Entradas'
    }
    return render(request, 'entradas/entradas_list.html', context)