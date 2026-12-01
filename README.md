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

## Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

```
http://127.0.0.1:8000/
```

Para detener el servidor: `Ctrl + C`.

## Páginas del sitio

| Ruta | Página | Template |
|------|--------|----------|
| `/` | Inicio | `posts/inicio.html` |
| `/posts/` | Listado de posts (de ejemplo) | `posts/lista_posts.html` |
| `/acerca/` | Acerca de | `posts/acerca.html` |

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
