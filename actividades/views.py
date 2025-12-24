from django.shortcuts import render
from .models import TonoCabello

def lista_tonos(request):
    # Obtener todos los tonos de cabello de la base de datos
    tonos = TonoCabello.objects.all()
    # Enviarlos al archivo HTML
    return render(request, 'lista_tonos.html', {'tonos': tonos})
