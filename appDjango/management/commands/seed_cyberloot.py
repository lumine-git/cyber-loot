from django.core.management.base import BaseCommand

from appDjango.models import Categoria, Produto


class Command(BaseCommand):
    help = 'Cria categorias e produtos iniciais para a loja Cyber Loot.'

    def handle(self, *args, **options):
        categorias = [
            'Teclados gamers',
            'Mouse gamers',
            'Headsets',
            'Cadeiras gamers',
            'Monitores',
            'Controles',
            'Acessorios RGB',
        ]

        categorias_db = {}
        for nome in categorias:
            categoria, _ = Categoria.objects.get_or_create(nome=nome)
            categorias_db[nome] = categoria

        produtos = [
            ('Teclado NeonStrike K87', 'Teclado mecanico compacto com switches rapidos, iluminacao RGB e estrutura reforcada.', 349.90, 14, 'Teclados gamers', True),
            ('Mouse PulseFire X', 'Mouse gamer leve com sensor de alta precisao e laterais texturizadas para mira competitiva.', 189.90, 22, 'Mouse gamers', True),
            ('Headset VoidWave 7.1', 'Headset com som surround, microfone flexivel e almofadas confortaveis para longas partidas.', 299.90, 11, 'Headsets', True),
            ('Cadeira Cyber Throne', 'Cadeira gamer ergonomica com apoio lombar, acabamento premium e visual futurista.', 1299.90, 5, 'Cadeiras gamers', True),
            ('Monitor Quantum 27', 'Monitor gamer 27 polegadas com alta taxa de atualizacao para gameplay fluido.', 1699.90, 7, 'Monitores', True),
            ('Controle Arcade Core', 'Controle sem fio com pegada confortavel para PC e jogos competitivos.', 259.90, 18, 'Controles', False),
            ('Kit Aura RGB', 'Fitas e controladora RGB para transformar qualquer setup em uma estacao cyberpunk.', 149.90, 30, 'Acessorios RGB', False),
        ]

        criados = 0
        for nome, descricao, preco, quantidade, categoria_nome, destaque in produtos:
            _, created = Produto.objects.get_or_create(
                nome=nome,
                defaults={
                    'descricao': descricao,
                    'preco': preco,
                    'quantidade': quantidade,
                    'categoria': categorias_db[categoria_nome],
                    'destaque': destaque,
                },
            )
            if created:
                criados += 1

        self.stdout.write(self.style.SUCCESS(f'Cyber Loot pronto: {criados} produtos criados.'))
