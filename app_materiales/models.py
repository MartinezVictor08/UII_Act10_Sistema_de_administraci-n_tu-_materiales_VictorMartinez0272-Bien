from django.db import models

class Material(models.Model):
    nombre_material = models.CharField(max_length=100)
    tipo_material = models.CharField(max_length=50)
    proveedor = models.CharField(max_length=100)
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    en_stock = models.IntegerField()

    def __str__(self):
        return f'Material: {self.nombre_material} {self.tipo_material}'