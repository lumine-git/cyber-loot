from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from appDjango.models import Produto
from .serializers import ProdutoSerializer
from firebase_config import get_db

@api_view(['GET'])
def listarProdutoApi(request):
    produtos = Produto.objects.all()
    serializer = ProdutoSerializer(produtos,many=True)
    return Response(serializer.data)

@api_view(['GET'])
def buscarProdutoApi(request,id):
    try:
        produto = Produto.objects.get(id=id)

    except Produto.DoesNotExist:
        return Response({'erro': 'Produto não encontrado'},status=status.HTTP_404_NOT_FOUND)

    serializer = ProdutoSerializer(produto)

    return Response(serializer.data)


@api_view(['POST'])
def cadastrarProdutoApi(request):
    serializer = ProdutoSerializer(data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def atualizarProdutoApi(request,id):
    try:
        produto = Produto.objects.get(id=id)
    except Produto.DoesNotExist:
        return Response({'erro': 'Produto não encontrado'},status=status.HTTP_404_NOT_FOUND)

    serializer = ProdutoSerializer(produto, data = request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def deletarProdutoApi(request,id):
    try:
        produto = Produto.objects.get(id=id)
    except Produto.DoesNotExist:
        return Response({'erro':'Produto não encontrado'},status=status.HTTP_404_NOT_FOUND)

    produto.delete()

    return Response({'mensagem':'Produto Excluído com Sucesso'},status=status.HTTP_204_NO_CONTENT)


def avaliacao(request):
    if request.method == 'POST':
        cliente = request.POST.get('cliente')
        comentario = request.POST.get('comentario')
        nota = request.POST.get('nota')

        try:
            db = get_db()
            if db is not None:
                db.collection('avaliacao').add({
                    'cliente': cliente,
                    'comentario': comentario,
                    'nota': int(nota),
                })
        except Exception:
            pass
        return redirect('avaliacao')

    avaliacoes = [
        {'cliente': 'Nexus Player', 'comentario': 'Entrega rapida e setup com visual insano.', 'nota': 5},
        {'cliente': 'Luna RGB', 'comentario': 'Meu teclado chegou perfeito para o campeonato.', 'nota': 5},
        {'cliente': 'Byte Hunter', 'comentario': 'Atendimento top e produtos de qualidade.', 'nota': 4},
    ]

    return render(request, 'avaliacao.html',{'avaliacoes':avaliacoes})
