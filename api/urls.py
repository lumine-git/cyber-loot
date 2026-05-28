from django.urls import path
from . import views

urlpatterns = [
    path('produtos/',views.listarProdutoApi,name='apiProduto'),
    path('produtos/<int:id>/',views.buscarProdutoApi,name='apiBuscarProduto'),
    path('produtos/cadastrar/',views.cadastrarProdutoApi,name='apiCadastrarProduto'),
    path('produtos/atualizar/<int:id>',views.atualizarProdutoApi,name='apiAtualizarProduto'),
    path('produtos/deletar/<int:id>',views.deletarProdutoApi,name='apiDeletarProduto'),
    path('avaliacao/', views.avaliacao ,name="avaliacao"),

]