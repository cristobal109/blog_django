# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django (`blog_project`) para construir un blog.
Incluye la configuración base del proyecto (idioma en español y zona horaria de Argentina) y una aplicación llamada `posts`.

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

Solo los posts con estado **Publicado** se muestran en el sitio. Los de estado
**Borrador** o **Archivado** quedan visibles únicamente en el admin.

> `db.sqlite3` está en `.gitignore`: cada persona genera su base local con `migrate`.

## Modelo `Post`

Definido en `posts/models.py`:

| Campo | Tipo | Detalle |
|-------|------|---------|
| `titulo` | `CharField` | Máximo 200 caracteres |
| `contenido` | `TextField` | Texto del post |
| `autor` | `CharField` | Nombre del autor |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True`, se completa sola |
| `estado` | `CharField` con `choices` | Borrador, Publicado o Archivado |

El método `__str__` devuelve el título. En `posts/admin.py`, la clase `PostAdmin`
muestra las columnas título, autor, estado y fecha de creación, con filtros y buscador.

## Páginas del sitio

| Ruta | Página | Template |
|------|--------|----------|
| `/` | Inicio (con los últimos 3 posts publicados) | `posts/inicio.html` |
| `/posts/` | Listado de posts publicados (desde la base de datos) | `posts/lista_posts.html` |
| `/acerca/` | Acerca de | `posts/acerca.html` |
| `/admin/` | Panel de administración de Django | — |

Flujo: **Ruta → Vista → Template → Estático**

- `blog_project/urls.py` conecta las rutas de la app con `include("posts.urls")`.
- `posts/urls.py` define las rutas de cada página.
- `posts/views.py` tiene una función por página que usa `render()`. `lista_posts` consulta los posts con `Post.objects.filter(estado="publicado").order_by("-fecha_creacion")` y los envía al template por contexto.
- `posts/templates/posts/base.html` es el layout base (menú, `{% load static %}` y `{% block content %}`); las demás páginas lo extienden con `{% extends 'posts/base.html' %}`.
- `posts/static/posts/css/estilos.css` tiene los estilos del sitio.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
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
    ├── migrations/
    │   └── 0001_initial.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── templates/
    │   └── posts/
    │       ├── base.html
    │       ├── inicio.html
    │       ├── lista_posts.html
    │       └── acerca.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Aplicaciones

- `posts`: aplicación inicial para manejar las publicaciones del blog (registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`).

## Configuración regional

- `LANGUAGE_CODE = "es-ar"`
- `TIME_ZONE = "America/Argentina/Buenos_Aires"`

## Autor

Cristóbal Pérez Gadano
