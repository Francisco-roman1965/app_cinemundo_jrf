from django.urls import path
from . import views

urlpatterns = [
    # Ruta para el punto 6: Slicing de entradas
    path('entradas/rango/', views.entradas_rango, name='entradas_rango'),

    # Ruta para el punto 9: Eliminar entrada por ID
    path('entradas/<int:id>/eliminar/', views.entrada_eliminar, name='entrada_eliminar'),

    # Ruta opcional: Listado de todas las entradas (útil para probar la eliminación)
    path('entradas/', views.entradas_list, name='entradas_list'),
]