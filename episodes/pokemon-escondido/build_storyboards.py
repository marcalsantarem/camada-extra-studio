#!/usr/bin/env python3
"""Monta os storyboards de pokemon-escondido-c01..c09. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, i, b, v, de=(.5, .5, 1.0), ate=(.5, .5, 1.06), **x): c.filme(i, b, v, de, ate, **V, **x)
def zo(x, y, a=1.2, b=1.45): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PC, PR = bx(7.0, 4.2, "#6B4A34"), bx(9.0, 4.6, "#2E2A2C"), bx(8.0, 4.4, "#7A6E62"), bx(9.0, 4.6, "#5E7A4E")
NIVEL = [.5, .5, 1.0]
MACHI, GUI = [139.44, 35.55], [-58.9, 5.2]
def cena(c, i, b, p, q, t, o, base=PM, mood=SALA, ceu=None, **x):
    if ceu: o = [*o, ceu]
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
CEUB = bloco([50, 30, .1], [0, 3.5, -3.7], "#7FB4D8"); CEUT = bloco([50, 30, .1], [0, 3.5, -3.7], "#2E3A5E")
SOLD = dict(key="#FFE2B0", rim="#BFD6FF", background="#7FB4D8", ambient=1.0, angle=.8)
NOI = dict(key="#C9D6F4", rim="#8FA6E0", background="#1A2440", ambient=1.1, angle=.8)
def trocadora(cab=True, x=.85): return [*gameboy(-x, .05, 0, 1.0), *gameboy(x, .05, 0, 1.0), *([deitado(.03, 2 * x - .7, [0, .3, .02], "#17181C")] if cab else [])]
def porto(): return [*mar("#1E5A86", -1.6), bloco([9, .16, 2.2], [0, .06, 1.2], "#A9926E"), *[cil(.07, .4, .07, [x, .3, .25], "#5A4632") for x in (-3, -1.5, 0, 1.5, 3)]]
def escr(cor="#4A4F5A"): return [*salam(cor), *mesa(0, .1, 2.4, .8, .6)]

# 1 ================================================================ gancho
c = Cap(1, 33.7, dict(lightAt=[20900, 22400, 23900, 27400]))
fl(c, "logo", 2.9, "j_logo"); fl(c, "lojas", 5.4, "j_caixas"); fl(c, "mundo", 8.1, "g_mato")
fl(c, "anuncio", 10.3, "j_150", (.5, .5, 1.05), (.5, .5, 1.3)); seq(c, ("naosabe", 12.2, "kyoto2", *A1))
seq(c, ("rosa", 15.7, "mewart", (.5, .5, 1.0), (.5, .42, 1.2)))
fl(c, "procura", 18.6, "g_floresta"); seq(c, ("lista", 20.9, "mn_fim", (.25, .4, 1.1), (.22, .35, 1.4)))
seq(c, ("q1", 22.4, "gb2", *zo(.4, .4, 1.2, 1.4))); fl(c, "q2", 23.9, "m_surge", (.6, .35, 1.2), (.64, .3, 1.5))
cena(c, "q3", 26.4, [1.8, 1.3, 5.2], [.5, .8, 3.6], [0, .5, 0], [*porto(), *carreta(.4, 1.0, .8, "#5E6E8A"), *luzinha(-.4, .22, 1.0, .13)], PN, NOI, CEUT)
fl(c, "promessa", 30.8, "m_bola"); fl(c, "sete", 33.7, "m_ficha", (.35, .35, 1.0), (.33, .33, 1.3))
c.tx = [T(.3, 2.8, "Japão, fevereiro de 1996", size=48), T(3.2, 5.2, "Pokémon Red e Green", size=50), T(8.3, 10.2, "O anúncio diz 150", size=54), T(10.5, 12.0, "A Nintendo não sabe", size=54, color="secondary"), T(13.8, 15.6, "Mew", size=64), T(18.8, 20.8, "A lista termina no 150", size=48), T(21.0, 22.3, "Quem escondeu?", size=54), T(22.5, 23.8, "Como escapou?", size=54), T(24.1, 26.3, "Embaixo do caminhão?", size=50), T(27.5, 30.6, "Dava para pegar", size=54), T(31.0, 33.2, "Sete anos para acreditar", size=48)]
c.so = [S("impacto", .1), S("clique", 3.0), S("passagem", 5.4), S("impacto", 8.3), S("toque", 12.3), S("passagem", 15.8), S("toque", 20.9), S("toque", 22.4), S("toque", 23.9), S("impacto", 27.5), S("clique", 31.0)]
c.salva()

# 2 ================================================================ o menino
c = Cap(2, 67.6, dict(already=4))
c.globo("machida", 2.0, gc((-1.7, 135, 36, 1.5, 0), (2.2, 139.4, 35.6, .35, .15)), (120, 15), pins=[pin(MACHI, "MACHIDA", .1)])
seq(c, ("setenta", 3.4, "aki76", *A1), ("besouro", 5.9, "besouro6", *zo(.55, .5, 1.05, 1.35)), ("doutor", 8.5, "mg_besouro", (.45, .5, 1.0), (.42, .48, 1.18)))
seq(c, ("nome", 10.8, "mg_escreve", (.5, .45, 1.0), (.5, .36, 1.35))); seq(c, ("nemjogo", 12.8, "caixa", *zo(.5, .5, 1.0, 1.12)), ("nembicho", 14.6, "mewpix", *zo(.5, .5, 1.0, 1.15)))
seq(c, ("mato", 16.2, "mg_mato", *A1), ("escava", 17.6, "mg_escava", *zo(.5, .55, 1.0, 1.15)), ("somem", 19.3, "mg_concreto", *zo(.5, .5, 1.0, 1.15)))
seq(c, ("fliper", 21.8, "mg_nave", (.4, .5, 1.0), (.5, .5, 1.2)))
seq(c, ("fz1", 23.4, "fz1", *zo(.5, .55, 1.0, 1.15)), ("mao", 25.4, "fz_lista", (.5, .15, 1.6), (.5, .3, 1.7)), ("xev", 28.4, "fz_xev", *zo(.5, .4, 1.0, 1.2)), ("xev3", 29.8, "fz_xev3", (.5, .3, 1.4), (.5, .55, 1.6)))
seq(c, ("bug", 34.9, "fz_bug", (.5, .5, 1.0), (.5, .17, 1.75))); seq(c, ("freak", 37.3, "fz21", *zo(.5, .7, 1.0, 1.3)))
cena(c, "empresa", 40.3, [-1.6, 1.7, 6.2], [.1, 1.55, 5.2], [0, .95, 0], [*salam("#4A5A6E"), CARTAZ("GAME FREAK, 1989", 0, 1.8, -1.36, 2.8, .44, 150, "#A83A32"), *mesa(-1.2, .2, 1.4, .7, .6), *codigo(-1.2, .62, .2, .6), *mesa(1.2, .2, 1.4, .7, .6), *codigo(1.2, .62, .2, .6), *taj(-.1, .2, 1.6), *homem(-2.2, .1, "#C98A1E", 1.5), *homem(2.2, .1, "#8E6AA8", 1.5)], PM, SALA)
seq(c, ("cabo", 43.4, "dupla", *zo(.5, .5, 1.0, 1.18))); fl(c, "disputa", 45.9, "g_rival", desde=3.1)
cena(c, "insetos", 49.5, [.7, 1.5, 4.4], [.0, 1.15, 3.5], [0, .6, 0], [parede("#3E5A4A"), *trocadora(), *[p for j in range(4) for p in mov(bes(-.55 - j * .5, .3, .05, .75), 45.9, 49.4, 2.1)]], PR, SALA)
seq(c, ("tentou", 54.3, "mg_tv", (.5, .5, 1.0), (.5, .45, 1.25)), ("dois", 60.1, "mg_dois", (.4, .5, 1.0), (.25, .5, 1.5)))
cena(c, "semjeito", 62.7, [-.8, 1.5, 4.4], [0, 1.2, 3.5], [0, .65, 0], [parede("#4A3E5A"), *trocadora(False, .95), CARTAZ("?", 0, .7, .1, .5, .5, 260, "#A83A32")], PM, SALA)
seq(c, ("troca", 64.2, "porta", *A2), ("segredo", 67.6, "fz_bug", (.5, .17, 1.8), (.5, .14, 2.1)))
c.tx = [T(2.2, 3.3, "Tóquio, anos 70", size=52), T(3.7, 5.8, "Atrás de besouros", size=52), T(6.1, 8.3, "O Doutor Inseto", size=54), T(8.7, 10.6, "Satoshi Tajiri", size=56, color="secondary"), T(14.8, 16.1, "O mato...", size=56), T(16.4, 17.5, "vira asfalto", size=56), T(17.8, 19.2, "Os insetos somem", size=52), T(19.6, 21.6, "Vai para o fliperama", size=50), T(22.0, 23.3, "Faz uma revista", size=52), T(23.6, 25.2, "Escrita à mão", size=54), T(26.0, 28.2, "Xevious", size=58), T(30.0, 34.7, "“The Game Bug”: os defeitos", size=46, color="secondary"), T(40.6, 43.2, "Um cabo", size=56), T(43.6, 45.7, "Todos veem disputa", size=50), T(46.1, 49.3, "Ele vê insetos", size=56), T(49.8, 54.0, "O item que não vem", size=52), T(56.8, 59.8, "O amigo tem dois iguais", size=48), T(60.4, 62.5, "E não dá para passar", size=50), T(62.9, 64.1, "Troca", size=60), T(64.4, 67.2, "e segredo", size=60, color="secondary")]
c.so += [S("passagem", 5.9), S("clique", 8.7), S("motor", 16.2, durationMs=1600, volume=.4), S("impacto", 17.7), S("clique", 22.0), S("clique", 25.5), S("toque", 30.0), S("carimbo", 37.4), S("clique", 40.5), S("passagem", 46.0), S("impacto", 58.9), S("toque", 62.8), S("toque", 64.3)]
c.salva()

# 3 ================================================================ seis anos
c = Cap(3, 52.1, dict(already=4))
seq(c, ("nintendo", 3.6, "kyoto", *A2))
cena(c, "reuniao", 5.5, [-1.4, 1.7, 5.2], [.1, 1.5, 4.3], [0, .95, 0], [*salam("#4A4F5A"), *mesa(0, .5, 3.0, .8, .56), *[p for i, x in enumerate((-1.1, -.35, .4, 1.15)) for p in homem(x, -.2, ("#22283A", "#3A3F4C", "#2A2A30", "#26324E")[i], 1.55, 1, .02, CAB, "#8E2A32")], *[CARTAZ("?", x, 1.62, -.25, .3, .3, 170, "#A83A32") for x in (-1.1, -.35, .4, 1.15)], *cartd(0, .6, .6, .8)], PM, SALA)
seq(c, ("miyamoto", 9.1, "miyamoto", (.55, .4, 1.0), (.66, .36, 1.35)))
cena(c, "pagina", 14.1, [1.2, 1.5, 4.2], [.1, 1.25, 3.3], [0, .85, 0], [*salam("#5E4A3A"), *crianca(-.8, .1, "#D8433A", 1.3), *crianca(.8, .1, "#3F6FA8", 1.3, 1, "#2A1A10"), *gameboy(-.42, .5, .35, .36), *gameboy(.42, .5, .35, .36), deitado(.018, .62, [0, .62, .36], "#17181C", fromMs=k(12.0))], PM, SALA)
seq(c, ("querTrocar", 15.8, "mg_criancas", *zo(.5, .5, 1.0, 1.15)), ("miya3", 17.3, "miyamoto3", *zo(.45, .4, 1.0, 1.15)))
fl(c, "doisjogos", 19.6, "j_caixas", (.5, .5, 1.1), (.5, .5, 1.35)); fl(c, "diferentes", 22.7, "j_tela")
fl(c, "sozinho", 25.8, "j_troca", (.5, .5, 1.0), (.5, .5, 1.12)); seq(c, ("simples", 27.9, "mg_escreve", *zo(.5, .7, 1.2, 1.35)))
c.motion("anos", 29.7, P("Calendario", .5, .47, 1.25, folhas=["1990", "1991", "1992", "1993", "1994", "1995", "1996"], durMs=1500, faixa="ANO"))
cena(c, "cofre", 31.6, [-1.3, 1.5, 4.2], [.1, 1.25, 3.4], [0, .8, 0], [*salam("#3E4A5A"), *ped(0, 0, 1.2, .55), *moeda(0, .6, .1, 2, .16), *moeda(.34, .6, .2, 1, .16), CARTAZ("CAIXA", 0, 1.38, -1.36, 1.3, .38, 150, "#2F5C8E")], PM, SALA)
seq(c, ("saem", 33.8, "mg_saem", *zo(.5, .6, 1.0, 1.15)))
cena(c, "pai", 37.2, [1.3, 1.5, 4.2], [.0, 1.35, 3.3], [0, .95, 0], [*salam("#5A4A3A"), *taj(-.7, 0, 1.55), *homem(.8, 0, "#6E6054", 1.6, 1, .02, "#B9B4AC", "#2F6FA8"), *mov(moeda(.42, .82, .3, 3, .12), 35.2, 36.6, -.8)], PM, SALA)
c.motion("trezentos", 40.2, P("Contador", .5, .48, 1.3, valor=300, rotulo="monstros desenhados, ou mais", durMs=1500))
seq(c, ("metade", 42.5, "mn_lista1", (.3, .5, 1.05), (.6, .5, 1.25))); fl(c, "frentecostas", 45.8, "g_luta", (.5, .42, 1.0), (.5, .42, 1.1))
cena(c, "cheio", 50.5, [-1.0, 1.3, 3.8], [0, 1.1, 3.0], [0, .75, 0], [*salam("#3A3F4C"), bloco([1.9, .06, .7], [0, .1, 0], "#5A5F6E"), bloco([.06, 1.3, .7], [-.95, .74, 0], "#5A5F6E"), bloco([.06, 1.3, .7], [.95, .74, 0], "#5A5F6E"), *[bloco([.3, .24, .5], [-.72 + i * .36, .26 + j * .26, 0], ("#D8433A", "#3F6FA8", "#3FA35B", "#C98A1E", "#8E6AA8")[(i * 2 + j) % 5], fromMs=k(45.8 + (j * 5 + i) * .19)) for j in range(4) for i in range(5) if (i, j) != (4, 3)], CARTAZ("MEMÓRIA", 0, 1.4, -1.36, 1.8, .4, 150, "#2F5C8E")], PM, SALA)
seq(c, ("quase", 52.1, "cartgb", *zo(.5, .5, 1.0, 1.2)))
c.tx = [T(.4, 3.4, "1990, na Nintendo", size=52), T(3.9, 5.4, "Ninguém entende", size=54), T(5.8, 8.9, "Miyamoto, criador do Mario", size=46, color="secondary"), T(9.5, 13.9, "A primeira página do projeto", size=44), T(14.3, 15.7, "“Quer trocar?”", size=54), T(17.6, 19.4, "Dois jogos", size=58), T(20.0, 22.5, "Quase iguais", size=54), T(23.4, 25.6, "Sozinho não completa", size=50), T(26.1, 27.7, "Parecia simples", size=54), T(28.1, 29.6, "Seis anos", size=60, color="secondary"), T(29.9, 31.5, "O dinheiro acaba", size=52), T(31.8, 33.6, "Cinco vão embora", size=52), T(34.1, 37.0, "Tajiri vive do pai", size=52), T(40.5, 42.3, "Entra a metade", size=54), T(43.0, 45.6, "Um de frente, um de costas", size=46), T(46.1, 50.3, "Memória quase cheia", size=50), T(50.7, 51.9, "Quase", size=60, color="secondary")]
c.so += [S("passagem", 5.6), S("clique", 12.0), S("toque", 14.2), S("impacto", 18.6), S("clique", 28.0), S("clique", 28.7), S("impacto", 29.8), S("passagem", 31.7), S("clique", 36.6), S("impacto", 38.8), S("clique", 46.0), S("clique", 47.0), S("clique", 48.0), S("toque", 50.6)]
c.salva()

# 4 ================================================================ trezentos bytes
c = Cap(4, 60.3, dict(already=4))
fl(c, "pronto", 1.7, "g_titulo", desde=2)
cena(c, "ferramentas", 6.2, [1.3, 1.5, 4.4], [.1, 1.25, 3.4], [0, .95, 0], [*escr(), *codigo(0, .62, .05, 1.0), *homem(-1.3, .1, "#C98A1E", 1.55), CARTAZ("TESTES", 1.35, 1.75, -1.36, 1.3, .36, 150, "#2F5C8E"), *risco(1.35, 1.75, -1.2, .8, fromMs=k(3.0))], PM, FRIO)
cena(c, "buraco", 10.6, [-1.0, 1.3, 4.0], [.2, 1.2, 3.2], [.1, .9, 0], [*salam("#3A3F4C"), bloco([1.9, .06, .7], [0, .1, 0], "#5A5F6E"), bloco([.06, 1.3, .7], [-.95, .74, 0], "#5A5F6E"), bloco([.06, 1.3, .7], [.95, .74, 0], "#5A5F6E"), *[bloco([.3, .24, .5], [-.72 + i * .36, .26 + j * .26, 0], ("#D8433A", "#3F6FA8", "#3FA35B", "#C98A1E", "#8E6AA8")[(i * 2 + j) % 5]) for j in range(4) for i in range(5) if (i, j) != (4, 3)], bloco([.32, .24, .04], [.72, 1.04, .2], "#FFD27A", glow=1.4, fromMs=k(7.8)), CARTAZ("300 BYTES", 0, 1.58, -1.36, 2.0, .42, 150, "#A83A32", fromMs=k(8.9))], PM, SALA)
cena(c, "geladeira", 14.9, [-1.2, 1.5, 4.0], [.0, 1.3, 3.0], [0, 1.0, 0], [*salam("#7A8A6E"), bloco([1.1, 1.9, .7], [0, .97, -.6], "#E9ECEF"), bloco([1.12, .03, .72], [0, 1.35, -.6], "#9AA0A8"), bloco([.05, .4, .06], [.42, 1.0, -.22], "#8A9098"), *folha(-.08, 1.12, -.2, .5, .5, 4), bola(.05, [-.08, 1.38, -.16], "#D8433A")], PM, SALA)
cena(c, "ordem", 18.6, [1.4, 1.6, 4.6], [.1, 1.4, 3.6], [0, 1.0, 0], [*salam("#5E3A3A"), *ped(0, .1, 1.0, .6), *cart(0, .64, .1, 1.1), *homem(-1.2, 0, "#22283A", 1.65, 1, .02, CAB, "#8E2A32"), CARTAZ("NÃO MEXER", 0, 1.68, -1.36, 2.4, .48, 170, "#A83A32", fromMs=k(16.2))], PM, SALA)
seq(c, ("bit", 20.0, "placa", *zo(.5, .4, 1.3, 1.5)))
CM = lambda: [*predios(-1.9, 4), bloco([2.4, .1, 1.1], [0, .5, 0], "#3A3A40"), bloco([2.4, 1.5, .06], [0, 1.25, -.52], "#E4E0D4"), bloco([.06, 1.5, 1.1], [-1.2, 1.25, 0], "#E4E0D4"), bloco([2.4, .06, 1.1], [0, 2.0, 0], "#E4E0D4"), bloco([.75, 1.1, 1.0], [1.62, 1.0, 0], "#C8452E"), *rodas([-.8, -.35, 1.55], .5, .24), *[bloco([w, h, .7], [x, .56 + y + h / 2, 0], q) for x, y, w, h, q in ((-.8, 0, .6, .6, "#A9834E"), (-.8, .62, .6, .55, "#8E6B48"), (-.15, 0, .6, .8, "#5E86AE"), (-.15, .82, .6, .5, "#A9834E"), (.5, 0, .6, .5, "#8E6AA8"), (.5, .52, .6, .35, "#A9834E"))]]
cena(c, "mudanca", 24.7, [-1.8, 1.7, 5.6], [.2, 1.45, 4.4], [.1, 1.0, 0], [*CM(), bloco([.5, .38, .05], [.5, 1.68, .3], "#FFD27A", glow=1.0, fromMs=k(22.7))], PC, SOLD, CEUB)
cena(c, "sensata", 27.0, [.9, 1.8, 3.6], [.6, 1.7, 2.9], [.35, 1.4, 0], [*CM(), bloco([.5, .38, .05], [.5, 1.68, .3], "#FFD27A", glow=1.0)], PC, SOLD, CEUB)
cena(c, "morimoto", 30.5, [-1.4, 1.5, 4.0], [.0, 1.3, 3.1], [.1, .95, 0], [*salam("#3A4A5E"), *mesa(.6, .3, 1.7, .8, .6), *codigo(.85, .62, .2, .8), *mori(-.55, .1, 1.65), *anda(luzinha(-.1, .95, .4, .1), (28.9, 0, 0, 0), (30.2, .9, .12, .25))], PM, FRIO)
seq(c, ("ken", 35.0, "fz_ken", *zo(.5, .5, 1.0, 1.15)), ("desenho", 39.2, "mewpix", (.5, .5, 1.0), (.5, .42, 1.3)))
EQ = lambda y=0: [*mesa(0, .5, 2.8, .7, .56), *mori(-.4, -.2, 1.55), *taj(.4, -.2, 1.55), *homem(-1.2, -.1, "#C98A1E", 1.5), *homem(1.2, -.1, "#8E6AA8", 1.5), *cart(0, .59, .5, .6)]
cena(c, "equipe", 43.6, [1.5, 1.6, 5.0], [.1, 1.4, 4.0], [0, .95, 0], [*salam("#4A5A6E"), *EQ()], PM, SALA)
fl(c, "naoaparece", 47.4, "g_dex")
cena(c, "combinado", 49.9, [-.9, 1.5, 4.4], [0, 1.45, 3.7], [0, 1.1, 0], [*salam("#2E3448"), *EQ(), CARTAZ("SEGREDO", 0, 1.72, -1.36, 1.9, .42, 160, "#A83A32")], PM, FRIO)
cena(c, "dentro", 56.3, [1.0, 1.2, 3.4], [0, 1.0, 2.5], [0, .75, 0], [*salam("#3A3440"), *ped(0, 0, .9, .4), *cart(0, .44, 0, 1.2, "#5A5F6E"), *luzinha(0, .76, .12, .09)], PM, SALA)
cena(c, "fabrica", 60.3, [-1.7, 1.6, 5.0], [.2, 1.3, 3.9], [0, .7, 0], [*salam("#5A5F6E"), bloco([8, .12, .8], [0, .5, 0], "#26262A"), *[cil(.06, .5, .06, [x, .25, z], "#8A9098") for x in (-2.4, -.8, .8, 2.4) for z in (-.3, .3)], *mov([p for j in range(8) for p in cart(-4.2 + j * .9, .56, 0, .85, "#5A5F6E")] + luzinha(-.6, .8, .1, .07), 56.3, 60.3, 1.2)], PM, SALA)
pay(c, (1, 27.4))
c.tx = [T(.3, 1.6, "Pronto", size=60), T(2.1, 6.0, "Saem as ferramentas de teste", size=44), T(6.8, 8.8, "Sobra um buraquinho", size=52), T(11.0, 14.7, "300 letras: um bilhete", size=50), T(18.8, 19.9, "Nem um bit", size=56), T(21.7, 24.5, "Sobrou um cantinho", size=52), T(24.9, 26.8, "O sensato não mexe", size=52), T(27.2, 30.3, "Shigeki Morimoto", size=54, color="secondary"), T(30.8, 32.9, "Ken Sugimori, o desenhista", size=46), T(33.2, 34.8, "Sem tempo", size=56), T(35.3, 38.9, "Morimoto desenha sozinho", size=46), T(39.5, 43.3, "Todos sabem. Até Tajiri", size=48), T(44.0, 47.2, "Existe, mas não aparece", size=48), T(47.7, 49.7, "Não contar a ninguém", size=50), T(52.0, 53.0, "Ou sai um dia...", size=50), T(53.3, 56.1, "ou fica para sempre", size=50), T(58.4, 60.0, "Com um clandestino", size=52, color="secondary")]
c.so += [S("impacto", .1), S("clique", 3.0), S("toque", 7.8), S("impacto", 8.9), S("clique", 13.2), S("carimbo", 16.2), S("toque", 22.7), S("impacto", 28.9), S("clique", 35.1), S("toque", 39.3), S("carimbo", 47.6), S("motor", 56.4, durationMs=3400, volume=.4)]
c.salva()

# 5 ================================================================ alguém viu
c = Cap(5, 53.8, dict(already=4, alreadyPaid=[1]))
fl(c, "chegam", 2.7, "j_turma")
cena(c, "devagar", 4.4, [1.5, 1.6, 4.8], [.2, 1.4, 3.9], [0, .95, -.2], [*salam("#6E5A7A"), *prat(0, -.9, 3.0, 3, 8, 1.0)], PM, SALA)
seq(c, ("velho", 6.8, "gb2", *A1)); fl(c, "defeitos", 10.2, "g_anda")
seq(c, ("mundo", 13.8, "kanto", (.5, .5, 1.0), (.45, .45, 1.3)))
cena(c, "rachadura", 15.6, [-.9, 1.2, 3.2], [0, 1.0, 2.4], [0, .72, 0], [*salam("#3A3440"), *ped(0, 0, 1.0, .4), *cart(0, .44, 0, 1.3, "#5A5F6E"), *[bloco([.03, l, .02], [x, y, .09], "#FFB765", glow=2.2, tilt=[dict(atMs=0, value=t)]) for x, y, l, t in ((.12, .98, .2, .4), (.05, .82, .2, -.5), (.12, .66, .2, .45), (.04, .53, .14, -.4))]], PM, SALA)
fl(c, "ordem", 18.3, "m_start"); fl(c, "atrapalha", 21.2, "n_bloco", (.45, .5, 1.0), (.35, .55, 1.3))
fl(c, "viu", 24.5, "m_surge", (.5, .5, 1.0), (.62, .32, 1.6))
seq(c, ("todos", 29.8, "mn_lista1", (.7, .5, 1.25), (.3, .5, 1.05)))
cena(c, "aparece", 33.4, [1.1, 1.4, 3.6], [.1, 1.2, 2.8], [0, .8, 0], [*salam("#2E3448"), *janela(1.6, 1.8, -1.42, True), *crianca(-.35, 0, "#D8433A", 1.6), *gameboy(.0, .5, .5, .5), *luzinha(.02, .95, .62, .06, fromMs=k(31.0))], PM, FRIO)
cena(c, "mansao", 38.4, [-1.3, 1.6, 4.2], [.0, 1.3, 3.1], [0, .95, 0], [*salam("#4A3A3E"), *janela(-1.9, 1.8, -1.42, True), *ped(0, 0, 1.3, .55), bloco([.95, .08, .66], [0, .62, .05], "#6B2E2A"), *folha(0, 1.0, .05, .62, .72, 6), *[bloco([.5, .06, .3], [x, .06, z], "#5A4A42", rotationY=r_) for x, z, r_ in ((-1.5, .6, .4), (1.4, .8, -.5), (1.9, .1, .9))]], PM, FRIO)
seq(c, ("selva", 40.2, "selva", *A1)); c.globo("guiana", 43.0, gc((38.5, -52, 0, 1.7, 0), (43.0, -58, 3, .75, .1)), (-30, 15), pins=[pin(GUI, "GUIANA", 40.3), pin([-60.0, -3.1], "MANAUS", 41.6)])
seq(c, ("cachoeira", 46.3, "kaieteur", (.55, .2, 1.05), (.55, .36, 1.12)))
cena(c, "liga", 50.3, [-1.5, 1.5, 4.4], [.1, 1.3, 3.5], [0, .9, 0], [*salam("#5E4A3A"), *crianca(-.9, .1, "#3F6FA8", 1.45), *mesa(.5, .2, 1.3, .7, .56), *fone(.5, .59, .25, .9), CARTAZ("QUE BICHO É ESSE?", 0, 1.68, -1.36, 2.9, .44, 150, "#2F5C8E", fromMs=k(48.8))], PM, SALA)
cena(c, "ninguem", 53.8, [1.4, 1.5, 4.4], [.0, 1.35, 3.4], [0, .95, 0], [*salam("#6E3A3A"), *mesa(0, .4, 2.6, .7, .56), *[p for x in (-.8, .8) for p in (*homem(x, -.2, "#22283A" if x < 0 else "#3A3F4C", 1.6, 1, .02, CAB, "#8E2A32"), *fone(x, .59, .45, .7))], *[CARTAZ("?", x, 1.6, -.25, .3, .3, 170, "#A83A32", fromMs=k(52.2)) for x in (-.8, .8)]], PM, SALA)
pay(c, (2, 21.8))
c.tx = [T(.3, 2.5, "Chegam às lojas", size=54), T(2.9, 4.3, "Vendem devagar", size=54), T(4.7, 6.7, "Um aparelho velho", size=52), T(7.1, 10.0, "E cheio de defeitos", size=52), T(10.6, 13.6, "Grande demais?", size=54), T(14.0, 15.5, "Rachaduras", size=58, color="secondary"), T(15.9, 18.1, "Na ordem certa...", size=52), T(18.5, 21.0, "o cartucho se atrapalha", size=48), T(21.9, 24.3, "Alguém vê o Mew", size=54, color="secondary"), T(26.4, 29.6, "Já contou todos", size=54), T(31.1, 33.2, "Este não está na lista", size=48), T(35.5, 38.2, "O diário da mansão", size=52), T(38.6, 40.1, "Achado na selva", size=52), T(40.5, 42.7, "Guiana: ali acharam o Mew", size=46), T(43.8, 46.1, "Onde está agora?", size=52), T(46.6, 48.7, "Ligam para a Nintendo", size=48), T(50.6, 53.4, "Lá, ninguém sabe", size=54, color="secondary")]
c.so += [S("clique", 4.6), S("impacto", 9.1), S("toque", 14.0), S("clique", 16.0), S("subida", 18.4), S("impacto", 23.1), S("toque", 31.0), S("passagem", 35.4), S("vento", 38.5, durationMs=3500, volume=.4), S("clique", 46.4), S("toque", 48.8), S("impacto", 52.2)]
c.salva()

# 6 ================================================================ o caminhão
c = Cap(6, 48.6, dict(already=4, alreadyPaid=[1, 2]))
fl(c, "boato", 2.9, "j_parque")
def recreio(a, n=5): return [*predios(-2.4, 6), bloco([5.4, 1.5, .3], [0, .77, -1.7], "#C9A98A"), *[bloco([.5, .6, .04], [x, .95, -1.53], "#5E7A92") for x in (-2, -1.1, 0, 1.1, 2)], *[p for i in range(n) for p in (menina if i % 2 else crianca)(-1.8 + i * .9, .2 + .25 * (i % 2), ("#D8433A", "#A8325E", "#3F6FA8", "#C98A1E", "#3FA35B")[i], 1.2)]]
cena(c, "recreio", 6.2, [-1.8, 1.7, 5.4], [.1, 1.3, 4.3], [0, .8, 0], [*recreio(0), *[CARTAZ("!", -1.8 + i * .9, 1.35, .2 + .25 * (i % 2), .3, .3, 180, "#A83A32", fromMs=k(3.6 + i * .5)) for i in range(5)]], PC, SOLD, CEUB)
cena(c, "caminhao", 8.5, [2.2, 1.7, 6.4], [.4, 1.4, 5.0], [0, .75, 0], [*porto(), *carreta(.2, 1.0, 1.0, "#5E6E8A")], PN, SOLD, CEUB)
fl(c, "porto", 11.2, "g_porto")
cena(c, "parado", 17.3, [-2.0, 1.2, 5.2], [-1.0, .95, 4.4], [-.1, .75, .9], [*porto(), *carreta(.2, 1.0, 1.0, "#5E6E8A"), CARTAZ("?", -.55, 1.0, 1.43, .5, .5, 240, "#A83A32", fromMs=k(13.2))], PN, SOLD, CEUB)
cena(c, "empurra", 21.7, [1.6, 1.3, 5.4], [-.4, .9, 4.1], [-.3, .6, .8], [*porto(), *mov(carreta(.2, 1.0, 1.0, "#5E6E8A"), 17.6, 19.2, .35), *mov([*crianca(-2.0, 1.1, "#D8433A", 1.3), *menina(-2.45, .9, "#3FA35B", 1.25)], 17.6, 19.2, .35), *luzinha(-.4, .22, 1.0, .13, fromMs=k(19.8))], PN, NOI, CEUT)
fl(c, "navio", 26.9, "g_atraca", (.5, .5, 1.0), (.5, .6, 1.12))
fl(c, "partiu", 32.0, "g_parte", (.5, .6, 1.05), (.5, .6, 1.12))
fl(c, "apague", 35.8, "g_ola"); seq(c, ("mentira", 39.5, "newyorker", *zo(.5, .55, 1.0, 1.12)))
cena(c, "nada", 42.0, [-1.4, 1.2, 4.6], [-.3, .9, 3.7], [0, .6, .8], [*porto(), *mov(carreta(.2, .9, 1.0, "#5E6E8A"), 39.6, 40.8, 1.9), bloco([2.2, .02, .9], [-.6, .15, 1.0], "#8A7556"), CARTAZ("NADA", -.7, .5, 1.1, 1.0, .4, 200, "#A83A32", fromMs=k(40.8))], PN, SOLD, CEUB)
fl(c, "existia", 43.9, "m_ficha", (.35, .35, 1.0), (.33, .33, 1.3)); fl(c, "possivel", 48.6, "j_troca2")
pay(c, (3, 39.7))
c.tx = [T(.3, 2.7, "Prato cheio para boato", size=48), T(3.2, 6.0, "Corre mais que notícia", size=48), T(6.6, 8.4, "O caminhão", size=58, color="secondary"), T(8.8, 11.0, "Parado no porto", size=52), T(11.6, 13.1, "Por que está ali?", size=52), T(15.4, 17.1, "Só pode ser ali", size=52), T(17.6, 19.2, "“Dá para empurrar”", size=50), T(20.0, 21.6, "“E o Mew aparece”", size=50), T(23.7, 26.7, "Só com o navio no porto", size=48), T(28.4, 31.6, "E ele já partiu", size=54), T(32.3, 35.6, "Quer testar? Recomece", size=48), T(36.2, 39.3, "Difícil de desmentir", size=50), T(42.3, 43.8, "Mas o Mew existia", size=52, color="secondary"), T(44.6, 48.2, "Então tudo parece possível", size=46)]
c.so += [S("clique", 3.7), S("clique", 4.7), S("clique", 5.6), S("impacto", 6.7), S("vento", 8.6, durationMs=3000, volume=.35), S("toque", 13.2), S("motor", 17.6, durationMs=1700, volume=.4), S("toque", 19.8), S("vento", 27.0, durationMs=4500, volume=.4), S("clique", 33.4), S("impacto", 40.8), S("toque", 42.1)]
c.salva()

# 7 ================================================================ a confissão
c = Cap(7, 54.0, dict(already=4, alreadyPaid=[1, 2, 3]))
cena(c, "piada", 4.7, [-1.5, 1.6, 4.8], [.1, 1.4, 3.8], [0, 1.0, 0], [*salam("#4A3E5A"), *mesa(0, .5, 2.0, .7, .56), *cart(0, .59, .5, .7, "#5A5F6E"), *luzinha(.0, .84, .62, .05), *mori(-.9, 0, 1.6), *homem(.9, 0, "#22283A", 1.7, 1, .02, CAB, "#8E2A32"), CARTAZ("151?", 0, 1.68, -1.36, 1.4, .46, 170, "#A83A32", fromMs=k(1.6))], PM, SALA)
fl(c, "amais", 7.1, "m_ficha", (.35, .35, 1.1), (.33, .33, 1.5))
cena(c, "perguntas", 9.3, [1.3, 1.5, 4.4], [0, 1.35, 3.5], [0, .85, 0], [*salam("#6E3A3A"), *mesa(0, .3, 3.0, .8, .6), *[p for i, x in enumerate((-1.0, 0, 1.0)) for p in anda(fone(x, .63, .35, .9, ("#A83A32", "#2F6FA8", "#3F7A4A")[i]), *[(7.1 + j * .22, 0, .05 * (j % 2), 0) for j in range(10)])]], PM, SALA)
cena(c, "premio", 12.6, [-1.2, 1.5, 4.2], [0, 1.4, 3.5], [0, 1.1, 0], [*salam("#2F5C5E"), *ped(0, 0, 1.0, .5), cil(.32, .5, .12, [0, 1.05, 0], "#F2C230", glow=.3), cil(.03, .3, .03, [-.36, 1.1, 0], "#F2C230"), cil(.03, .3, .03, [.36, 1.1, 0], "#F2C230"), bloco([.14, .04, .04], [-.31, 1.24, 0], "#F2C230"), bloco([.14, .04, .04], [.31, 1.24, 0], "#F2C230"), bloco([.18, .04, .04], [-.28, .96, 0], "#F2C230"), bloco([.18, .04, .04], [.28, .96, 0], "#F2C230"), cil(.05, .2, .05, [0, .7, 0], "#C9A24B"), cil(.22, .07, .22, [0, .58, 0], "#C9A24B"), *luzinha(0, 1.42, 0, .14, fromMs=k(10.6)), CARTAZ("PRÊMIO", 0, 1.72, -1.36, 1.7, .42, 160, "#A8742F", fromMs=k(11.4))], PM, SALA)
seq(c, ("coro", 16.6, "coro", *zo(.5, .4, 1.0, 1.2)))
c.motion("vinte", 20.6, P("Gente", .5, .45, 1.2, total=20, acesos=20, colunas=10, durMs=1800))
c.motion("esperavam", 23.1, P("Contador", .5, .48, 1.3, valor=3000, rotulo="cartas, esperavam eles", durMs=1200))
c.motion("cartas", 25.2, P("Barras3D", .62, .46, 1.05, dados=[dict(v=.04, rotulo="esperavam", texto="3 mil"), dict(v=1, rotulo="chegaram", texto="78 mil", cor="#F08DB0")]))
cena(c, "correio", 29.7, [1.3, 1.5, 4.2], [.0, 1.2, 3.2], [0, .75, 0], [*salam("#5E4A3A"), *mesa(0, .2, 2.4, .9, .55), *[p for i in range(5) for p in envelope(-.9 + i * .22, .78 + .02 * i, .1 + i * .05, .9)], *mov(cart(.55, .6, .35, .8, "#5A5F6E"), 27.2, 29.2, -.35)], PM, SALA)
cena(c, "umporum", 33.4, [-1.4, 1.5, 4.2], [.0, 1.3, 3.3], [.1, .9, 0], [*salam("#3A4A5E"), *mesa(.3, .3, 2.6, .8, .6), *codigo(.1, .62, .15, .8), *mori(-1.2, .1, 1.65), *[p for i in range(5) for p in ate(cart(.75 + (i % 3) * .3, .63 + (i // 3) * .3, .45, .6, "#5A5F6E"), 30.0 + i * .6)]], PM, FRIO)
cena(c, "entrega", 36.3, [1.2, 1.5, 4.0], [-.1, 1.3, 3.0], [0, .95, 0], [*salam("#5E6E4A"), *mori(-.6, 0, 1.65), *crianca(.75, .1, "#D8433A", 1.35), *mov(cart(-.3, .72, .4, .7, "#5A5F6E"), 34.6, 35.8, .65), *mov(luzinha(-.3, .98, .5, .05), 34.6, 35.8, .65)], PM, SALA)
c.motion("viram", 44.6, P("FichaFatos", .5, .44, 1.15, itens=[dict(valor="1 MÊS", texto="de vendas, agora em 1 semana", emMs=c.r(38.5)), dict(valor="3 a 4x", texto="mais, pouco depois", emMs=c.r(42.2))], largura=1000))
seq(c, ("iwata", 49.5, "iwata", (.5, .16, 1.0), (.5, .16, 1.3))); seq(c, ("velho", 51.0, "gb", *zo(.5, .5, 1.0, 1.1)), ("bicho", 54.0, "mewart", (.5, .5, 1.0), (.5, .42, 1.2)))
c.tx = [T(1.2, 4.5, "A piada virou problema", size=48), T(5.0, 7.0, "Um a mais no cartucho", size=48), T(7.3, 9.1, "E todos perguntando", size=50), T(9.6, 11.3, "Em vez de esconder", size=52), T(13.9, 16.4, "CoroCoro, a revista", size=52), T(16.9, 20.4, "20 ganhadores", size=56, color="secondary"), T(23.4, 25.0, "Chegam 78 mil", size=56, color="secondary"), T(27.3, 29.5, "O cartucho vai pelo correio", size=44), T(30.0, 33.2, "Um por um", size=58), T(33.7, 36.1, "Morimoto faz a entrega", size=48), T(37.0, 44.3, "As vendas viram", size=54), T(44.9, 47.2, "Satoru Iwata, da Nintendo", size=48), T(47.5, 49.3, "Ali tudo mudou", size=52), T(51.3, 53.6, "Um bicho clandestino", size=50)]
c.so += [S("impacto", 1.6), S("clique", 7.2), S("clique", 7.9), S("clique", 8.6), S("toque", 10.6), S("carimbo", 11.4), S("clique", 17.0), S("impacto", 23.5), S("clique", 30.0), S("clique", 30.6), S("clique", 31.2), S("clique", 31.8), S("toque", 34.7), S("subida", 41.8), S("impacto", 47.5)]
c.salva()

# 8 ================================================================ missingno
c = Cap(8, 54.5, dict(already=4, alreadyPaid=[1, 2, 3]))
fl(c, "eua", 2.0, "u_entra"); fl(c, "cacada", 4.7, "u_onibus"); fl(c, "jogar", 7.0, "u_console"); fl(c, "esconderam", 9.0, "u_caixas")
fl(c, "acham", 11.3, "n_nada2"); seq(c, ("segundo", 13.5, "missing", (.5, .5, 1.0), (.62, .35, 1.5)))
fl(c, "velhinho", 15.6, "n_velho"); fl(c, "ilha", 17.3, "m_voa"); fl(c, "nade", 20.6, "n_nada"); fl(c, "surge", 24.8, "n_surge", (.5, .5, 1.0), (.6, .35, 1.4), desde=1.95)
fl(c, "numero", 26.5, "n_num"); seq(c, ("memoria", 30.2, "placa", *zo(.5, .4, 1.2, 1.5)))
seq(c, ("letras", 34.3, "telanome", *zo(.5, .4, 1.0, 1.18))); seq(c, ("avisa", 38.1, "noa", *A1)); fl(c, "sexto", 42.6, "n_item")
seq(c, ("personagem", 46.1, "mewpix", *zo(.5, .5, 1.0, 1.15))); fl(c, "erro", 49.7, "n_bloco", (.45, .5, 1.0), (.33, .55, 1.35), desde=4)
cena(c, "dentro", 54.5, [-1.1, 1.4, 3.8], [0, 1.1, 2.7], [0, .75, 0], [*salam("#2E3448"), *ped(0, 0, 1.1, .3), *gameboy(-.5, .34, 0, 1.0), bloco([.72, 1.18, .04], [.55, .93, -.05], "#2F6B3F"), *[bloco([w, h, .05], [.55 + x, .93 + y, 0], "#17181C") for x, y, w, h in ((-.12, .25, .3, .22), (.18, -.1, .22, .3), (-.15, -.3, .24, .16))], *[bloco([.02, .4, .02], [.3 + i * .1, .8, -.01], "#C9A24B", glow=.6) for i in range(6)], *luzinha(.68, 1.2, .1, .06)], PM, FRIO)
c.tx = [T(.4, 2.7, "Estados Unidos, 1998", size=50), T(5.0, 6.9, "Não só jogar", size=54), T(7.3, 8.9, "Achar o escondido", size=52), T(9.4, 11.2, "Um segundo clandestino", size=48), T(11.6, 13.3, "Ninguém escondeu", size=52), T(13.8, 15.4, "1. O velhinho", size=54), T(15.8, 17.2, "2. A ilha", size=54), T(17.6, 20.4, "3. Nade na costa", size=54), T(21.8, 24.6, "MissingNo", size=60, color="secondary"), T(24.9, 26.3, "Número faltando", size=54), T(26.8, 30.0, "Leu a memória errada", size=50), T(30.5, 34.0, "Lê o seu nome", size=54), T(35.4, 38.0, "“Não toquem nisso”", size=50), T(40.2, 42.4, "Multiplica o 6º item", size=50, color="secondary"), T(43.0, 45.9, "Personagem, como erro", size=48), T(46.4, 49.5, "Erro, como personagem", size=48), T(52.5, 54.2, "O lado de dentro", size=54)]
c.so += [S("passagem", 2.0), S("clique", 7.1), S("impacto", 11.9), S("clique", 13.7), S("clique", 15.7), S("clique", 17.5), S("impacto", 20.8), S("toque", 26.6), S("carimbo", 35.4), S("toque", 40.1), S("passagem", 46.2), S("subida", 52.3)]
c.salva()

# 9 ================================================================ se não acredita, tente
c = Cap(9, 100.8, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("passam", 1.6, "gb2", *zo(.5, .5, 1.05, 1.15)), ("quer", 4.3, "cartgb", *zo(.5, .5, 1.0, 1.12)))
seq(c, ("evento", 7.1, "loja", *A1))
cena(c, "internet", 11.7, [1.4, 1.5, 4.2], [.0, 1.3, 3.3], [0, .95, 0], [*salam("#3A4A5E"), *mesa(.3, .3, 1.8, .8, .6), *codigo(.4, .62, .2, .9), *homem(-.9, .1, "#5A5F6E", 1.65), CARTAZ("FALSO", .4, 1.68, -1.36, 1.5, .42, 170, "#A83A32", fromMs=k(7.4))], PM, FRIO)
c.motion("data", 14.2, P("CartaoData", .5, .47, 1.3, semana="Abril", dia="19", mes="2003"))
cena(c, "scythe", 19.4, [-1.3, 1.5, 4.0], [.0, 1.3, 3.0], [.1, .95, 0], [*salam("#3E3450"), *janela(-1.7, 1.8, -1.42, True), *mesa(.5, .3, 1.7, .8, .6), *codigo(.6, .62, .2, .85), *menina(-.6, .1, "#8E6AA8", 1.6), CARTAZ("FÓRUM DE JOGOS", .5, 1.7, -1.36, 2.1, .36, 130, "#2F5C8E")], PM, FRIO)
c.motion("tente", 22.1, P("Baloes", .5, .45, 1.2, itens=[dict(texto="Se não acredita, tente.", lado="e", emMs=c.r(19.6))], largura=760, corpo=46), **R)
fl(c, "recreio", 24.6, "j_troca")
fl(c, "porta", 26.1, "m_porta"); fl(c, "start", 30.4, "m_start"); fl(c, "voe", 32.3, "m_voa"); fl(c, "garoto", 34.1, "m_garoto"); fl(c, "volte", 37.3, "m_volta")
c.motion("parar", 40.0, P("Baloes", .5, .45, 1.15, itens=[dict(texto="Isso precisa parar.", lado="d", emMs=c.r(37.5))], largura=760, corpo=44), **R)
cena(c, "veterano", 45.4, [1.3, 1.5, 4.0], [.1, 1.3, 3.0], [0, .95, 0], [*salam("#4A5A4A"), *mesa(.4, .3, 1.7, .8, .6), *codigo(.8, .62, .2, .7), *homem(-.6, .1, "#26324E", 1.7, 1, .02, "#5A3A24"), *gameboy(-.1, .62, .45, .5)], PM, SALA)
fl(c, "menu", 48.7, "m_menu"); fl(c, "aparece", 51.7, "m_surge", (.5, .5, 1.0), (.6, .34, 1.45)); fl(c, "captura", 55.4, "m_bola")
fl(c, "defeito", 56.8, "m_numeros")
c.motion("vinteum", 60.0, P("Contador", .5, .48, 1.3, valor=21, rotulo="o número interno do Mew", durMs=1200))
fl(c, "atributo", 63.5, "m_garoto", (.5, .5, 1.0), (.62, .32, 1.4))
c.motion("iguais", 64.7, P("CartoesNumero", .5, .46, 1.8, itens=["21", "21"], em=[0, 250], rotulo="os dois iguais"))
fl(c, "chama", 68.4, "m_luta"); seq(c, ("quem", 71.5, "akinoite", *A2))
cena(c, "circulava", 74.5, [-1.0, 1.4, 3.6], [0, 1.25, 2.8], [0, .95, 0], [*salam("#2E3448"), *mesa(0, .2, 2.2, .8, .6), *codigo(0, .62, .1, 1.1)], PM, FRIO)
c.motion("primeira", 78.8, P("CartoesNumero", .5, .46, 1.7, itens=["2002"], em=[0], rotulo="a versão mais antiga"))
c.motion("falso", 81.0, P("Baloes", .5, .45, 1.3, itens=[dict(texto="Falso.", lado="d", emMs=c.r(79.0))], largura=600, corpo=54), **R)
c.motion("assinado", 84.6, P("FichaFatos", .5, .46, 1.0, itens=[dict(valor="1", texto="comentário, dizendo que era falso", emMs=100), dict(valor="?", texto="assinado por: “Nintendo”", emMs=c.r(83.3))], largura=1000))
seq(c, ("ateHoje", 87.2, "kyoto2", *A2), ("menino", 91.3, "mg_besouro", (.42, .5, 1.0), (.42, .48, 1.15)), ("pedra", 94.6, "mg_pedra", *zo(.4, .5, 1.0, 1.15)))
seq(c, ("sete", 98.0, "mewpix", *zo(.5, .5, 1.0, 1.1)), ("bicho", 100.8, "besouro6", *zo(.55, .5, 1.0, 1.2)))
c.tx = [T(2.0, 4.2, "Mew no cartucho antigo?", size=46), T(4.6, 7.0, "Só evento ou trapaça", size=50), T(9.7, 11.5, "Todo fã sabe", size=54), T(15.8, 18.6, "TheScythe posta a receita", size=46, color="secondary"), T(22.4, 24.4, "Mentira de recreio?", size=50), T(24.8, 26.0, "Fique na porta", size=52), T(26.4, 30.2, "Um passo, e Start", size=52), T(30.6, 32.2, "Voe", size=58), T(32.5, 34.0, "Lute com o garoto", size=50), T(34.2, 35.2, "Volte", size=58), T(40.3, 43.5, "Um veterano testa", size=52), T(43.8, 45.2, "E volta para contar", size=50), T(45.6, 48.5, "O menu abre sozinho", size=50), T(48.9, 51.5, "E ele aparece", size=56, color="secondary"), T(51.9, 53.2, "Dá para capturar", size=52), T(55.6, 56.7, "Era defeito", size=56), T(60.3, 63.3, "O atributo do bicho: 21", size=48), T(65.0, 68.2, "O jogo confunde os dois", size=48), T(68.7, 71.3, "Não foi ela", size=54), T(71.8, 74.2, "Já circulava, ignorada", size=48), T(84.9, 87.0, "Ninguém sabe quem foi", size=50, color="secondary"), T(94.9, 97.9, "Um defeito e sete anos", size=48), T(98.2, 100.4, "Tinha um bicho ali", size=50)]
c.so += [S("clique", 4.4), S("carimbo", 7.4), S("impacto", 11.9), S("toque", 19.7), S("clique", 24.7), S("clique", 28.6), S("passagem", 30.5), S("clique", 32.4), S("toque", 37.5), S("clique", 45.6), S("impacto", 48.9), S("toque", 55.5), S("impacto", 58.4), S("clique", 63.6), S("clique", 63.9), S("subida", 66.0), S("impacto", 74.8), S("toque", 79.1), S("impacto", 83.4), S("passagem", 91.4), S("toque", 98.1)]
c.salva()
