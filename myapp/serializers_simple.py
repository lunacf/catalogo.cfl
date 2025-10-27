# Mi primera API con Django REST Framework
from rest_framework import serializers
from .models import Categoria, Producto

class CategoriaSerializer(serializers.ModelSerializer):
    """Convierte el modelo Categoria a JSON para la API"""
    
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion']  # Qué campos enviar en JSON

class ProductoSerializer(serializers.ModelSerializer):
    """Convierte el modelo Producto a JSON para la API"""
    
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    
    class Meta:
        model = Producto
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 
            'precio_costo', 'precio_venta', 'stock', 
            'categoria', 'categoria_nombre', 'activo'
        ]