from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q
from .models import Producto, Categoria
from .forms import ProductoForm, CategoriaForm, BusquedaProductoForm

def home(request):
    """Vista principal con catálogo de productos"""
    categorias = Categoria.objects.all()
    productos = Producto.objects.filter(activo=True).select_related('categoria')
    
    # Filtro por categoría si se especifica
    categoria_id = request.GET.get('categoria')
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    
    # Filtro por búsqueda
    busqueda = request.GET.get('buscar')
    if busqueda:
        productos = productos.filter(
            Q(nombre__icontains=busqueda) | 
            Q(codigo__icontains=busqueda) |
            Q(descripcion__icontains=busqueda)
        )
    
    context = {
        'productos': productos,
        'categorias': categorias,
        'categoria_seleccionada': categoria_id,
        'busqueda': busqueda,
    }
    return render(request, 'myapp/home.html', context)

def categorias(request):
    """Vista de todas las categorías"""
    categorias = Categoria.objects.all().prefetch_related('productos')
    return render(request, 'myapp/categorias.html', {'categorias': categorias})

def producto_detalle(request, producto_id):
    """Vista de detalle de un producto específico"""
    producto = get_object_or_404(Producto, id=producto_id, activo=True)
    productos_relacionados = Producto.objects.filter(
        categoria=producto.categoria, 
        activo=True
    ).exclude(id=producto.id)[:4]
    
    context = {
        'producto': producto,
        'productos_relacionados': productos_relacionados,
    }
    return render(request, 'myapp/producto_detalle.html', context)

def agregar_producto(request):
    """Vista para agregar un nuevo producto"""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'Producto "{producto.nombre}" agregado exitosamente.')
            return redirect('producto_detalle', producto_id=producto.id)
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = ProductoForm()
    
    return render(request, 'myapp/agregar_producto.html', {'form': form})

def editar_producto(request, producto_id):
    """Vista para editar un producto existente"""
    producto = get_object_or_404(Producto, id=producto_id)
    
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'Producto "{producto.nombre}" actualizado exitosamente.')
            return redirect('producto_detalle', producto_id=producto.id)
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = ProductoForm(instance=producto)
    
    return render(request, 'myapp/editar_producto.html', {
        'form': form, 
        'producto': producto
    })

def agregar_categoria(request):
    """Vista para agregar una nueva categoría"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'Categoría "{categoria.nombre}" creada exitosamente.')
            return redirect('categorias')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = CategoriaForm()
    
    return render(request, 'myapp/agregar_categoria.html', {'form': form})

def eliminar_categoria(request, categoria_id):
    """Vista para eliminar una categoría"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    
    if request.method == 'POST':
        nombre_categoria = categoria.nombre
        # Verificar si tiene productos asociados
        if categoria.productos.count() > 0:
            messages.error(request, f'No se puede eliminar "{nombre_categoria}" porque tiene {categoria.productos.count()} producto(s) asociado(s).')
        else:
            categoria.delete()
            messages.success(request, f'Categoría "{nombre_categoria}" eliminada exitosamente.')
        return redirect('categorias')
    
    return render(request, 'myapp/confirmar_eliminar_categoria.html', {'categoria': categoria})

def busqueda_avanzada(request):
    """Vista de búsqueda avanzada de productos"""
    form = BusquedaProductoForm(request.GET)
    productos = Producto.objects.filter(activo=True).select_related('categoria')
    
    if form.is_valid():
        buscar = form.cleaned_data.get('buscar')
        categoria = form.cleaned_data.get('categoria')
        stock_bajo = form.cleaned_data.get('stock_bajo')
        
        if buscar:
            productos = productos.filter(
                Q(nombre__icontains=buscar) | 
                Q(codigo__icontains=buscar) |
                Q(descripcion__icontains=buscar)
            )
        
        if categoria:
            productos = productos.filter(categoria=categoria)
            
        if stock_bajo:
            productos = [p for p in productos if p.stock_bajo]
    
    return render(request, 'myapp/busqueda_avanzada.html', {
        'form': form,
        'productos': productos
    })
