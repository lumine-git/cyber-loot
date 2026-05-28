from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Contato(models.Model):
    nome = models.CharField(max_length=100)
    assunto = models.CharField(max_length=100)
    email = models.CharField(max_length=200)
    mensagem = models.CharField(max_length=1000)
    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, default='')
    imagem = models.ImageField(upload_to='imgProduto/', blank=True, null=True)
    quantidade = models.IntegerField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    destaque = models.BooleanField(default=False)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank= True
    )

    def __str__(self):
        return self.nome

    @property
    def em_estoque(self):
        return self.quantidade > 0


class Venda(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vendas')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name='vendas')
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    criada_em = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-criada_em']

    def __str__(self):
        return f'{self.usuario.username} comprou {self.produto.nome}'


class CarrinhoItem(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='itens_carrinho')
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='itens_carrinho')
    quantidade = models.PositiveIntegerField(default=1)
    criado_em = models.DateTimeField(default=timezone.now)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('usuario', 'produto')
        ordering = ['-atualizado_em']

    def __str__(self):
        return f'{self.quantidade}x {self.produto.nome} no carrinho de {self.usuario.username}'

    @property
    def subtotal(self):
        return self.produto.preco * self.quantidade
