from decimal import Decimal
from unittest.mock import patch
from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from appDjango.models import CarrinhoItem, Categoria, Produto, Venda


class CyberLootViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username="player1",
            password="senha123",
        )
        self.staff = User.objects.create_user(
            username="admin1",
            password="senha123",
            is_staff=True,
        )
        self.categoria = Categoria.objects.create(nome="Perifericos")
        self.produto = Produto.objects.create(
            nome="Teclado Cyber",
            preco=Decimal("199.90"),
            quantidade=5,
            categoria=self.categoria,
            destaque=True,
        )

    def test_index_carrega_com_sucesso(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)

    def test_quem_somos_carrega_com_sucesso(self):
        response = self.client.get(reverse("quem_somos"))
        self.assertEqual(response.status_code, 200)

    def test_listar_produto_e_filtro_categoria(self):
        response = self.client.get(reverse("produto"))
        self.assertEqual(response.status_code, 200)

        response_filtrado = self.client.get(
            reverse("produto"),
            {"categoria": self.categoria.id},
        )
        self.assertEqual(response_filtrado.status_code, 200)

    def test_dashboard_exige_staff(self):
        self.client.login(username="player1", password="senha123")
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)

        self.client.login(username="admin1", password="senha123")
        response_admin = self.client.get(reverse("dashboard"))
        self.assertEqual(response_admin.status_code, 200)

    def test_adicionar_e_comprar_produto(self):
        self.client.login(username="player1", password="senha123")

        resp_add = self.client.post(
            reverse("adicionar_carrinho", args=[self.produto.id])
        )
        self.assertEqual(resp_add.status_code, 302)
        self.assertTrue(
            CarrinhoItem.objects.filter(
                usuario=self.user, produto=self.produto
            ).exists()
        )

        resp_buy = self.client.post(
            reverse("comprar_produto", args=[self.produto.id])
        )
        self.assertEqual(resp_buy.status_code, 302)
        self.assertTrue(
            Venda.objects.filter(
                usuario=self.user, produto=self.produto
            ).exists()
        )
        self.produto.refresh_from_db()
        self.assertEqual(self.produto.quantidade, 4)

    def test_perfil_usuario_logado(self):
        self.client.login(username="player1", password="senha123")
        response = self.client.get(reverse("perfil"))
        self.assertEqual(response.status_code, 200)

    def test_avaliacoes_carregam_sem_firebase(self):
        response = self.client.get(reverse("avaliacao"))
        self.assertEqual(response.status_code, 200)

    def test_enviar_avaliacao_sem_firebase(self):
        with patch("api.views.get_db", return_value=None):
            response = self.client.post(
                reverse("avaliacao"),
                {"cliente": "Player", "comentario": "Tudo certo", "nota": "5"},
            )
        self.assertRedirects(response, reverse("avaliacao"))
