from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name_plural = "Categorías"

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    codigo = models.CharField(max_length=50, unique=True, help_text="Código único del producto")
    precio_costo = models.DecimalField(max_digits=10, decimal_places=2, help_text="Precio de costo")
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, help_text="Precio de venta al público")
    stock = models.IntegerField(default=0, help_text="Cantidad disponible en inventario")
    stock_minimo = models.IntegerField(default=5, help_text="Stock mínimo para alertas")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos')
    # imagen = models.ImageField(upload_to='productos/', blank=True, null=True)  # Comentado hasta instalar Pillow
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
    
    @property
    def margen_ganancia(self):
        """Calcula el margen de ganancia en porcentaje"""
        if self.precio_costo > 0:
            return ((self.precio_venta - self.precio_costo) / self.precio_costo) * 100
        return 0
    
    @property
    def stock_bajo(self):
        """Verifica si el stock está por debajo del mínimo"""
        return self.stock <= self.stock_minimo
    
    class Meta:
        ordering = ['categoria', 'nombre']

class Productos:
    """Clase contenedora para operaciones relacionadas con productos"""
    
    @staticmethod
    def obtener_productos_activos():
        """Retorna un queryset de productos activos"""
        return Producto.objects.filter(activo=True)
        ordering = ['nombre']
        
    @staticmethod
    def buscar_por_codigo(codigo):
        """Busca un producto por su código único"""
        try:
            return Producto.objects.get(codigo=codigo)
        except Producto.DoesNotExist:
            return None
        