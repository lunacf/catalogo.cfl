from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('categorias/', views.categorias, name='categorias'),
    path('producto/<int:producto_id>/', views.producto_detalle, name='producto_detalle'),
    
    # URLs para agregar/editar
    path('agregar-producto/', views.agregar_producto, name='agregar_producto'),
    path('editar-producto/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('agregar-categoria/', views.agregar_categoria, name='agregar_categoria'),
    path('eliminar-categoria/<int:categoria_id>/', views.eliminar_categoria, name='eliminar_categoria'),
    path('busqueda/', views.busqueda_avanzada, name='busqueda_avanzada'),
]