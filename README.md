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
    └── views.py
```

## Aplicaciones

- `posts`: aplicación inicial para manejar las publicaciones del blog (registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`).

## Configuración regional

- `LANGUAGE_CODE = "es-ar"`
- `TIME_ZONE = "America/Argentina/Buenos_Aires"`

## Autor

Cristóbal Pérez Gadano
