from django.contrib import admin
from appDjango.models import CarrinhoItem, Categoria, Contato, Produto, Venda

admin.site.register(Categoria)
admin.site.register(Contato)

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ("nome" , "preco" , "quantidade" , "categoria", "destaque")
    search_fields = ("nome",)
    list_filter = ("preco", "categoria", "destaque")


@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ("usuario", "produto", "quantidade", "total", "criada_em")
    search_fields = ("usuario__username", "produto__nome")
    list_filter = ("criada_em",)


@admin.register(CarrinhoItem)
class CarrinhoItemAdmin(admin.ModelAdmin):
    list_display = ("usuario", "produto", "quantidade", "atualizado_em")
    search_fields = ("usuario__username", "produto__nome")

# Register your models here.
