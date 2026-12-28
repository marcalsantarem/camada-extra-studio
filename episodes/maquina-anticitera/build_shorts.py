import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "maquina-anticitera"


def pedra():
    c = Short(L + "-pedra", "A pedra que tinha uma engrenagem dentro", "prova_primeiro", badge="CIENCIA", emphasis=[("engrenagem", "accent"), ("racha.", "primary"), ("relógio.", "accent"), ("celular", "primary"), ("eclipse.", "accent"), ("afundou.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("E ela"), "a1", (.45, .5, 1.05), (.5, .5, 1.4))
    c.foto("praga", e("Em 1900"), "praga3", (.5, .4, 1.05), (.5, .4, 1.25))
    c.reusa("desce", e("Tiram"), "c02:desce", .5)
    c.foto("est", e("E um pedaço"), "efe2", (.5, .3, 1.05), (.5, .25, 1.3))
    c.reusa("largada", e("No museu"), "c02:largada", .9)
    c.reusa("racha", e("aparecem", 60), "c03:racha", .6)
    c.reusa("dentes", e("Quase"), "c01:dentes")
    c.reusa("sabios", e("Teve"), "c03:sabios", .78)
    c.reusa("caiu", e("É como"), "c03:caiu", .5)
    c.reusa("mumia", e("Só com"), "c03:mumia", 1.0)
    c.foto("raio", e("trinta"), "fd", (.5, .5, 1.05), (.5, .5, 1.3))
    c.reusa("trinta", e("Era uma"), "c04:trinta")
    c.foto("maq", e("Então"), "r2", (.5, .5, 1.05), (.5, .45, 1.35))
    c.reusa("outras", e("Porque"), "c08:outras", .75)
    c.reusa("forno", e("Esta"), "c08:forno", .5)
    c.reusa("afunda", e("O pior"), "c08:afunda", .55)
    c.foto("fim", c.fim(1700), "a1", (.5, .5, 1.35), (.5, .5, 1.1))
    c.tit(("abre", "Isto é uma máquina"), ("praga", "1.000 anos antes"), ("desce", "Navio de 2 mil anos", "Grécia, 1900"), ("est", "O tesouro"), ("largada", "“Só uma pedra”"), ("racha", "Ela racha"), ("dentes", "Dentes de relógio"), ("sabios", "Ninguém acredita"), ("caiu", "“Caiu de um barco!”"), ("mumia", "Culpa do turista?"), ("raio", "Raio X"), ("trinta", "30 engrenagens"), ("maq", "Previa eclipses", "Réplica"), ("outras", "Cadê as outras?"), ("forno", "Derretidas"), ("afunda", "Esta afundou"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("clique", "praga"), ("vento", "desce"), ("passagem", "est"), ("toque", "largada"), ("impacto", "racha"), ("clique", "dentes", 200), ("toque", "sabios"), ("passagem", "caiu"), ("impacto", "mumia"), ("subida", "raio"), ("impacto", "trinta"), ("passagem", "maq"), ("toque", "outras"), ("carimbo", "forno"), ("vento", "afunda"), ("impacto", "fim"))
    c.salva()


def olimpiada():
    c = Short(L + "-olimpiada", "O computador de 2 mil anos que sabia das Olimpíadas", "investigacao", badge="CIENCIA", emphasis=[("Olímpicos.", "accent"), ("manivela.", "primary"), ("campeonatos.", "accent"), ("Brasileirão.", "primary"), ("Dodona,", "accent"), ("coração.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("Ele tem"), "r6", (.5, .5, 1.05), (.5, .5, 1.3), look="vivo")
    c.reusa("mar", e("É uma"), "c07:agua", .55)
    c.reusa("caixa", e("Você gira"), "c05:liga", .6)
    c.reusa("giram", e("e ela"), "c05:giram")
    c.reusa("ceu", e("e até"), "c05:sol"); c.sc[-1]["layers"][0]["y"] -= .05
    c.foto("eclipse", e("Aí, em"), "ecl1", (.45, .45, 1.05), (.42, .4, 1.4))
    c.foto("letras", e("E não"), "fd", (.5, .4, 1.15), (.5, .4, 1.5))
    c.reusa("jogos", e("É como"), "c06:jogos"); c.sc[-1]["layers"][0]["y"] -= .05
    c.reusa("nasa", e("Mas, no"), "c06:nasa", 1.0)
    c.foto("corr", e("o de Dodona"), "corr", (.4, .5, 1.05), (.6, .5, 1.25))
    c.reusa("dodona", e("Quem"), "c06:dodona")
    c.reusa("cidades", e("Talvez"), "c06:cidades", 1.0)
    c.reusa("dono", e("O nome"), "c06:dono", .65)
    c.foto("pista", e("o time"), "dod1", (.5, .5, 1.05), (.6, .5, 1.25), look="vivo")
    c.foto("fim", c.fim(1700), "r6", (.5, .5, 1.3), (.5, .5, 1.05), look="vivo")
    c.tit(("abre", "Sabia das Olimpíadas"), ("mar", "2 mil anos"), ("caixa", "Madeira e manivela"), ("giram", "30 engrenagens"), ("ceu", "Sol e Lua"), ("eclipse", "Até eclipse"), ("letras", "Umas letrinhas", "2008"), ("jogos", "Jogos gregos"), ("nasa", "Tipo isso"), ("corr", "Um não combina"), ("dodona", "Dodona"), ("cidades", "Por que logo ela?"), ("dono", "O dono?"), ("pista", "Era de Dodona?"))
    c.fecho(c.sc[-1]["startMs"] + 600)
    c.sons(("impacto", "abre"), ("vento", "mar"), ("clique", "caixa", 300), ("clique", "giram"), ("passagem", "ceu"), ("impacto", "eclipse"), ("passagem", "letras"), ("impacto", "jogos"), ("toque", "nasa"), ("passagem", "corr"), ("vento", "dodona"), ("toque", "cidades"), ("subida", "dono"), ("passagem", "pista"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["pedra", "olimpiada"]: globals()[f]()
