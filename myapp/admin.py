from django.contrib import admin
from .models import Producto, Categoria

# Register your models here.
# añade modelos al sitio de administracion

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'descripcion']
    search_fields = ['nombre']
    fields = ['nombre', 'descripcion']

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'nombre', 'categoria', 'precio_costo', 'precio_venta', 'stock', 'activo']
    search_fields = ['nombre', 'codigo', 'descripcion']
    list_filter = ['categoria', 'activo']
    list_editable = ['precio_venta', 'stock', 'activo']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('codigo', 'nombre', 'descripcion', 'categoria')
        }),
        ('Precios', {
            'fields': ('precio_costo', 'precio_venta')
        }),
        ('Inventario', {
            'fields': ('stock', 'stock_minimo', 'activo')
        }),
        ('Fechas', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        """Hace que las fechas sean solo lectura y agrega campos calculados"""
        readonly = list(self.readonly_fields)
        if obj:  # Solo si el objeto ya existe
            readonly.extend(['margen_ganancia', 'stock_bajo'])
        return readonly
    
    def margen_ganancia(self, obj):
        """Muestra el margen de ganancia en el admin"""
        return f"{obj.margen_ganancia:.1f}%"
    margen_ganancia.short_description = "Margen de Ganancia"
    
    def stock_bajo(self, obj):
        """Muestra si el stock está bajo"""
        return "⚠️ Sí" if obj.stock_bajo else "✅ No"
    stock_bajo.short_description = "Stock Bajo"
    stock_bajo.boolean = True

admin.site.site_header = "Inventario Ferretería Casa Cecilia"
admin.site.site_title = "Ferretería Admin"
admin.site.index_title = "Panel de Control - Ferretería Casa Cecilia"