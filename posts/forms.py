from django import forms
from .models import Post


class PostForm(forms.ModelForm):

    class Meta:
        model = Post

        fields = [
            'titulo',
            'contenido',
            'autor',
            'seccion',
            'estado',
            'imagen',
            'archivo_pdf',
        ]
