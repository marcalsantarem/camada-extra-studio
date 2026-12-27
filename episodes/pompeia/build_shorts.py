import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "pompeia"


def almoco():
    c = Short(L + "-almoco", "O almoço que ficou pronto há 2 mil anos", "prova_primeiro", emphasis=[("almoço.", "accent"), ("lanchonete", "primary"), ("caracol.", "accent"), ("enganosa", "primary"), ("Vesúvio", "accent"), ("Esperando", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("Ele está"), "snack3", (.6, .5, 1.02), (.45, .5, 1.12), look="vivo")
    c.reusa("pote", e("Esta é"), "c01:pote", .5)
    c.reusa("lanche", e("Balcão"), "c01:manha", .5)
    c.foto("balcao", e("Na frente"), "snack15", (.7, .5, 1.05), (.5, .5, 1.2))
    c.foto("patos", e("É o"), "snack8", (.2, .5, 1.05), (.3, .5, 1.25), look="vivo")
    c.foto("galo", e("E, dentro"), "snack9", (.5, .5, 1.05), (.6, .5, 1.3), look="vivo")
    c.foto("osso", e("Mas não"), "snack11", (.5, .6, 1.05), (.5, .7, 1.3))
    c.motion("lista", e("Tudo indica"), P("ListaRiscada", y=.42, s=1.08, largura=560, itens=[dict(texto=q, emMs=c.r(w)) for q, w in (("Pato", "Tinha"), ("Porco", "porco"), ("Cabra", "Cabra"), ("Peixe", "Peixe"), ("Caracol", "caracol"))]))
    c.reusa("panela", e("No balcão"), "c03:panela", .75)
    c.foto("cao", e("E, do lado"), "snack13", (.5, .5, 1.05), (.55, .5, 1.3), look="vivo")
    c.reusa("caozinho", e("Então o"), "c03:caozinho", 1.0)
    c.reusa("vulcao", e("e a cinza"), "c01:noite", .6)
    c.foto("aer", e("E, em"), "aer", (.4, .5, 1.05), (.6, .5, 1.2))
    c.foto("fim", c.fim(1700), "snack11", (.5, .7, 1.3), (.5, .6, 1.05), look="vivo")
    c.tit(("abre", "Tem almoço aqui dentro"), ("pote", "Quase 2 mil anos"), ("lanche", "Uma lanchonete", "Pompeia"), ("balcao", "Balcão para a rua"), ("patos", "Patos na propaganda"), ("galo", "O cardápio com foto"), ("osso", "Osso de pato"), ("lista", "No pote"), ("panela", "Tudo no ensopado?"), ("cao", "O cão da pintura"), ("caozinho", "O cão de verdade"), ("vulcao", "O Vesúvio explode"), ("aer", "1/3 ainda enterrado"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("toque", "pote"), ("passagem", "lanche"), ("passagem", "balcao"), ("clique", "patos"), ("clique", "galo"), ("impacto", "osso"), ("clique", "lista", 300), ("toque", "panela"), ("passagem", "cao"), ("impacto", "caozinho"), ("subida", "vulcao"), ("vento", "aer"), ("toque", "fim"))
    c.salva()


def familia():
    c = Short(L + "-familia", "A família de Pompeia que não era uma família", "comparacao", emphasis=[("mãe", "accent"), ("DNA", "primary"), ("gesso.", "accent"), ("homem.", "primary"), ("família.", "accent"), ("colo", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("O DNA"), "c09:colo", .5)
    c.reusa("exame", e("Pompeia, ano"), "c09:dna")
    c.reusa("vulcao", e("A cinza"), "c07:desaba", .6)
    c.foto("ruinas", e("Séculos"), "abb", (.5, .5, 1.05), (.5, .5, 1.25))
    c.reusa("gesso", e("E aparecem"), "c09:gesso", .8)
    c.foto("dobra", e("Numa casa"), "fug", (.5, .55, 1.05), (.5, .65, 1.35))
    c.reusa("escada", e("Perto"), "c09:escada", .5, None, None, corte=(0, .5))
    c.reusa("quatro", e("Mãe, pai"), "c09:escada", .8, corte=(.5, 1))
    c.reusa("rotulos", e("Em 2024"), "c09:rotulos", 1.0, [.25, 1.1, 0])
    c.reusa("dna", e("A mãe era"), "c09:dna")
    c.reusa("naoera", e("Nenhum"), "c09:naoera", .72)
    c.reusa("nenhum", e("Então, quem"), "c09:naoera", .95)
    c.foto("quem", e("Só sobrou"), "neo", (.3, .4, 1.05), (.65, .4, 1.25))
    c.reusa("fim", c.fim(1700), "c09:colo", .5, None, (.2, -.1))
    c.tit(("abre", "Mãe e filho?"), ("exame", "O DNA discorda"), ("vulcao", "O vulcão", "Pompeia, ano 79"), ("ruinas", "Só fica o molde vazio"), ("gesso", "Gesso nos buracos"), ("dobra", "E elas aparecem"), ("escada", "Bracelete de ouro"), ("quatro", "Mais dois"), ("rotulos", "“A família”"), ("dna", "Sai o DNA", "2024"), ("naoera", "Era um homem"), ("nenhum", "Ninguém é parente"), ("quem", "Quem eram?", "Ninguém sabe"), ("fim", "Não era filho dele"))
    c.tx[-1]["endMs"] = c.fim(0) - 300; c.fecho(c.fim(0) - 150)
    c.sons(("impacto", "abre"), ("toque", "exame"), ("subida", "vulcao"), ("vento", "ruinas"), ("clique", "gesso", 300), ("passagem", "dobra"), ("toque", "escada"), ("passagem", "quatro"), ("clique", "rotulos", 200), ("passagem", "dna"), ("impacto", "naoera"), ("impacto", "nenhum"), ("passagem", "quem"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["almoco", "familia"]: globals()[f]()
