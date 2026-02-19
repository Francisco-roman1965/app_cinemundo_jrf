from django.urls import path
from . import views

urlpatterns = [
    # Ruta para el punto 7: Búsqueda por prefijo
    path('snacks/prefijo/', views.snacks_prefijo, name='snacks_prefijo'),

    # Ruta para el punto 10: Actualización dinámica de precios con F expressions
    path('snacks/actualizar-precios/', views.snacks_actualizar_precios, name='snacks_actualizar_precios'),

    # Ruta opcional: Listado de todos los snacks
    path('snacks/', views.snacks_list, name='snacks_list'),
]