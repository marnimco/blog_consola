
from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'autor',
        'seccion',
        'estado',
        'fecha_creacion'
    )

    list_filter = (
        'seccion',
        'estado',
        'fecha_creacion'
    )

    search_fields = (
        'titulo',
        'contenido'
    )