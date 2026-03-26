from django.db import models
from django.utils import timezone


class Laboratorio(models.Model):
    """Catálogo de laboratorios farmacéuticos."""
    nombre = models.CharField(max_length=200, unique=True, verbose_name="Nombre del Laboratorio")
    direccion = models.TextField(blank=True, null=True, verbose_name="Dirección")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Laboratorio"
        verbose_name_plural = "Laboratorios"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class PrincipioActivo(models.Model):
    """Catálogo de principios activos de medicamentos."""
    nombre = models.CharField(max_length=200, verbose_name="Principio Activo")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")

    class Meta:
        verbose_name = "Principio Activo"
        verbose_name_plural = "Principios Activos"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class CatalogoLaboratorio(models.Model):
    """Relación entre laboratorio, principio activo y costo."""
    laboratorio = models.ForeignKey(
        Laboratorio, on_delete=models.CASCADE,
        related_name='catalogo', verbose_name="Laboratorio"
    )
    principio_activo = models.ForeignKey(
        PrincipioActivo, on_delete=models.CASCADE,
        related_name='catalogo', verbose_name="Principio Activo"
    )
    costo = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Costo"
    )
    precio_venta = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Precio de Venta"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Catálogo de Laboratorio"
        verbose_name_plural = "Catálogo de Laboratorios"
        ordering = ['laboratorio', 'principio_activo']
        unique_together = ['laboratorio', 'principio_activo']

    def __str__(self):
        return f"{self.laboratorio.nombre} - {self.principio_activo.nombre}"

    @property
    def margen(self):
        if self.costo and self.costo > 0:
            return ((self.precio_venta - self.costo) / self.costo) * 100
        return 0


class Producto(models.Model):
    """Producto/medicamento en inventario."""
    codigo_barras = models.CharField(
        max_length=50, unique=True, verbose_name="Código de Barras"
    )
    nombre = models.CharField(max_length=300, verbose_name="Nombre del Producto")
    laboratorio = models.ForeignKey(
        Laboratorio, on_delete=models.CASCADE,
        related_name='productos', verbose_name="Laboratorio"
    )
    principio_activo = models.ForeignKey(
        PrincipioActivo, on_delete=models.CASCADE,
        related_name='productos', verbose_name="Principio Activo"
    )
    presentacion = models.CharField(
        max_length=200, blank=True, null=True, verbose_name="Presentación"
    )
    fecha_caducidad = models.DateField(verbose_name="Fecha de Caducidad")
    lote = models.CharField(max_length=100, blank=True, null=True, verbose_name="Lote")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    costo = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Costo"
    )
    precio_venta = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, verbose_name="Precio de Venta"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última Actualización")

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['fecha_caducidad', 'nombre']

    def __str__(self):
        return f"{self.nombre} ({self.codigo_barras})"

    @property
    def esta_vencido(self):
        return self.fecha_caducidad < timezone.now().date()

    @property
    def dias_para_vencer(self):
        delta = self.fecha_caducidad - timezone.now().date()
        return delta.days

    @property
    def proximo_a_vencer(self):
        """Producto próximo a vencer si quedan 90 días o menos."""
        return 0 < self.dias_para_vencer <= 90

    @property
    def estado_caducidad(self):
        dias = self.dias_para_vencer
        if dias < 0:
            return 'vencido'
        elif dias <= 30:
            return 'critico'
        elif dias <= 90:
            return 'proximo'
        else:
            return 'vigente'
