from django.shortcuts import render


def inicio(request):
    """Muestra la página de inicio del blog."""
    return render(request, "posts/inicio.html")


def lista_posts(request):
    """Muestra un listado de posts de ejemplo (todavía sin base de datos)."""
    posts = [
        {
            "titulo": "Mis primeros pasos con Python",
            "autor": "Cristóbal",
            "resumen": "Cómo arranqué a programar: variables, listas y mis primeros scripts.",
        },
        {
            "titulo": "Del blog por consola a la web",
            "autor": "Cristóbal",
            "resumen": "El camino desde un sistema en la terminal hasta este sitio hecho con Django.",
        },
        {
            "titulo": "Templates y herencia en Django",
            "autor": "Cristóbal",
            "resumen": "Por qué conviene tener un base.html y cómo lo extienden las demás páginas.",
        },
    ]
    return render(request, "posts/lista_posts.html", {"posts": posts})


def acerca(request):
    """Muestra la página 'Acerca de'."""
    return render(request, "posts/acerca.html")
