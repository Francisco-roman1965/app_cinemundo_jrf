from django.urls import path
from . import views

urlpatterns = [
    path('peliculas/', views.peliculas_list, name='peliculas_list'),                          # Punto 1
    path('peliculas/unica/', views.pelicula_unica, name='pelicula_unica'),                    # Punto 2
    path('peliculas/contiene/', views.peliculas_contiene, name='peliculas_contiene'),         # Punto 3
    path('peliculas/termina/', views.peliculas_termina, name='peliculas_termina'),            # Punto 4
    path('peliculas/actualizar/', views.peliculas_actualizar, name='peliculas_actualizar'),   # Punto 8
]