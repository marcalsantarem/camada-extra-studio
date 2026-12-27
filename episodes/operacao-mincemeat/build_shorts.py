import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "operacao-mincemeat"


def cilio():
    c = Short(L + "-cilio", "O cílio que entregou os espiões de Hitler", "investigacao", emphasis=[("cílio", "accent"), ("armadilha.", "primary"), ("falsos.", "accent"), ("leu?", "primary"), ("lacre.", "accent"), ("isca.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("caíram"), "cilio2", (.5, .5, 1.1), (.5, .5, 1.3), look="vivo")
    c.reusa("carta", e("1943"), "c06:dentro", .7)
    c.reusa("tubo", e("e colocam"), "c06:corrente", .88)
    c.reusa("mar", e("Os segredos"), "c06:vai", .65)
    c.reusa("grecia", e("Mentira"), "c06:grecia")
    c.foto("sicilia", e("Mas como"), "husky1", (.4, .5, 1.05), (.55, .5, 1.2))
    c.reusa("isca", e("Um só"), "c06:dentro", .55, None, (.2, -.1))
    c.foto("canaris", e("Enfiam"), "canaris", (.5, .4, 1.05), (.5, .35, 1.25))
    c.reusa("haste", e("enrolam"), "c08:haste", .85)
    c.reusa("enrola", e("Sem quebrar"), "c08:enrola", .85)
    c.reusa("lacre", e("Semanas"), "c08:lacre", .7)
    c.reusa("volta", e("O papel"), "c08:lupa", .7)
    c.reusa("sumiu", e("Churchill"), "c08:virgula", .7)
    c.foto("churchill", e("Hitler manda"), "churchill", (.45, .4, 1.05), (.45, .35, 1.25))
    c.foto("tanques", e("E o ataque"), "panzergr", (.3, .5, 1.05), (.5, .5, 1.2))
    c.reusa("tabuleiro", e("Os espiões"), "c09:tabuleiro", 5.6, None, (.05, -.4))
    c.foto("fim", c.fim(1700), "cilio2", (.5, .5, 1.3), (.5, .5, 1.1), look="vivo")
    c.tit(("abre", "Um cílio"), ("carta", "A armadilha"), ("tubo", "Segredos de mentira", "1943"), ("mar", "Um morto no mar"), ("grecia", "“Vai ser na Grécia”"), ("sicilia", "Era na Sicília"), ("isca", "Um cílio no envelope"), ("canaris", "O espião de Hitler"), ("haste", "Haste pela fresta"), ("enrola", "Enrola e puxa"), ("lacre", "Ninguém percebe"), ("volta", "De volta a Londres"), ("sumiu", "E o cílio?"), ("churchill", "“Engoliram a isca”"), ("tanques", "Tanques para a Grécia"), ("tabuleiro", "Ataque na Sicília"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("toque", "carta"), ("passagem", "tubo"), ("vento", "mar"), ("clique", "grecia", 200), ("passagem", "sicilia"), ("toque", "isca"), ("impacto", "canaris"), ("toque", "haste"), ("clique", "enrola"), ("carimbo", "lacre"), ("passagem", "volta"), ("impacto", "sumiu"), ("passagem", "churchill"), ("motor", "tanques"), ("toque", "tabuleiro"), ("impacto", "fim"))
    c.salva()


def nome():
    c = Short(L + "-nome", "O major que nunca existiu devia dinheiro no banco", "contagem", emphasis=[("existiu.", "accent"), ("morto,", "primary"), ("banco,", "accent"), ("devendo.", "primary"), ("Glyndwr", "accent"), ("não.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("ele nunca", 60), "major", (.88, .45, 1.1), (.86, .45, 1.35))
    c.reusa("ficha", e("1943"), "c05:ficha")
    c.foto("guerra", e("O corpo"), "hitler2", (.3, .4, 1.05), (.5, .4, 1.25))
    c.reusa("corpo", e("O nome"), "c04:escritorio", .5, [.72, .8, 0])
    c.reusa("martin", e("A foto"), "c05:meio", .75)
    c.reusa("sosia", e("A noiva"), "c05:sosia")
    c.foto("noiva", e("Tem carta"), "wo", (.6, .5, 1.05), (.6, .4, 1.25))
    c.reusa("cartas", e("Recibo"), "c05:cartas", .7)
    c.foto("anel", e("E uma"), "anel", (.5, .5, 1.05), (.5, .5, 1.3), look="vivo")
    c.reusa("banco", e("Esse é"), "c05:banco")
    c.reusa("espiao", e("Gente"), "c05:perfeito", .75)
    c.reusa("devendo", e("Largam"), "c05:divida")
    c.reusa("mar", e("E os alemães"), "c06:vai", .65)
    c.foto("hitler", e("Mas quem"), "hitler", (.6, .4, 1.05), (.6, .35, 1.25))
    c.reusa("arquivo", e("Glyndwr"), "c10:lendo", .65)
    c.foto("placa", e("Não tinha"), "placa", (.5, .5, 1.05), (.5, .5, 1.25))
    c.reusa("ninguem", e("O major era"), "c10:ninguem", .6)
    c.foto("fim", c.fim(1700), "lapide", (.5, .5, 1.05), (.5, .45, 1.25))
    c.tit(("abre", "Major William Martin"), ("ficha", "Ele nunca existiu"), ("guerra", "Enganar Hitler", "1943"), ("corpo", "Falta inventar a vida"), ("martin", "Um nome comum"), ("sosia", "Foto de um sósia"), ("noiva", "A noiva"), ("cartas", "Carta de amor"), ("anel", "Recibo do anel"), ("banco", "Bronca do banco"), ("espiao", "Espião: tudo em ordem"), ("devendo", "Gente de verdade:"), ("mar", "Perto da Espanha"), ("hitler", "Hitler acredita"), ("arquivo", "50 anos depois"), ("placa", "Glyndwr Michael"), ("ninguem", "Ninguém foi buscar"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("carimbo", "ficha", 300), ("passagem", "guerra"), ("toque", "corpo"), ("clique", "martin"), ("passagem", "sosia"), ("passagem", "noiva"), ("toque", "cartas"), ("clique", "anel"), ("toque", "banco"), ("toque", "espiao"), ("carimbo", "devendo", 200), ("vento", "mar"), ("impacto", "hitler"), ("passagem", "arquivo"), ("impacto", "placa"), ("vento", "ninguem"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["cilio", "nome"]: globals()[f]()
