from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario basado en el modelo Post. Se usa para crear y para editar."""

    class Meta:
        model = Post
        fields = ["titulo", "contenido", "autor", "estado", "imagen"]
        labels = {
            "titulo": "Título",
            "contenido": "Contenido",
            "autor": "Autor",
            "estado": "Estado",
            "imagen": "Imagen (opcional)",
        }
        widgets = {
            "contenido": forms.Textarea(attrs={"rows": 8}),
        }
