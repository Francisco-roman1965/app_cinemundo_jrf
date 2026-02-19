from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Pelicula


# Create your views here.

# ============================================
# PUNTO 1: Listado completo de películas
# URL: /peliculas/
# Template: cine/peliculas_list.html
# ============================================
def peliculas_list(request):
    """
    Vista que obtiene todas las películas y las muestra en una lista.
    """
    # ORM: Obtener todas las películas
    peliculas = Pelicula.objects.all()

    context = {
        'peliculas': peliculas,
        'titulo': 'Listado Completo de Películas'
    }
    return render(request, 'peliculas/peliculas_list.html', context)


# ============================================
# PUNTO 2: Obtener UNA película por datos exactos (get)
# URL: /peliculas/unica/
# Template: cine/pelicula_unica.html
# ============================================
def pelicula_unica(request):
    """
    Vista que busca UNA película por título y clasificación exactos.
    Maneja el caso cuando no existe.
    """
    # Obtener parámetros GET
    titulo = request.GET.get('titulo', '')
    clasificacion = request.GET.get('clasificacion', '')

    pelicula = None
    error = None

    # Solo buscar si se proporcionaron ambos parámetros
    if titulo and clasificacion:
        try:
            # ORM: get con título y clasificación exactos
            pelicula = Pelicula.objects.get(
                titulo__iexact=titulo.strip(),  # iexact para ignorar mayúsculas/minúsculas
                clasificacion__iexact=clasificacion.strip()
            )
        except Pelicula.DoesNotExist:
            error = f"No se encontró ninguna película con título '{titulo}' y clasificación '{clasificacion}'"
        except Pelicula.MultipleObjectsReturned:
            # Por si acaso hay duplicados (aunque no debería)
            pelicula = Pelicula.objects.filter(
                titulo__iexact=titulo.strip(),
                clasificacion__iexact=clasificacion.strip()
            ).first()
            error = "Se encontraron múltiples películas. Mostrando la primera."

    context = {
        'pelicula': pelicula,
        'error': error,
        'titulo': 'Búsqueda de Película por Datos Exactos',
        'titulo_buscado': titulo,
        'clasificacion_buscada': clasificacion
    }
    return render(request, 'peliculas/pelicula_unica.html', context)


# ============================================
# PUNTO 3: Búsqueda por parte del título (contains)
# URL: /peliculas/contiene/
# Template: cine/peliculas_contiene.html
# ============================================
def peliculas_contiene(request):
    """
    Vista que busca películas que contengan un texto en su título.
    """
    # Obtener parámetro GET
    texto = request.GET.get('q', '')

    peliculas = []

    # Solo buscar si hay texto
    if texto:
        # ORM: filtrar por parte del título (contains, ignorando mayúsculas)
        peliculas = Pelicula.objects.filter(
            titulo__icontains=texto.strip()
        ).order_by('titulo')

    context = {
        'peliculas': peliculas,
        'texto_buscado': texto,
        'titulo': 'Búsqueda por Palabra en Título'
    }
    return render(request, 'peliculas/peliculas_contiene.html', context)


# ============================================
# PUNTO 4: Filtro por últimos caracteres del título (endswith)
# URL: /peliculas/termina/
# Template: cine/peliculas_termina.html
# ============================================
def peliculas_termina(request):
    """
    Vista que busca películas cuyo título termina con un texto específico.
    """
    # Obtener parámetro GET
    texto = request.GET.get('texto', '')

    peliculas = []

    # Solo buscar si hay texto
    if texto:
        # ORM: filtrar por últimos caracteres (endswith, ignorando mayúsculas)
        peliculas = Pelicula.objects.filter(
            titulo__iendswith=texto.strip()
        ).order_by('titulo')

    context = {
        'peliculas': peliculas,
        'texto_buscado': texto,
        'titulo': 'Búsqueda por Final del Título'
    }
    return render(request, 'peliculas/peliculas_termina.html', context)


# ============================================
# PUNTO 8: Actualización masiva con update() por prefijo (startswith)
# URL: /peliculas/actualizar/
# Template: cine/peliculas_actualizar.html
# ============================================
def peliculas_actualizar(request):
    """
    Vista que actualiza masivamente la clasificación de películas
    filtradas por prefijo del género.
    """
    # Obtener parámetro GET
    nueva_clasificacion = request.GET.get('nueva_clasificacion', '')

    # Prefijo fijo para el filtro (como indica el enunciado)
    pref = "Acc"  # Puedes cambiar esto según necesites

    peliculas_actualizadas = []
    cantidad_actualizada = 0
    mensaje = ""

    # Solo actualizar si se proporcionó nueva clasificación
    if nueva_clasificacion:
        # ORM 1: Filtrar por prefijo y actualizar masivamente
        cantidad_actualizada = Pelicula.objects.filter(
            genero__startswith=pref
        ).update(
            clasificacion=nueva_clasificacion.strip().upper()
        )

        # ORM 2: Consultar las películas actualizadas para mostrarlas
        peliculas_actualizadas = Pelicula.objects.filter(
            genero__startswith=pref
        ).order_by('titulo')

        if cantidad_actualizada > 0:
            mensaje = f"Se actualizaron {cantidad_actualizada} películas del género que comienza con '{pref}' a clasificación '{nueva_clasificacion}'"
        else:
            mensaje = f"No se encontraron películas con género que comience con '{pref}'"

    context = {
        'peliculas': peliculas_actualizadas,
        'cantidad': cantidad_actualizada,
        'mensaje': mensaje,
        'prefijo': pref,
        'nueva_clasificacion': nueva_clasificacion,
        'titulo': 'Actualización Masiva de Películas'
    }
    return render(request, 'peliculas/peliculas_actualizar.html', context)
