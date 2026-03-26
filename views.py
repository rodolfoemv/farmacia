from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Producto, Laboratorio, PrincipioActivo, CatalogoLaboratorio
from .forms import ProductoForm, LaboratorioForm, PrincipioActivoForm, CatalogoLaboratorioForm


# ===================== PRODUCTOS =====================

def producto_lista(request):
    """Lista de todos los productos en inventario."""
    query = request.GET.get('q', '')
    productos = Producto.objects.filter(activo=True)
    if query:
        productos = productos.filter(
            Q(codigo_barras__icontains=query) |
            Q(nombre__icontains=query) |
            Q(principio_activo__nombre__icontains=query) |
            Q(laboratorio__nombre__icontains=query)
        )
    return render(request, 'inventario/producto_lista.html', {
        'productos': productos,
        'query': query
    })


def producto_crear(request):
    """Captura de nuevo producto con código de barras."""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'Producto "{producto.nombre}" registrado exitosamente.')
            return redirect('inventario:producto_lista')
    else:
        form = ProductoForm()
    return render(request, 'inventario/producto_form.html', {
        'form': form,
        'titulo': 'Captura de Producto',
        'laboratorios': Laboratorio.objects.filter(activo=True),
        'principios': PrincipioActivo.objects.all(),
    })


def producto_editar(request, pk):
    """Editar un producto existente."""
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f'Producto "{producto.nombre}" actualizado.')
            return redirect('inventario:producto_lista')
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'inventario/producto_form.html', {
        'form': form,
        'titulo': 'Editar Producto',
        'producto': producto,
    })


def producto_eliminar(request, pk):
    """Desactivar un producto (soft delete)."""
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.activo = False
        producto.save()
        messages.success(request, f'Producto "{producto.nombre}" eliminado.')
    return redirect('inventario:producto_lista')


def buscar_codigo_barras(request):
    """API para buscar producto por código de barras (AJAX)."""
    codigo = request.GET.get('codigo', '')
    try:
        producto = Producto.objects.get(codigo_barras=codigo, activo=True)
        return JsonResponse({
            'encontrado': True,
            'id': producto.id,
            'nombre': producto.nombre,
            'laboratorio': producto.laboratorio.nombre,
            'principio_activo': producto.principio_activo.nombre,
            'stock': producto.stock,
            'precio_venta': str(producto.precio_venta),
            'fecha_caducidad': producto.fecha_caducidad.strftime('%Y-%m-%d'),
        })
    except Producto.DoesNotExist:
        return JsonResponse({'encontrado': False})


# ===================== LABORATORIOS =====================

def laboratorio_lista(request):
    """Lista de laboratorios."""
    laboratorios = Laboratorio.objects.filter(activo=True)
    return render(request, 'inventario/laboratorio_lista.html', {
        'laboratorios': laboratorios
    })


def laboratorio_crear(request):
    """Crear nuevo laboratorio."""
    if request.method == 'POST':
        form = LaboratorioForm(request.POST)
        if form.is_valid():
            lab = form.save()
            messages.success(request, f'Laboratorio "{lab.nombre}" creado.')
            return redirect('inventario:laboratorio_lista')
    else:
        form = LaboratorioForm()
    return render(request, 'inventario/laboratorio_form.html', {
        'form': form,
        'titulo': 'Nuevo Laboratorio'
    })


def laboratorio_editar(request, pk):
    """Editar laboratorio."""
    laboratorio = get_object_or_404(Laboratorio, pk=pk)
    if request.method == 'POST':
        form = LaboratorioForm(request.POST, instance=laboratorio)
        if form.is_valid():
            form.save()
            messages.success(request, f'Laboratorio "{laboratorio.nombre}" actualizado.')
            return redirect('inventario:laboratorio_lista')
    else:
        form = LaboratorioForm(instance=laboratorio)
    return render(request, 'inventario/laboratorio_form.html', {
        'form': form,
        'titulo': 'Editar Laboratorio'
    })


