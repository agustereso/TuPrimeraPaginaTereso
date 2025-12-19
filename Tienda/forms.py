from django import forms
from .models import Categoria, Producto, Cliente, Carrito, ItemCarrito

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre']

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'categoria', 'precio', 'descripcion']

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'email']

class CarritoForm(forms.ModelForm):
    class Meta:
        model = Carrito
        fields = ['cliente']

class ItemCarritoForm(forms.ModelForm):
    class Meta:
        model = ItemCarrito
        fields = ['carrito', 'producto', 'cantidad']

class BuscarProductoForm(forms.Form):
    nombre = forms.CharField(max_length=120, required=False)
