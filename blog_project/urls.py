"""
Configuración de URLs del proyecto blog_project.

Las rutas de la app `posts` se definen en posts/urls.py
y se conectan acá usando include().
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("posts.urls")),
]

# Sirve las imágenes subidas (media) solo durante el desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
