from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria
# Create your views here.

def inicio(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'miApp/index.html', {
        'productos': productos, 
        'categorias': categorias
        })

def categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'miApp/categoria.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria': categoria
    })

def detalle(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    categorias = Categoria.objects.all()
    return render(request, 'miApp/detalle.html', {
        'producto': producto,
        'categorias': categorias
    })
