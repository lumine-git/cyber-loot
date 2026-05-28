from decimal import Decimal

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import Group
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import get_object_or_404, render,redirect
from django.urls import reverse_lazy

from appDjango.models import CarrinhoItem
from appDjango.models import Categoria
from appDjango.models import Contato
from appDjango.models import Produto
from appDjango.models import Venda
from appDjango.forms import FormCategoria
from appDjango.forms import FormContato
from appDjango.forms import FormProduto
from appDjango.forms import FormUsuario 
from appDjango.forms import FormEditarUsuario


class CyberLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        if self.request.user.is_staff or self.request.user.is_superuser:
            return reverse_lazy('dashboard')
        return reverse_lazy('index')


@staff_member_required(login_url="login")
def dashboard(request):
    contexto = {
        'total_usuarios': User.objects.count(),
        'total_produtos': Produto.objects.count(),
        'total_categorias': Categoria.objects.count(),
        'total_vendas': Venda.objects.count(),
        'total_contatos': Contato.objects.count(),
        'vendas_recentes': Venda.objects.select_related('usuario', 'produto')[:6],
    }
    return render(request, "dashboard.html", contexto)

def index(request):
    destaques = Produto.objects.select_related('categoria').filter(destaque=True)[:6]
    if not destaques:
        destaques = Produto.objects.select_related('categoria')[:6]

    avaliacoes = [
        {'cliente': 'Nexus Player', 'comentario': 'Entrega rapida e setup com visual insano.', 'nota': 5},
        {'cliente': 'Luna RGB', 'comentario': 'Meu teclado chegou perfeito para o campeonato.', 'nota': 5},
        {'cliente': 'Byte Hunter', 'comentario': 'Atendimento top e produtos de qualidade.', 'nota': 4},
    ]
    return render(request, 'index.html', {'destaques': destaques, 'avaliacoes': avaliacoes})


def quem_somos(request):
    return render(request, 'quem-somos.html')

@staff_member_required(login_url="login")
def listarCategoria(request):
    _categorias = Categoria.objects.all()
    return render(request,'categoria.html',{'categorias':_categorias})

@staff_member_required(login_url="login")
def delcat(request,cat_id):
       return render(request, 'confirmarExcluircat.html', {'cat_id': cat_id})

@staff_member_required(login_url="login")
def confirmarExcluirCat(request, cat_id):
    _categoria = get_object_or_404(Categoria, id=cat_id)
    _categoria.delete()
    messages.success(request, 'Categoria removida com sucesso.')
    return redirect('categoria')

@staff_member_required(login_url="login")
def delprod(request,id_prod):
    return render(request, 'confirmarExcluirProd.html', {'id_prod': id_prod})
  
@staff_member_required(login_url="login")
def confirmarExcluirProd(request, id_prod):
  _produto = get_object_or_404(Produto, id=id_prod)
  _produto.delete()
  messages.success(request, 'Produto removido com sucesso.')
  return redirect('produto')
  
@staff_member_required(login_url="login")
def addcat(request):
    formulario = FormCategoria(request.POST or None)
    if request.POST:
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Categoria salva com sucesso.')
            return redirect('categoria')
    return render(request,'add-categoria.html',{'form':formulario})

@staff_member_required(login_url="login")
def editcat(request,id_cat):
    _categoria = get_object_or_404(Categoria, id=id_cat)
    formulario = FormCategoria(request.POST or None, instance = _categoria)
    if request.POST:
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Categoria atualizada com sucesso.')
            return redirect('categoria')
    return render(request,"editarcategoria.html",{'form':formulario})

@staff_member_required(login_url="login")
def listExcluir(request):
    _cont = Contato.objects.all()
    return render(request, 'listExcluir.html', {'cont': _cont})

@login_required
def formcont(request):
    formulario = FormContato(request.POST or None)
    if request.POST:
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Mensagem enviada para a Cyber Loot.')
            return redirect('index')
    return render(request,"formulariodoContato.html",{'form':formulario})

@staff_member_required(login_url="login")
def deletarcont(request,id_cont):
      return render(request, 'confirmarExcluirCont.html', {'id_cont': id_cont})

@staff_member_required(login_url="login")
def confirmarExcluirCont(request,id_cont):
    _contato = get_object_or_404(Contato, id=id_cont)
    _contato.delete()
    messages.success(request, 'Contato removido com sucesso.')
    return redirect('listExcluir')

