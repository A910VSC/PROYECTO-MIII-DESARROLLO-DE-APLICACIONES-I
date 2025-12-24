from django.db import models

class TonoCabello(models.Model):
    nombre = models.CharField(max_length=100)
    codigo_color = models.CharField(max_length=7)  # Para código HEX como #FF5733
    familia = models.CharField(max_length=50)  # Ej: Rubios, Castaños, Rojos, Negros
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} ({self.codigo_color})"