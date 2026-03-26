from django import forms
from .models import Producto, Laboratorio, PrincipioActivo, CatalogoLaboratorio


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = [
            'codigo_barras', 'nombre', 'laboratorio', 'principio_activo',
            'presentacion', 'fecha_caducidad', 'lote', 'stock',
            'costo', 'precio_venta'
        ]
        widgets = {
            'codigo_barras': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escanee o ingrese el código de barras',
                'autofocus': True,
                'id': 'codigo_barras_input'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto'
            }),
            'laboratorio': forms.Select(attrs={'class': 'form-select'}),
            'principio_activo': forms.Select(attrs={'class': 'form-select'}),
            'presentacion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Caja con 20 tabletas de 500mg'
            }),
            'fecha_caducidad': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'lote': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Número de lote'
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),
            'costo': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'precio_venta': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
        }


class LaboratorioForm(forms.ModelForm):
    class Meta:
        model = Laboratorio
        fields = ['nombre', 'direccion', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del laboratorio'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Dirección del laboratorio'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Teléfono de contacto'
            }),
        }


class PrincipioActivoForm(forms.ModelForm):
    class Meta:
        model = PrincipioActivo
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del principio activo'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción del principio activo'
            }),
        }


class CatalogoLaboratorioForm(forms.ModelForm):
    class Meta:
        model = CatalogoLaboratorio
        fields = ['laboratorio', 'principio_activo', 'costo', 'precio_venta']
        widgets = {
            'laboratorio': forms.Select(attrs={'class': 'form-select'}),
            'principio_activo': forms.Select(attrs={'class': 'form-select'}),
            'costo': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
            'precio_venta': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
        }
