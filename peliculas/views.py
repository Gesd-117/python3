from django.shortcuts import render
from typing import Dict, Any

# Create your views here.
def inicio(request):
    datos: Dict[str, Any] = {
        'titulo': 'Portal de peliculas',
        "encabezado": 'Listado de peliculas',
    }
    return render(request, 'peliculas/index.html', datos)