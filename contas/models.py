
from django.db import models
from django.contrib.auth.models import AbstractUser


class Turno(models.Model):
    codigo = models.CharField("Código", max_length=1, unique=True, db_index=True)  # A, B, C, D, E
    nome = models.CharField("Nome", max_length=30, unique=True)                    # Turno A, etc.
    ativo = models.BooleanField(default=True)

    class Meta:
        db_table = "turno"
        ordering = ["codigo"]
        verbose_name = "Turno"
        verbose_name_plural = "Turnos"

    def __str__(self):
        return f"{self.codigo} - {self.nome}"

class Perfil(models.Model):
    cod_perfil = models.CharField("Código", max_length=10, unique=True, db_column="cod_perfil")
    perfil = models.CharField("Perfil", max_length=50, unique=True, db_column="perfil")

    class Meta:
        db_table = "perfil"                 # mantém o nome da tabela como você quiser
        ordering = ["perfil"]
        verbose_name = "Perfil"
        verbose_name_plural = "Perfis"
        indexes = [
            models.Index(fields=["cod_perfil"]),
            models.Index(fields=["perfil"]),
        ]

    def __str__(self):
        return f"{self.cod_perfil} - {self.perfil}"


class Unidade(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    
    def __str__(self): return self.nome

class Usuario(AbstractUser):  
    id = models.BigAutoField(primary_key=True, db_column='id_usu')
    nome = models.CharField(max_length=120)  # espelha seu "nome"
    matricula = models.PositiveIntegerField(unique=True)
    turno =  turno = models.ForeignKey("contas.Turno", on_delete=models.PROTECT, related_name="usuarios", db_column="turno",)
    perfil = models.ForeignKey(Perfil, on_delete=models.PROTECT, related_name='usuarios')
    id_brk = models.IntegerField(null=True, blank=True)   # TODO: virar FK quando a tabela existir
    unidade = models.ForeignKey(Unidade, on_delete=models.PROTECT, related_name='usuarios')
    integrante = models.BooleanField(default=True)


class Meta:
        db_table = 'usuarios'
        ordering = ['matricula']
        indexes = [models.Index(fields=['matricula']),]


def __str__(self):
        return f'{self.matricula} - {self.username}'