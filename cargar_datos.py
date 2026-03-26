"""
Script para cargar datos de prueba en el sistema FarmaciaPOS.
Ejecutar: python3 manage.py shell < cargar_datos.py
"""
import os
import sys
import django
from datetime import date, timedelta
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmacia_pos.settings')
django.setup()

from inventario.models import Laboratorio, PrincipioActivo, CatalogoLaboratorio, Producto
from ventas.models import Venta, DetalleVenta
from django.utils import timezone

print("=== Cargando datos de prueba para FarmaciaPOS ===\n")

# ============================================
# LABORATORIOS
# ============================================
laboratorios_data = [
    {"nombre": "Bayer", "direccion": "Av. Insurgentes Sur 1234, CDMX", "telefono": "55-1234-5678"},
    {"nombre": "Pfizer", "direccion": "Blvd. Manuel Ávila Camacho 36, CDMX", "telefono": "55-2345-6789"},
    {"nombre": "Roche", "direccion": "Av. Paseo de la Reforma 255, CDMX", "telefono": "55-3456-7890"},
    {"nombre": "Novartis", "direccion": "Calz. de Tlalpan 1000, CDMX", "telefono": "55-4567-8901"},
    {"nombre": "Sanofi", "direccion": "Av. Universidad 1738, CDMX", "telefono": "55-5678-9012"},
    {"nombre": "GlaxoSmithKline", "direccion": "Av. Revolución 1425, CDMX", "telefono": "55-6789-0123"},
    {"nombre": "Genomma Lab", "direccion": "Av. Insurgentes Sur 1685, CDMX", "telefono": "55-7890-1234"},
    {"nombre": "Laboratorios Sophia", "direccion": "Av. Américas 1600, Guadalajara", "telefono": "33-1234-5678"},
    {"nombre": "Armstrong", "direccion": "Calz. México-Xochimilco 5020, CDMX", "telefono": "55-8901-2345"},
    {"nombre": "Medix", "direccion": "Av. Ejército Nacional 453, CDMX", "telefono": "55-9012-3456"},
]

laboratorios = {}
for data in laboratorios_data:
    lab, created = Laboratorio.objects.get_or_create(nombre=data["nombre"], defaults=data)
    laboratorios[data["nombre"]] = lab
    print(f"  {'Creado' if created else 'Existe'}: Laboratorio {lab.nombre}")

print(f"\nTotal laboratorios: {Laboratorio.objects.count()}\n")

# ============================================
# PRINCIPIOS ACTIVOS
# ============================================
principios_data = [
    {"nombre": "Paracetamol", "descripcion": "Analgésico y antipirético de uso común"},
    {"nombre": "Ibuprofeno", "descripcion": "Antiinflamatorio no esteroideo (AINE)"},
    {"nombre": "Amoxicilina", "descripcion": "Antibiótico de amplio espectro, familia penicilinas"},
    {"nombre": "Omeprazol", "descripcion": "Inhibidor de bomba de protones para acidez gástrica"},
    {"nombre": "Metformina", "descripcion": "Antidiabético oral para diabetes tipo 2"},
    {"nombre": "Losartán", "descripcion": "Antagonista de receptores de angiotensina II para hipertensión"},
    {"nombre": "Atorvastatina", "descripcion": "Estatina para reducir colesterol"},
    {"nombre": "Diclofenaco", "descripcion": "Antiinflamatorio no esteroideo (AINE)"},
    {"nombre": "Ciprofloxacino", "descripcion": "Antibiótico fluoroquinolona de amplio espectro"},
    {"nombre": "Loratadina", "descripcion": "Antihistamínico para alergias"},
    {"nombre": "Ranitidina", "descripcion": "Antagonista H2 para úlcera gástrica"},
    {"nombre": "Naproxeno", "descripcion": "Antiinflamatorio no esteroideo (AINE)"},
    {"nombre": "Aspirina (Ácido Acetilsalicílico)", "descripcion": "Analgésico, antipirético y antiinflamatorio"},
    {"nombre": "Cetirizina", "descripcion": "Antihistamínico de segunda generación"},
    {"nombre": "Clonazepam", "descripcion": "Benzodiazepina ansiolítica y anticonvulsivante"},
]

principios = {}
for data in principios_data:
    pa, created = PrincipioActivo.objects.get_or_create(nombre=data["nombre"], defaults=data)
    principios[data["nombre"]] = pa
    print(f"  {'Creado' if created else 'Existe'}: P.A. {pa.nombre}")

print(f"\nTotal principios activos: {PrincipioActivo.objects.count()}\n")

