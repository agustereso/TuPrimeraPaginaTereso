from django.shortcuts import render, redirect
from .forms import (
    CategoriaForm, ProductoForm, ClienteForm, CarritoForm, ItemCarritoForm,
    BuscarProductoForm
)
# pylint: disable=no-member
from .models import Producto



def home(request):
    productos = Producto.objects.all()
    return render(request, "Tienda/home.html", {"productos": productos})

def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Tienda/form.html", {"form": form, "titulo": "Alta Categoría"})

def crear_producto(request):
    form = ProductoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Tienda/form.html", {"form": form, "titulo": "Alta Producto"})

def crear_cliente(request):
    form = ClienteForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Tienda/form.html", {"form": form, "titulo": "Alta Cliente"})

def crear_carrito(request):
    form = CarritoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Tienda/form.html", {"form": form, "titulo": "Crear Carrito"})

def crear_item(request):
    form = ItemCarritoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Tienda/form.html", {"form": form, "titulo": "Agregar Item al Carrito"})

def buscar_producto(request):
    form = BuscarProductoForm(request.GET or None)
    resultados = []
    if form.is_valid():
        nombre = form.cleaned_data.get("nombre")
        if nombre:
            resultados = Producto.objects.filter(nombre__icontains=nombre)
    return render(request, "Tienda/buscar.html", {"form": form, "resultados": resultados})
