import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "db-cooper"


def gravata():
    c = Short(L + "-gravata", "O ladrão perfeito esqueceu a gravata", "investigacao", emphasis=[("gravata", "accent"), ("bomba", "primary"), ("some", "accent"), ("lava.", "primary"), ("titânio", "accent"), ("crachá.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("Mas esqueceu"), "c01:salto", .6)
    c.reusa("poltrona", e("1971"), "c01:gravata", .45)
    c.foto("retrato", e("Pede o"), "retrato", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.reusa("dinheiro", e("Cuidadoso"), "c03:quatro", .6)
    c.reusa("fosforos", e("Depois"), "c09:fosforos", .65)
    c.reusa("pula", e("No banco"), "c01:pula", .5)
    c.reusa("banco", e("E gravata"), "c09:poltrona", .45)
    c.reusa("poeira", e("Quase quarenta"), "c09:poeira", .6)
    c.foto("sem", e("E acham"), "sem", (.4, .5, 1.05), (.6, .5, 1.25))
    c.foto("titanio", e("Quem mexia"), "titanio", (.5, .5, 1.05), (.4, .5, 1.3))
    c.foto("fabrica", e("Não é"), "producao", (.5, .5, 1.05), (.5, .6, 1.3))
    c.reusa("naoprova", e("Mas talvez"), "c09:naoprova")
    c.reusa("engenheiro", e("Ele lembrou"), "c09:engenheiro", .65)
    c.reusa("lembrou", e("E esqueceu"), "c09:fosforos", .7)
    c.reusa("fim", c.fim(1700), "c09:fim", .45)
    c.tit(("abre", "Nunca foi achado", "US$ 200 mil"), ("poltrona", "Esqueceu a gravata"), ("retrato", "O homem de terno", "1971"), ("dinheiro", "Dinheiro e paraquedas"), ("fosforos", "Leva até os fósforos"), ("pula", "Some na noite"), ("banco", "Fica a gravata"), ("poeira", "Poeira do trabalho"), ("sem", "No microscópio", "Quase 40 anos depois"), ("titanio", "Titânio puro"), ("fabrica", "Fábrica de avião"), ("naoprova", "Prova? Só pista"), ("engenheiro", "Ele fazia aviões?"), ("lembrou", "Lembrou disto"))
    c.fecho(c.sc[-1]["startMs"] + 600)
    c.sons(("impacto", "abre"), ("toque", "poltrona"), ("passagem", "retrato"), ("clique", "dinheiro", 300), ("toque", "fosforos"), ("vento", "pula"), ("impacto", "banco"), ("passagem", "poeira"), ("motor", "sem"), ("impacto", "titanio"), ("passagem", "fabrica"), ("carimbo", "naoprova"), ("toque", "engenheiro"), ("clique", "lembrou"), ("impacto", "fim"))
    c.salva()


def menino():
    c = Short(L + "-menino", "O menino que achou o dinheiro do ladrão", "fim_primeiro", emphasis=[("oito", "accent"), ("dinheiro", "primary"), ("Nada.", "accent"), ("maços", "primary"), ("Piorou.", "accent"), ("algas", "primary"), ("complicou.", "accent")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("Nove anos"), "c01:q_menino", .72)
    c.foto("retrato", e("e pulou"), "compb2", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.reusa("pula", e("Procuraram"), "c01:pula", .5)
    c.reusa("helis", e("e até"), "c06:helis", .6)
    c.foto("sr71", e("Nada"), "sr71", (.5, .5, 1.05), (.5, .55, 1.3))
    c.reusa("soldados", e("Até que"), "c06:soldados", .95)
    c.reusa("alisa", e("E bate"), "c08:alisa", .6)
    c.foto("notas", e("O FBI"), "notas", (.4, .5, 1.05), (.6, .5, 1.25))
    c.reusa("quanto", e("Caso"), "c08:quanto")
    c.foto("algas", e("São algas"), "diat", (.4, .5, 1.05), (.6, .5, 1.3), look="vivo")
    c.reusa("meses", e("Ou seja"), "c08:meses")
    c.reusa("naonoite", e("Então, onde"), "c08:naonoite", .7)
    c.reusa("onde", e("O menino"), "c08:onde")
    c.reusa("fim", c.fim(1700), "c01:q_menino", .5, None, (.2, -.1))
    c.tit(("abre", "Ele achou o dinheiro", "8 anos de idade"), ("retrato", "O ladrão", "US$ 200 mil"), ("pula", "Pulou no escuro"), ("helis", "Buscas por toda parte"), ("sr71", "Até avião espião"), ("soldados", "Nada"), ("alisa", "Brian, na areia", "1980"), ("notas", "As notas de verdade"), ("quanto", "Era o dinheiro dele"), ("algas", "Algas nas notas", "2020"), ("meses", "Só na primavera"), ("naonoite", "Não caiu naquela noite"), ("onde", "Onde ficou?"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("passagem", "retrato"), ("vento", "pula"), ("motor", "helis"), ("passagem", "sr71"), ("toque", "soldados"), ("passagem", "alisa"), ("impacto", "notas"), ("carimbo", "quanto", 300), ("impacto", "algas"), ("clique", "meses", 300), ("vento", "naonoite"), ("subida", "onde"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["gravata", "menino"]: globals()[f]()
