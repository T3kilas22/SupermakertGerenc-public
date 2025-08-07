from django.shortcuts import render, redirect
from app.models import Produto

# Create your views here.
def index(request):
    produtos = Produto.objects.all()
    return render(request, 'index.html', {'produtos': produtos})

def adicionar_produto(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        estoque = request.POST.get('estoque')
        foto = request.FILES.get('foto')
        Produto.addProduto(nome, estoque, foto)
        return redirect('index')
    return render(request, 'index.html')


def vender_produto(request, id):
    if request.method == 'POST':
        quantidade = int(request.POST.get('quantidade'))
        if Produto.vender(id, quantidade):
            return redirect('index')
        else:
            return render(request, 'index.html', {'error': 'Estoque insuficiente'})
    return render(request, 'index.html')

def delete_produto(request, id):
    Produto.deleteProduto(id)
    return redirect('index')