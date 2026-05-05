from django.shortcuts import render
from .models import Autor, Seccion, Articulo
from .forms import AutorForm, SeccionForm, ArticuloForm

def inicio(request):
    return render(request, "blog/inicio.html")

def form_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            Autor.objects.create(nombre=info['nombre'], apellido=info['apellido'], email=info['email'])
            return render(request, "blog/inicio.html", {"mensaje": "Autor guardado!"})
    else:
        form = AutorForm()
    return render(request, "blog/form_autor.html", {"form": form})

def buscar_articulo(request):
    return render(request, "blog/busqueda.html")

def resultados_busqueda(request):
    if request.GET["titulo"]:
        titulo = request.GET["titulo"]
        articulos = Articulo.objects.filter(titulo__icontains=titulo)
        return render(request, "blog/resultados.html", {"articulos": articulos, "titulo": titulo})
    return render(request, "blog/busqueda.html", {"mensaje": "No enviaste datos"})