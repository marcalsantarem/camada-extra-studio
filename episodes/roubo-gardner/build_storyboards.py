#!/usr/bin/env python3
"""Monta os storyboards de roubo-gardner-c01..c09. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def esc(c, i, b, f, *m): c.foto(i, b, f, *(m or [(.5, .5, 1.05), (.5, .45, 1.25)]), look="escuro")
def imp_(c, i, b, f, h=450, x=.5):
    w = round(h * aspecto(f)); w, h = (900, round(900 / aspecto(f))) if w > 900 else (w, h)
    c.motion(i, b, P("FotoImpressa", x, .4, 1.0, largura=w, altura=h, presa="nada", children=c.fig(f)))
def zo(x, y, a=1.2, b=1.45): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PC, PT = bx(7.6, 4.4, MARM), bx(9.0, 5.0, "#23262E"), bx(8.0, 4.4, "#6E655A"), bx(8.0, 4.6, "#4A2E22")
BOS, PAR, VEN, CTT, PHI, LON = [-71.1, 42.34], [2.35, 48.86], [12.33, 45.44], [-72.68, 41.76], [-75.16, 39.95], [0, 51.5]
def cena(c, i, b, p, q, t, o, base=PM, mood=MUSEU, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def ped(x=0, z=0, w=.8, h=.6): return [bloco([w, h, w * .8], [x, h / 2, z], "#3A3E46"), bloco([w * 1.1, .05, w * .9], [x, h, z], "#C9C4B8")]
def rua_(abre=None): return [*muro(), *portam(0, -1.4, abre), *camerav(1.5, 2.35, -1.25, .9, -1), *[bloco([1.0, 1.1, .05], [x, 1.7, -1.36], "#D9CDB4") for x in (-2.7, 3.1)], *[bloco([.84, .94, .06], [x, 1.7, -1.35], "#141E30") for x in (-2.7, 3.1)]]
def mesav(bot=.8): return [*salam("#4A4F5A"), *balcaov(0, .2, 2.4, bot), *monitor(-.6, .8, .1, .6, "#10202E", "#8FD0FF", jogo=False)]
def holanda(c, some_t=None, some_v=None): return [*salam(), *quadro(c, "tempestade", -1.55, 1.75, -1.4, 1.35, some=some_t), *quadro(c, "dama", 0, 1.75, -1.4, 1.25), *quadro(c, "concerto", 1.45, 1.75, -1.4, .95, some=some_v)]

# 1 ================================================================ gancho
c = Cap(1, 37.3, dict(lightAt=[19300, 23000, 26200, 29100]))
cena(c, "chegam", 3.5, [2.4, 1.7, 6.4], [.9, 1.5, 5.2], [0, 1.0, -.4], [*rua_(), *mov(pol(-2.3, .5, 1.65), 0, 3.3, 1.9), *mov(pol(-3.1, .3, 1.55), 0, 3.3, 1.9)], PN, NOTURNO)
c.motion("hora", 5.4, P("Relogio", .5, .48, 1.1, de=60, ate=80, durMs=1300))
cena(c, "campainha", 8.3, [1.5, 1.45, 3.4], [.5, 1.35, 2.7], [0, 1.0, -.4], [*rua_(), *pol(-.38, .1, 1.65), *pol(.42, -.05, 1.55)], PN, NOTURNO)
cena(c, "abre", 9.9, [-1.2, 1.6, 4.2], [-.3, 1.4, 3.4], [0, 1.0, -.6], [*rua_(8.6), *vig(0, -1.0, 1.55, fromMs=k(8.6)), *pol(-.95, .2, 1.65), *pol(.95, .1, 1.55)], PN, NOTURNO)
c.motion("minutos", 12.0, P("Contador", .5, .48, 1.3, valor=81, rotulo="minutos lá dentro", durMs=1300))
seq(c, ("obras", 14.1, "tempestade", (.45, .62, 1.0), (.45, .7, 1.2)))
c.motion("valor", 17.0, P("Contador", .5, .48, 1.3, valor=500, rotulo="milhões de dólares", durMs=1700))
cena(c, "falsos", 19.1, [.9, 1.45, 2.6], [.1, 1.3, 1.9], [0, 1.1, 0], [*rua_(), *pol(0, .1, 1.65, big=False), *anda(bigode(0, .02 + .625 * 1.65, .1 + .125 * 1.65, 1.65), (17.4, 0, 0, 0), (17.9, .1, -.12, .05), (18.5, .16, -.95, .1))], PN, NOTURNO)
imp_(c, "q1", 22.8, "gu1")
seq(c, ("q2", 26.0, "tortoni_vazio2", *zo(.5, .55, 1.0, 1.6)))
seq(c, ("q3", 29.0, "vazias", (.5, .5, 1.0), (.68, .4, 1.5)))
cena(c, "devolve", 32.6, [-1.4, 1.6, 4.8], [.1, 1.4, 3.8], [0, .95, 0], [*salam("#4A4F5A"), *mesa(0, .3, 1.8, .7, .6), *homem(-1.35, .1, "#4A4038", 1.6), *quadro(c, "concerto", -.2, 1.05, .3, .62, g=.05), *vig(1.35, .1, 1.6, cor="#2A3246")], PM, MUSEU)
cena(c, "rico", 34.4, [1.2, 1.6, 4.2], [.1, 1.4, 3.4], [0, .85, 0], [*salam("#4A4F5A"), *homem(-.8, .1, "#4A4038", 1.6), *pilhan(.5, .3, 9, 1.4, a=32.7), *pilhan(1.2, .2, 7, 1.4, a=33.0)], PM, MUSEU)
esc(c, "ninguem", 37.3, "vazias", *zo(.68, .4, 1.5, 1.75))
c.tx = [T(.5, 3.2, "Boston, março de 1990", size=50), T(5.6, 7.9, "Dois policiais?", size=54), T(12.2, 14.0, "13 obras de arte", size=52), T(17.2, 18.9, "Nunca foram policiais", size=50, color="secondary"), T(19.3, 22.6, "Por que levar um copo?", size=48), T(23.1, 25.8, "Uma sala sem passos?", size=50), T(26.3, 28.8, "Por que molduras vazias?", size=48), T(29.2, 32.3, "Devolver não dá cadeia", size=48), T(32.8, 34.2, "Dá dinheiro", size=56), T(35.2, 36.9, "Ninguém devolve", size=54, color="secondary")]
c.so += [S("vento", .1, durationMs=3400, volume=.4), S("clique", 4.9), S("toque", 6.6), S("toque", 7.2), S("impacto", 8.6), S("impacto", 15.6), S("clique", 18.4), S("toque", 19.3), S("toque", 23.0), S("toque", 26.2), S("impacto", 29.1), S("clique", 32.9), S("subida", 34.9)]
c.salva()

# 2 ================================================================ a dona que proibiu mudanças
c = Cap(2, 58.2, dict(already=4))
seq(c, ("luto", 2.3, "sargent", *zo(.5, .15, 1.0, 1.12)))
cena(c, "filho", 7.2, [1.2, 1.5, 4.2], [.2, 1.3, 3.4], [0, .8, 0], [parede("#3A3440"), *janela(1.7, 1.8, -1.42, False), *dama(-.7, .1, 1.55), bloco([.7, .3, .42], [.6, .34, .1], "#8E6440"), bloco([.62, .1, .36], [.6, .52, .1], "#F2F4F6"), *[deitado(.22, .04, [.6 + d * .3, .14, .1], "#6B4830") for d in (-1, 1)]], PT, dict(FRIO, focus=[0, .8, 0]))
cena(c, "maca", 10.4, [-1.8, 1.8, 6.0], [.3, 1.6, 5.0], [0, .9, 0], [bloco([50, 30, .1], [0, 3.5, -3.7], "#5E7A92"), bloco([5.6, 1.5, .8], [1.2, .9, -1.6], "#1E242E"), bloco([5.7, .1, .9], [1.2, 1.68, -1.6], "#C9C4B8"), *[cil(.24, 1.1, .24, [x, 2.2, -1.6], "#B5402A") for x in (.4, 1.8)], *mov([*homem(-2.3, .5, "#2A3246", 1.4), *homem(-.5, .5, "#2A3246", 1.4), bloco([1.6, .06, .5], [-1.4, .72, .5], "#E9E4D4"), bloco([1.2, .14, .4], [-1.3, .82, .5], "#8E6AA8"), bola(.13, [-2.0, .9, .5], "#F0C6A6")], 7.2, 10.4, 1.3)], PT, SALA)
seq(c, ("outra", 12.3, "zorn", (.5, .06, 1.0), (.5, .14, 1.12)))
c.globo("paris", 15.0, gc((12.3, -40, 47, 2.0, 0), (15.1, 2.3, 48.5, .6, .25)), (0, 20), routes=[rota(12.4, 14.6, BOS, PAR)], pins=[pin(BOS, "BOSTON", 12.4, side="left"), pin(PAR, "PARIS, 1892", 14.0)])
seq(c, ("vermeer", 16.8, "concerto", *zo(.5, .5, 1.0, 1.15)))
c.motion("trinta", 19.8, *[P("FotoImpressa", x, .43, largura=330, altura=390, presa="nada", children=c.fig(f)) for x, f in ((.24, "vermA"), (.5, "concerto"), (.76, "vermB"))])
seq(c, ("cresce", 22.4, "sala25", *A1))
seq(c, ("veneza", 24.5, "veneza", *A1), ("boston", 25.6, "palacio2", *zo(.5, .5, 1.0, 1.05)), ("jardim", 27.1, "patio", (.5, .62, 1.0), (.5, .45, 1.25)))
cena(c, "arruma", 30.2, [-1.5, 1.7, 5.6], [.2, 1.5, 4.6], [0, 1.1, 0], [*salam("#5E4A3A"), *quadro(c, "dama", 1.5, 1.75, -1.4, 1.1), *quadro(c, "flinck", .1, 1.8, -1.4, .7, fromMs=k(28.2)), *quadro(c, "selo", -1.2, 1.8, -1.4, .55, fromMs=k(29.2)), *dama(-1.3, .3, 1.55, cor="#E9E4D4"), *homem(1.0, .2, "#5A4A3A", 1.5), *mesa(0, .1, .9, .5, .5), *vaso(0, .53, .1, .7)], PM, MUSEU)
seq(c, ("ticiano", 32.7, "ticiano", *zo(.5, .45, 1.0, 1.15)))
cena(c, "seda", 36.7, [1.3, 1.5, 4.6], [.1, 1.3, 3.6], [0, 1.15, 0], [*salam("#7A2E36"), *quadro(c, "ticiano", 0, 2.05, -1.4, 1.2), bloco([1.7, .85, .03], [0, .92, -1.37], "#A9C49A", fromMs=k(32.9)), *[bloco([.02, .85, .035], [-.75 + i * .25, .92, -1.365], "#8EAA80", fromMs=k(32.9)) for i in range(7)], *dama(1.5, .2, 1.55, cor="#A9C49A")], PM, MUSEU)
cena(c, "festa", 43.2, [-1.7, 1.8, 5.8], [.2, 1.5, 4.5], [0, .85, 0], [*salam("#5E4A3A"), *mesa(0, .5, 2.6, .8, .6), *[p for i in range(4) for p in garrafa(-1.0 + i * .28, .63, .5, .62)], *[p for i in range(9) for p in (disco(.13, .07, [.25 + (i % 3) * .28, .69 + (i // 3) * .12, .5], "#D9A05A", fromMs=k(42.0)), disco(.045, .08, [.25 + (i % 3) * .28, .69 + (i // 3) * .12, .5], "#4A2E1A", fromMs=k(42.0)))], *[p for i, x in enumerate((-2.2, -1.5, 1.5, 2.2)) for p in homem(x, -.4, "#17171B", 1.5, 1, .02, CAB, "#E9E4D4")], *[bloco([.12, .5, .08], [x + .22, .75, -.15], "#8E4A22") for x in (-2.2, -1.5)]], PT, SALA)
seq(c, ("morre", 45.5, "patio_pb", *zo(.5, .5, 1.0, 1.15)))
c.motion("ordem", 54.4, P("ListaRiscada", .5, .47, 1.15, itens=[dict(texto="Vender", emMs=c.r(47.5), riscaMs=c.r(49.9)), dict(texto="Comprar", emMs=c.r(47.9), riscaMs=c.r(51.5)), dict(texto="Mudar de lugar", emMs=c.r(48.3), riscaMs=c.r(53.1))]), fundo="papel")
seq(c, ("armadilha", 58.2, "patio_pb", (.5, .5, 1.0), (.5, .45, 1.3)))
c.tx = [T(2.6, 4.7, "Isabella Stewart Gardner", size=50), T(5.0, 7.0, "Perde o único filho", size=52), T(7.5, 10.2, "Numa maca, para a Europa", size=46), T(10.6, 12.1, "Volta outra", size=56), T(15.2, 16.6, "Um Vermeer", size=56, color="secondary"), T(17.0, 19.6, "Só 34 no mundo", size=52), T(20.2, 22.2, "Não cabe em casa", size=52), T(23.3, 24.5, "Veneza", size=58), T(24.7, 25.5, "Boston", size=58), T(25.7, 27.0, "Com jardim no meio", size=50), T(27.4, 30.0, "Um ano arrumando", size=52), T(31.0, 32.5, "Um Ticiano", size=54), T(35.0, 36.6, "O vestido dela", size=54), T(37.0, 39.2, "A festa, 1903", size=54), T(41.3, 43.0, "Champanhe e rosquinha", size=50), T(43.5, 45.4, "1924", size=58), T(45.8, 48.5, "A ordem dela", size=54), T(54.7, 56.3, "Por amor", size=56), T(56.6, 57.8, "Uma armadilha", size=54, color="secondary")]
c.so += [S("vento", 7.4, durationMs=3000, volume=.4), S("toque", 14.0), S("impacto", 15.2), S("clique", 28.2), S("clique", 29.2), S("toque", 32.9), S("clique", 42.0), S("carimbo", 49.9), S("carimbo", 51.5), S("carimbo", 53.1), S("impacto", 56.6)]
c.salva()

# 3 ================================================================ o segredo que todos sabiam
c = Cap(3, 57.3, dict(already=4))
c.motion("sessenta", 3.5, P("Rolagem", .5, .48, 1.4, valores=["1924", "1984"], em=[c.r(.1), c.r(1.2)], rotulo="sessenta anos depois"))
seq(c, ("calor", 7.8, "patio", (.5, .35, 1.4), (.5, .6, 1.1)))
cena(c, "seguro", 12.0, [-1.4, 1.7, 5.4], [.1, 1.5, 4.4], [0, 1.2, 0], [*salam(), *quadro(c, "tempestade", -1.5, 1.75, -1.4, 1.2), *quadro(c, "dama", 0, 1.75, -1.4, 1.2), *quadro(c, "concerto", 1.45, 1.75, -1.4, .95), CARTAZ("SEM SEGURO", 0, .75, -.2, 2.2, .46, 160, VM, fromMs=k(7.9))], PM, MUSEU)
cena(c, "ferrari", 16.8, [-1.8, 1.6, 5.8], [.3, 1.3, 4.6], [0, .7, 0], [*predios(-1.9, 5), *esporte(0, .2, 1.25), *anda(chaveo(-.35, 1.3, .3, 1.0, fromMs=k(13.9)), (13.9, 0, .5, 0), (14.4, 0, 0, 0)), *homem(-2.1, .5, "#3A3F4C", 1.45, fromMs=k(15.0)), *homem(2.2, .4, "#4A4038", 1.45, fromMs=k(15.4))], PN, NOTURNO)
seq(c, ("vizinho", 19.2, "rua", *A1))
esc(c, "plano", 24.8, "boston", *A1)
cena(c, "sensores", 29.3, [-1.5, 1.7, 5.4], [.1, 1.5, 4.4], [0, 1.3, 0], [*salam("#4A4F5A"), *[p for i in range(8) for p in sensor(-2.45 + i * .7, 2.35, -1.38, .85, 26.0 + i * .14)], *[p for i, x in enumerate((-1.8, -.6, .6, 1.8)) for p in [dict(q, fromMs=k(27.7 + i * .25)) for q in camerav(x, 1.45, -1.25, 1.1, 1 if x < 0 else -1)]]], PM, MUSEU)
seq(c, ("fora", 33.6, "palacio", *A2))
cena(c, "botao", 38.8, [1.6, 1.7, 3.8], [.9, 1.35, 2.2], [.6, .85, .2], [*mesav(.6)], PM, MUSEU)
cena(c, "salario", 44.0, [-1.5, 1.7, 5.2], [.1, 1.45, 4.3], [0, .95, 0], [*salam("#5A4632"), *mesa(.9, .3, 2.0, .8, .6), *[p for i, x in enumerate((.3, .95, 1.6)) for p in homem(x, -.3, ("#2A3246", "#3A2A32", "#2A3A32")[i], 1.55, 1, .02, "#A9A49A", "#8E2A32")], *homem(-1.3, .3, "#5A5F6E", 1.65, 1, .02, CAB, "#2F6FA8"), CARTAZ("NÃO", .95, 1.72, -1.36, 1.2, .5, 190, VM, fromMs=k(42.5))], PM, SALA)
seq(c, ("guardas", 49.7, "patio_pb", (.5, .4, 1.3), (.5, .55, 1.05)))
cena(c, "laser", 54.1, [-1.4, 1.8, 5.4], [.1, 1.5, 4.4], [0, 1.1, 0], [*salam("#3A3F4C"), *quadro(c, "concerto", 0, 1.7, -1.4, .9), *[bloco([6.0, .02, .02], [0, .4 + i * .42, .1 + i * .1], "#FF2A1E", glow=2.6, tilt=[dict(atMs=0, value=(-.12, .1, -.06, .13)[i])], untilMs=k(52.0)) for i in range(4)], bloco([.03, 1.8, .03], [.9, 2.4, .2], "#C9B27A", fromMs=k(52.4)), *[dict(p, fromMs=k(52.4)) for p in homem(.9, .2, "#17181C", 1.2, 1, .9)], *risco(0, 1.3, .8, 1.6, fromMs=k(53.4))], PM, NOTURNO)
cena(c, "tira", 57.3, [1.5, 1.6, 4.0], [.6, 1.35, 3.0], [.3, .95, .1], [*mesav(.75), *anda(vig(.1, -.35, 1.65), (54.6, 0, 0, 0), (56.6, -1.7, 0, .1))], PM, MUSEU)
c.tx = [T(3.8, 5.0, "Sem dinheiro", size=54), T(5.4, 7.6, "Sem controle de temperatura", size=46), T(12.3, 16.6, "Ferrari com a chave dentro", size=48), T(17.2, 19.0, "De olho", size=56), T(19.5, 20.8, "1982", size=58), T(21.1, 24.5, "Quadrilha planeja roubar", size=48), T(26.1, 27.6, "60 sensores", size=54), T(27.9, 29.2, "4 câmeras", size=54), T(29.6, 31.2, "Só do lado de fora", size=50), T(31.6, 33.4, "Dentro, caro demais", size=50), T(35.1, 38.5, "Um único botão", size=54, color="secondary"), T(39.2, 42.2, "Salário melhor?", size=52), T(44.3, 47.0, "Pouco mais que o mínimo", size=48), T(47.4, 49.5, "Todos sabiam", size=54), T(50.8, 53.9, "Laser? Corda? Não precisa", size=46), T(54.5, 57.0, "Basta tirar o vigia", size=50, color="secondary")]
c.so += [S("clique", 1.2), S("carimbo", 7.9), S("clique", 14.3), S("toque", 21.0), S("clique", 26.0), S("clique", 27.7), S("clique", 28.2), S("impacto", 35.0), S("carimbo", 42.5), S("impacto", 53.4), S("subida", 54.4)]
c.salva()

# 4 ================================================================ uma e vinte e quatro
c = Cap(4, 77.0, dict(already=4))
FUM = [*salam("#4A4F5A")]
esc(c, "patricio", 2.8, "torres", (.5, .5, 1.05), (.5, .4, 1.25))
cena(c, "bebendo", 5.5, [-1.7, 1.7, 5.8], [.2, 1.5, 4.7], [0, .9, 0], [*predios(-1.9, 7), *[p for i, x in enumerate((-2.1, -1.2, -.2, .8, 1.7, 2.5)) for p in mov([*homem(x, .1 + (i % 2) * .45, "#2F7A46", 1.45, 1, .02, (CAB, "#B9602A", "#8A5A2E")[i % 3]), cil(.17, .02, .17, [x, 1.17, .1 + (i % 2) * .45], "#1E5A32"), cil(.1, .18, .1, [x, 1.27, .1 + (i % 2) * .45], "#1E5A32"), cil(.06, .16, .06, [x + .25, .72, .3 + (i % 2) * .45], "#E9B23A", glow=.5)], 2.8, 5.6, .25)]], PN, NOTURNO)
cena(c, "vigias", 8.1, [1.4, 1.6, 4.8], [-.1, 1.4, 3.9], [0, .95, 0], [*mesav(1.05), *vig(0, -.35, 1.6), *vig(.62, -.35, 1.6, cab="#22160F")], PM, MUSEU)
cena(c, "abath", 10.7, [1.2, 1.5, 3.2], [.6, 1.35, 2.3], [.25, 1.05, -.2], [*mesav(1.0), *vig(.3, -.35, 1.65)], PM, MUSEU)
seq(c, ("hestand", 15.0, "sala25", *A2))
cena(c, "alarme", 18.7, [-1.4, 1.7, 4.4], [.1, 1.5, 3.4], [0, 1.35, -1], [*salam("#4A4F5A"), bloco([1.9, 1.1, .12], [0, 1.5, -1.38], "#C9CCD2"), *[p for i in range(8) for p in (bola(.07, [-.7 + (i % 4) * .46, 1.75 - (i // 4) * .42, -1.29], "#4A1512"), bola(.08, [-.7 + (i % 4) * .46, 1.75 - (i // 4) * .42, -1.28], "#FF3A2A", glow=2.4, fromMs=k(15.6 + i * .22)))], *vig(1.4, .1, 1.6)], PM, ALERTA)
esc(c, "nada", 22.6, "patio", (.5, .7, 1.4), (.5, .35, 1.1))
cena(c, "desliga", 25.5, [1.1, 1.5, 3.6], [.2, 1.45, 2.9], [0, 1.35, -1], [*salam("#4A4F5A"), bloco([1.9, 1.1, .12], [0, 1.5, -1.38], "#C9CCD2"), *[p for i in range(8) for p in (bola(.07, [-.7 + (i % 4) * .46, 1.75 - (i // 4) * .42, -1.29], "#4A1512"), bola(.08, [-.7 + (i % 4) * .46, 1.75 - (i // 4) * .42, -1.28], "#FF3A2A", glow=2.4, untilMs=k(24.2)))], *vig(1.25, -.2, 1.6)], PM, MUSEU)
cena(c, "campainha", 28.3, [2.2, 1.7, 5.4], [.9, 1.45, 4.2], [0, 1.0, -.4], [*rua_(), *mov(pol(-1.7, .2, 1.65), 25.5, 26.8, 1.3), *mov(pol(-2.5, .05, 1.55), 25.5, 27.0, 2.9)], PN, NOTURNO)
seq(c, ("cartamuseu", 31.6, "carta", (.5, .3, 1.15), (.42, .36, 1.6)))
cena(c, "abre", 35.5, [-1.4, 1.6, 4.4], [-.2, 1.4, 3.3], [0, 1.0, -.6], [*rua_(34.4), *vig(0, -1.0, 1.55, fromMs=k(34.4)), *pol(-.95, .2, 1.65), *pol(.95, .1, 1.55)], PN, NOTURNO)
cena(c, "bigode", 39.3, [.8, 1.4, 2.5], [.1, 1.25, 1.5], [0, 1.12, 0], [*salam("#4A4F5A"), *pol(0, .1, 1.65)], PM, MUSEU)
seq(c, ("retrato", 42.8, "retrato", (.5, .5, 1.0), (.5, .5, 1.1)))
cena(c, "conheco", 49.6, [-1.6, 1.6, 4.8], [.1, 1.4, 3.7], [0, 1.0, 0], [*mesav(.95), *vig(.3, -.35, 1.6), *pol(-1.35, .75, 1.6, big=False), *pol(-2.2, .4, 1.68), *folha(-.95, 1.0, .95, .34, .44, 4, fromMs=k(44.5))], PM, MUSEU)
cena(c, "sai", 54.2, [1.8, 1.6, 4.4], [1.1, 1.35, 3.0], [.5, .95, .1], [*mesav(.8), *anda(vig(.3, -.35, 1.6), (49.8, 0, 0, 0), (50.6, -1.5, 0, 0), (51.6, -1.7, 0, 1.0)), *pol(-2.3, .5, 1.6)], PM, MUSEU)
cena(c, "algema", 58.8, [-1.5, 1.6, 4.6], [.1, 1.4, 3.6], [0, .95, 0], [*salam("#4A4F5A"), *vig(-.75, .2, 1.6), *pol(-1.5, -.1, 1.65), *vig(.85, .2, 1.6, cab="#22160F", fromMs=k(55.8)), *pol(1.6, -.1, 1.6, big=False), *[disco(.06, .03, [x + d * .08, .62, .5], "#D9DDE4", glow=.5, fromMs=k(a)) for x, a in ((-.75, 54.4), (.85, 57.3)) for d in (-1, 1)]], PM, MUSEU)
cena(c, "porao", 64.6, [1.7, 1.7, 5.2], [-.1, 1.4, 4.0], [0, .95, 0], [*porao(), *preso(-1.4, -.6, 1.55, fita=58.9), *preso(1.4, -.6, 1.55, cab="#22160F", fita=59.6), *mov(pol(-.35, .2, 1.65), 58.9, 64.5, .3), *pol(.55, 0, 1.55, big=False)], PN, SALA)
cena(c, "carteiras", 68.8, [-.9, 1.5, 3.0], [.1, 1.3, 2.2], [0, .85, 0], [*porao(), *mesa(0, .1, 1.5, .7, .55), *[p for x in (-.38, .38) for p in (bloco([.5, .03, .36], [x, .6, .12], "#4A2E1C"), bloco([.34, .02, .22], [x, .625, .12], "#DCE8F2", fromMs=k(65.6)), bloco([.1, .02, .13], [x - .09, .637, .12], "#8A9AAE", fromMs=k(65.6)), bloco([.12, .02, .02], [x + .08, .637, .08], "#5A6A7E", fromMs=k(65.6)), bloco([.12, .02, .02], [x + .08, .637, .14], "#5A6A7E", fromMs=k(65.6)))]], PN, SALA)
seq(c, ("deles", 73.2, "patio_pb", (.5, .55, 1.0), (.5, .4, 1.2)))
c.motion("treze", 77.0, P("Contador", .5, .48, 1.3, valor=13, rotulo="minutos sem fazer nada", durMs=1500))
c.tx = [T(.3, 2.6, "Dia de São Patrício", size=52), T(3.0, 5.3, "Boston na rua", size=54), T(5.8, 7.9, "Lá dentro, dois vigias", size=50), T(8.4, 10.5, "Rick Abath, 23 anos", size=50), T(11.0, 12.5, "Randy Hestand, 25", size=52), T(12.8, 14.8, "Raro à noite", size=50), T(15.9, 18.5, "Alarmes de incêndio", size=52), T(20.5, 22.4, "Nem fogo, nem fumaça", size=50), T(24.1, 25.3, "Desligado", size=56), T(25.7, 28.0, "1h20", size=60), T(28.6, 31.2, "Falsos policiais, diz a carta", size=44), T(31.8, 33.2, "Regra: não abrir", size=52), T(33.5, 35.3, "1h24", size=60, color="secondary"), T(38.0, 39.2, "Bigode falso?", size=56), T(39.6, 42.5, "O retrato falado", size=52), T(43.0, 44.2, "“Eu te conheço?”", size=52), T(44.5, 46.6, "“Tem um mandado”", size=52), T(46.9, 49.4, "“Saia daí”", size=56), T(52.0, 54.0, "O único botão", size=54, color="secondary"), T(54.6, 57.0, "Algemado", size=56), T(57.3, 58.6, "Os dois", size=56), T(59.2, 61.3, "Fita na cabeça", size=54), T(61.7, 64.4, "Para o porão", size=54), T(66.6, 68.6, "Sabem onde moram", size=52), T(69.1, 70.7, "O museu é deles", size=54), T(71.2, 73.0, "E então...", size=54)]
c.so += [S("vento", .2, durationMs=2600, volume=.4), S("toque", 8.4), S("toque", 10.8), S("impacto", 15.7), S("clique", 24.2), S("toque", 26.8), S("toque", 27.3), S("impacto", 34.4), S("impacto", 39.2), S("carimbo", 44.6), S("impacto", 52.0), S("clique", 54.4), S("clique", 57.3), S("clique", 65.6), S("impacto", 75.8)]
c.salva()

# 5 ================================================================ a sala holandesa
c = Cap(5, 63.9, dict(already=4))
c.motion("espera", 5.2, P("Relogio", .5, .44, .95, de=95, ate=108, durMs=4200))
cena(c, "passos", 12.2, [.2, 4.6, 3.0], [-.5, 3.7, 1.9], [-.6, .1, -.1], [*planta(), *passos_([(.4, 1.0), (.4, .6), (.4, .1), (-.3, -.2), (-1.0, -.5), (-1.5, -.7), (-1.9, -.9), (-2.2, -.6)], 7.1, .4)], PN, dict(NOTURNO, focus=[-.4, .1, 0]))
cena(c, "apita", 17.4, [1.5, 1.6, 4.4], [.1, 1.45, 3.3], [0, 1.2, -.4], [*salam(), *quadro(c, "tempestade", 0, 1.85, -1.4, 1.5), bloco([.3, .2, .16], [1.2, .5, -1.2], "#E9E4D4"), bola(.05, [1.2, .55, -1.1], "#FF3A2A", glow=2.6, fromMs=k(13.8)), lz(0, 1.2, .8, -.7, 6, 2.4, "#FF3A2A", fromMs=k(13.8)), *mov(pol(-1.5, .3, 1.6), 12.3, 13.8, .4), *pol(-2.1, .1, 1.55, big=False)], PM, NOTURNO)
cena(c, "quebra", 19.2, [-.4, 1.1, 2.2], [.4, .85, 1.2], [1.0, .5, -.9], [*salam(), bloco([.3, .2, .16], [1.0, .5, -1.0], "#E9E4D4", untilMs=k(18.2)), bola(.05, [1.0, .55, -.9], "#FF3A2A", glow=2.6, untilMs=k(18.2)), *[bloco([.1, .07, .07], [round(.75 + (i % 4) * .18, 2), .06, round(-.8 + (i // 4) * .2, 2)], "#D9D4C6" if i % 3 else "#3A6A4A", rotationY=i * .8, fromMs=k(18.2)) for i in range(8)], *pol(.35, -.7, 1.6)], PM, NOTURNO)
seq(c, ("tempestade", 26.2, "tempestade", (.5, .62, 1.0), (.42, .66, 1.3)))
cena(c, "chao", 30.3, [-1.5, 1.9, 4.6], [.1, 1.5, 3.4], [0, .7, 0], [*salam(), *vazio(0, 1.95, -1.4, 1.05, 1.3, fromMs=k(26.4)), *ladrilhos(), bloco([1.35, .06, 1.6], [0, .08, .5], OUROM), bloco([1.1, .07, 1.35], [0, .085, .5], "#2E4250"), *[bloco([.16, .012, .09], [round(-1.1 + (i * .37) % 2.2, 2), .05, round(-.3 + (i * .53) % 1.7, 2)], "#CFE8F2", glow=.7, rotationY=i * 1.1, fromMs=k(29.0)) for i in range(18)], *pol(-1.5, .1, 1.6), *pol(1.6, .0, 1.55, big=False)], PM, NOTURNO)
cena(c, "corta", 32.6, [1.0, 1.4, 3.0], [.1, 1.3, 2.2], [0, 1.15, -.2], [*salam(), *quadro(c, "tempestade", 0, 1.3, -.6, 1.4), *mov([bloco([.06, .3, .03], [-.72, 1.75, -.42], "#E9EEF4", glow=.9), bloco([.07, .2, .05], [-.72, 1.98, -.42], "#1A1A1E")], 30.5, 32.4, 0, -1.0), *pol(-1.35, -.2, 1.6)], PM, NOTURNO)
seq(c, ("barco", 35.8, "tempestade", (.5, .66, 1.3), (.52, .74, 1.7)), ("homem", 39.2, "tempestade", (.5, .74, 2.0), (.49, .735, 3.0)))
seq(c, ("vermeer", 44.6, "concerto", (.5, .5, 1.0), (.55, .62, 1.35)))
cena(c, "metade", 47.3, [-1.3, 1.6, 4.6], [.1, 1.4, 3.8], [0, .95, 0], [*salam("#3A3F4C"), *quadro(c, "concerto", -1.0, 1.15, -.1, 1.0), *[bloco([.32, .4, .03], [round(.55 + (i % 4) * .42, 2), round(.75 + (i // 4) * .55, 2), -.1], ("#6B5A44", "#4E5A66", "#7A4A36")[i % 3]) for i in range(12)], CARTAZ("METADE", -1.0, .3, .3, 1.2, .34, 130, VM, fromMs=k(45.6)), CARTAZ("AS OUTRAS 12", 1.2, .3, .3, 1.7, .34, 130, "#2F5C8E", fromMs=k(46.2))], PM, MUSEU)
seq(c, ("valioso", 51.5, "concerto", (.6, .55, 1.5), (.45, .5, 1.1)))
imp_(c, "selo", 56.5, "selo")
cena(c, "especial", 63.9, [1.6, 1.7, 5.2], [-.1, 1.45, 4.1], [0, 1.1, 0], [*salam(), *vazio(-1.4, 1.75, -1.4, 1.05, 1.3), *vazio(.1, 1.75, -1.4, 1.0, 1.2), *vazio(1.5, 1.75, -1.4, .8, .9), *pol(-.7, .2, 1.65), *pol(.6, .1, 1.55, big=False), *vaso(1.5, .02, .4, 1.0, fromMs=k(61.4))], PM, NOTURNO)
c.tx = [T(.4, 4.8, "Esperando a polícia?", size=52), T(5.6, 6.9, "1h48", size=60), T(7.3, 10.3, "Os primeiros passos", size=52), T(10.7, 12.0, "Sala holandesa", size=54), T(14.0, 17.2, "Aviso para visitante", size=50), T(17.7, 19.0, "Quebrado", size=56), T(20.3, 22.9, "Rembrandt, 1633", size=54), T(23.5, 26.0, "Seu único mar", size=54), T(26.6, 28.7, "No chão de mármore", size=52), T(30.6, 32.4, "Cortado à lâmina", size=52), T(36.1, 38.8, "Ele olha para nós", size=52), T(39.6, 42.0, "O Concerto, Vermeer", size=52, color="secondary"), T(42.4, 44.4, "Aquele, de Paris", size=52), T(47.9, 51.2, "O roubado mais valioso", size=48), T(53.4, 56.2, "Tamanho de um selo", size=52), T(56.8, 59.4, "Parecem especialistas", size=50), T(60.3, 63.2, "E aí fica esquisito", size=52)]
c.so += [S("clique", .4), S("impacto", 5.5), S("clique", 7.1), S("clique", 7.9), S("clique", 8.7), S("clique", 9.5), S("toque", 13.8), S("toque", 14.3), S("impacto", 18.2), S("impacto", 26.8), S("impacto", 29.0), S("passagem", 30.6), S("toque", 36.0), S("impacto", 39.6), S("clique", 45.6), S("subida", 60.2)]
c.salva()

# 6 ================================================================ o que eles deixaram
c = Cap(6, 67.3, dict(already=4))
cena(c, "copo", 2.5, [1.1, 1.4, 3.6], [.1, 1.2, 2.6], [0, .85, 0], [*salam(), *mesa(0, .1, 1.4, .7, .6), *vaso(0, .63, .1, 1.0), *pol(-1.1, -.1, 1.6)], PM, NOTURNO)
imp_(c, "bronze", 8.5, "gu2")
c.motion("troco", 11.0, P("Balanca", .5, .5, 1.0, esquerda=txt("copo", 34), direita=txt("quadros", 34), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(9.6), peso=.95)]))
seq(c, ("flinck", 15.2, "flinck", *A1))
cena(c, "aluno", 19.5, [-1.4, 1.6, 4.4], [.1, 1.4, 3.5], [0, 1.1, 0], [*salam("#5E4A3A"), *quadro(c, "flinck", 0, 1.55, -.8, 1.1), CARTAZ("REMBRANDT", 0, .62, -.6, 1.7, .34, 140, "#2F5C8E", untilMs=k(18.0)), CARTAZ("GOVAERT FLINCK", 0, .62, -.6, 2.0, .34, 140, VM, fromMs=k(18.0)), *homem(1.6, .1, "#5A5F6E", 1.6, 1, .02, "#B9B4AC", "#8E2A32")], PM, MUSEU)
cena(c, "bandeira", 25.4, [1.4, 1.6, 4.4], [.1, 1.4, 3.4], [0, 1.15, 0], [*salam("#5E4A3A"), *bandeira(.1, 1.55, -1.2, 1.1), *aguia(-.6, 2.65, -1.2, .62), *[bola(.03, [x, y, -1.14], "#C9CCD2", glow=.8, **({"untilMs": k(a)} if a else {})) for x, y, a in ((-.5, 2.02, 21.0), (.7, 2.02, 21.8), (-.5, 1.08, 22.5), (.7, 1.08, None), (.1, 2.02, None), (.1, 1.08, None))], *pol(-1.35, -.2, 1.65), *pol(1.4, -.2, 1.55, big=False)], PM, NOTURNO)
cena(c, "aguia", 31.4, [-1.0, 1.4, 3.2], [.1, 1.2, 2.3], [0, .95, 0], [*salam("#5E4A3A"), *ped(0, 0, .8, .6), *aguia(0, .63, 0, 1.35), CARTAZ("OURO?", -1.0, 1.35, -1.36, 1.1, .4, 150, "#B98A34", fromMs=k(28.4), untilMs=k(30.2)), CARTAZ("BRONZE", 1.0, 1.35, -1.36, 1.3, .4, 150, VM, fromMs=k(30.3))], PM, MUSEU)
seq(c, ("degas1", 33.1, "pesage", *A1), ("degas2", 34.6, "florenca", *A2))
imp_(c, "degas3", 36.4, "jockeys")
seq(c, ("rafael", 39.5, "rafael", (.3, .45, 1.15), (.12, .47, 1.7)), ("botti", 41.1, "botti", *zo(.5, .4, 1.0, 1.15)), ("michel", 43.0, "michel", *zo(.5, .4, 1.0, 1.15)), ("ticiano", 47.9, "ticiano", *A1))
cena(c, "escada", 49.9, [1.8, 1.7, 5.4], [.2, 1.5, 4.4], [0, 1.1, -.4], [*salam("#5E4A3A"), *escada(0, .2, 6, 2.2), *pol(-1.6, .9, 1.55), *pol(1.6, .9, 1.5, big=False), CARTAZ("3º ANDAR", 0, 2.05, -1.36, 1.6, .4, 150, "#2F5C8E")], PM, NOTURNO)
cena(c, "macaneta", 53.4, [-1.5, 1.6, 4.8], [.1, 1.4, 3.7], [0, .85, 0], [*salam("#3A2A3E"), *vitrine(-1.5, -.5, 1.1), *vitrine(1.5, -.5, 1.1), *mov([*homem(-.2, .5, "#17181C", 1.6), bola(.1, [.2, .82, .85], "#F2C230", glow=1.0), cil(.09, .05, .09, [.2, .82, .78], "#C9A24B")], 51.4, 53.4, .5)], PM, SALA)
cena(c, "encomenda", 60.6, [1.5, 1.7, 5.0], [-.1, 1.45, 4.0], [0, .95, 0], [parede("#3E4A5A"), *mesa(0, .35, 2.2, .8, .6), *vaso(-.75, .63, .35, .62), *aguia(.0, .63, .35, .62), *quadro(c, "selo", .75, .95, .35, .36, g=.05), *homem(-1.0, -.35, "#2A3246", 1.6, 1, .02, CAB, "#8E2A32"), *homem(.9, -.35, "#4A4038", 1.55, 1, .02, "#8A8478", "#2F6FA8"), CARTAZ("ENCOMENDA?", 0, 1.85, -1.36, 2.2, .44, 150, "#2F5C8E", fromMs=k(54.4)), *risco(0, 1.85, -1.2, 1.0, fromMs=k(57.0))], PM, SALA)
cena(c, "levar", 64.9, [-1.5, 1.6, 4.8], [0, 1.4, 3.8], [0, .95, 0], [*salam(), *vazio(-1.3, 1.75, -1.4, 1.0, 1.2), *quadro(c, "dama", 1.3, 1.75, -1.4, 1.15), *pol(-.5, .2, 1.65), *pol(.5, .2, 1.55, big=False), *vaso(-1.2, .02, .6, .9), *aguia(1.2, .02, .6, .8)], PM, NOTURNO)
seq(c, ("falta", 67.3, "tortoni_vazio2", *zo(.5, .55, 1.2, 1.7)))
pay(c, (1, 60.8))
c.tx = [T(.3, 2.3, "Levam um copo", size=54), T(2.8, 4.2, "Chinês, de bronze", size=52), T(4.5, 6.1, "3 mil anos", size=56), T(6.4, 8.3, "Peça parecida, do Met", size=46), T(8.8, 10.8, "Troco", size=56), T(12.6, 15.0, "Rembrandt?", size=56), T(15.5, 17.6, "Mudaram de ideia", size=52), T(20.7, 22.8, "Bandeira de Napoleão", size=50), T(23.2, 25.2, "Desistem dos parafusos", size=48), T(25.6, 27.8, "Levam só a águia", size=52), T(31.6, 33.0, "Cinco Degas", size=54), T(34.7, 36.2, "Menos de US$ 100 mil", size=48), T(36.8, 37.8, "E o que ficou?", size=54), T(38.1, 39.4, "Rafael", size=58), T(39.7, 41.0, "Botticelli", size=58), T(41.3, 42.9, "Michelangelo", size=58), T(44.6, 47.7, "Ticiano, no 3º andar", size=50, color="secondary"), T(48.1, 49.7, "Nem subiram", size=56), T(50.1, 51.4, "Invadir uma joalheria", size=50), T(51.7, 53.2, "E levar a maçaneta", size=52), T(58.2, 60.4, "Sabiam entrar", size=54), T(60.8, 62.8, "Não sabiam escolher", size=52), T(63.2, 64.7, "Falta uma obra", size=54), T(65.4, 66.9, "O maior nó", size=56)]
c.so += [S("toque", 1.0), S("clique", 9.6), S("carimbo", 18.0), S("clique", 21.0), S("clique", 21.8), S("clique", 22.5), S("impacto", 25.6), S("carimbo", 30.3), S("toque", 38.0), S("toque", 39.6), S("toque", 41.2), S("impacto", 44.5), S("toque", 51.6), S("impacto", 57.0), S("impacto", 60.8), S("subida", 65.1)]
c.salva()

# 7 ================================================================ a sala sem passos
def azul(c, some=None): return [*salam("#3E5C94"), *(quadro(c, "tortoni", 0, 1.55, -1.4, .62, some=some))]
c = Cap(7, 75.7, dict(already=4, alreadyPaid=[1]))
seq(c, ("azul", 3.9, "tortoni_vazio", (.5, .3, 1.0), (.5, .42, 1.2)))
seq(c, ("manet", 6.8, "tortoni", (.5, .5, 1.0), (.55, .45, 1.2)))
cena(c, "sumiu", 8.5, [1.2, 1.5, 3.4], [.1, 1.45, 2.6], [0, 1.4, -.8], [*salam("#3E5C94"), *quadro(c, "tortoni", 0, 1.55, -1.4, .62, untilMs=k(7.4)), bloco([.86, .7, .02], [0, 1.55, -1.43], "#54749F", fromMs=k(7.4)), *mesa(0, -.9, 1.6, .5, .7)], PM, NOTURNO)
cena(c, "mesa", 11.6, [-1.2, 1.7, 3.4], [.1, 1.5, 2.6], [0, .85, 0], [*salam("#4A4632"), *mesa(0, .1, 2.0, .9, .62, "#7A5230"), *moldura(0, 1.05, .0, .8, .6, g=.09), CARTAZ("CHEFE", .65, .74, .5, .6, .2, 90, "#2A3246"), *fone(-.75, .65, .1, .7), *cad(0, -.7, "#3A2A22", 1.3)], PM, SALA)
cena(c, "fita", 17.5, [1.4, 1.6, 4.4], [.1, 1.4, 3.4], [0, .95, 0], [*salam("#4A4F5A"), *mesa(0, .1, 2.6, .8, .6), *monitor(0, .63, 0, .8, "#10202E", "#8FD0FF", jogo=False), *anda([bloco([.42, .1, .26], [-.9, .7, .25], "#17181C"), *[disco(.06, .02, [-.9 + d * .1, .7, .39], "#E9E4D4") for d in (-1, 1)]], (13.6, 0, 0, 0), (14.4, -.5, .4, .1)), *anda(deitada(.9, .65, .25), (15.5, 0, 0, 0), (16.3, .5, .4, .1)), *pol(-1.7, 0, 1.6), *pol(1.75, 0, 1.55, big=False)], PM, NOTURNO)
cena(c, "disco", 20.0, [-.9, 1.3, 2.6], [.0, 1.15, 1.8], [0, .85, 0], [*salam("#4A4F5A"), *mesa(0, .1, 2.2, .8, .55), bloco([.9, .22, .6], [0, .7, .1], "#C9C4B0"), *monitor(0, .82, .05, .62, jogo=False), CARTAZ("REGISTRO DOS SENSORES", 0, 1.62, -1.36, 1.9, .26, 90, "#2F5C8E"), bola(.03, [.36, .7, .42], "#5BE58A", glow=2.6)], PM, MUSEU)
cena(c, "seguir", 24.5, [.6, 4.6, 3.0], [-.3, 4.0, 2.2], [0, .1, 0], [*planta(), *passos_([(.4, 1.0), (.4, .4), (.2, -.1), (-.5, -.4), (-1.2, -.7), (-1.8, -1.0), (-2.1, -.5), (-1.4, -.3), (-.4, -.6), (.5, -.9), (1.1, -.6), (1.7, -.4), (2.1, .2), (2.1, .9), (1.8, 1.3)], 20.1, .28)], PN, dict(NOTURNO, focus=[0, .1, 0]))
cena(c, "ninguem", 28.7, [-1.2, 3.6, 3.4], [-1.6, 2.7, 2.4], [-1.6, .1, .9], [*planta(), *[dict(i, fromMs=0) for i in passos_([(.4, 1.0), (.4, .4), (.2, -.1), (-.5, -.4), (-1.2, -.7), (-1.8, -1.0)], 0, 0)], *[bloco([1.86, .03, .05], [-1.75, .4, 1.0 + s * .65], "#7FE3F2", glow=1.8) for s in (-1, 1)], *[bloco([.05, .03, 1.3], [-1.75 + s * .93, .4, 1.0], "#7FE3F2", glow=1.8) for s in (-1, 1)], CARTAZ("SALA AZUL", -1.75, .55, 1.75, 1.2, .3, 120, "#2F5C8E")], PN, dict(NOTURNO, focus=[-1.5, .1, .8]))
cena(c, "ronda", 34.2, [1.3, 1.6, 4.4], [.1, 1.45, 3.4], [0, 1.15, -.2], [*azul(c), *mesa(0, -.9, 1.6, .5, .7), *mov(vig(-1.6, .3, 1.6), 28.8, 33.8, 2.6), *mov([bola(.06, [-1.2, .75, .5], "#FFF0C0", glow=2.6), lz(0, -.9, 1.0, .8, 4, 2.6, "#FFF0C0")], 28.8, 33.8, 2.6), *[disco(.06, .01, [-1.6 + i * .28, .03, .55], "#FF8A3A", glow=1.4, fromMs=k(28.9 + i * .5)) for i in range(0)]], PM, NOTURNO)
c.motion("suspeita", 36.5, P("Suspeitos", .5, .5, 1, qtd=3, alvo=1, alvoMs=c.r(35.0)))
cena(c, "porta", 44.6, [-1.7, 1.6, 5.0], [.1, 1.4, 4.0], [0, 1.05, -.6], [*rua_(37.4), *vig(0, -1.0, 1.55, fromMs=k(37.4))], PN, NOTURNO)
cena(c, "prova", 48.9, [1.3, 1.6, 4.2], [.1, 1.4, 3.4], [0, .95, 0], [parede("#3A3F4C"), *ped(-.8, 0, .8, .55), *ped(.8, 0, .8, .55), bloco([.5, .9, .06], [-.8, 1.05, 0], "#5A3826"), bola(.035, [-.65, 1.05, .05], "#E2B84A"), *[cil(.09, .03, .15, [.65 + j * .3, .6, (-.08, .1)[j]], "#FF8A3A", glow=1.2) for j in (0, 1)], CARTAZ("NÃO É PROVA", .1, 1.44, -1.36, 2.3, .46, 150, VM, fromMs=k(45.4))], PM, SALA)
seq(c, ("agente", 54.2, "fbi_degas", (.5, .1, 1.0), (.5, .35, 1.2)))
esc(c, "abath", 57.9, "palacio", *A2)
cena(c, "tecnico", 62.4, [1.2, 1.5, 3.8], [.2, 1.45, 2.8], [0, 1.35, -.4], [*salam("#3E5C94"), *sensor(0, 1.85, -1.36, 2.0, 60.0), *homem(-1.0, -.2, "#C98A1E", 1.6, 1, .02, CAB), CARTAZ("FUNCIONA", .85, 1.35, -1.34, 1.1, .32, 150, "#3F7A4A", fromMs=k(61.0))], PM, MUSEU)
seq(c, ("deboche", 66.7, "tortoni", (.55, .4, 1.5), (.5, .5, 1.1)))
seq(c, ("honesta", 70.8, "tortoni_vazio", (.5, .5, 1.0), (.5, .42, 1.3)), ("sempassos", 75.7, "tortoni_vazio2", (.5, .5, 1.05), (.5, .6, 1.7)))
pay(c, (2, 68.3))
c.tx = [T(1.0, 3.7, "A Sala Azul", size=54), T(4.2, 6.6, "Manet, Chez Tortoni", size=50), T(7.4, 8.4, "Sumiu", size=58), T(8.8, 11.3, "Na mesa do chefe", size=52), T(13.7, 15.3, "Levaram a fita", size=52), T(15.6, 17.2, "E o papel", size=54), T(17.8, 19.8, "Esqueceram o disco", size=52, color="secondary"), T(20.9, 24.2, "Sala por sala", size=54), T(27.4, 28.5, "Ninguém entrou", size=54), T(29.0, 31.4, "Só passos de antes", size=52), T(31.8, 33.8, "A ronda de Abath", size=52), T(34.6, 36.2, "A suspeita", size=56), T(37.6, 40.9, "Porta aberta, um instante", size=46), T(41.5, 44.3, "“Faço sempre”", size=52), T(47.3, 48.7, "Nunca acusado", size=54), T(49.3, 53.9, "Para o FBI, incapazes", size=50), T(54.6, 57.6, "Inocência até 2024", size=52), T(58.2, 59.5, "O sensor falhou?", size=52), T(59.7, 62.2, "Técnico testou o sensor", size=48), T(62.8, 66.4, "Deboche de quem?", size=52), T(68.3, 70.6, "Ninguém sabe", size=58, color="secondary"), T(73.0, 75.2, "Uma sala sem passos", size=52)]
c.so += [S("impacto", 7.4), S("impacto", 9.0), S("clique", 14.0), S("clique", 15.8), S("toque", 18.3), *[S("clique", 20.2 + i * .56) for i in range(7)], S("impacto", 27.4), S("impacto", 35.0), S("toque", 37.4), S("carimbo", 45.4), S("clique", 61.0), S("impacto", 68.3), S("vento", 71.0, durationMs=4000, volume=.4)]
c.salva()

# 8 ================================================================ a carta e o fundo falso
c = Cap(8, 75.9, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "carta", 3.4, [1.2, 1.5, 3.8], [.1, 1.3, 2.8], [0, .85, 0], [*salam("#5E4A3A"), *mesa(0, .1, 1.8, .8, .6), *anda(envelope_(0, .95, .15, 1.2), (.2, 1.2, .8, .3), (1.4, 0, 0, 0))], PM, SALA)
esc(c, "aviso", 9.6, "vazias", (.5, .5, 1.0), (.68, .4, 1.35))
c.motion("pede", 13.7, P("Contador", .5, .48, 1.3, valor=2600000, rotulo="dólares", durMs=2000))
cena(c, "codigo", 21.0, [-1.4, 1.6, 4.2], [.1, 1.4, 3.2], [0, .9, 0], [parede("#3E4A5A"), *mesa(0, .1, 2.2, .9, .6), *jornalm(0, .63, .15, 1.0, 14.9)], PM, SALA)
c.motion("globe", 23.3, P("CartaoData", .5, .46, 1.0, semana="Dom", dia="1", mes="Mai"))
cena(c, "segunda", 30.8, [1.4, 1.6, 4.4], [0, 1.4, 3.3], [0, 1.0, 0], [parede("#2A2E36"), *mesa(0, .4, 1.6, .7, .6), *homem(0, -.2, "#2A2A30", 1.65), *deitada(0, .64, .45, .5, .36), bloco([.42, .1, .06], [0, 1.16, .0], "#0A0A0C"), *[lz(0, d * 2.4, 1.4, 1.2, 5, 4, "#FF3B30" if d > 0 else "#3B7BFF", fromMs=k(27.2)) for d in (-1, 1)]], PN, BREU)
esc(c, "nunca", 32.7, "ponte", *A1)
c.globo("ctt", 39.0, gc((32.7, -71.6, 42.1, .7, 0), (39.0, -72.4, 41.9, .3, .2)), (100, 10), pins=[pin(BOS, "BOSTON", 33.4), pin(CTT, "CONNECTICUT, 2012", 36.7, side="left")])
cena(c, "viuva", 43.0, [-1.3, 1.6, 4.4], [.1, 1.4, 3.4], [0, .95, 0], [parede("#4A4256"), *mesa(.1, .4, 1.4, .7, .6), *dama(-.9, 0, 1.6, cab="#8A8478"), *homem(1.0, 0, "#22283A", 1.6, 1, .02, CAB, "#8E2A32"), *quadro(c, "selo", .1, 1.0, .35, .5, g=.05, fromMs=k(40.6))], PM, SALA)
cena(c, "galpao", 48.9, [1.7, 2.0, 4.6], [.1, 1.9, 3.0], [0, .3, .3], [*galpao(), *[bloco([.3, .05, 1.5], [round(-1.5 + i * .33, 2), .09, .4], "#8E6B48" if i % 2 else "#7A5A3E", **({"moves": [dict(atMs=k(44.2), position=[round(-1.5 + i * .33, 2), .09, .4]), dict(atMs=k(45.4), position=[round(-1.5 + i * .33, 2) + (1.6 if i > 4 else -1.6), .14, .1])]} if 3 <= i <= 6 else {})) for i in range(10)], bloco([1.35, .03, 1.45], [0, .05, .4], "#0A0806"), *homem(-2.1, -.3, "#22335C", 1.55), *homem(2.1, -.3, "#22335C", 1.5)], PT, SALA)
cena(c, "jornal", 53.3, [-1.1, 1.6, 3.2], [.1, 1.4, 2.4], [0, .75, 0], [*porao(), *mesa(0, .1, 1.8, .8, .55), *jornalm(0, .58, .15, 1.0)], PN, SALA)
c.motion("lista", 56.5, P("Trecho", .5, .48, 1.0, antes="Rembrandt, Vermeer, Manet, Degas:", frase="quanto cada um valeria no mercado clandestino.", depois="A lista estava junto do jornal de 1990.", marcaMs=c.r(54.8), largura=900, corpo=40), **R)
cena(c, "jurou", 62.2, [1.4, 1.6, 4.4], [.1, 1.45, 3.4], [0, 1.0, 0], [parede("#3A3634"), *homem(0, .1, "#5E5A54", 1.65, 1, .02, "#C9C6C0"), *[cil(.03, 2.6, .03, [round(-1.6 + i * .4, 2), 1.3, .9], "#8A8F99", fromMs=k(59.2)) for i in range(9)]], PN, BREU)
cena(c, "fbi", 66.4, [-1.5, 1.6, 4.8], [.1, 1.45, 3.8], [0, 1.05, 0], [parede("#22335C"), bloco([.9, .95, .5], [0, .5, .3], "#5B3B26"), *homem(0, -.2, "#17181C", 1.95, 1, .02, CAB, "#8E2A32"), CARTAZ("SABEMOS QUEM FOI", 0, 1.85, -1.36, 2.7, .42, 150, "#2F5C8E", fromMs=k(64.0)), *[p for x in (-1.9, 1.9) for p in bandeira(x, 1.5, -1.1, .8)][:0]], PM, SALA)
seq(c, ("retrato", 68.5, "retrato", (.5, .5, 1.05), (.5, .5, 1.15)))
c.motion("mortos", 71.9, P("Suspeitos", .5, .5, 1, qtd=2, texto="Os dois já morreram"))
esc(c, "quadros", 75.9, "tempestade", (.45, .66, 1.4), (.5, .64, 1.05))
c.tx = [T(.4, 3.2, "Uma carta, 1994", size=54), T(3.7, 6.2, "“Posso negociar”", size=52), T(6.6, 9.4, "Sabe os segredos", size=52), T(15.0, 17.0, "Um código no jornal", size=50), T(17.3, 18.5, "O museu topa", size=54), T(21.2, 23.1, "No Boston Globe", size=52), T(23.6, 25.1, "Segunda carta", size=54), T(25.5, 27.0, "Com medo", size=56), T(27.4, 30.6, "“Preciso pensar”", size=52), T(31.0, 32.5, "Silêncio", size=58, color="secondary"), T(39.4, 42.8, "A viúva contou", size=52), T(44.2, 45.5, "Piso falso", size=56), T(46.5, 48.6, "Vazio", size=60), T(49.9, 53.1, "Jornal do roubo, guardado", size=46), T(56.8, 58.9, "“Nunca tive os quadros”", size=54), T(59.3, 62.0, "Preso, mas por drogas", size=48), T(62.5, 63.9, "2013", size=60), T(66.7, 68.3, "Sem dar os nomes", size=52), T(68.9, 70.2, "2015", size=60), T(72.3, 75.4, "E os quadros?", size=58, color="secondary")]
c.so += [S("passagem", .3), S("toque", 1.5), S("impacto", 10.0), S("impacto", 17.2), S("clique", 21.2), S("motor", 27.2, durationMs=2500, volume=.35), S("impacto", 31.0), S("toque", 36.7), S("passagem", 44.2), S("impacto", 47.7), S("toque", 50.0), S("clique", 54.8), S("impacto", 59.2), S("impacto", 64.0), S("impacto", 70.4), S("subida", 72.0)]
c.salva()

# 9 ================================================================ as molduras
c = Cap(9, 71.0, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("visita", 2.6, "patio", *zo(.5, .5, 1.0, 1.12)), ("vazias", 8.9, "vazias", (.5, .5, 1.0), (.68, .4, 1.6)))
seq(c, ("mandou", 11.3, "sargent", *zo(.5, .19, 1.0, 1.15)), ("lugar", 15.1, "molduras", *A1))
cena(c, "testamento", 22.0, [1.4, 1.6, 4.6], [.1, 1.45, 3.6], [0, 1.2, 0], [*salam(), *vazio(0, 1.75, -1.4, 1.1, 1.35), *ped(-1.35, .1, .8, .55), *folha(-1.35, 1.0, .1, .6, .72, 5), *dama(1.4, .1, 1.55)], PM, MUSEU)
c.motion("prazo", 29.1, P("Rolagem", .5, .48, 1.4, valores=["1990", "1995"], em=[c.r(22.2), c.r(24.4)], rotulo="fim do prazo para punir"))
cena(c, "promotor", 33.5, [-1.4, 1.6, 4.4], [.1, 1.45, 3.5], [0, 1.0, 0], [parede("#3E3A34"), bloco([2.2, .9, .6], [0, .47, .2], "#5B3B26"), *homem(0, -.3, "#17181C", 1.7, 1, .02, "#8A8478", "#2F6FA8"), *anda([cil(.1, .24, .1, [.75, 1.12, .3], "#7A4A2A"), cil(.03, .5, .03, [.75, .98, .3], "#8E6440")], (30.0, 0, .25, 0), (30.5, 0, 0, 0)), CARTAZ("SEM PROCESSO", 0, 1.57, -1.36, 2.4, .42, 150, "#3F7A4A", fromMs=k(31.0))], PM, SALA)
cena(c, "recompensa", 44.2, [1.5, 1.6, 5.4], [-.1, 1.5, 4.6], [0, .55, 0], [*salam("#4A4F5A"), *pilhan(-1.3, .1, 3, 1.5, a=35.2), *pilhan(-.1, .1, 8, 1.5, a=37.6), *pilhan(1.1, .1, 16, 1.5, a=39.2), CARTAZ("US$ 1 MILHÃO", -1.3, .16, .75, 1.05, .26, 90, "#2F5C8E", fromMs=k(35.6)), CARTAZ("US$ 5 MILHÕES", -.1, .16, .75, 1.1, .26, 90, "#2F5C8E", fromMs=k(37.8)), CARTAZ("US$ 10 MILHÕES", 1.15, .16, .75, 1.2, .26, 90, VM, fromMs=k(39.8))], PM, MUSEU)
cena(c, "telefone", 48.6, [-.9, 1.4, 3.0], [.0, 1.2, 2.2], [0, .8, 0], [*salam("#4A4F5A"), *mesa(0, .1, 1.5, .8, .6), *fone(0, .63, .1, 1.3)], PM, SALA)
esc(c, "morrido", 50.8, "fens", *A2)
cena(c, "sotao", 55.3, [1.6, 1.7, 5.0], [.1, 1.45, 3.9], [0, .95, 0], [parede("#4A3826"), *[bloco([.14, 3.4, .2], [d * 2.0, 1.9, -1.2], "#6B4A30", tilt=[dict(atMs=0, value=d * .75)]) for d in (-1, 1)], *[bloco([.7, .5, .5], [x, .27, -.6], q) for x, q in ((-1.7, "#A9834E"), (1.75, "#8E6B48"))], *quadro(c, "concerto", .1, .75, -.7, 1.0), bloco([1.15, .6, .06], [.25, .5, -.55], "#8A8478", tilt=[dict(atMs=0, value=.12)]), *homem(-1.2, .4, "#5A7A8E", 1.55), bola(.06, [0, 2.3, -.4], "#FFD27A", glow=2.5)], PT, SALA)
seq(c, ("treze", 56.8, "tempestade", *zo(.5, .66, 1.0, 1.12)), ("oitenta", 58.6, "dama", *zo(.5, .3, 1.0, 1.12)), ("zero", 60.4, "concerto", *zo(.5, .5, 1.0, 1.12)))
seq(c, ("esperam", 63.5, "vazias", (.68, .4, 1.6), (.5, .5, 1.05)))
cena(c, "porta", 71.0, [2.0, 1.7, 5.8], [.3, 1.45, 4.3], [0, 1.05, -.4], [*rua_(69.6), *mov([*homem(-2.3, .1, "#3A3F4C", 1.6), bloco([.75, .62, .07], [-1.95, .72, .4], "#A9834E"), bloco([.77, .03, .08], [-1.95, .72, .4], "#E9E4D4")], 63.6, 67.6, 1.75)], PN, NOTURNO)
pay(c, (3, 14.0))
c.tx = [T(5.1, 7.2, "Molduras vazias", size=54), T(9.2, 11.1, "Não mexer em nada", size=52), T(12.3, 14.8, "O lugar está guardado", size=48, color="secondary"), T(15.6, 19.2, "O mesmo testamento", size=52), T(20.4, 21.8, "O mais absurdo", size=54), T(33.8, 35.0, "E a recompensa?", size=54), T(41.5, 44.0, "A maior de todas", size=52), T(44.5, 47.3, "Dez milhões. E nada", size=52), T(48.9, 50.6, "Morreu com alguém?", size=50), T(51.2, 54.9, "Num sótão?", size=56), T(55.5, 56.7, "13 obras", size=58), T(57.0, 58.5, "81 minutos", size=58), T(58.8, 60.3, "Zero de volta", size=56, color="secondary"), T(65.3, 67.4, "E se um dia...", size=52)]
c.so += [S("impacto", 5.0), S("toque", 14.0), S("clique", 24.4), S("carimbo", 31.0), S("clique", 35.6), S("clique", 37.8), S("impacto", 39.8), S("impacto", 47.5), S("impacto", 58.7), S("vento", 63.6, durationMs=6000, volume=.4), S("toque", 67.6), S("toque", 68.1)]
c.salva()
