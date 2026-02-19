from django.urls import path
from . import views

urlpatterns = [
    # Ruta principal para el punto 5
    path('funciones/orden-mixto/', views.funciones_orden_mixto, name='funciones_orden_mixto'),

    # Rutas opcionales (comentadas si no se usan)
    # path('funciones/pelicula/<int:pelicula_id>/', views.funciones_por_pelicula, name='funciones_por_pelicula'),
    # path('funciones/disponibles/', views.funciones_disponibles, name='funciones_disponibles'),
]