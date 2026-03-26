# FarmaciaPOS - Documento de Entrega del Sistema

## Sistema de Punto de Venta para Farmacia

**Tecnologías:** Django 5.2 + PostgreSQL 14 + Bootstrap 5 + Chart.js

---

## Acceso al Sistema

| Recurso | URL |
|---|---|
| **Sistema Principal** | http://localhost:8000 |
| **Tablero de Control** | http://localhost:8000/dashboard/ |
| **Punto de Venta** | http://localhost:8000/ventas/ |
| **Inventario de Productos** | http://localhost:8000/inventario/productos/ |
| **Captura de Producto** | http://localhost:8000/inventario/productos/crear/ |
| **Catálogo de Laboratorios** | http://localhost:8000/inventario/catalogo/ |
| **Laboratorios** | http://localhost:8000/inventario/laboratorios/ |
| **Principios Activos** | http://localhost:8000/inventario/principios-activos/ |
| **Historial de Ventas** | http://localhost:8000/ventas/historial/ |
| **Admin Django** | http://localhost:8000/admin/ |

**Credenciales Admin:** usuario `admin` / contraseña `admin123`

---

## Módulos Implementados

### 1. Captura de Productos (Código de Barras)

El módulo permite registrar productos farmacéuticos con los siguientes campos:

- **Código de barras**: campo con autofocus, compatible con lectores físicos de código de barras. Al escanear, el cursor se posiciona automáticamente en este campo.
- **Nombre del producto**: nombre comercial del medicamento.
- **Laboratorio**: selección del laboratorio fabricante desde el catálogo.
- **Principio activo**: selección del principio activo del medicamento.
- **Presentación**: descripción de la presentación (ej: "Caja con 20 tabletas de 500mg").
- **Fecha de caducidad**: campo tipo fecha para registrar la caducidad del lote.
- **Lote**: número de lote del producto.
- **Stock**: cantidad de unidades disponibles.
- **Costo y Precio de venta**: valores monetarios del producto.

Ruta: `/inventario/productos/crear/`

### 2. Catálogo de Laboratorios

Tabla que relaciona cada laboratorio con sus principios activos y costos:

- Muestra la relación **Laboratorio - Principio Activo - Costo - Precio de Venta**.
- Calcula automáticamente el **margen de ganancia** en porcentaje.
- Permite búsqueda por laboratorio o principio activo.
- CRUD completo: crear, editar y eliminar entradas.

Ruta: `/inventario/catalogo/`

### 3. Módulo de Ventas (Punto de Venta)

El punto de venta permite realizar ventas de forma ágil:

- **Búsqueda por principio activo**: al escribir el nombre del principio activo (ej: "paracetamol"), el sistema muestra todos los productos disponibles que lo contienen.
- **Priorización por fecha de caducidad**: los resultados se ordenan por fecha de caducidad ascendente, mostrando primero los productos que están más próximos a vencer.
- **Alertas visuales**: los productos próximos a vencer se marcan con badges de color rojo ("VENCE PRONTO") o naranja ("Próximo a vencer") con la cantidad de días restantes.
- **Carrito interactivo**: al seleccionar un producto, se agrega al ticket de venta con controles para ajustar cantidad.
- **Registro de venta**: al cobrar, el sistema registra la venta con folio único, descuenta el stock de cada producto vendido y muestra confirmación.
- **Validación de stock**: no permite vender más unidades de las disponibles.

Ruta: `/ventas/`

### 4. Tablero de Control (Dashboard)

Panel con estadísticas en tiempo real:

- **Ventas del día**: monto total y cantidad de ventas realizadas hoy.
- **Ventas del mes**: acumulado del mes actual con cantidad de transacciones.
- **Stock total**: número de productos y unidades totales en inventario.
- **Productos próximos a vencer**: listado de productos que vencen en los próximos 90 días, ordenados por urgencia.
- **Productos vencidos**: alerta de productos caducados que aún tienen stock.
- **Stock bajo**: productos con 5 o menos unidades disponibles.
- **Gráfica de ventas**: gráfica de barras y línea mostrando las ventas diarias del mes (monto y cantidad).
- **Productos vendidos hoy**: detalle de los productos más vendidos del día.

Ruta: `/dashboard/`

---

## Base de Datos (PostgreSQL)

### Diagrama de Modelos

```
Laboratorio (1) ──── (N) CatalogoLaboratorio (N) ──── (1) PrincipioActivo
     │                                                          │
     │                                                          │
     └──── (N) Producto (N) ────────────────────────────────────┘
                  │
                  │
                  └──── (N) DetalleVenta (N) ──── (1) Venta
```

### Configuración de la Base de Datos

```
Base de datos: farmacia_pos
Usuario: farmacia_user
Contraseña: farmacia2024
Host: localhost
Puerto: 5432
```

---

## Datos de Prueba Cargados

El sistema viene precargado con datos realistas para demostración:

| Entidad | Cantidad | Ejemplos |
|---|---|---|
| Laboratorios | 10 | Bayer, Pfizer, Roche, Novartis, Sanofi, GSK, Genomma Lab |
| Principios Activos | 15 | Paracetamol, Ibuprofeno, Amoxicilina, Omeprazol, Metformina |
| Catálogo | 19 | Relaciones laboratorio-principio activo con costos |
| Productos | 20 | Con diferentes estados de caducidad (vigentes, próximos, vencidos) |
| Ventas | 6 | Ventas de los últimos 5 días con detalles |

---

## Instrucciones de Instalación en Producción

```bash
# 1. Instalar dependencias del sistema
sudo apt install postgresql postgresql-contrib libpq-dev python3-pip

# 2. Instalar dependencias de Python
pip install django psycopg2-binary django-widget-tweaks

# 3. Configurar PostgreSQL
sudo -u postgres psql -c "CREATE USER farmacia_user WITH PASSWORD 'farmacia2024';"
sudo -u postgres psql -c "CREATE DATABASE farmacia_pos OWNER farmacia_user;"

# 4. Aplicar migraciones
python manage.py migrate

# 5. Crear superusuario
python manage.py createsuperuser

# 6. Cargar datos de prueba (opcional)
python cargar_datos.py

# 7. Iniciar servidor
python manage.py runserver 0.0.0.0:8000
```

---

*Sistema desarrollado con Django 5.2 + PostgreSQL 14*
