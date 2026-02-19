from django.shortcuts import render
from .models import Funcion


# Create your views here.

# ============================================
# PUNTO 5: Ordenamiento mixto (2 campos)
# URL: /funciones/orden-mixto/
# Template: cine/funciones_orden_mixto.html
# ============================================
def funciones_orden_mixto(request):
    """
    Vista que obtiene todas las funciones y las ordena por:
    1. estado ascendente (disponible, agotada, cancelada, etc.)
    2. fecha_hora descendente (más recientes primero)
    """
    # ORM: Ordenar funciones por estado ascendente y fecha_hora descendente
    funciones = Funcion.objects.all().order_by('estado', '-fecha_hora')

    # También podríamos filtrar solo funciones disponibles si se requiere
    # funciones = Funcion.objects.filter(estado='disponible').order_by('estado', '-fecha_hora')

    # Contar funciones por estado para estadísticas
    total_funciones = funciones.count()
    disponibles = funciones.filter(estado='disponible').count()
    agotadas = funciones.filter(estado='agotada').count()
    canceladas = funciones.filter(estado='cancelada').count()
    proximamente = funciones.filter(estado='proximamente').count()

    context = {
        'funciones': funciones,
        'total_funciones': total_funciones,
        'disponibles': disponibles,
        'agotadas': agotadas,
        'canceladas': canceladas,
        'proximamente': proximamente,
        'titulo': 'Funciones Ordenadas por Estado y Fecha'
    }

    return render(request, 'funciones/funciones_orden_mixto.html', context)


# Vistas adicionales útiles (opcionales, no requeridas en el examen)

def funciones_por_pelicula(request, pelicula_id):
    """
    Vista opcional: Muestra las funciones de una película específica
    """
    from peliculas.models import Pelicula

    pelicula = Pelicula.objects.get(id=pelicula_id)
    funciones = Funcion.objects.filter(
        pelicula=pelicula
    ).order_by('fecha_hora')

    context = {
        'pelicula': pelicula,
        'funciones': funciones,
        'titulo': f'Funciones de {pelicula.titulo}'
    }
    return render(request, 'funciones/funciones_por_pelicula.html', context)


def funciones_disponibles(request):
    """
    Vista opcional: Muestra solo funciones disponibles
    """
    funciones = Funcion.objects.filter(
        estado='disponible'
    ).order_by('fecha_hora')

    context = {
        'funciones': funciones,
        'titulo': 'Funciones Disponibles'
    }
    return render(request, 'funciones/funciones_disponibles.html', context)
