from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [
    # Productos
    path('productos/', views.producto_lista, name='producto_lista'),
    path('productos/crear/', views.producto_crear, name='producto_crear'),
    path('productos/<int:pk>/editar/', views.producto_editar, name='producto_editar'),
    path('productos/<int:pk>/eliminar/', views.producto_eliminar, name='producto_eliminar'),
    path('api/buscar-codigo/', views.buscar_codigo_barras, name='buscar_codigo_barras'),

    # Laboratorios
    path('laboratorios/', views.laboratorio_lista, name='laboratorio_lista'),
    path('laboratorios/crear/', views.laboratorio_crear, name='laboratorio_crear'),
    path('laboratorios/<int:pk>/editar/', views.laboratorio_editar, name='laboratorio_editar'),
    path('laboratorios/<int:pk>/eliminar/', views.laboratorio_eliminar, name='laboratorio_eliminar'),

    # Principios Activos
    path('principios-activos/', views.principio_activo_lista, name='principio_activo_lista'),
    path('principios-activos/crear/', views.principio_activo_crear, name='principio_activo_crear'),
    path('principios-activos/<int:pk>/editar/', views.principio_activo_editar, name='principio_activo_editar'),

    # Catálogo de Laboratorios
    path('catalogo/', views.catalogo_lista, name='catalogo_lista'),
    path('catalogo/crear/', views.catalogo_crear, name='catalogo_crear'),
    path('catalogo/<int:pk>/editar/', views.catalogo_editar, name='catalogo_editar'),
    path('catalogo/<int:pk>/eliminar/', views.catalogo_eliminar, name='catalogo_eliminar'),
]
