import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "chernobyl"


def botao():
    c = Short(L + "-botao", "O botão de desligar que explodiu Chernobyl", "investigacao", badge="CIENCIA", emphasis=[("desligar.", "accent"), ("explode.", "primary"), ("grafite.", "accent"), ("acelera.", "primary"), ("defeito", "accent"), ("voa.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("Segundos"), "c01:aperta", .66)
    c.reusa("explode", e("Como"), "c05:explosao", .55)
    c.foto("usina", e("Quem"), "iaea1", (.5, .4, 1.02), (.5, .5, 1.25))
    c.reusa("barras", e("Naquela"), "c04:barras", .55)
    c.foto("noite", e("quase"), "i35", (.45, .5, 1.05), (.5, .5, 1.2))
    c.reusa("cima", e("O botão"), "c04:apagado", .5)
    c.reusa("botao", e("Só que"), "c05:azcinco", .7)
    c.reusa("ponta", e("E nesse"), "c05:ponta", .92)
    c.reusa("acelera", e("A potência"), "c05:acelera", .5)
    c.reusa("dispara", e("A tampa"), "c05:dispara")
    c.reusa("tampa", e("A culpa"), "c05:tampa", .55)
    c.reusa("culpa", e("Mas"), "c01:culpa", .8)
    c.foto("igna", e("o mesmo"), "igna", (.45, .6, 1.05), (.5, .65, 1.25), look="vivo")
    c.reusa("teste83", e("Quem"), "c10:teste83", .5)
    c.reusa("gaveta", e("Quem estava"), "c10:gaveta", .6)
    c.foto("painel", e("E o"), "i43", (.5, .6, 1.02), (.4, .6, 1.2))
    c.reusa("fim", c.fim(1900), "c01:q_botao", .6)
    c.tit(("abre", "Botão de desligar", "Chernobyl, 1986"), ("explode", "Segundos depois"), ("usina", "Como assim?"), ("barras", "Desceu, freou", "Barras de controle"), ("noite", "Um teste de segurança"), ("cima", "Quase todas em cima"), ("botao", "Desce tudo de uma vez"), ("ponta", "O defeito"), ("acelera", "O freio acelera"), ("dispara", "10 vezes o máximo"), ("tampa", "1.000 toneladas"), ("culpa", "“Culpa deles”"), ("igna", "Outra usina, 1983", "3 anos antes"), ("teste83", "O mesmo defeito"), ("gaveta", "Ficaram sabendo", "Os projetistas"), ("painel", "Ninguém avisou", "Quem operava"))
    c.fecho(c.fala[-1]["endMs"] - 500)
    c.sons(("impacto", "abre"), ("impacto", "explode", 200), ("passagem", "usina"), ("clique", "barras", 300), ("passagem", "noite"), ("toque", "cima"), ("clique", "botao", 300), ("impacto", "ponta", 300), ("subida", "acelera"), ("subida", "dispara"), ("impacto", "tampa"), ("carimbo", "culpa", 300), ("passagem", "igna"), ("subida", "teste83"), ("carimbo", "gaveta", 300), ("passagem", "painel"), ("impacto", "fim"))
    c.salva()


def sapato():
    c = Short(L + "-sapato", "O sapato que entregou Chernobyl ao mundo", "investigacao", emphasis=[("sapato.", "accent"), ("dispara.", "primary"), ("rua.", "accent"), ("vizinho.", "primary"), ("não.", "accent"), ("silêncio,", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("Na Suécia"), "c08:sapato", .92)
    c.reusa("suecia", e("Um funcionário"), "c08:suecia")
    c.foto("fors", e("passa"), "fors", (.4, .5, 1.05), (.5, .45, 1.25))
    c.reusa("alarme", e("O problema"), "c08:alarme", .55)
    c.reusa("sapato", e("Tinha"), "c07:sapato", .7, None, (.35, .1))
    c.foto("rua", e("É como"), "mus3", (.5, .6, 1.02), (.5, .5, 1.2), look="escuro")
    c.reusa("vizinho", e("Os suecos"), "c08:vizinho", .8)
    c.foto("reviram", e("Então"), "fors", (.75, .5, 1.3), (.6, .4, 1.5), look="contraste")
    c.reusa("vento", e("Perguntam"), "c08:vento")
    c.reusa("pergunta", e("Mas"), "c08:pergunta")
    c.foto("usina", e("Só quando"), "iaea1", (.5, .5, 1.25), (.5, .4, 1.02))
    c.reusa("alerta", e("Às"), "c07:silencio")
    c.reusa("jornal", e("Dois dias"), "c08:telejornal", .7)
    c.reusa("aviso", e("E se"), "c08:aviso")
    c.reusa("fim", c.fim(1700), "c08:sapato", .92, None, (.2, -.15))
    c.tit(("abre", "Descobriu o desastre", "Um sapato"), ("suecia", "28 de abril de 1986", "Suécia"), ("fors", "Usina de Forsmark"), ("alarme", "O alarme dispara"), ("sapato", "O problema: o sapato"), ("rua", "Radiação vinda da rua"), ("vizinho", "O fogo é no vizinho"), ("reviram", "Aqui, nada"), ("vento", "O vento dizia"), ("pergunta", "Perguntam a Moscou"), ("usina", "Tinha explodido", "2 dias antes"), ("alerta", "Suécia ameaça avisar"), ("jornal", "20 segundos", "Na TV de Moscou"), ("aviso", "Só isso"))
    c.tx.append(topo(c.sc[-1]["startMs"] + 80, c.t("talvez") - 150, "Graças a ele", size=58)); c.fecho(c.t("talvez"))
    c.sons(("impacto", "abre"), ("passagem", "suecia"), ("toque", "fors"), ("impacto", "alarme", 300), ("toque", "sapato"), ("vento", "rua"), ("impacto", "vizinho", 300), ("passagem", "reviram"), ("vento", "vento"), ("clique", "pergunta", 200), ("impacto", "usina"), ("passagem", "alerta"), ("clique", "jornal"), ("toque", "aviso"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["botao", "sapato"]: globals()[f]()
