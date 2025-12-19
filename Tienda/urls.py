from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("categoria/crear/", views.crear_categoria, name="crear_categoria"),
    path("producto/crear/", views.crear_producto, name="crear_producto"),
    path("cliente/crear/", views.crear_cliente, name="crear_cliente"),
    path("carrito/crear/", views.crear_carrito, name="crear_carrito"),
    path("item/crear/", views.crear_item, name="crear_item"),
    path("producto/buscar/", views.buscar_producto, name="buscar_producto"),
]
