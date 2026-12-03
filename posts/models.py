
from django.db import models


class Post(models.Model):

    ESTADOS = [
        ('borrador', 'Borrador'),
        ('publicado', 'Publicado'),
        ('archivado', 'Archivado'),
    ]

    SECCIONES = [
        ('sobre_mi', 'Sobre mí'),
        ('libros', 'Libros'),
        ('poemas', 'Poemas'),
    ]

    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='borrador'
    )

    seccion = models.CharField(
        max_length=20,
        choices=SECCIONES,
        default='poemas'
    )

    def __str__(self):
        return self.titulo