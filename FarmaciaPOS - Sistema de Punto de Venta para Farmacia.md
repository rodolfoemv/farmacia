# FarmaciaPOS - Sistema de Punto de Venta para Farmacia

Sistema completo de Punto de Venta (POS) desarrollado con **Django 5.2** y **PostgreSQL**, diseñado específicamente para farmacias. Incluye gestión de inventario, catálogo de laboratorios, módulo de ventas con búsqueda por principio activo y tablero de control con estadísticas en tiempo real.

---

## Características Principales

### Módulo de Captura de Productos
- Registro de productos mediante **código de barras** (compatible con lectores físicos)
- Campos para **fecha de caducidad**, **laboratorio**, **principio activo**, lote y presentación
- Gestión de stock, costo y precio de venta
- Indicadores visuales de estado de caducidad (vigente, próximo, crítico, vencido)

### Catálogo de Laboratorios
- Tabla de catálogo que relaciona **laboratorios** con **principios activos** y **costos**
- Cálculo automático de **margen de ganancia**
- Búsqueda por laboratorio o principio activo
- CRUD completo para laboratorios y principios activos

### Módulo de Ventas (Punto de Venta)
- Búsqueda en tiempo real por **principio activo**, nombre o código de barras
- **Priorización automática**: los productos próximos a vencer se muestran primero
- Alertas visuales para productos con caducidad crítica
- Carrito de compras interactivo con ajuste de cantidades
- Registro de venta con **descuento automático del stock**
- Generación de folio único por venta
- Historial completo de ventas con detalle

### Tablero de Control (Dashboard)
- **Ventas del día**: total monetario y cantidad de transacciones
- **Ventas del mes**: acumulado mensual con gráfica por día
- **Stock total**: productos y unidades en inventario
- **Productos próximos a vencer**: listado con días restantes
- **Productos vencidos**: alerta de productos caducados en stock
- **Stock bajo**: productos con 5 o menos unidades
- **Gráfica interactiva**: ventas diarias del mes (Chart.js)

---

## Tecnologías Utilizadas

| Componente | Tecnología |
|---|---|
| Backend | Django 5.2 (Python 3.11) |
| Base de Datos | PostgreSQL 14 |
| Frontend | Bootstrap 5.3, Bootstrap Icons |
| Gráficas | Chart.js 4.4 |
| Tipografía | Google Fonts (Inter) |
| ORM | Django ORM con psycopg2 |

---

## Estructura del Proyecto

```
farmacia_pos/
├── farmacia_pos/          # Configuración principal del proyecto
│   ├── settings.py        # Configuración Django + PostgreSQL
│   ├── urls.py            # URLs principales
│   └── wsgi.py
├── inventario/            # App de gestión de inventario
│   ├── models.py          # Laboratorio, PrincipioActivo, CatalogoLaboratorio, Producto
│   ├── views.py           # Vistas CRUD para todos los modelos
│   ├── forms.py           # Formularios Django
│   ├── urls.py            # Rutas de inventario
│   └── templates/inventario/
├── ventas/                # App de punto de venta
│   ├── models.py          # Venta, DetalleVenta
│   ├── views.py           # POS, búsqueda AJAX, registro de ventas
│   ├── urls.py            # Rutas de ventas
│   └── templates/ventas/
├── dashboard/             # App de tablero de control
│   ├── views.py           # Estadísticas y métricas
│   ├── urls.py            # Rutas del dashboard
│   └── templates/dashboard/
├── templates/             # Templates globales
│   └── base.html          # Template base con sidebar y navegación
├── static/                # Archivos estáticos
│   ├── css/styles.css     # Estilos personalizados
│   └── js/app.js          # JavaScript global
├── cargar_datos.py        # Script de datos de prueba
└── manage.py
```

---

## Instalación y Configuración

### Requisitos Previos
- Python 3.11+
- PostgreSQL 14+
- pip (gestor de paquetes Python)

### Paso 1: Clonar el Repositorio
```bash
git clone <url-del-repositorio>
cd farmacia_pos
```

