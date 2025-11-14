from django.shortcuts import render
from django.http import HttpResponse    
from .models import carta
# Create your views here.

def ver_cartas(request):
    if request.method == 'POST':
            nome_carta = request.POST.get('carta')
            descricao_carta = request.POST.get('descrição')

            nova_carta = carta(nome=nome_carta, descricao=descricao_carta)
            carta.save(nova_carta)
    return render(request, 'ver_cartas.html')


def ver_golem(request):
    return render(request, 'golem.html')