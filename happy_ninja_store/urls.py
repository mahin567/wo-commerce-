# happy_ninja_store/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static  # <-- Important import

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
]

# This serves static and media files ONLY when DEBUG = True
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)