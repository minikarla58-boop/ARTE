from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator

class User(AbstractUser):
    # Campos adicionales para el registro
    nombre_real = models.CharField(max_length=150)
    apodo = models.CharField(max_length=50, unique=True)
    direccion = models.TextField()
    tiene_descuento_primera_compra = models.BooleanField(default=True)

class ArtProduct(models.Model):
    TIPO_CHOICES = [('DIGITAL', 'Digital'), ('FISICO', 'Físico')]
    LICENCIA_CHOICES = [('PERSONAL', 'Personal'), ('COMERCIAL', 'Comercial')]
    
    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField()
    
    # Campos para productos físicos
    embalaje = models.CharField(max_length=100, blank=True, null=True)
    empresa_envio = models.CharField(max_length=100, blank=True, null=True)
    tiempo_entrega_dias = models.IntegerField(default=7)
    
    # Campos para productos digitales
    archivo_zip = models.FileField(upload_to='art_digital/', blank=True, null=True)
    licencia = models.CharField(max_length=10, choices=LICENCIA_CHOICES, default='PERSONAL')

    def __str__(self):
        return self.titulo

class Commission(models.Model):
    ESTADO_CHOICES = [('SOLICITADO', 'Solicitado'), ('EN_PROCESO', 'En Proceso'), ('FINALIZADO', 'Finalizado')]
    
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    tema = models.CharField(max_length=255)
    estilo = models.CharField(max_length=100)
    paleta_colores = models.CharField(max_length=200)
    referencias = models.URLField(blank=True)
    
    # Matriz de Complejidad
    num_personajes = models.IntegerField(default=1)
    con_fondo_detallado = models.BooleanField(default=False)
    
    # Control de Revisiones
    revisiones_incluidas = models.IntegerField(default=3)
    revisiones_extras_realizadas = models.IntegerField(default=0)
    costo_por_revision_extra = models.DecimalField(max_digits=6, decimal_places=2, default=15.00)
    
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='SOLICITADO')
    precio_final = models.DecimalField(max_digits=10, decimal_places=2, editable=False)

    def save(self, *args, **kwargs):
        # Lógica de Cotización: Base $50 + $20 por personaje extra + $30 si hay fondo
        base = 50
        extra_personajes = (self.num_personajes - 1) * 20
        extra_fondo = 30 if self.con_fondo_detallado else 0
        extra_revisiones = self.revisiones_extras_realizadas * self.costo_por_revision_extra
        
        self.precio_final = base + extra_personajes + extra_fondo + extra_revisiones
        super().save(*args, **kwargs)