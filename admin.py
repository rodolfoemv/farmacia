from django.contrib import admin
from .models import Laboratorio, PrincipioActivo, CatalogoLaboratorio, Producto


@admin.register(Laboratorio)
class LaboratorioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'telefono', 'activo', 'fecha_registro']
    search_fields = ['nombre']
    list_filter = ['activo']


@admin.register(PrincipioActivo)
class PrincipioActivoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'descripcion']
    search_fields = ['nombre']


@admin.register(CatalogoLaboratorio)
class CatalogoLaboratorioAdmin(admin.ModelAdmin):
    list_display = ['laboratorio', 'principio_activo', 'costo', 'precio_venta', 'activo']
    search_fields = ['laboratorio__nombre', 'principio_activo__nombre']
    list_filter = ['laboratorio', 'activo']


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['codigo_barras', 'nombre', 'laboratorio', 'principio_activo',
                    'fecha_caducidad', 'stock', 'precio_venta', 'activo']
    search_fields = ['codigo_barras', 'nombre', 'principio_activo__nombre']
    list_filter = ['laboratorio', 'activo']
