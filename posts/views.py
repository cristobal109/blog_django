from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def inicio(request):
    """Muestra la página de inicio con los últimos posts publicados."""
    ultimos_posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {
        "posts": ultimos_posts
    }
    return render(request, "posts/inicio.html", context)


def acerca(request):
    """Muestra la página 'Acerca de'."""
    return render(request, "posts/acerca.html")


# ===== CRUD de posts =====

def lista_posts(request):
    """READ: muestra todos los posts, con su estado, para poder gestionarlos."""
    posts = Post.objects.order_by("-fecha_creacion")
    context = {
        "posts": posts
    }
    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, pk):
    """READ: muestra un post individual. Si no existe, devuelve un error 404."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, "posts/detalle_post.html", {"post": post})


def crear_post(request):
    """CREATE: muestra el formulario vacío (GET) o guarda un post nuevo (POST)."""
    if request.method == "POST":
        # request.POST trae los textos y request.FILES trae la imagen
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            messages.success(request, "El post se creó correctamente.")
            return redirect("detalle_post", pk=post.pk)
    else:
        form = PostForm()

    return render(request, "posts/post_form.html", {"form": form})


def editar_post(request, pk):
    """UPDATE: muestra el formulario con los datos actuales (GET) o los guarda (POST)."""
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        # instance=post hace que se modifique el post existente en vez de crear otro
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "El post se actualizó correctamente.")
            return redirect("detalle_post", pk=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, "posts/post_form.html", {"form": form, "post": post})


def eliminar_post(request, pk):
    """DELETE: pide confirmación (GET) y recién borra el post al confirmar (POST)."""
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        messages.success(request, "El post se eliminó correctamente.")
        return redirect("lista_posts")

    return render(request, "posts/post_confirm_delete.html", {"post": post})
