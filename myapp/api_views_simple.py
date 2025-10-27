# Mi primera API Views con Django REST Framework
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Categoria, Producto
from .serializers_simple import CategoriaSerializer, ProductoSerializer

# 🏷️ API PARA CATEGORÍAS
class CategoriaViewSet(viewsets.ModelViewSet):
    """
    API que permite:
    - GET /api/categorias/ → Lista todas las categorías
    - POST /api/categorias/ → Crear nueva categoría
    - GET /api/categorias/1/ → Ver categoría específica
    - PUT /api/categorias/1/ → Actualizar categoría
    - DELETE /api/categorias/1/ → Eliminar categoría
    """
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

# 📦 API PARA PRODUCTOS
class ProductoViewSet(viewsets.ModelViewSet):
    """
    API que permite operaciones CRUD completas para productos
    """
    queryset = Producto.objects.select_related('categoria')  # Optimización
    serializer_class = ProductoSerializer
    
    def get_queryset(self):
        """Personalizar qué productos mostrar"""
        queryset = super().get_queryset()
        
        # Filtrar solo productos activos por defecto
        activo = self.request.query_params.get('activo', 'true')
        if activo.lower() == 'true':
            queryset = queryset.filter(activo=True)
            
        return queryset