import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Post

# Carpeta temporal para que las pruebas no ensucien media/
MEDIA_DE_PRUEBA = tempfile.mkdtemp()


def crear_imagen(nombre):
    """Genera una imagen PNG chiquita en memoria."""
    archivo = BytesIO()
    Image.new("RGB", (10, 10), "orange").save(archivo, "PNG")
    return SimpleUploadedFile(nombre, archivo.getvalue(), content_type="image/png")


@override_settings(MEDIA_ROOT=MEDIA_DE_PRUEBA)
class CrudPostTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_DE_PRUEBA, ignore_errors=True)

    def setUp(self):
        self.datos = {
            "titulo": "Post de prueba",
            "contenido": "Contenido",
            "autor": "Cristóbal",
            "estado": "publicado",
        }

    def test_crear_con_imagen_y_verla_en_el_detalle(self):
        self.datos["imagen"] = crear_imagen("uno.png")
        respuesta = self.client.post(reverse("crear_post"), self.datos, follow=True)
        post = Post.objects.get()
        self.assertRedirects(respuesta, reverse("detalle_post", args=[post.pk]))
        self.assertContains(respuesta, post.imagen.url)

    def test_crear_sin_imagen(self):
        respuesta = self.client.post(reverse("crear_post"), self.datos, follow=True)
        self.assertContains(respuesta, "Este post no tiene imagen")
        self.assertContains(self.client.get(reverse("lista_posts")), "Post de prueba")

    def test_editar_y_cambiar_la_imagen(self):
        post = Post.objects.create(**self.datos, imagen=crear_imagen("vieja.png"))
        self.datos.update(titulo="Título nuevo", imagen=crear_imagen("nueva.png"))
        self.client.post(reverse("editar_post", args=[post.pk]), self.datos)
        post.refresh_from_db()
        self.assertEqual(post.titulo, "Título nuevo")
        self.assertIn("nueva", post.imagen.name)

    def test_eliminar_pide_confirmacion(self):
        post = Post.objects.create(**self.datos)
        url = reverse("eliminar_post", args=[post.pk])
        self.assertContains(self.client.get(url), "¿Seguro")
        self.assertTrue(Post.objects.exists())
        self.assertRedirects(self.client.post(url), reverse("lista_posts"))
        self.assertFalse(Post.objects.exists())

    def test_rechaza_un_archivo_que_no_es_imagen(self):
        self.datos["imagen"] = SimpleUploadedFile("nota.txt", b"hola")
        self.client.post(reverse("crear_post"), self.datos)
        self.assertFalse(Post.objects.exists())
