"""
Configuración de URLs del proyecto blog_project.

Las rutas de la app `posts` se definen en posts/urls.py
y se conectan acá usando include().
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("posts.urls")),
]
