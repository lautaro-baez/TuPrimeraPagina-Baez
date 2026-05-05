from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name="Inicio"),
    path('nuevo-autor/', views.form_autor, name="AutorForm"),
    path('buscar/', views.buscar_articulo, name="Buscar"),
    path('resultados/', views.resultados_busqueda, name="ResultadosBusqueda"),
]