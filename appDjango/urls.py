from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('quem-somos', views.quem_somos, name="quemsomos"),
    path('categoria', views.listarCategoria, name = "categoria"),
    path('add-cat', views.addcat, name = "addcat"),
    path('edit-cat/<int:id_cat>', views.editcat ,name="editcat"),
    path('del-cat/<int:cat_id>', views.delcat, name = "delcat"),
    path('confirmarexcluirCat/<int:cat_id>', views.confirmarExcluirCat, name="confirmarExcluirCat"),


    path('contato',views.formcont,name="contato"),
    path('listar-e-excluir',views.listExcluir,name="listExcluir"),
    path('del-cont/<int:id_cont>',views.deletarcont,name="delcont"),
    path('confirmarexcluirCont/<int:id_cont>', views.confirmarExcluirCont, name="confirmarExcluirCont"),

    path('add-produto',views.addProduto, name="addproduto"),
    path('produto',views.listarProduto, name="produto"),
    path('comprar/<int:id_prod>',views.comprarProduto, name="comprarproduto"),
    path('carrinho',views.carrinho, name="carrinho"),
    path('carrinho/adicionar/<int:id_prod>',views.adicionarCarrinho, name="adicionarcarrinho"),
    path('carrinho/atualizar/<int:item_id>',views.atualizarCarrinho, name="atualizarcarrinho"),
    path('carrinho/remover/<int:item_id>',views.removerCarrinho, name="removercarrinho"),
    path('carrinho/finalizar',views.finalizarCompra, name="finalizarcompra"),
    path('edit-prod/<int:id_prod>',views.prodEditar, name="prodEditar"),
    path('del-prod/<int:id_prod>',views.delprod,name="delprod"),
    path('confirmarexcluirProd/<int:id_prod>', views.confirmarExcluirProd, name="confirmarDelProd"),

    path('usuario',views.listarUsuario, name="usuario"),
    path('perfil',views.perfil, name="perfil"),
    path('perfil/editar',views.editarPerfil, name="editarperfil"),
    path('criarconta',views.criarconta,name="criarconta"),
    path('editarUsuario/<int:u_id>',views.editarUsuario,name="editusuario"),
    path('deletarUsuario/<int:u_id>',views.deletarUsuario,name="deleteusuario"),
    path('confirmarExcluirUsuario/<int:u_id>',views.confirmarExcluirUsuario,name="confirmarDelUsu"),
    path('vendas',views.listarVendas,name="vendas"),
    path("dashboards", views.dashboard, name="dashboard"),
]
