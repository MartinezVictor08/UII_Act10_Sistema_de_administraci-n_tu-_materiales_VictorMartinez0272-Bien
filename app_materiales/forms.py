from django import forms
from .models import Material

class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['nombre_material', 'tipo_material', 'proveedor', 'costo_unitario', 'en_stock']
        labels = {
            'nombre_material': 'Nombre del Material',
            'tipo_material': 'Tipo de Material',
            'proveedor': 'Proveedor',
            'costo_unitario': 'Costo Unitario',
            'en_stock': 'Cantidad en Stock',
        }
        widgets = {
            'nombre_material': forms.TextInput(attrs={'class': 'form-control'}),
            'tipo_material': forms.TextInput(attrs={'class': 'form-control'}),
            'proveedor': forms.TextInput(attrs={'class': 'form-control'}),
            'costo_unitario': forms.NumberInput(attrs={'class': 'form-control'}),
            'en_stock': forms.NumberInput(attrs={'class': 'form-control'}),
        }