# ============================================
# CATÁLOGO DE LABORATORIOS
# ============================================
catalogo_data = [
    ("Bayer", "Aspirina (Ácido Acetilsalicílico)", 15.00, 35.00),
    ("Bayer", "Ciprofloxacino", 45.00, 89.00),
    ("Pfizer", "Ibuprofeno", 20.00, 45.00),
    ("Pfizer", "Atorvastatina", 80.00, 165.00),
    ("Roche", "Omeprazol", 25.00, 55.00),
    ("Roche", "Diclofenaco", 18.00, 42.00),
    ("Novartis", "Losartán", 35.00, 75.00),
    ("Novartis", "Metformina", 30.00, 65.00),
    ("Sanofi", "Loratadina", 22.00, 48.00),
    ("Sanofi", "Paracetamol", 10.00, 28.00),
    ("GlaxoSmithKline", "Amoxicilina", 40.00, 85.00),
    ("GlaxoSmithKline", "Cetirizina", 25.00, 52.00),
    ("Genomma Lab", "Paracetamol", 8.00, 22.00),
    ("Genomma Lab", "Naproxeno", 15.00, 38.00),
    ("Laboratorios Sophia", "Diclofenaco", 16.00, 40.00),
    ("Armstrong", "Ranitidina", 20.00, 45.00),
    ("Armstrong", "Omeprazol", 22.00, 50.00),
    ("Medix", "Clonazepam", 55.00, 120.00),
    ("Medix", "Ibuprofeno", 18.00, 40.00),
]

for lab_nombre, pa_nombre, costo, precio in catalogo_data:
    cat, created = CatalogoLaboratorio.objects.get_or_create(
        laboratorio=laboratorios[lab_nombre],
        principio_activo=principios[pa_nombre],
        defaults={'costo': Decimal(str(costo)), 'precio_venta': Decimal(str(precio))}
    )
    print(f"  {'Creado' if created else 'Existe'}: {lab_nombre} - {pa_nombre} (${costo} / ${precio})")

print(f"\nTotal catálogo: {CatalogoLaboratorio.objects.count()}\n")

# ============================================
# PRODUCTOS (con diferentes fechas de caducidad)
# ============================================
hoy = date.today()

productos_data = [
    # Productos vigentes (caducidad lejana)
    ("7501001164003", "Aspirina 500mg Caja 40 Tab", "Bayer", "Aspirina (Ácido Acetilsalicílico)", "Caja con 40 tabletas de 500mg", hoy + timedelta(days=365), "L2024A01", 50, 15.00, 35.00),
    ("7501001164010", "Ciprofloxacino 500mg Caja 12 Tab", "Bayer", "Ciprofloxacino", "Caja con 12 tabletas de 500mg", hoy + timedelta(days=300), "L2024B02", 30, 45.00, 89.00),
    ("7501298201011", "Advil 400mg Caja 20 Cap", "Pfizer", "Ibuprofeno", "Caja con 20 cápsulas de 400mg", hoy + timedelta(days=400), "L2024C03", 60, 20.00, 45.00),
    ("7501298201028", "Lipitor 20mg Caja 30 Tab", "Pfizer", "Atorvastatina", "Caja con 30 tabletas de 20mg", hoy + timedelta(days=350), "L2024D04", 25, 80.00, 165.00),
    ("7501003311001", "Omeprazol 20mg Caja 14 Cap", "Roche", "Omeprazol", "Caja con 14 cápsulas de 20mg", hoy + timedelta(days=280), "L2024E05", 40, 25.00, 55.00),
    ("7501003311018", "Voltarén 100mg Caja 20 Tab", "Roche", "Diclofenaco", "Caja con 20 tabletas de 100mg", hoy + timedelta(days=320), "L2024F06", 35, 18.00, 42.00),
    ("7501082260014", "Cozaar 50mg Caja 30 Tab", "Novartis", "Losartán", "Caja con 30 tabletas de 50mg", hoy + timedelta(days=450), "L2024G07", 20, 35.00, 75.00),
    ("7501082260021", "Glucophage 850mg Caja 30 Tab", "Novartis", "Metformina", "Caja con 30 tabletas de 850mg", hoy + timedelta(days=380), "L2024H08", 45, 30.00, 65.00),
    ("7501070600013", "Clarityne 10mg Caja 10 Tab", "Sanofi", "Loratadina", "Caja con 10 tabletas de 10mg", hoy + timedelta(days=250), "L2024I09", 55, 22.00, 48.00),

    # Productos próximos a vencer (30-90 días)
    ("7501070600020", "Tempra 500mg Caja 20 Tab", "Sanofi", "Paracetamol", "Caja con 20 tabletas de 500mg", hoy + timedelta(days=60), "L2023J10", 80, 10.00, 28.00),
    ("7501050600017", "Amoxil 500mg Caja 12 Cap", "GlaxoSmithKline", "Amoxicilina", "Caja con 12 cápsulas de 500mg", hoy + timedelta(days=45), "L2023K11", 25, 40.00, 85.00),
    ("7501050600024", "Zyrtec 10mg Caja 20 Tab", "GlaxoSmithKline", "Cetirizina", "Caja con 20 tabletas de 10mg", hoy + timedelta(days=75), "L2023L12", 30, 25.00, 52.00),
    ("7501125100013", "Tempra Forte 1g Caja 10 Tab", "Genomma Lab", "Paracetamol", "Caja con 10 tabletas de 1g", hoy + timedelta(days=50), "L2023M13", 100, 8.00, 22.00),

    # Productos críticos (menos de 30 días)
    ("7501125100020", "Flanax 550mg Caja 10 Tab", "Genomma Lab", "Naproxeno", "Caja con 10 tabletas de 550mg", hoy + timedelta(days=15), "L2023N14", 40, 15.00, 38.00),
    ("7501300400016", "Voltarén Gel 50g", "Laboratorios Sophia", "Diclofenaco", "Tubo con 50g de gel", hoy + timedelta(days=20), "L2023O15", 15, 16.00, 40.00),
    ("7501400200019", "Ranisen 150mg Caja 20 Tab", "Armstrong", "Ranitidina", "Caja con 20 tabletas de 150mg", hoy + timedelta(days=10), "L2023P16", 20, 20.00, 45.00),

    # Productos vencidos
    ("7501400200026", "Omeprazol Genérico 20mg Caja 14", "Armstrong", "Omeprazol", "Caja con 14 cápsulas de 20mg", hoy - timedelta(days=15), "L2023Q17", 10, 22.00, 50.00),

    # Más productos vigentes
    ("7501500300012", "Rivotril 2mg Caja 30 Tab", "Medix", "Clonazepam", "Caja con 30 tabletas de 2mg", hoy + timedelta(days=500), "L2024R18", 15, 55.00, 120.00),
    ("7501500300029", "Motrin 600mg Caja 10 Tab", "Medix", "Ibuprofeno", "Caja con 10 tabletas de 600mg", hoy + timedelta(days=200), "L2024S19", 70, 18.00, 40.00),

    # Productos con stock bajo
    ("7501001164027", "Aspirina Protect 100mg Caja 28", "Bayer", "Aspirina (Ácido Acetilsalicílico)", "Caja con 28 tabletas de 100mg", hoy + timedelta(days=180), "L2024T20", 3, 18.00, 42.00),
]