@staff_member_required(login_url="login")
def addProduto(request):
    if request.method == 'POST':
        form = FormProduto(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto cadastrado com sucesso.')
            return redirect('produto')
    else:
        form = FormProduto()

    return render(request, 'add-produto.html',{'form':form})

def listarProduto(request):
    categoria_id = request.GET.get('categoria')
    _produtos = Produto.objects.select_related('categoria').all()
    if categoria_id:
        _produtos = _produtos.filter(categoria_id=categoria_id)
    categorias = Categoria.objects.all()
    return render (request, 'produto.html',{'produtos':_produtos, 'categorias': categorias, 'categoria_selecionada': categoria_id})
    
@staff_member_required(login_url="login")
def prodEditar(request,id_prod):
    _produto = get_object_or_404(Produto, id=id_prod)
    formulario = FormProduto(request.POST or None, request.FILES or None, instance = _produto)
    if request.POST:
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Produto atualizado com sucesso.')
            return redirect('produto')
    return render(request,"prodEditar.html",{'form':formulario})

def criarconta(request):
    if request.POST:
        formulario = FormUsuario(request.POST or None)
        if formulario.is_valid():
            usuario = formulario.save()
            grupo_cliente, _ = Group.objects.get_or_create(name="Cliente")
            usuario.groups.add(grupo_cliente)
            login(request, usuario)
            messages.success(request, 'Conta criada. Voce ja esta logado na Cyber Loot.')
            return redirect('index')
    else:
        formulario = FormUsuario()
    return render(request,'criarconta.html',{'form':formulario})

@staff_member_required(login_url="login")
def listarUsuario(request):
    _Usuario = User.objects.all()
    return render (request, 'usuario.html',{'usuario':_Usuario})

@staff_member_required(login_url="login")
def editarUsuario(request,u_id):
    _Usuario = get_object_or_404(User, id=u_id)
    formulario = FormEditarUsuario(request.POST or None, instance = _Usuario)
    if request.POST:
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Usuario atualizado com sucesso.')
            return redirect('usuario')
    return render(request,'editarUsu.html',{'form':formulario})

@staff_member_required(login_url="login")
def deletarUsuario(request,u_id):
    return render(request, 'confirmarExcluirUsuario.html', {'u_id': u_id})


@staff_member_required(login_url="login")
def confirmarExcluirUsuario(request,u_id):
    _Usuario = get_object_or_404(User, id=u_id)
    _Usuario.delete()
    messages.success(request, 'Usuario removido com sucesso.')
    return redirect('usuario')


@login_required
def perfil(request):
    vendas = Venda.objects.select_related('produto').filter(usuario=request.user)
    total_gasto = sum((venda.total for venda in vendas), Decimal('0.00'))
    return render(request, 'perfil.html', {'vendas': vendas, 'total_gasto': total_gasto})


@login_required
def editarPerfil(request):
    formulario = FormEditarUsuario(request.POST or None, instance=request.user)
    if request.method == 'POST' and formulario.is_valid():
        formulario.save()
        messages.success(request, 'Perfil atualizado com sucesso.')
        return redirect('perfil')
    return render(request, 'editar-perfil.html', {'form': formulario})


def _cart_context(usuario):
    itens = CarrinhoItem.objects.select_related('produto', 'produto__categoria').filter(usuario=usuario)
    total = sum((item.subtotal for item in itens), Decimal('0.00'))
    return itens, total


@login_required
def carrinho(request):
    itens, total = _cart_context(request.user)
    return render(request, 'carrinho.html', {'itens': itens, 'total': total})


@login_required
def adicionarCarrinho(request, id_prod):
    produto = get_object_or_404(Produto, id=id_prod)
    if not produto.em_estoque:
        messages.error(request, 'Este item esta sem estoque no momento.')
        return redirect('produto')

    item, created = CarrinhoItem.objects.get_or_create(
        usuario=request.user,
        produto=produto,
        defaults={'quantidade': 1},
    )
    if not created:
        if item.quantidade >= produto.quantidade:
            messages.warning(request, 'Voce ja adicionou todo o estoque disponivel desse produto.')
        else:
            item.quantidade += 1
            item.save(update_fields=['quantidade'])

    messages.success(request, f'{produto.nome} adicionado ao carrinho.')
    return redirect('carrinho')


@login_required
def atualizarCarrinho(request, item_id):
    item = get_object_or_404(CarrinhoItem, id=item_id, usuario=request.user)
    if request.method == 'POST':
        try:
            quantidade = int(request.POST.get('quantidade', 1))
        except ValueError:
            quantidade = 1
        quantidade = max(1, quantidade)
        if quantidade > item.produto.quantidade:
            quantidade = item.produto.quantidade
            messages.warning(request, 'Quantidade ajustada ao estoque disponivel.')
        item.quantidade = quantidade
        item.save(update_fields=['quantidade'])
        messages.success(request, 'Carrinho atualizado.')
    return redirect('carrinho')


@login_required
def removerCarrinho(request, item_id):
    item = get_object_or_404(CarrinhoItem, id=item_id, usuario=request.user)
    item.delete()
    messages.success(request, 'Produto removido do carrinho.')
    return redirect('carrinho')


@login_required
@transaction.atomic
def finalizarCompra(request):
    itens = CarrinhoItem.objects.select_related('produto').select_for_update().filter(usuario=request.user)
    if not itens.exists():
        messages.warning(request, 'Seu carrinho esta vazio.')
        return redirect('carrinho')

    for item in itens:
        produto = Produto.objects.select_for_update().get(id=item.produto_id)
        if item.quantidade > produto.quantidade:
            messages.error(request, f'Estoque insuficiente para {produto.nome}.')
            return redirect('carrinho')

    for item in itens:
        produto = Produto.objects.select_for_update().get(id=item.produto_id)
        produto.quantidade -= item.quantidade
        produto.save(update_fields=['quantidade'])
        Venda.objects.create(
            usuario=request.user,
            produto=produto,
            quantidade=item.quantidade,
            preco_unitario=produto.preco,
            total=produto.preco * item.quantidade,
        )

    itens.delete()
    messages.success(request, 'Compra finalizada. Seu loot foi registrado no perfil.')
    return redirect('perfil')


@login_required
@transaction.atomic
def comprarProduto(request, id_prod):
    produto = get_object_or_404(Produto.objects.select_for_update(), id=id_prod)
    if not produto.em_estoque:
        messages.error(request, 'Este item esta sem estoque no momento.')
        return redirect('produto')

    quantidade = 1
    produto.quantidade -= quantidade
    produto.save(update_fields=['quantidade'])

    Venda.objects.create(
        usuario=request.user,
        produto=produto,
        quantidade=quantidade,
        preco_unitario=produto.preco,
        total=produto.preco * quantidade,
    )
    messages.success(request, f'Compra de {produto.nome} finalizada. Loot garantido!')
    return redirect('perfil')


@staff_member_required(login_url="login")
def listarVendas(request):
    vendas = Venda.objects.select_related('usuario', 'produto')
    return render(request, 'vendas.html', {'vendas': vendas})
