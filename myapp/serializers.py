from rest_framework import serializers
from .models import Producto, Categoria

class CategoriaSerializer(serializers.ModelSerializer):
    productos_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion', 'productos_count']
    
    def get_productos_count(self, obj):
        return obj.productos.filter(activo=True).count()

class ProductoListSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    margen_ganancia = serializers.SerializerMethodField()
    stock_bajo = serializers.SerializerMethodField()
    
    class Meta:
        model = Producto
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 'precio_costo', 
            'precio_venta', 'stock', 'stock_minimo', 'categoria', 
            'categoria_nombre', 'activo', 'margen_ganancia', 'stock_bajo',
            'fecha_creacion', 'fecha_actualizacion'
        ]
    
    def get_margen_ganancia(self, obj):
        return obj.margen_ganancia
    
    def get_stock_bajo(self, obj):
        return obj.stock_bajo

class ProductoDetailSerializer(serializers.ModelSerializer):
    categoria = CategoriaSerializer(read_only=True)
    categoria_id = serializers.IntegerField(write_only=True)
    margen_ganancia = serializers.SerializerMethodField()
    stock_bajo = serializers.SerializerMethodField()
    
    class Meta:
        model = Producto
        fields = [
            'id', 'codigo', 'nombre', 'descripcion', 'precio_costo', 
            'precio_venta', 'stock', 'stock_minimo', 'categoria', 
            'categoria_id', 'activo', 'margen_ganancia', 'stock_bajo',
            'fecha_creacion', 'fecha_actualizacion'
        ]
    
    def get_margen_ganancia(self, obj):
        return obj.margen_ganancia
    
    def get_stock_bajo(self, obj):
        return obj.stock_bajo

class ProductoCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = [
            'codigo', 'nombre', 'descripcion', 'precio_costo', 
            'precio_venta', 'stock', 'stock_minimo', 'categoria', 'activo'
        ]
    
    def validate_codigo(self, value):
        """Validar que el código sea único"""
        if self.instance:
            # Si estamos editando, excluir el producto actual
            if Producto.objects.filter(codigo=value).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("Ya existe un producto con este código.")
        else:
            # Si estamos creando
            if Producto.objects.filter(codigo=value).exists():
                raise serializers.ValidationError("Ya existe un producto con este código.")
        return value
    
    def validate(self, data):
        """Validaciones adicionales"""
        if data.get('precio_venta', 0) <= data.get('precio_costo', 0):
            raise serializers.ValidationError({
                'precio_venta': 'El precio de venta debe ser mayor al precio de costo.'
            })
        
        if data.get('stock', 0) < 0:
            raise serializers.ValidationError({
                'stock': 'El stock no puede ser negativo.'
            })
            
        return data