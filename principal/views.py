from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# --- API DE PRODUCTOS (Punto 2) ---
@api_view(['GET'])
def lista_productos(request):
    productos = [
        {"nombre": "Laptop Gamer", "precio": 1500},
        {"nombre": "Mouse Inalámbrico", "precio": 25},
        {"nombre": "Teclado Mecánico", "precio": 80},
    ]
    return Response(productos)

# --- LÓGICA PAR O IMPAR (Punto 1) ---
def verificar_numero(request):
    if request.method == 'POST':
        numero = int(request.POST.get('numero', 0))
        resultado = "Es PAR" if numero % 2 == 0 else "Es IMPAR"
        return JsonResponse({'resultado': resultado})
    return render(request, 'formulario.html')
