from django.shortcuts import render, redirect, get_object_or_404
from .models import Vehiculo
from .forms import VehiculoForm

def listar(request):
    vehiculos = Vehiculo.objects.all()
    return render(request, 'listar.html', {'vehiculos': vehiculos})

def crear(request):
    if request.method == 'POST':
        form = VehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar')
    else:
        form = VehiculoForm()
    return render(request, 'crear.html', {'form': form})

def editar(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    if request.method == 'POST':
        form = VehiculoForm(request.POST, instance=vehiculo)
        if form.is_valid():
            form.save()
            return redirect('listar')
    else:
        form = VehiculoForm(instance=vehiculo)
    return render(request, 'editar.html', {'form': form})

def eliminar(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    if request.method == 'POST':
        vehiculo.delete()
        return redirect('listar')
    return render(request, 'eliminar.html', {'vehiculo': vehiculo})
