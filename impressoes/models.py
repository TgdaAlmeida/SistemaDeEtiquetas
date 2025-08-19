from django.db import models

DPI_CHOICES = [(203, "203 dpi"), (300, "300 dpi")]

class LayoutEtiqueta(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    descricao = models.TextField(blank=True)
    largura_mm = models.DecimalField(max_digits=6, decimal_places=2)   # ex: 100.00
    altura_mm  = models.DecimalField(max_digits=6, decimal_places=2)   # ex: 50.00
    dpi = models.IntegerField(choices=DPI_CHOICES, default=203)
    # Template ZPL com placeholders do Django/Jinja: {{ matricula }}, {{ pos_nome.x }}, etc
    zpl_template = models.TextField()

    def __str__(self):
        return self.nome
    

    