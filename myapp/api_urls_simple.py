# URLs para mi primera API
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views_simple import ProductoViewSet, CategoriaViewSet

# 🔗 ROUTER: Crea automáticamente las URLs para CRUD
router = DefaultRouter()
router.register(r'productos', ProductoViewSet, basename='api-producto')
router.register(r'categorias', CategoriaViewSet, basename='api-categoria')

# 📋 URLs disponibles:
# GET /api/productos/ → Lista de productos
# POST /api/productos/ → Crear producto
# GET /api/productos/1/ → Ver producto ID=1
# PUT /api/productos/1/ → Actualizar producto ID=1
# DELETE /api/productos/1/ → Eliminar producto ID=1
# Lo mismo para categorías

urlpatterns = [
    path('api/', include(router.urls)),
    
    # 🖥️ Interfaz web de la API (para probar)
    path('api-auth/', include('rest_framework.urls')),
]