for codigo, nombre, lab_nombre, pa_nombre, presentacion, caducidad, lote, stock, costo, precio in productos_data:
    prod, created = Producto.objects.get_or_create(
        codigo_barras=codigo,
        defaults={
            'nombre': nombre,
            'laboratorio': laboratorios[lab_nombre],
            'principio_activo': principios[pa_nombre],
            'presentacion': presentacion,
            'fecha_caducidad': caducidad,
            'lote': lote,
            'stock': stock,
            'costo': Decimal(str(costo)),
            'precio_venta': Decimal(str(precio)),
        }
    )
    estado = "VENCIDO" if caducidad < hoy else f"{(caducidad - hoy).days}d"
    print(f"  {'Creado' if created else 'Existe'}: {nombre} | Stock: {stock} | Caduca: {estado}")

print(f"\nTotal productos: {Producto.objects.count()}\n")

# ============================================
# VENTAS DE PRUEBA
# ============================================
print("=== Creando ventas de prueba ===\n")

# Ventas de días anteriores del mes
from django.utils import timezone as tz
import random

ventas_prueba = [
    (hoy - timedelta(days=5), [("7501001164003", 2), ("7501298201011", 1)]),
    (hoy - timedelta(days=4), [("7501003311001", 3), ("7501070600013", 2), ("7501082260021", 1)]),
    (hoy - timedelta(days=3), [("7501298201028", 1), ("7501500300029", 2)]),
    (hoy - timedelta(days=2), [("7501001164010", 1), ("7501050600017", 2), ("7501125100013", 3)]),
    (hoy - timedelta(days=1), [("7501082260014", 1), ("7501003311018", 2), ("7501070600020", 4)]),
    (hoy, [("7501298201011", 1), ("7501003311001", 2)]),
]

for i, (fecha_venta, items) in enumerate(ventas_prueba):
    folio = f"V{fecha_venta.strftime('%Y%m%d')}{i+1:04d}"
    venta, created = Venta.objects.get_or_create(
        folio=folio,
        defaults={'total': 0}
    )
    if created:
        # Ajustar fecha
        Venta.objects.filter(pk=venta.pk).update(
            fecha=tz.make_aware(
                tz.datetime(fecha_venta.year, fecha_venta.month, fecha_venta.day, 10+i, 30, 0)
            )
        )

        total = Decimal('0')
        for codigo, cantidad in items:
            try:
                producto = Producto.objects.get(codigo_barras=codigo)
                subtotal = producto.precio_venta * cantidad
                DetalleVenta.objects.create(
                    venta=venta,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=producto.precio_venta,
                    subtotal=subtotal
                )
                total += subtotal
                print(f"  Venta {folio}: {producto.nombre} x{cantidad} = ${subtotal}")
            except Producto.DoesNotExist:
                print(f"  WARN: Producto {codigo} no encontrado")

        venta.total = total
        venta.save()
        print(f"  >> Venta {folio} total: ${total}\n")

print(f"\nTotal ventas: {Venta.objects.count()}")
print("\n=== Datos de prueba cargados exitosamente ===")
