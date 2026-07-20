from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def formacoes(request):
    return render(request, 'formacoes.html')

def projetos(request):
    return render(request, 'projetos.html')