from django.db import models

#1 paso: crear el modelo de datos
class EMpleado(models.Model):
    nombre = models.CharField(max_length=100)
    puesto= models.CharField(max_length=50)
    salario= models.DecimalField(max_digits=10, decimal_places=2)
    fecha_contratacion= models.DateField() #tipo fecha

    def __str__(self):
        return f"{self.nombre} - {self.puesto}" #concatena el nombre y el puesto