from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response

from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Producto, Categoria
from .serializers import (
    ProductoListSerializer, ProductoDetailSerializer, 
    ProductoCreateUpdateSerializer, CategoriaSerializer
)

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre']
    ordering = ['nombre']

class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.select_related('categoria')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['categoria', 'activo']
    search_fields = ['nombre', 'codigo', 'descripcion']
    ordering_fields = ['nombre', 'precio_venta', 'stock', 'fecha_creacion']
    ordering = ['-fecha_creacion']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProductoListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return ProductoCreateUpdateSerializer
        return ProductoDetailSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtro por stock bajo
        stock_bajo = self.request.query_params.get('stock_bajo', None)
        if stock_bajo is not None:
            if stock_bajo.lower() == 'true':
                # Filtrar productos con stock bajo
                productos_stock_bajo = []
                for producto in queryset:
                    if producto.stock_bajo:
                        productos_stock_bajo.append(producto.id)
                queryset = queryset.filter(id__in=productos_stock_bajo)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def stock_bajo(self, request):
        """Endpoint personalizado para productos con stock bajo"""
        productos = self.get_queryset()
        productos_stock_bajo = [p for p in productos if p.stock_bajo]
        
        page = self.paginate_queryset(productos_stock_bajo)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(productos_stock_bajo, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_categoria(self, request):
        """Agrupa productos por categoría"""
        categoria_id = request.query_params.get('categoria_id')
        if not categoria_id:
            return Response({'error': 'categoria_id es requerido'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        productos = self.get_queryset().filter(categoria_id=categoria_id, activo=True)
        serializer = self.get_serializer(productos, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def actualizar_stock(self, request, pk=None):
        """Actualiza solo el stock de un producto"""
        producto = self.get_object()
        nuevo_stock = request.data.get('stock')
        
        if nuevo_stock is None:
            return Response({'error': 'stock es requerido'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        try:
            nuevo_stock = int(nuevo_stock)
            if nuevo_stock < 0:
                return Response({'error': 'El stock no puede ser negativo'}, 
                              status=status.HTTP_400_BAD_REQUEST)
            
            producto.stock = nuevo_stock
            producto.save()
            
            serializer = self.get_serializer(producto)
            return Response(serializer.data)
        
        except ValueError:
            return Response({'error': 'Stock debe ser un número válido'}, 
                          status=status.HTTP_400_BAD_REQUEST)