from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import Material
from .forms import MaterialForm

# Create your views here.
def index(request):
    return render(request, 'app_materiales/index.html',{
        'materiales': Material.objects.all()
    })

def view_material(request, id):
    material = Material.objects.get(pk=id)
    return HttpResponseRedirect(reverse('index'))

def add(request):
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            new_nombre_material = form.cleaned_data['nombre_material']
            new_tipo_material = form.cleaned_data['tipo_material']
            new_proveedor = form.cleaned_data['proveedor']
            new_costo_unitario = form.cleaned_data['costo_unitario']
            new_en_stock = form.cleaned_data['en_stock']
            
            new_material = Material(
                nombre_material = new_nombre_material,
                tipo_material = new_tipo_material,
                proveedor = new_proveedor,
                costo_unitario = new_costo_unitario,
                en_stock = new_en_stock
            )

            new_material.save()
            return render(request, 'app_materiales/add.html', {
                'form': MaterialForm(),
                'success': True
            })
    else:
        form = MaterialForm()
        
    return render(request, 'app_materiales/add.html', {
        'form': form
    })

def edit(request, id):
    if request.method == 'POST':
        material = Material.objects.get(pk=id)
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return render(request, 'app_materiales/edit.html', {
                'form': form,
                'success': True
            })
    else:
        material = Material.objects.get(pk=id)
        form = MaterialForm(instance=material)
        
    return render(request, 'app_materiales/edit.html', {
        'form': form,
    })

def delete(request, id):
    if request.method == 'POST':
        material = Material.objects.get(pk=id)
        material.delete()
    return HttpResponseRedirect(reverse('index'))