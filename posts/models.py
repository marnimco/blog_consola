
from django.db import models
from django.core.validators import FileExtensionValidator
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

    archivo_pdf = models.FileField(
        upload_to='libros/',
        blank=True,
        validators=[FileExtensionValidator(['pdf'])]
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

    orden = models.PositiveIntegerField(
        default=100,
        verbose_name="Orden en libros"
    )

    def __str__(self):
        return self.titulo