### Paso 2: Instalar Dependencias
```bash
pip install django psycopg2-binary django-widget-tweaks
```

### Paso 3: Configurar PostgreSQL
```sql
-- Ejecutar en psql como superusuario
CREATE USER farmacia_user WITH PASSWORD 'farmacia2024';
CREATE DATABASE farmacia_pos OWNER farmacia_user;
ALTER USER farmacia_user CREATEDB;
```

### Paso 4: Aplicar Migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### Paso 5: Crear Superusuario (Admin)
```bash
python manage.py createsuperuser
```

### Paso 6: Cargar Datos de Prueba (Opcional)
```bash
python cargar_datos.py
```

### Paso 7: Iniciar el Servidor
```bash
python manage.py runserver
```

Acceder al sistema en: **http://localhost:8000**

---

## Modelos de Datos

### Laboratorio
| Campo | Tipo | Descripción |
|---|---|---|
| nombre | CharField(200) | Nombre del laboratorio (único) |
| direccion | TextField | Dirección física |
| telefono | CharField(20) | Teléfono de contacto |
| activo | BooleanField | Estado activo/inactivo |

### PrincipioActivo
| Campo | Tipo | Descripción |
|---|---|---|
| nombre | CharField(200) | Nombre del principio activo |
| descripcion | TextField | Descripción del compuesto |

### CatalogoLaboratorio
| Campo | Tipo | Descripción |
|---|---|---|
| laboratorio | ForeignKey | Referencia al laboratorio |
| principio_activo | ForeignKey | Referencia al principio activo |
| costo | DecimalField | Costo de adquisición |
| precio_venta | DecimalField | Precio de venta al público |

### Producto
| Campo | Tipo | Descripción |
|---|---|---|
| codigo_barras | CharField(50) | Código de barras (único) |
| nombre | CharField(300) | Nombre del producto |
| laboratorio | ForeignKey | Laboratorio fabricante |
| principio_activo | ForeignKey | Principio activo del medicamento |
| presentacion | CharField(200) | Presentación del producto |
| fecha_caducidad | DateField | Fecha de caducidad del lote |
| lote | CharField(100) | Número de lote |
| stock | PositiveIntegerField | Unidades en inventario |
| costo | DecimalField | Costo unitario |
| precio_venta | DecimalField | Precio de venta unitario |

### Venta / DetalleVenta
| Campo | Tipo | Descripción |
|---|---|---|
| folio | CharField(20) | Folio único de la venta |
| fecha | DateTimeField | Fecha y hora de la venta |
| total | DecimalField | Total de la venta |
| producto | ForeignKey | Producto vendido (en detalle) |
| cantidad | PositiveIntegerField | Cantidad vendida |
| precio_unitario | DecimalField | Precio al momento de la venta |

---

## APIs Internas

| Endpoint | Método | Descripción |
|---|---|---|
| `/inventario/api/buscar-codigo/?codigo=XXX` | GET | Buscar producto por código de barras |
| `/ventas/api/buscar/?q=XXX` | GET | Buscar productos por principio activo/nombre |
| `/ventas/api/registrar/` | POST | Registrar una venta completa |
| `/dashboard/api/ventas-grafica/` | GET | Datos de ventas para gráfica |

---

## Credenciales de Prueba

| Recurso | Valor |
|---|---|
| URL Admin Django | http://localhost:8000/admin/ |
| Usuario Admin | admin |
| Contraseña Admin | admin123 |
| Base de Datos | farmacia_pos |
| Usuario BD | farmacia_user |
| Contraseña BD | farmacia2024 |

---

## Datos de Prueba Incluidos

El script `cargar_datos.py` carga:
- **10 laboratorios** farmacéuticos (Bayer, Pfizer, Roche, Novartis, etc.)
- **15 principios activos** (Paracetamol, Ibuprofeno, Amoxicilina, etc.)
- **19 entradas** en el catálogo de laboratorios con costos y precios
- **20 productos** con diferentes estados de caducidad
- **6 ventas** de prueba con sus detalles

---

## Licencia

Este proyecto es de uso libre para fines educativos y comerciales.
