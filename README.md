# TuPrimeraPaginaTereso – Proyecto Django  

## 📝 Descripción  
Este proyecto corresponde a la **Tercera Entrega – Tu Primera Página con Django (Coderhouse)**.  
Es una web estilo tienda/carrito construida usando el patrón **MVT**, herencia de plantillas, modelos, formularios y un buscador conectado a base de datos.

---

## 🚀 Tecnologías utilizadas  
- Python  
- Django 4.2  
- HTML + Bootstrap  
- SQLite3  
- Patrón MVT  

---

## 📁 Aplicación principal: **Tienda**  

### Modelos creados:  
- Categoria  
- Producto  
- Cliente  
- Carrito  
- ItemCarrito  

Cada modelo cuenta con su formulario de carga.  

---

## 🌐 Rutas en el navegador  

| Funcionalidad | URL |
|--------------|-----|
| Home | `/` |
| Crear Categoría | `/categoria/crear/` |
| Crear Producto | `/producto/crear/` |
| Crear Cliente | `/cliente/crear/` |
| Crear Carrito | `/carrito/crear/` |
| Agregar Item al Carrito | `/item/crear/` |
| Buscar Producto | `/producto/buscar/` |
| Admin Django | `/admin/` |

---

## ▶️ Cómo ejecutar el proyecto  

Instalar Django:  
pip install django  

Crear base y tablas:  
python manage.py makemigrations  
python manage.py migrate  

Ejecutar servidor web:  
python manage.py runserver  

Abrir en navegador:  
http://127.0.0.1:8000/  

---

## 📌 Orden recomendado para probar  

1️⃣ Crear categoría  
2️⃣ Crear producto  
3️⃣ Crear cliente  
4️⃣ Crear carrito  
5️⃣ Agregar item  
6️⃣ Buscar producto  
7️⃣ Visualizar en Home  

---

## 🎯 Objetivos de la entrega  

- Uso del patrón MVT  
- Herencia de plantillas (base.html + herencia html)  
- Formularios conectados a modelos  
- ORM con base SQLite  
- Búsqueda por nombre  
- Página web funcional  

---

## ✍️ Autoría  

Proyecto desarrollado por **Agustina Tereso** para curso Python – Coderhouse.
