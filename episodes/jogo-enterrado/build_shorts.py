import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "jogo-enterrado"


def pacman():
    c = Short(L + "-pacman", "A Atari fez mais Pac-Man do que existiam videogames", "contagem", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("aparelhos Pac-Man. sobravam convites cinco lixão.".split())], bgm="bgm_quirky", longo=L)
    c.tabela(
        ("abre", "A Atari", "c02:doze", "12 milhões de jogos"),
        ("atari", "1982", "v_atari", "A dona dos videogames", "1982"),
        ("fatia", "tem uns", "c02:fatia", "80% do mercado"),
        ("febre", "E vai", "v_fant", "A febre: Pac-Man"),
        ("dez", "Faça", "c02:dez", "10 milhões de aparelhos"),
        ("doze", "Cartuchos", "c02:doze", "12 milhões de jogos"),
        ("conta", "Se cada", "c02:conta", "Sobram 2 milhões"),
        ("convites", "É como", "c02:convites", "Mais convites que gente", None, dict(sem=lambda x: x["type"] == "panel")),
        ("aposta", "A aposta", "v_alegre", "Comprariam o aparelho?"),
        ("piscam", "Só que", "p_joga", "Os fantasmas piscam", None, dict(card=True)),
        ("vende", "Mesmo assim", "c02:vende", "7 milhões vendidos"),
        ("campeao", "É o", "v_menina", "O campeão"),
        ("sobra", "E sobram", "c02:sobra", "Sobram 5 milhões"),
        ("susto", "O maior", "c05:entupida", "Sucesso e encalhe"),
        ("et", "No mesmo", "cartucho", "Aí veio o E.T."),
        ("fim", "Esse", "c01:trator", ""),
    )
    c.salva()


def semanas():
    c = Short(L + "-semanas", "Ele teve 5 semanas para fazer o jogo do E.T.", "cronologico", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("semanas. Warshaw, Spielberg. testa buraco. terapeuta.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Cinco semanas", "c03:prazo", "5 semanas"),
        ("fone", "Julho", "c03:telefone", "Toca o telefone", "Julho de 1982"),
        ("hsw", "para Howard", "hsw", "Howard Scott Warshaw", "Programador da Atari"),
        ("natal", "O ET", "caixa", "Nas lojas no Natal", None, dict(z=1.0, y=.45)),
        ("seis", "O jogo", "c03:compara", "O anterior: 6 meses", None, dict(layers=[dict(piece="CartoesNumero", props=dict(itens=["6 meses"], em=[200], rotulo="para fazer o jogo anterior"), x=.5, y=.46, scale=1.3)])),
        ("ideia", "Em poucos", "c03:jatinho", "Até Spielberg, de jatinho"),
        ("pacman", "E Spielberg", "c03:spielberg", "“Tipo Pac-Man?”"),
        ("programa", "Warshaw não", "c03:programa", "Ele não muda a ideia"),
        ("teste", "E sem", "c03:etapas", "Ninguém testa"),
        ("buraco", "O problema", "g_poco1", "Um buraco", None, dict(card=True)),
        ("cai", "Você cai", "g_cai2", "Cai", None, dict(card=True)),
        ("sobe", "Sobe devagar", "g_sobe", "Sobe. E cai de novo", None, dict(card=True)),
        ("crianca", "Uma criança", "v_desenho", "1 minuto bastava?", None, dict(x=.75, y=.35)),
        ("encalha", "O jogo encalhou", "c05:cesto", "Encalhou"),
        ("queda", "O mercado", "c09:queda", "O mercado desaba"),
        ("culpa", "E a culpa", "hsw3", "A culpa caiu nele"),
        ("terap", "Warshaw saiu", "c09:terapeuta", "Virou terapeuta"),
        ("fim", "Hoje", "g_sobe", "", None, dict(card=True)),
    )
    c.salva()


for f in sys.argv[1:] or ["pacman", "semanas"]: globals()[f]()
