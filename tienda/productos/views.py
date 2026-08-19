from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def inicio(request):
 return HttpResponse("Bienvenido a Tienda Django")

# productos/views.py
from django.http import HttpResponse
def inicio(request):
 return HttpResponse("Bienvenido a Tienda Django")
def acerca(request):
 return HttpResponse("Programación Back End - TI3041")

# productos/views.py
from django.http import HttpResponse
def inicio(request):
 return HttpResponse("Bienvenido a Tienda Django")
def acerca(request):
 return HttpResponse("Programación Back End - TI3041")

from django.http import HttpResponse
def lista(request):
 return HttpResponse("Catálogo de productos")
def detalle(request, id):
 return HttpResponse(f"Mostrando producto número {id}")
def categoria(request, nombre):
 return HttpResponse(f"Categoría seleccionada: {nombre}")
def oferta(request, porcentaje):
 return HttpResponse(f"Oferta disponible: {porcentaje}% de descuento")

