from django.contrib import admin
from django.urls import path
from actividades.views import lista_actividades  # Importamos la vista

urlpatterns = [
    path('admin/', admin.site.url)
]

urlpatterns = [
    path('', views.lista_tonos, name='lista_tonos'),
]
