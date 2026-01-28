from django.shortcuts import render
from typing import Dict, Any
from .services import ver_peliculas

# Create your views here.
def inicio(request):
    
    parametros: Dict[str, str] = {
        'genres': '28',
        'page': '1'
    }
    
    datos: Dict[str, Any] = {
        'titulo': 'Portal de peliculas',
        "encabezado": 'Listado de peliculas',
        'peliculas': ver_peliculas(parametros)
    }
    return render(request, 'peliculas/index.html', datos)