def laboratorio_eliminar(request, pk):
    """Desactivar laboratorio."""
    laboratorio = get_object_or_404(Laboratorio, pk=pk)
    if request.method == 'POST':
        laboratorio.activo = False
        laboratorio.save()
        messages.success(request, f'Laboratorio "{laboratorio.nombre}" eliminado.')
    return redirect('inventario:laboratorio_lista')


# ===================== PRINCIPIO ACTIVO =====================

def principio_activo_lista(request):
    """Lista de principios activos."""
    principios = PrincipioActivo.objects.all()
    return render(request, 'inventario/principio_activo_lista.html', {
        'principios': principios
    })


def principio_activo_crear(request):
    """Crear nuevo principio activo."""
    if request.method == 'POST':
        form = PrincipioActivoForm(request.POST)
        if form.is_valid():
            pa = form.save()
            messages.success(request, f'Principio activo "{pa.nombre}" creado.')
            return redirect('inventario:principio_activo_lista')
    else:
        form = PrincipioActivoForm()
    return render(request, 'inventario/principio_activo_form.html', {
        'form': form,
        'titulo': 'Nuevo Principio Activo'
    })


def principio_activo_editar(request, pk):
    """Editar principio activo."""
    principio = get_object_or_404(PrincipioActivo, pk=pk)
    if request.method == 'POST':
        form = PrincipioActivoForm(request.POST, instance=principio)
        if form.is_valid():
            form.save()
            messages.success(request, f'Principio activo "{principio.nombre}" actualizado.')
            return redirect('inventario:principio_activo_lista')
    else:
        form = PrincipioActivoForm(instance=principio)
    return render(request, 'inventario/principio_activo_form.html', {
        'form': form,
        'titulo': 'Editar Principio Activo'
    })


# ===================== CATÁLOGO LABORATORIOS =====================

def catalogo_lista(request):
    """Lista del catálogo de laboratorios con principio activo y costo."""
    query = request.GET.get('q', '')
    catalogo = CatalogoLaboratorio.objects.filter(activo=True).select_related(
        'laboratorio', 'principio_activo'
    )
    if query:
        catalogo = catalogo.filter(
            Q(laboratorio__nombre__icontains=query) |
            Q(principio_activo__nombre__icontains=query)
        )
    return render(request, 'inventario/catalogo_lista.html', {
        'catalogo': catalogo,
        'query': query
    })


def catalogo_crear(request):
    """Crear entrada en catálogo."""
    if request.method == 'POST':
        form = CatalogoLaboratorioForm(request.POST)
        if form.is_valid():
            cat = form.save()
            messages.success(request, f'Entrada de catálogo creada: {cat}')
            return redirect('inventario:catalogo_lista')
    else:
        form = CatalogoLaboratorioForm()
    return render(request, 'inventario/catalogo_form.html', {
        'form': form,
        'titulo': 'Nueva Entrada de Catálogo'
    })


def catalogo_editar(request, pk):
    """Editar entrada de catálogo."""
    entrada = get_object_or_404(CatalogoLaboratorio, pk=pk)
    if request.method == 'POST':
        form = CatalogoLaboratorioForm(request.POST, instance=entrada)
        if form.is_valid():
            form.save()
            messages.success(request, 'Entrada de catálogo actualizada.')
            return redirect('inventario:catalogo_lista')
    else:
        form = CatalogoLaboratorioForm(instance=entrada)
    return render(request, 'inventario/catalogo_form.html', {
        'form': form,
        'titulo': 'Editar Entrada de Catálogo'
    })


def catalogo_eliminar(request, pk):
    """Desactivar entrada de catálogo."""
    entrada = get_object_or_404(CatalogoLaboratorio, pk=pk)
    if request.method == 'POST':
        entrada.activo = False
        entrada.save()
        messages.success(request, 'Entrada de catálogo eliminada.')
    return redirect('inventario:catalogo_lista')
