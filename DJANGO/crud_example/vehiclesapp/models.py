from django.db import models

class Vehiculo(models.Model):
    COLORLIST = (
        ('1', 'Rojo'),
        ('2', 'Azul'),
        ('3', 'Verde')

    )

    placa = models.CharField(max_length=6)
    marca = models.CharField(max_length=20)
    color = models.CharField(max_length=1, choices=COLORLIST)
    modelo = models.IntegerField()

    def __str__(self):
        return f"{self.placa} - {self.marca}"
