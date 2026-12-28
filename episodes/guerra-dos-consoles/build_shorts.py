import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "guerra-dos-consoles"


def prototipo():
    c = Short(L + "-prototipo", "O PlayStation que rodava cartucho da Nintendo", "prova_primeiro", emphasis=[("PlayStation", "accent"), ("Nintendo", "primary"), ("juntas", "accent"), ("prima", "primary"), ("sótão", "accent"), ("rival", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("Leia"), "proto3", (.72, .5, 1.02), (.66, .5, 1.1))
    c.foto("nome", e("Agora"), "proto3", (.62, .5, 1.25), (.68, .5, 1.6))
    c.foto("encaixe", e("Não"), "protorear", (.6, .35, 1.1), (.62, .3, 1.5))
    c.foto("prova", e("Em"), "proto5", (.5, .4, 1.02), (.45, .55, 1.2))
    c.reusa("junta", e("Só"), "c03:junta", 4.0, [0, .8, 0])
    c.reusa("reler", e("Em 1991"), "c03:reler")
    c.reusa("dia1", e("seguinte", 420), "c04:dia1", 3.9, [0, 1.15, 0])
    c.reusa("dia2", e("noiva", 600), "c04:dia2", 3.9, [0, 1.15, 0], (.2, -.1))
    c.reusa("noiva", e("foi", 450), "c04:noiva", 3.4, [.4, 1.0, 0])
    c.foto("psx", e("Dos"), "psx2", (.5, .5, 1.05), (.55, .55, 1.25))
    c.reusa("sumiram", e("Este"), "c06:duzentos", 3.0, [0, .3, 0], alto=.45)
    c.reusa("falencia", e("acabou", 250), "c10:escritorio", 3.2, [.4, .9, 0])
    c.reusa("sotao", e("Quem"), "c01:sotao", 3.0, [0, .6, 0])
    c.reusa("filho", e("Vendido"), "c10:filho", 3.9, [.1, .8, 0])
    c.reusa("preco", e("ainda", 450), "c01:preco")
    c.foto("fim", c.fala[-1]["endMs"] + 1500, "proto2", (.45, .5, 1.02), (.5, .4, 1.25))
    c.tit(("abre", "Lote de US$ 75"), ("nome", "PlayStation", "Está escrito"), ("encaixe", "Cartucho da Nintendo", "Mas o encaixe é de"), ("prova", "Não é montagem"), ("junta", "Nintendo + Sony", "1988"), ("reler", "Quem manda nos jogos?"), ("noiva", "A Sony levou um fora"), ("psx", "Fez sozinha", "A Sony"), ("sumiram", "Quase todos sumiram"), ("falencia", "Empresa falida"), ("sotao", "Acabou num sótão"), ("filho", "O filho descobriu"), ("preco", "Vendido!"))
    c.tit(("dia1", "1991, dia 1"), ("dia2", "Dia 2"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("cartucho", 2) - 120, "Ainda liga", size=58)); c.fecho(c.t("cartucho", 2))
    c.sons(("impacto", "abre"), ("clique", "nome", 200), ("clique", "encaixe", 200), ("toque", "junta"), ("passagem", "reler"), ("impacto", "dia1"), ("impacto", "dia2"), ("passagem", "psx"), ("subida", "sumiram"), ("carimbo", "falencia", 300), ("toque", "filho"), ("impacto", "preco"), ("clique", "fim"))
    c.salva()


def tectoy():
    c = Short(L + "-tectoy", "O país onde a Sega ganhou a guerra", "comparacao", emphasis=[("Sega", "accent"), ("Brasil", "accent"), ("Tectoy", "primary"), ("Mônica", "accent"), ("Chapolim", "primary"), ("oito", "accent")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("No"), "c08:castelo", 3.4, [.2, 1.1, 0], corte=(0, .5), poe=dict(host=(1.15, None, 1.2)))
    c.reusa("brasil", e("Setembro"), "c07:brasil", desvio=(0, -2), pins=[])
    c.foto("tecto", e("Uma"), "tecto3", (.4, .45, 1.05), (.45, .45, 1.25))
    c.reusa("brinquedos", e("lança"), "c05:barbie", 3.2, [0, 1.1, 0], sem=lambda o: o["position"][2] > .7)
    c.foto("master", e("Montado"), "sms1", (.4, .5, 1.0), (.62, .5, 1.05))
    c.reusa("manaus", e("Nos"), "c08:manaus")
    c.reusa("apanhou", e("Aqui"), "c08:apanhou")
    c.reusa("tempo", e("Foi"), "c08:tempo")
    c.reusa("sofa", e("Tectoy", 320), "c08:sofa", 4.2, [-.1, .9, 0])
    c.reusa("monica", e("Outro"), "c08:heroi", 3.4, [0, 1.0, 0], corte=(.3, .68), poe=dict(host=(-1.0, None, .1)))
    c.reusa("chapolim", e("De"), "c08:heroi", 3.4, [0, 1.0, 0], (.2, 0), corte=(.72, 1), poe=dict(host=(-1.0, None, .1)))
    c.reusa("oitenta", e("resto", 300), "c08:oitenta")
    c.foto("resto", e("Aqui"), "satmega", (.4, .4, 1.05), (.6, .4, 1.2))
    c.foto("venda", e("Até"), "tecto5", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
    c.reusa("milhoes", e("Então"), "c08:oito")
    c.reusa("fim", c.fala[-1]["endMs"] + 1500, "c08:castelo", 3.4, [.2, 1.1, 0], (.22, -.15), poe=dict(host=(.95, None, 1.2)))
    c.tit(("abre", "A Sega perdeu a guerra", "No mundo inteiro"), ("brasil", "Ninguém avisou", "No Brasil"), ("tecto", "Setembro de 1989"), ("brinquedos", "Uma empresa de brinquedos", "Tectoy"), ("master", "Master System"), ("manaus", "Feito em Manaus"), ("tempo", "Só 4 anos depois", "Nintendo no Brasil"), ("sofa", "A Sega virou de casa"), ("monica", "Entra a Mônica", "Troca o herói"), ("chapolim", "E o Chapolim"), ("oitenta", "8 em cada 10 consoles", "Vendidos no Brasil"), ("resto", "Saiu de linha", "Resto do mundo"), ("venda", "Continuou à venda", "Brasil"), ("milhoes", "Vendidos no Brasil", "Até 2016"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("estava", 2) - 250, "A Sega ganhou?", size=58)); c.fecho(c.t("estava", 2) - 130)
    c.sons(("impacto", "abre"), ("passagem", "brasil"), ("clique", "tecto"), ("toque", "master"), ("passagem", "manaus"), ("impacto", "apanhou", 300), ("clique", "tempo", 300), ("toque", "sofa"), ("clique", "monica", 300), ("clique", "chapolim", 300), ("subida", "oitenta"), ("passagem", "resto"), ("impacto", "milhoes", 700), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["prototipo", "tectoy"]: globals()[f]()
