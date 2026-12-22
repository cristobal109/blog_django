# Blog Django

Blog web desarrollado con Django, con CRUD de publicaciones y carga de imágenes.

## Descripción

Proyecto Django (`blog_project`) con una aplicación llamada `posts`, que permite crear, ver, editar y eliminar
publicaciones desde el propio sitio. Cada publicación puede tener una imagen.

## Requisitos

- Python 3.10 o superior
- Git

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/cristobal109/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual:

En Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Crear la base de datos (aplica las migraciones y genera `db.sqlite3`):

```bash
python manage.py migrate
```

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

```
http://127.0.0.1:8000/
```

Para detener el servidor: `Ctrl + C`.

## Panel de administración

1. Crear un superusuario (pide nombre de usuario, email y contraseña):

   ```bash
   python manage.py createsuperuser
   ```

2. Iniciar el servidor con `python manage.py runserver`.
3. Entrar a `http://127.0.0.1:8000/admin/` e ingresar con ese usuario.
4. En la sección **Posts** se pueden crear, editar y eliminar publicaciones.

> `db.sqlite3` está en `.gitignore`: cada persona genera su base local con `migrate`.

## Operaciones CRUD

Se hacen desde el sitio, sin entrar al admin:

| Operación | Ruta | Vista | Template |
|-----------|------|-------|----------|
| Listar | `/posts/` | `lista_posts` | `lista_posts.html` |
| Ver detalle | `/posts/<id>/` | `detalle_post` | `detalle_post.html` |
| Crear | `/posts/crear/` | `crear_post` | `post_form.html` |
| Editar | `/posts/<id>/editar/` | `editar_post` | `post_form.html` |
| Eliminar | `/posts/<id>/eliminar/` | `eliminar_post` | `post_confirm_delete.html` |

- Crear y editar usan `PostForm`, un `ModelForm` definido en `posts/forms.py`.
- Eliminar muestra primero una página de confirmación.
- El listado muestra los posts en cualquier estado, para poder gestionarlos. El inicio muestra solo los **publicados**.
- Todavía no hay login: cualquier visitante puede usar estas operaciones.

## Manejo de imágenes

**Dependencia nueva:** `Pillow`, necesaria para usar `ImageField`. Ya está en `requirements.txt`.

Cómo se configuró:

1. En `posts/models.py` se agregó `imagen = models.ImageField(upload_to='posts/', null=True, blank=True)`. Es opcional.
2. Se generó la migración `0002_post_imagen.py`, que se aplica con `python manage.py migrate`.
3. En `settings.py` se definió `MEDIA_URL = '/media/'` (la URL de las imágenes) y `MEDIA_ROOT = BASE_DIR / 'media'` (la carpeta donde se guardan).
4. En `blog_project/urls.py` se usa `static()` para servir los archivos media durante el desarrollo.
5. En `post_form.html` el formulario tiene `enctype="multipart/form-data"`, y las vistas de crear y editar reciben `request.FILES`.
6. Los templates usan `{% if post.imagen %}` para no fallar cuando un post no tiene imagen.

Cómo probarlo:

1. Iniciar el servidor y entrar a `http://127.0.0.1:8000/posts/crear/`.
2. Completar los datos, elegir una imagen y tocar **Guardar**.
3. Se abre el detalle del post con la imagen. El archivo queda en `media/posts/`.
4. Tocar **Editar** y elegir otra imagen para cambiarla, o marcar la casilla **Eliminar** para quitarla.
5. Crear otro post sin imagen: el detalle muestra un mensaje en su lugar.

También hay pruebas automáticas de todo el CRUD:

```bash
python manage.py test
```

> Las imágenes subidas no se guardan en el repositorio (están en `.gitignore`).
> Al reemplazar una imagen o eliminar un post, el archivo anterior queda en `media/posts/`.

## Modelo `Post`

Definido en `posts/models.py`:

| Campo | Tipo | Detalle |
|-------|------|---------|
| `titulo` | `CharField` | Máximo 200 caracteres |
| `contenido` | `TextField` | Texto del post |
| `autor` | `CharField` | Nombre del autor |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True`, se completa sola |
| `estado` | `CharField` con `choices` | Borrador, Publicado o Archivado |
| `imagen` | `ImageField` | Opcional, se guarda en `media/posts/` |

El método `__str__` devuelve el título. En `posts/admin.py`, la clase `PostAdmin`
muestra las columnas título, autor, estado y fecha de creación, con filtros y buscador.

## Páginas del sitio

| Ruta | Página | Template |
|------|--------|----------|
| `/` | Inicio (con los últimos 3 posts publicados) | `posts/inicio.html` |
| `/posts/...` | CRUD de posts (ver [Operaciones CRUD](#operaciones-crud)) | — |
| `/acerca/` | Acerca de | `posts/acerca.html` |
| `/admin/` | Panel de administración de Django | — |

Flujo: **Ruta → Vista → Template → Estático**

- `blog_project/urls.py` conecta las rutas de la app con `include("posts.urls")`.
- `posts/urls.py` define las rutas de cada página.
- `posts/views.py` tiene una función por página que usa `render()`.
- `posts/templates/posts/base.html` es el layout base (menú, `{% load static %}` y `{% block content %}`); las demás páginas lo extienden con `{% extends 'posts/base.html' %}`.
- `posts/static/posts/css/estilos.css` tiene los estilos del sitio.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── media/
│   └── posts/
├── blog_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── migrations/
    │   ├── 0001_initial.py
    │   └── 0002_post_imagen.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── lista_posts.html
    │       ├── detalle_post.html
    │       ├── post_form.html
    │       ├── post_confirm_delete.html
    │       └── acerca.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Aplicaciones

- `posts`: aplicación para manejar las publicaciones del blog (registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`).

## Configuración regional

- `LANGUAGE_CODE = "es-ar"`
- `TIME_ZONE = "America/Argentina/Buenos_Aires"`

## Autor

Cristóbal Pérez Gadano
