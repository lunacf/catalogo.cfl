from django.core.management.base import BaseCommand
from myapp.models import Categoria

class Command(BaseCommand):
    help = 'Crea categorías iniciales para la ferretería'

    def handle(self, *args, **options):
        categorias_iniciales = [
            {
                'nombre': 'Herramientas Manuales',
                'descripcion': 'Martillos, destornilladores, llaves, alicates y demás herramientas de mano'
            },
            {
                'nombre': 'Herramientas Eléctricas',
                'descripcion': 'Taladros, amoladoras, sierras eléctricas y herramientas con motor'
            },
            {
                'nombre': 'Tornillería y Fijaciones',
                'descripcion': 'Tornillos, tuercas, pernos, arandelas, clavos y elementos de fijación'
            },
            {
                'nombre': 'Pinturas y Barnices',
                'descripcion': 'Pinturas, barnices, esmaltes, pinceles y rodillos'
            },
            {
                'nombre': 'Plomería',
                'descripcion': 'Caños, conexiones, llaves, grifos y accesorios de plomería'
            },
            {
                'nombre': 'Electricidad',
                'descripcion': 'Cables, tomas, llaves, disyuntores y material eléctrico'
            },
            {
                'nombre': 'Construcción',
                'descripcion': 'Cemento, ladrillos, hierros, maderas y materiales de construcción'
            },
            {
                'nombre': 'Jardinería',
                'descripcion': 'Herramientas de jardín, mangueras, aspersores y accesorios'
            },
            {
                'nombre': 'Cerrajería',
                'descripcion': 'Cerraduras, candados, llaves, bisagras y herrajes'
            },
            {
                'nombre': 'Seguridad',
                'descripcion': 'Elementos de protección personal, cascos, guantes, anteojos'
            }
        ]

        categorias_creadas = 0
        for cat_data in categorias_iniciales:
            categoria, created = Categoria.objects.get_or_create(
                nombre=cat_data['nombre'],
                defaults={'descripcion': cat_data['descripcion']}
            )
            if created:
                categorias_creadas += 1
                self.stdout.write(
                    self.style.SUCCESS(f' Categoría creada: {categoria.nombre}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'  Ya existe: {categoria.nombre}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n Proceso completado: {categorias_creadas} categorías nuevas creadas')
        )