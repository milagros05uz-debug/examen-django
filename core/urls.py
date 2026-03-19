from django.contrib import admin
from django.urls import path
from principal import views # Importamos las vistas que escribimos recién

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/productos/', views.lista_productos), # La ruta para la API JSON
    path('verificar/', views.verificar_numero),      # La ruta para el formulario
]