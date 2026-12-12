
from django.db import models

from django_prose_editor.fields import ProseEditorField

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

    contenido = ProseEditorField(
        extensions={
            "Bold": True,
            "Italic": True,
            "HardBreak": True,
            "TextAlign": {
                "types": ["paragraph"]
            },
        },
        sanitize=True
    )

    autor = models.CharField(max_length=100)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    imagen = models.ImageField(
    upload_to='posts/',
    null=True,
    blank=True
    )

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