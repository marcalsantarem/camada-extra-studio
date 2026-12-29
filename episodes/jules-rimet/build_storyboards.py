#!/usr/bin/env python3
"""Monta os storyboards de jules-rimet-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def esc(c, i, b, f, *m): c.foto(i, b, f, *(m or [(.5, .5, 1.05), (.5, .45, 1.25)]), look="escuro")
def fl(c, i, b, v, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), **x): c.filme(i, b, v, de, ate, **V, **x)
def imp_(c, i, b, f, h=450, x=.5):
    w = round(h * aspecto(f)); w, h = (900, round(900 / aspecto(f))) if w > 900 else (w, h)
    c.motion(i, b, P("FotoImpressa", x, .4, 1.0, largura=w, altura=h, presa="nada", children=c.fig(f)))
def zo(x, y, a=1.2, b=1.45): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PC, PT = bx(7.6, 4.4, "#7E7468"), bx(9.0, 5.0, "#23262E"), bx(8.0, 4.4, "#6E655A"), bx(8.0, 4.6, "#4A2E22")
RIO, URU, ROM, LON, CFR, FRA, SPO = [-43.2, -22.9], [-56.2, -34.9], [12.5, 41.9], [-.1, 51.5], [-42.0, -22.9], [2.35, 46.8], [-46.6, -23.55]
def cena(c, i, b, p, q, t, o, base=PM, mood=MUSEU, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def ped(x=0, z=0, w=.8, h=.6): return [bloco([w, h, w * .8], [x, h / 2, z], "#3A3E46"), bloco([w * 1.1, .05, w * .9], [x, h, z], "#C9C4B8")]
def par(c, dentro="taca"):
    """a ideia do vídeo: a verdadeira atrás do vidro com moldura de madeira, a cópia no cofre"""
    return [*salac(), *vitr(-1.35, -1.2), *taca(c, -1.35, .82, -1.1, 1.05), *cofrea(1.35, -.7, 1.0), *taca(c, 1.3, .14, -.6, 1.05, luz=False), dict(type="light", position=[1.3, 1.2, .3], color="#BFD4FF", intensity=1.6, distance=2.2)]

# 1 ================================================================ gancho
c = Cap(1, 37.2, dict(lightAt=[21600, 23600, 26400, 29000]))
fl(c, "ergue", 3.8, "t_ergue", desde=.6)
cena(c, "duas", 7.1, [-.5, 1.8, 6.6], [.1, 1.6, 5.4], [0, 1.0, -.6], par(c))
fl(c, "real", 11.2, "t_recebe", desde=1.2)
cena(c, "copia", 13.1, [2.6, 1.4, 3.4], [1.9, 1.2, 2.4], [1.3, .75, -.6], par(c))
cena(c, "cofre", 15.1, [1.6, 1.5, 4.4], [.4, 1.3, 3.4], [0, .85, 0], [*salac("#4A4F5A"), *cofref(0, -.3, 1.05)], PM, NOTURNO)
cena(c, "vitrine", 17.3, [-1.4, 1.6, 3.6], [-.3, 1.5, 2.6], [0, 1.35, -1], [*salac(), *vitr(), *taca(c, 0, .82, -1.1, 1.05)])
cena(c, "errada", 21.5, [.6, 1.9, 6.4], [-.1, 1.6, 5.2], [0, 1.0, -.6], [*par(c), CARTAZ("VERDADEIRA", -1.35, .42, -.8, 1.5, .34, 130, "#8E2A2A", fromMs=k(18.0)), CARTAZ("CÓPIA", 1.3, 1.95, -.2, 1.1, .34, 140, "#2F5C8E", fromMs=k(20.1))])
cena(c, "q1", 23.5, [-1.1, 1.5, 3.8], [-.2, 1.35, 3.0], [0, .95, 0], [parede("#4A3A2E"), *masc(0, 0, "#26282E", 1.65), *pecabra(.42, .95, .3, .9)], PN, NOTURNO)
cena(c, "q2", 26.3, [1.2, 1.5, 3.9], [.2, 1.3, 3.1], [0, .95, 0], [*salac("#4A4F5A"), *cofref(.95, -.7, .95), *broa(-.45, .1, 1.6), *risco(-.45, 1.75, .3, .4, fromMs=k(25.4))], PM, NOTURNO)
seq(c, ("q3", 28.9, "pickles", *zo(.42, .14, 1.0, 1.12)))
cena(c, "derretida", 32.6, [-1.0, 1.7, 4.2], [.1, 1.45, 3.2], [0, .95, 0], [parede("#2E2620"), *forno(0, 0, 1.0), *mov(taca(c, 0, 1.0, 0, .95), 29.4, 32.4, 0, -.35)], PN, dict(NOTURNO, ambient=.7))
seq(c, ("vazia", 37.2, "vitvazia", (.5, .5, 1.02), (.4, .6, 1.25)))
c.tx = [T(.4, 3.5, "Rio, dezembro de 1983", size=50), T(4.9, 6.9, "Duas taças Jules Rimet", size=48), T(11.5, 13.0, "Uma cópia", size=56), T(17.5, 19.3, "Trancaram a errada", size=52, color="secondary"), T(21.6, 23.4, "Quem teve a ideia?", size=50), T(23.7, 26.1, "Por que ele disse não?", size=48), T(26.5, 28.7, "E um cachorro inglês?", size=48), T(32.9, 34.9, "Nunca foi provado", size=52, color="secondary"), T(35.2, 37.0, "A vitrine, depois do roubo", size=44)]
c.so += [S("impacto", .1), S("toque", 4.9), S("clique", 13.2), S("impacto", 18.0), S("impacto", 20.1), S("toque", 21.6), S("toque", 23.6), S("toque", 26.4), S("impacto", 29.0), S("subida", 33.0)]
c.salva()

# 2 ================================================================ a caixa de sapato
c = Cap(2, 52.6, dict(already=4))
seq(c, ("duas", 2.2, "coupe", *zo(.5, .2, 1.0, 1.1)))
seq(c, ("deusa", 3.8, "replica", *zo(.5, .32, 1.05, 1.25)), ("nike", 5.5, "nike2", *zo(.5, .35, 1.0, 1.15)))
c.motion("medidas", 9.3, P("FotoImpressa", .3, .43, largura=330, altura=430, presa="nada", children=c.fig("replica", .5, .5)), P("FichaFatos", .68, .45, 1.1, itens=[dict(valor="35 cm", texto="de altura", emMs=c.r(5.8)), dict(valor="< 4 kg", texto="de peso", emMs=c.r(7.4))], largura=520))
seq(c, ("lafleur", 12.0, "replica", (.5, .75, 1.7), (.5, .3, 1.5)))
seq(c, ("rimet", 14.8, "rimet33", *zo(.5, .3, 1.0, 1.15)))
cena(c, "regra", 19.3, [-1.4, 1.7, 5.4], [.2, 1.5, 4.5], [0, .95, 0], [*salac("#3E4A5E"), *ped(1.0, 0, .8, .55), *taca(c, 1.0, .58, 0, 1.1), *[p for i in range(3) for p in CARTAZ_(f"{i + 1}ª COPA", -1.9 + i * .72, 1.1 + i * .34, -1.25, .66, .34, 110, "#1E7A4A", 15.5 + i * .5)]])
c.globo("mar", 23.8, gc((19.4, -12, 22, 2.6, 0), (22.2, -40, -14, 1.7, .1), (23.8, -52, -30, .9, .2)), (-30, 0), routes=[rota(19.6, 22.6, [5, 44], [-12, 34], [-32, 0], [-40, -22], URU)], pins=[pin([5, 44], "FRANÇA", 19.6, side="left"), pin(URU, "URUGUAI, 1930", 22.0)])
seq(c, ("italia", 25.1, "it34b"), ("bi", 27.3, "it38"))
seq(c, ("guerra", 28.9, "tigre", *A1))
cena(c, "barassi", 34.1, [1.3, 1.6, 4.2], [.1, 1.4, 3.2], [0, .95, 0], [*salam("#4E4638"), *janela(1.7, 1.8, -1.42, True), *terno(-.35, .1, "#3A3F4C", 1.65), *mesa(.75, .2, .9, .6, .6), *taca(c, .75, .64, .2, .75), CARTAZ("BARASSI", -.35, .36, .5, .8, .24, 120, "#22335C", fromMs=k(30.3))], PT, SALA)
cena(c, "banco", 38.0, [-1.6, 1.7, 5.8], [.3, 1.5, 4.6], [0, 1.3, -.3], [bloco([7.5, 3.4, .3], [0, 1.7, -1.6], "#9A8E78"), *[p for x in (-2.6, -1.3, 1.3, 2.6) for p in (cil(.17, 2.4, .2, [x, 1.22, -1.15], "#D8CDB4"), bloco([.5, .12, .5], [x, 2.45, -1.15], "#D8CDB4"))], bloco([6.4, .4, .7], [0, 2.72, -1.2], "#C9BCA0"), CARTAZ("BANCO", 0, 2.72, -.82, 1.5, .3, 150, "#4A3A2A"), bloco([1.1, 2.0, .05], [0, 1.0, -1.42], "#2E2018"), *mov([*terno(0, -.5, "#3A3F4C", 1.5), bloco([.42, .62, .26], [.4, .55, -.3], "#5A3A26")], 35.8, 37.9, 1.1, 0, .9)], PN, NOTURNO)
cena(c, "onde", 39.7, [.9, 1.4, 3.0], [.1, 1.3, 2.4], [0, 1.0, 0], [*salam("#4E4638"), *terno(-.3, 0, "#3A3F4C", 1.65), *mesa(.62, .1, .6, .55, .5), *taca(c, .62, .54, .1, .75)], PT, SALA)
cena(c, "caixa", 42.9, [-1.3, 1.5, 4.2], [.1, 1.1, 3.0], [0, .5, .2], [*salam("#4E4638"), *quartoc(), *mov([*sapato(.1, .03, 1.15, .9)], 41.0, 42.4, 0, 0, -.75)], PT, SALA)
cena(c, "chinelos", 46.6, [1.0, 1.1, 3.4], [-.2, .85, 2.7], [-.25, .35, .3], [*salam("#4E4638"), *quartoc(), *sapato(.1, .03, .42, .8), *chinelo(-.75, .85, 1.0)], PT, SALA)
cena(c, "seguro", 50.1, [-1.0, 1.7, 4.4], [-.1, 1.4, 3.5], [0, .8, .1], [*salam("#4E4638"), *quartoc(), *sapato(.1, .03, .42, .8), *deitadoc()], PT, FRIO)
seq(c, ("paz", 52.6, "hall", *A1))
c.tx = [T(.4, 2.1, "Ela sumiu duas vezes", size=50), T(4.4, 5.5, "A Vitória", size=56), T(10.2, 11.9, "Abel Lafleur, escultor", size=48), T(13.4, 14.7, "Jules Rimet", size=54), T(18.1, 19.2, "Para sempre", size=56, color="secondary"), T(26.1, 27.2, "Itália, bicampeã", size=52), T(27.6, 28.8, "Aí vem a guerra", size=54), T(36.9, 37.9, "Em segredo", size=54), T(38.3, 39.6, "Onde esconder?", size=54), T(39.9, 42.7, "Numa caixa de sapato", size=50), T(43.4, 46.4, "Ao lado dos chinelos", size=50), T(47.8, 50.0, "O lugar mais seguro", size=50), T(50.5, 52.4, "Ela some na paz", size=52)]
c.so += [S("toque", 5.8), S("toque", 7.4), S("clique", 15.5), S("clique", 16.0), S("clique", 16.5), S("impacto", 18.1), S("vento", 19.6, durationMs=3400, volume=.4), S("toque", 22.0), S("impacto", 27.5), S("toque", 30.4), S("passagem", 35.8), S("impacto", 39.9), S("clique", 42.4), S("impacto", 50.4)]
c.salva()

# 3 ================================================================ Londres, 1966
c = Cap(3, 66.8, dict(already=4))
c.globo("londres", 3.3, gc((.1, -10, 40, 1.8, 0), (3.3, -.5, 51.2, .5, .3)), (0, 5), pins=[pin(LON, "LONDRES, 1966", 1.0)])
fl(c, "copa", 5.6, "w_estadio")
cena(c, "selos", 10.5, [-1.6, 1.7, 5.6], [.1, 1.5, 4.4], [0, .95, 0], [*expo(c), *vitri(c, 0, 0), *guarda(-1.6, .4), *guarda(1.65, .3)], PM, MUSEU)
c.motion("hora", 13.6, P("CartaoData", .33, .46, 1.15, semana="DOM", dia="20", mes="MAR"), P("Relogio", .67, .47, 1.0, de=700, ate=730, durMs=1100))
cena(c, "sumiu", 17.0, [1.3, 1.6, 4.0], [.2, 1.4, 2.9], [0, .95, 0], [*expo(c), *vitri(c, 0, 0, some=15.4, aberta=True)], PM, NOTURNO)
seq(c, ("penny", 19.8, "penny", *zo(.5, .4, 1.0, 1.25)))
cena(c, "ninguem", 21.3, [-1.2, 1.7, 3.8], [-.9, 1.6, 2.9], [-1.1, 1.6, -1.4], expo(c), PM, MUSEU)
cena(c, "pacote", 27.0, [1.1, 1.5, 3.8], [.1, 1.3, 2.8], [0, .85, 0], [*salam("#4A4F5A"), *mesa(0, .1, 1.7, .8, .6), bloco([.6, .3, .42], [-.4, .79, .1], "#A9834E"), bloco([.62, .03, .44], [-.4, .86, .1], "#E9E4D4"), *[dict(p, fromMs=k(22.4)) for p in (cil(.13, .06, .13, [.15, .67, .25], OURO, glow=.4),)], *folha(.6, .96, .1, .5, .6, 3, "£ 15.000", fromMs=k(23.2))], PM, SALA)
cena(c, "ameaca", 28.7, [-.8, 1.6, 3.4], [.1, 1.4, 2.7], [0, .95, 0], [parede("#2E2620"), *forno(0, 0, 1.0), *taca(c, 0, .78, 0, .85)], PN, dict(NOTURNO, ambient=.7))
cena(c, "mala", 32.6, [1.4, 1.9, 3.4], [.2, 1.8, 2.4], [0, .72, .1], [*salam("#4A4F5A"), *mesa(0, .1, 1.9, .95, .6), *malad(0, .63, .15)], PM, SALA)
cena(c, "preso", 37.0, [-1.4, 1.6, 4.4], [.1, 1.45, 3.4], [0, .95, 0], [*predios(-1.9, 7), *homem(0, .1, "#5A4A3A", 1.6), *[p for d in (-1, 1) for p in guarda(d * .75, -.1)]], PN, NOTURNO)
seq(c, ("nada", 38.6, "yard", *zo(.5, .5, 1.0, 1.2)))
seq(c, ("rua", 40.2, "beulah", *A1))
cena(c, "passeio", 44.9, [1.7, 1.4, 4.6], [.5, 1.0, 3.5], [.2, .55, .2], [bloco([50, 30, .1], [0, 3.5, -3.7], "#1C2740"), *[bola(.42, [x, .32, -1.0], "#2F4A34") for x in (-2.6, -1.9, -1.2, -.5, .3, 1.1, 1.9, 2.6)], *embrulho(1.35, .02, -.35, .8), *mov(homem(-1.7, .3, "#3E4A5E", 1.55), 40.3, 42.8, .9), *mov(pickles(-.95, .5, .95), 40.3, 42.8, 1.35)], PN, NOTURNO)
seq(c, ("jornal", 46.7, "pickles", *zo(.42, .12, 1.0, 1.15)))
cena(c, "dentro", 48.5, [-.9, 1.3, 2.9], [0, 1.0, 2.1], [0, .5, 0], [*[bola(.42, [x, .32, -1.1], "#2F4A34") for x in (-2.2, -1.4, -.6, .3, 1.1, 1.9)], *embrulho(0, .02, -.1, 1.0), *anda(taca(c, 0, .02, .0, .85), (46.9, 0, -.1, -.3), (47.7, 0, .2, .15))], PN, NOTURNO)
cena(c, "quem", 51.7, [1.3, 1.5, 3.6], [.2, 1.4, 2.7], [0, .95, 0], [*expo(c), *vitri(c, 0, 0, some=0, aberta=True), CARTAZ("?", 0, 1.05, .1, .4, .5, 260, "#22335C", fromMs=k(50.0))], PM, NOTURNO)
imp_(c, "dono", 54.1, "pickles", 560, .6)
seq(c, ("medalha", 56.6, "coleira", *zo(.5, .5, 1.0, 1.2)), ("placa", 58.9, "placapick", *zo(.5, .5, 1.0, 1.15)))
cena(c, "dirigente", 63.6, [-1.3, 1.5, 3.8], [0, 1.35, 2.9], [0, 1.0, 0], [*salac("#4E5A4A"), *terno(.75, 0, "#26324E", 1.65), bloco([1.6, .7, .5], [.75, .37, .5], "#5B3B26"), CARTAZ("BRASIL", .75, .4, .78, .9, .28, 130, "#1E7A4A")], PM, MUSEU)
fl(c, "futebol", 66.8, "r_maraca")
pay(c, (3, 42.9))
c.tx = [T(3.5, 5.5, "Quatro meses para a Copa", size=46), T(5.9, 8.4, "Exposição de selos", size=52), T(8.8, 10.4, "Guarda dia e noite", size=52), T(15.5, 16.8, "Sumiu", size=60), T(17.3, 19.7, "3 milhões de libras", size=50), T(20.0, 21.2, "Ninguém tocou", size=54), T(25.3, 26.9, "Ou ela derrete", size=54), T(27.2, 28.6, "Guarde essa ameaça", size=50), T(29.4, 32.4, "Embaixo, só papel", size=52), T(34.9, 36.9, "“Sou só o mensageiro”", size=46), T(38.8, 40.1, "7 dias depois", size=54), T(42.9, 44.8, "Pickles", size=60, color="secondary"), T(47.4, 48.4, "A deusa", size=56), T(49.9, 51.5, "Nunca ficou provado", size=48), T(51.9, 54.0, "O dono vira suspeito", size=50), T(56.0, 58.7, "Medalha, filme e ração", size=46), T(61.4, 63.5, "“Aqui, nunca”", size=54)]
c.so += [S("toque", 1.0), S("clique", 12.3), S("impacto", 15.5), S("impacto", 22.4), S("clique", 23.2), S("impacto", 25.3), S("clique", 31.4), S("vento", 40.3, durationMs=3000, volume=.4), S("impacto", 42.9), S("impacto", 47.4), S("toque", 50.0), S("carimbo", 56.0), S("impacto", 64.5)]
c.salva()

# 4 ================================================================ a vitrine errada
c = Cap(4, 48.9, dict(already=4, alreadyPaid=[3]))
fl(c, "placar", 5.2, "t_placar", corta=.2)
fl(c, "ergue", 11.2, "t_ergue", desde=.3)
seq(c, ("outra", 15.1, "fifataca", *zo(.5, .4, 1.0, 1.15)))
c.globo("rio", 17.2, gc((15.2, -52, -18, 1.5, 0), (17.2, -43.4, -22.6, .35, .3)), (-60, -10), pins=[pin(RIO, "RIO DE JANEIRO", 15.6)])
cena(c, "sede", 19.8, [-1.8, 1.4, 6.4], [.2, 2.0, 5.2], [0, 2.0, -.6], [*sede(None, False), bloco([.36, .42, .05], [.3, 4.0, -1.17], "#FFD27A", glow=2.2, fromMs=k(18.6))], PN, dict(MUSEU, focus=[0, 2, 0]))
cena(c, "sala", 23.8, [1.5, 1.7, 5.2], [.2, 1.5, 3.8], [0, 1.2, -.8], [*salac(), *vitr(), *taca(c, 0, .82, -1.1, 1.05), *mesa(-1.9, -.3, 1.3, .7, .6), *cad(-1.9, -.95, "#3A2A1E", 1.1)])
seq(c, ("vidro", 25.2, "replica", *zo(.5, .4, 1.0, 1.1)))
cena(c, "madeira", 28.3, [-1.5, 1.4, 2.8], [-.85, 1.25, 1.6], [-.55, 1.2, -.9], [*salac(), *vitr(), *taca(c, 0, .82, -1.1, 1.05)])
cena(c, "papelao", 31.4, [1.7, 1.6, 5.0], [.2, 1.4, 4.0], [0, .95, 0], [*casapap()], PC, MUSEU)
cena(c, "copia", 36.2, [1.4, 1.4, 4.2], [.3, 1.2, 2.9], [0, .8, 0], [*salac("#4A4F5A"), *cofrea(0, -.3, 1.05), *taca(c, -.03, .15, -.2, 1.1, luz=False), dict(type="light", position=[0, 1.2, .8], color="#BFD4FF", intensity=1.8, distance=2.4)], PM, MUSEU)
cena(c, "trocar", 41.3, [-.5, 1.8, 6.4], [.1, 1.6, 5.4], [0, 1.0, -.6], [*salac(), *vitr(-1.35, -1.2), *cofrea(1.35, -.7, 1.0), *anda(taca(c, -1.35, .82, -.55, 1.0, luz=False), (36.4, 0, 0, 0), (37.6, 1.35, .7, .7), (38.6, 2.7, -.6, .1)), *anda(taca(c, 1.35, .22, -.45, 1.0, luz=False), (36.4, 0, 0, 0), (37.6, -1.35, -.2, .9), (38.6, -2.7, .6, -.1)), dict(type="light", position=[0, 1.6, 1.2], color="#FFD98A", intensity=2, distance=4)])
seq(c, ("tarde", 42.9, "vitvazia", *zo(.4, .7, 1.2, 1.35)))
c.motion("anos", 46.5, P("Rolagem", .5, .48, 1.4, valores=["1970", "1983"], em=[c.r(43.1), c.r(44.4)], rotulo="e todo mundo só vê a taça"))
cena(c, "repara", 48.9, [1.4, 1.5, 3.4], [.8, 1.3, 2.0], [.4, 1.2, -.9], [*salac(), *vitr(), *taca(c, 0, .82, -1.1, 1.05), *masc(1.15, -.1, "#26282E", 1.6)], PM, NOTURNO)
c.tx = [T(.3, 2.8, "21 de junho de 1970", size=52), T(5.5, 7.3, "Carlos Alberto", size=54), T(9.6, 11.1, "Agora ela é nossa", size=54, color="secondary"), T(12.9, 15.0, "Essa ninguém leva", size=50), T(17.4, 19.6, "CBF, 9º andar", size=54), T(21.5, 23.7, "Vidro à prova de balas", size=48), T(26.4, 28.2, "Moldura de madeira", size=52, color="secondary"), T(32.9, 36.0, "A cópia: protegidíssima", size=46), T(36.5, 38.5, "Por que não trocar?", size=52), T(41.5, 42.8, "Tarde demais: vazia", size=52), T(46.8, 48.6, "Alguém repara na madeira", size=46)]
c.so += [S("impacto", 2.9), S("impacto", 5.4), S("impacto", 9.7), S("toque", 15.6), S("toque", 18.6), S("impacto", 25.5), S("impacto", 28.8), S("clique", 34.0), S("passagem", 36.6), S("impacto", 41.4), S("clique", 43.9), S("impacto", 47.4)]
c.salva()

# 5 ================================================================ o ladrão que disse não
c = Cap(5, 56.2, dict(already=4, alreadyPaid=[3]))
cena(c, "peralta", 4.0, [-1.2, 1.5, 3.8], [0, 1.35, 2.8], [0, .95, 0], [*salac("#4E5A4A"), *peralta(.7, 0, 1.65), CARTAZ("PERALTA", .7, .36, .5, .9, .26, 130, "#8E4A1E", fromMs=k(1.8))], PM, MUSEU)
seq(c, ("bancario", 5.0, "riobranco", *A1))
cena(c, "circula", 8.2, [1.6, 1.8, 5.6], [.1, 1.5, 4.6], [0, 1.0, -.4], [*salac(), *vitr(.9), *taca(c, .9, .82, -1.1, 1.05), *terno(-1.8, -.5, "#26324E", 1.55), *mov(peralta(-1.0, .5, 1.6), 5.2, 7.9, 1.6)], PM, MUSEU)
cena(c, "bar", 14.3, [-1.5, 1.6, 4.6], [0, 1.4, 3.6], [0, .85, 0], [*barv(), *mesa(0, .3, 1.3, .8, .6), *cartas(), *peralta(-1.05, .1, 1.5), *broa(1.05, .1, 1.5), *copo(-.45, .63, .35, 1.0), *copo(.5, .63, .2, 1.0)], PT, SALA)
cena(c, "broa", 17.0, [1.2, 1.5, 4.0], [.1, 1.35, 3.0], [0, .95, 0], [*salac("#4A4F5A"), *cofref(1.15, -.6, .95), *broa(-.1, .1, 1.65), *pecabra(.35, .85, .4, .7), CARTAZ("BROA", -.1, .72, .6, .7, .26, 130, "#2F4A5E")], PM, NOTURNO)
c.motion("inqueritos", 19.5, P("Contador", .5, .48, 1.4, valor=18, rotulo="inquéritos", durMs=1100))
cena(c, "nao", 22.5, [-.9, 1.4, 3.2], [.1, 1.3, 2.4], [.4, 1.0, 0], [*barv(), *mesa(0, .3, 1.3, .8, .6), *cartas(), *broa(.75, .1, 1.55), CARTAZ("NÃO", -.1, 1.2, .1, .7, .34, 170, VM, fromMs=k(20.5))], PT, SALA)
fl(c, "setenta", 25.0, "t_gente")
fl(c, "aquela", 28.2, "t_recebe", desde=2.6)
cena(c, "irmao", 29.7, [1.1, 1.4, 3.4], [.3, 1.2, 2.5], [0, .8, 0], [*salam("#4E4638"), *tvv(c, .2, .1), *cad(-1.0, .5, "#6B4830", 1.2)], PT, FRIO)
cena(c, "lembra", 33.1, [-1.3, 1.5, 3.8], [0, 1.35, 2.9], [0, 1.0, 0], [*salac("#4E5A4A"), *terno(.75, 0, "#26324E", 1.65), bloco([1.6, .7, .5], [.75, .37, .5], "#5B3B26"), CARTAZ("BRASIL", .75, .4, .78, .9, .28, 130, "#1E7A4A")], PM, MUSEU)
fl(c, "amava", 35.7, "t_abraco")
fl(c, "pena", 38.0, "r_pred")
cena(c, "outros", 43.6, [-1.4, 1.6, 5.0], [.1, 1.4, 3.9], [0, .9, 0], [*barv(), *peralta(-1.5, -.1, 1.5), *[dict(p, fromMs=k(38.0)) for p in barbudo(0, .1, 1.62)], *[dict(p, fromMs=k(40.6)) for p in luizb(1.35, .1, 1.52)], CARTAZ("CHICO BARBUDO", 0, .62, .6, 1.2, .24, 110, "#2F4A3A", fromMs=k(39.1)), CARTAZ("LUIZ BIGODE", 1.3, .58, .6, 1.0, .24, 110, "#6E2E48", fromMs=k(42.0))], PT, SALA)
cena(c, "mapa", 45.9, [.9, 2.5, 2.6], [.1, 2.3, 1.8], [0, .65, .1], [*salam("#4E4638"), *mesa(0, .1, 2.0, 1.1, .6), *mapap()], PT, SALA)
fl(c, "predio", 47.0, "r_centro")
cena(c, "jornalista", 52.8, [1.6, 1.6, 5.0], [.1, 1.4, 3.9], [0, .95, 0], [*salac(), *portam(1.7, -1.35, None, 2.0, 1.0, "#5A3A26", False), CARTAZ("PRESIDENTE", 1.7, 2.3, -1.25, 1.1, .24, 110, "#4A3A2A"), *mesa(.75, .3, 1.2, .6, .6), *dama(.75, -.25, 1.5, cor="#4A5B8E"), *mov(barbudo(-1.9, .3, 1.6), 47.0, 48.4, .95), CARTAZ("IMPRENSA", -.95, .78, .62, .5, .16, 80, "#2F5C8E", fromMs=k(48.4)), *risco(1.7, 1.1, -1.0, .8, fromMs=k(50.9))], PM, MUSEU)
cena(c, "licenca", 56.2, [-1.6, 1.5, 6.0], [.1, 1.6, 4.8], [0, 1.3, -.6], [*sede(None, True), *masc(-.6, .6, "#26282E", 1.45), *masc(.55, .5, "#2E3238", 1.4)], PN, NOTURNO)
pay(c, (1, 2.0), (2, 23.4))
c.tx = [T(1.9, 3.9, "O dono da ideia", size=52), T(4.3, 8.0, "Entra e sai da CBF", size=52), T(10.3, 13.1, "Uma proposta no bar", size=50), T(14.6, 16.9, "Arrombador de cofres", size=50), T(21.2, 22.4, "Não é medo", size=54), T(23.4, 24.9, "O irmão teve um infarto", size=46), T(25.2, 28.0, "Vendo esta cena", size=54, color="secondary"), T(28.3, 29.6, "Aquela mesma", size=54), T(29.9, 32.9, "“Aqui, nunca”", size=52), T(33.4, 35.6, "Um ladrão que amava futebol", size=42), T(38.4, 40.5, "Um ex-policial", size=52), T(40.8, 43.3, "E um decorador", size=52), T(43.9, 45.8, "O mapa do prédio", size=52), T(47.4, 50.6, "Fingindo ser jornalista", size=48), T(51.0, 52.7, "Não passa", size=56), T(54.1, 56.0, "Sem pedir licença", size=52)]
c.so += [S("impacto", 2.0), S("toque", 10.2), S("clique", 14.4), S("impacto", 20.5), S("impacto", 23.4), S("toque", 28.4), S("clique", 38.0), S("clique", 40.6), S("clique", 44.0), S("carimbo", 50.9), S("impacto", 54.1)]
c.salva()

# 6 ================================================================ vinte minutos
c = Cap(6, 44.3, dict(already=4, alreadyPaid=[1, 2, 3]))
fl(c, "noite", 2.7, "r_noite")
c.motion("quando", 5.8, P("CartaoData", .33, .46, 1.15, semana="SEG", dia="19", mes="DEZ"), P("Relogio", .67, .47, 1.0, de=1230, ate=1260, durMs=1200))
cena(c, "entram", 8.7, [-1.8, 1.5, 6.0], [.2, 1.6, 4.7], [0, 1.3, -.8], [*sede(6.4, True), *mov(masc(-1.6, .9, "#26282E", 1.45), 5.9, 8.0, 1.4, 0, -1.2), *mov(masc(-2.5, .8, "#2E3238", 1.4), 5.9, 8.4, 2.5, 0, -1.3)], PN, NOTURNO)
seq(c, ("vigia", 12.5, "vigreal", (.5, .4, 1.0), (.5, .3, 1.2)))
cena(c, "amarra", 16.1, [1.3, 1.5, 3.9], [.2, 1.25, 2.7], [0, .85, 0], [*salac("#4A4F5A"), *cad(0, -.05, "#3A2A1E", 1.35), *vigia(0, .1, 1.55, fita=14.0, corda=12.7), *masc(-1.05, -.2, "#26282E", 1.6), *masc(1.05, -.25, "#2E3238", 1.55)], PM, NOTURNO)
seq(c, ("chaves", 17.6, "vigreal", *zo(.08, .55, 1.6, 1.8)))
cena(c, "sobem", 19.5, [-1.4, 1.5, 4.6], [.1, 1.5, 3.8], [0, 1.2, -.4], [*elevador(), *masc(-.3, -.4, "#26282E", 1.5), *masc(.35, -.5, "#2E3238", 1.45), CARTAZ("9º ANDAR", 0, 1.85, -1.2, 1.2, .3, 130, "#8E2A2A", fromMs=k(18.4))], PN, NOTURNO)
cena(c, "vidro", 23.0, [1.4, 1.5, 3.4], [.4, 1.4, 2.5], [0, 1.3, -1], [*salac(), *vitr(), *taca(c, 0, .82, -1.1, 1.05), *masc(-1.35, -.3, "#26282E", 1.6)], PM, NOTURNO)
seq(c, ("ferro", 24.3, "pecabra", *zo(.5, .5, 1.0, 1.12)))
cena(c, "pe", 26.6, [-1.3, 1.5, 3.4], [-.4, 1.35, 2.4], [0, 1.2, -.9], [*salac(), *vitr(tira=24.9), *taca(c, 0, .82, -1.1, 1.05), *masc(-1.35, -.35, "#26282E", 1.6), *anda(pecabra(-.85, 1.2, -.55, .85, .5), (24.3, -.15, 0, .15), (24.6, .05, 0, 0), (24.8, -.05, .05, .1), (25.0, .05, 0, 0))], PM, NOTURNO)
c.motion("vinte", 29.6, P("Contador", .5, .48, 1.4, valor=20, rotulo="minutos", durMs=1200))
seq(c, ("vaziou", 31.0, "vitvazia", (.5, .5, 1.05), (.4, .6, 1.2)))
cena(c, "levam", 32.6, [1.2, 1.7, 5.0], [0, 1.5, 3.9], [0, 1.1, -.4], [*salac(), bloco([1.15, 1.35, .04], [0, 1.42, -1.32], "#1E1814"), *mov([*masc(-.5, .1, "#26282E", 1.6), *taca(c, -.05, .62, .4, .8)], 31.0, 32.6, -.7, 0, .5), *mov([*masc(.75, -.1, "#2E3238", 1.55), *trofeus(1.2, .55, .25)], 31.0, 32.6, -.5, 0, .5)], PM, NOTURNO)
cena(c, "rua", 38.2, [1.8, 1.5, 6.0], [.3, 1.4, 4.6], [.2, .9, -.3], [*sede(35.6, True), *carroh(-2.3, .7, .8, "#3A4A6E", False), *anda([*peralta(1.6, .7, 1.5), CARTAZ("PERALTA", 1.6, .4, 1.15, .75, .22, 110, "#8E4A1E"), *lanche(1.28, .62, .95, 1.1)], (34.7, 0, 0, 0), (37.8, -1.5, 0, -1.4))], PN, NOTURNO)
cena(c, "cofre", 41.6, [-1.4, 1.5, 4.2], [-.1, 1.3, 3.1], [0, .85, 0], [*salac("#4A4F5A"), *cofref(0, -.3, 1.1)], PM, NOTURNO)
cena(c, "tranquila", 44.3, [1.2, 1.3, 3.4], [.2, 1.1, 2.5], [0, .8, 0], [*salac("#4A4F5A"), *cofrea(0, -.3, 1.1), *taca(c, -.03, .16, -.2, 1.1), CARTAZ("Z z z", -.42, 1.32, .25, .5, .2, 110, "#2F5C8E")], PM, FRIO)
c.tx = [T(.3, 2.5, "19 de dezembro de 1983", size=48), T(6.1, 8.5, "Dois mascarados", size=54), T(9.0, 12.3, "O vigia da CBF", size=54), T(13.8, 16.0, "Esparadrapo nos olhos", size=48), T(19.7, 22.8, "O vidro aguenta tiro", size=50), T(24.9, 26.5, "Sai inteiro", size=58), T(29.8, 30.8, "Vazia", size=56), T(31.1, 32.4, "E outros troféus", size=52), T(34.6, 38.0, "Um lanche para os ladrões?", size=44), T(38.4, 41.4, "Ninguém encostou", size=54), T(42.0, 44.1, "Noite tranquila", size=54)]
c.so += [S("clique", 4.6), S("passagem", 6.4), S("impacto", 9.0), S("clique", 12.7), S("impacto", 14.0), S("toque", 18.4), S("clique", 23.4), S("clique", 24.6), S("impacto", 24.9), S("motor", 32.8, durationMs=2600, volume=.35), S("toque", 39.6), S("impacto", 41.7)]
c.salva()

# 7 ================================================================ a loja com nome de taça
c = Cap(7, 49.1, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("policia", 2.0, "deleg", *A1))
cena(c, "faxineiros", 7.4, [-1.4, 1.6, 5.0], [.1, 1.4, 4.0], [0, .95, 0], [*grade(), *homem(-1.6, -.2, "#4E7A8E", 1.5), *homem(-.85, -.3, "#4E7A8E", 1.45, 2), *[dict(p, fromMs=k(4.0)) for p in vigia(.35, -.2, 1.5)], *[dict(p, fromMs=k(5.8)) for p in dama(1.25, -.2, 1.4, cor="#7A5A8E")]], PN, NOTURNO)
cena(c, "tv", 11.1, [1.3, 1.5, 3.8], [.2, 1.3, 2.9], [0, .9, 0], [*barv(), *tvv(c, .75, -.3, "vitvazia"), *broa(-.7, .2, 1.6)], PT, SALA)
cena(c, "denuncia", 16.4, [-1.5, 1.6, 4.8], [.1, 1.4, 3.7], [0, .95, 0], [*salam("#4A5A6E"), CARTAZ("POLÍCIA", -.3, 1.72, -1.38, 1.8, .4, 170, "#22335C"), *balcaov(.7, .1, 1.8, .6), *pol(.7, -.45, 1.6), *mov(broa(-2.0, .3, 1.55), 11.2, 12.8, 1.2), *[dict(p, fromMs=k(14.8)) for p in jornalv(.7, 1.02, .1)]], PM, MUSEU)
fl(c, "semanas", 18.9, "r_praia")
cena(c, "preso", 25.3, [1.2, 1.5, 4.0], [.1, 1.35, 3.0], [0, .95, 0], [*salam("#4A4F5A"), *mesa(0, .5, 1.4, .6, .6), *peralta(-.25, -.1, 1.6), CARTAZ("PERALTA", -.25, 1.5, -.3, .7, .2, 100, "#8E4A1E"), *pol(-1.4, -.4, 1.6), *folha(.5, .93, .55, .5, .56, 4, "CONFESSO", fromMs=k(20.8)), *risco(.5, .9, .75, .45, fromMs=k(23.4))], PM, NOTURNO)
cena(c, "nomes", 31.2, [-1.0, 1.7, 6.6], [.1, 1.5, 5.6], [0, .9, 0], [*salam("#4A4F5A"), *peralta(-1.95, 0, 1.5), *[dict(p, fromMs=k(26.8)) for p in barbudo(-.65, 0, 1.6)], *[dict(p, fromMs=k(27.6)) for p in luizb(.6, 0, 1.5)], *[dict(p, fromMs=k(28.8)) for p in hernan(1.9, 0, 1.6)], CARTAZ("HERNANDEZ", 1.9, .34, .55, 1.0, .24, 110, "#4A4F5A", fromMs=k(30.0))], PM, SALA)
seq(c, ("ouro", 32.9, "barras", *zo(.45, .5, 1.0, 1.12)))
cena(c, "loja", 42.2, [-1.6, 1.5, 5.6], [.1, 1.5, 4.0], [0, 1.2, -.6], [*loja(), *[p for i in range(12) for p in mov(pol(-3.4 - (i % 6) * .42, .75 - (i // 6) * .55, 1.3), 33.2, 35.8, 2.9)]], PN, NOTURNO)
seq(c, ("rimet", 44.1, "rimet33", *zo(.5, .3, 1.0, 1.15)))
cena(c, "barra", 49.1, [1.2, 1.6, 3.8], [.1, 1.35, 2.7], [0, .85, 0], [parede("#2E2620"), *mesa(0, 0, 1.8, .9, .6), *taca(c, 0, .64, 0, .85, untilMs=k(46.5)), *barra(0, .64, .1, 1.3, fromMs=k(46.5))], PN, SALA)
c.tx = [T(.3, 1.9, "A polícia erra", size=54), T(2.3, 3.8, "Dois faxineiros", size=54), T(5.7, 7.2, "Até a filha do vigia", size=50), T(9.6, 11.0, "Broa entende na hora", size=50), T(11.4, 14.5, "O ladrão procura a polícia", size=44), T(14.8, 16.3, "Ninguém dá atenção", size=50), T(16.7, 18.8, "Só semanas depois", size=52), T(20.8, 22.0, "Confessa", size=56), T(23.3, 25.1, "“Sob tortura”", size=54), T(31.2, 32.7, "Negociante de ouro", size=50), T(33.8, 36.0, "12 policiais", size=54), T(38.7, 40.3, "O nome novo", size=54), T(40.5, 42.1, "Auri: de ouro", size=52), T(42.9, 44.0, "Rimet: de Jules Rimet", size=52, color="secondary"), T(46.6, 48.9, "Virou barra de ouro?", size=50)]
c.so += [S("clique", 2.2), S("clique", 4.0), S("clique", 5.8), S("toque", 9.7), S("toque", 14.8), S("impacto", 20.8), S("impacto", 23.4), S("clique", 26.8), S("clique", 27.6), S("impacto", 28.8), S("motor", 33.0, durationMs=2200, volume=.35), S("impacto", 38.7), S("toque", 40.5), S("impacto", 43.0), S("impacto", 46.5)]
c.salva()

# 8 ================================================================ a conta não fecha
c = Cap(8, 44.0, dict(already=4, alreadyPaid=[1, 2, 3], pay=[]))
seq(c, ("barras", 2.0, "barras", *zo(.45, .5, 1.0, 1.15)))
cena(c, "pericia", 9.3, [-1.3, 1.6, 4.2], [.1, 1.4, 3.1], [0, .9, 0], [parede("#3A3630"), *mesa(0, 0, 2.6, .9, .6), *homem(-1.75, -.2, "#E9EEF2", 1.65), *[bola(.05, [-.95 + (i % 4) * .1, .68, .1 + (i // 4) * .1], OURO, glow=.6, fromMs=k(5.3)) for i in range(8)], *taca(c, .85, .64, .05, .85), CARTAZ("≠", 0, .92, .35, .45, .45, 240, VM, fromMs=k(7.4)), CARTAZ("OFICINA", -.8, .5, .5, .8, .22, 100, "#4A3A2A"), CARTAZ("TAÇA", .85, .5, .5, .6, .22, 100, "#4A3A2A")], PM, MUSEU)
seq(c, ("feita", 12.3, "barras2", *zo(.6, .5, 1.0, 1.15)))
cena(c, "prata", 17.4, [1.0, 1.5, 3.4], [.1, 1.3, 2.4], [0, 1.0, 0], [*salam("#3E4A5E"), *ped(0, 0, .8, .5), *taca(c, 0, .53, 0, 1.15), *[dict(p, fromMs=k(14.6)) for p in (*barra(-1.05, .03, .5, 1.1, "#C4CCD4"),)], CARTAZ("PRATA", -.78, .95, .3, .7, .26, 120, "#5A6672", fromMs=k(14.6)), CARTAZ("BANHO DE OURO", .78, 1.05, .3, .72, .24, 90, "#8E6A1E", fromMs=k(15.6))], PM, MUSEU)
cena(c, "bombom", 22.0, [-.9, 1.4, 2.8], [.1, 1.15, 1.9], [0, .8, 0], [parede("#5A3A46"), *mesa(0, 0, 1.8, .9, .6), *bombom(-.42, .63, .1, 1.1), *[dict(p, fromMs=k(19.9)) for p in bombomab(.45, .63, .1, 1.1)]], PT, MUSEU)
cena(c, "balanca", 25.2, [1.2, 1.7, 4.0], [.1, 1.45, 3.1], [0, 1.0, 0], [*salam("#3E4A5E"), *mesa(0, 0, 2.2, .9, .5), bloco([1.9, .06, .1], [0, 1.0, 0], "#C9A24B", tilt=lv((22.8, 0), (23.6, .22))), cil(.05, .5, .09, [0, .76, 0], "#C9A24B"), *anda(taca(c, -.8, 1.04, .02, .85), (22.8, 0, 0, 0), (23.6, 0, -.2, 0)), *anda(barra(.8, 1.04, .02, .8), (22.8, 0, 0, 0), (23.6, 0, .2, 0))], PM, MUSEU)
seq(c, ("dele", 26.9, "deleg", *A2))
cena(c, "delegado", 28.8, [-1.2, 1.5, 3.8], [0, 1.35, 2.9], [0, 1.0, 0], [*salam("#4A5A6E"), *terno(0, -.1, "#4A4038", 1.65), *mesa(0, .5, 1.6, .6, .6), CARTAZ("DELEGADO", 0, .4, .85, .95, .24, 110, "#22335C")], PM, SALA)
seq(c, ("vendida", 30.8, "replica", *zo(.5, .3, 1.1, 1.3)))
cena(c, "clandestino", 33.2, [1.6, 1.6, 5.0], [.1, 1.4, 3.8], [0, .95, 0], [*galpao(), *terno(-1.1, 0, "#17181C", 1.6), *homem(1.1, 0, "#5A4A6E", 1.6, 1, .02, "#C9C4B8"), *mesa(0, .2, .9, .6, .55), *taca(c, 0, .59, .2, .9), *pilhan(.75, .1, 5, .8, .02)], PN, NOTURNO)
cena(c, "nega", 37.1, [-1.1, 1.5, 3.8], [0, 1.35, 2.8], [0, .95, 0], [*loja(), *hernan(0, 0, 1.65), CARTAZ("“NÃO DERRETI”", 0, .4, .55, 1.3, .26, 110, "#4A4F5A", fromMs=k(35.2))], PN, NOTURNO)
seq(c, ("londres", 38.8, "hall", *A2))
cena(c, "falaram", 40.9, [-.8, 1.6, 3.4], [.1, 1.4, 2.7], [0, .95, 0], [parede("#2E2620"), *forno(0, 0, 1.0), *taca(c, 0, .78, 0, .85), *risco(0, 1.2, .4, .8, fromMs=k(40.2))], PN, dict(NOTURNO, ambient=.7))
seq(c, ("pick", 42.0, "pickles", *zo(.42, .12, 1.0, 1.08)))
cena(c, "inteira", 44.0, [.9, 1.2, 2.9], [.1, .95, 2.0], [0, .5, 0], [*[bola(.42, [x, .32, -1.1], "#2F4A34") for x in (-2.2, -1.4, -.6, .3, 1.1, 1.9)], *embrulho(0, .02, -.2, 1.0), *taca(c, 0, .22, .05, .85)], PN, NOTURNO)
c.tx = [T(.3, 1.9, "A conta não fecha", size=54, color="secondary"), T(3.0, 5.2, "1. A oficina", size=54), T(7.3, 9.1, "Não era igual", size=56), T(10.0, 12.2, "2. Ouro de quê?", size=54), T(12.6, 14.4, "Não era de ouro", size=54), T(17.6, 19.7, "Como um bombom", size=54), T(19.9, 21.9, "Só o papel é dourado", size=52), T(22.9, 25.0, "3. Inteira, vale mais", size=50), T(29.2, 33.0, "Vendida às escondidas?", size=48), T(37.3, 38.7, "Lembra de Londres?", size=52), T(41.1, 43.0, "Estava inteira", size=56, color="secondary")]
c.so += [S("impacto", .2), S("toque", 2.8), S("clique", 5.3), S("impacto", 7.4), S("toque", 10.2), S("impacto", 12.6), S("clique", 14.6), S("clique", 15.6), S("clique", 19.9), S("impacto", 23.5), S("toque", 30.9), S("impacto", 35.2), S("carimbo", 40.2), S("impacto", 41.2)]
c.layers.pop("pay"); c.salva()

# 9 ================================================================ todo mundo some
c = Cap(9, 47.8, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("somem", 2.7, "vigreal", (.6, .3, 1.5), (.5, .45, 1.1)))
cena(c, "broa", 7.6, [1.1, 1.5, 3.8], [.1, 1.3, 2.9], [0, .95, 0], [*salam("#4A3A2E"), *tribunal(), *broa(0, .3, 1.55, untilMs=k(4.6)), CARTAZ("1985", 0, .72, .9, .8, .32, 160, "#3A3F4C", fromMs=k(4.6))], PM, SALA)
cena(c, "condenados", 12.7, [-1.5, 1.7, 5.4], [.1, 1.4, 4.2], [0, .95, 0], [*salam("#4A3A2E"), CARTAZ("CONDENADOS", 0, 1.75, -1.38, 2.2, .4, 160, "#8E2A2A", fromMs=k(9.2)), *[p for i, f in enumerate((peralta, barbudo, luizb, hernan)) for p in anda(f(-1.65 + i * 1.1, 0, 1.5), (11.0, 0, 0, 0), (12.4, 3.2 if i > 1 else -3.2, 0, .3))]], PM, SALA)
cena(c, "bar", 15.1, [1.2, 1.5, 4.2], [.2, 1.3, 3.2], [0, .85, 0], [*barv(), *mesa(0, .3, 1.2, .8, .6), *copo(-.2, .63, .4, 1.1), *garrafa(.25, .63, .3, .6), bloco([.5, .06, .46], [.75, .1, .8], "#6B4830", tilt=[dict(atMs=0, value=1.4)]), bloco([.06, .5, .46], [1.0, .3, .8], "#6B4830")], PT, FRIO)
c.globo("cabofrio", 18.2, gc((15.2, -46, -22, 1.0, 0), (18.2, -42.2, -22.8, .3, .3)), (-70, -10), pins=[pin(RIO, "RIO", 15.4, side="left"), pin(CFR, "CABO FRIO", 16.9)])
seq(c, ("caseiro", 20.4, "cabofrio", *A1))
cena(c, "conversa", 24.0, [-1.4, 1.6, 4.6], [.1, 1.4, 3.6], [0, .9, 0], [*barv(), *mesa(0, .3, 1.3, .8, .6), *copo(-.4, .63, .4, 1.0), *copo(.4, .63, .3, 1.0), *peralta(-1.05, .1, 1.5), CARTAZ("PERALTA", -1.05, .7, .5, .7, .2, 100, "#8E4A1E"), *pol(1.05, .1, 1.5), *pol(.1, -.55, 1.5)], PT, SALA)
c.motion("onze", 26.1, P("Rolagem", .5, .48, 1.4, valores=["1983", "1994"], em=[c.r(24.1), c.r(24.9)], rotulo="preso, enfim"))
c.globo("franca", 29.9, gc((26.2, -20, 10, 2.6, 0), (28.2, 0, 44, .9, .2), (29.9, -46, -22.5, 1.0, .2)), (-20, 5), routes=[rota(26.4, 28.0, RIO, FRA), rota(28.4, 29.6, FRA, SPO, cor=VERM)], pins=[pin(FRA, "FRANÇA", 27.6), pin(SPO, "SÃO PAULO", 29.2, side="left")])
cena(c, "cocaina", 35.0, [1.3, 1.6, 4.4], [.1, 1.4, 3.3], [0, .9, 0], [*salam("#4A4F5A"), *hernan(-.75, -.1, 1.6), CARTAZ("HERNANDEZ", -.75, .72, .3, .85, .22, 105, "#4A4F5A"), *mesa(.7, .3, 1.4, .8, .55), *[bloco([.42, .14, .28], [.4 + (i % 3) * .3, .66 + (i // 3) * .15, .3], "#E9EEF2", fromMs=k(30.4 + i * .15)) for i in range(7)]], PM, NOTURNO)
cena(c, "bigode", 37.9, [-1.2, 1.5, 3.9], [0, 1.35, 3.0], [0, .95, 0], [*grade(), *luizb(.22, -.1, 1.6), CARTAZ("BIGODE", .22, .75, .7, .7, .22, 110, "#6E2E48"), dict(type="light", position=[.2, 1.6, 1.4], color="#C9D9FF", intensity=3, distance=3)], PN, NOTURNO)
cena(c, "pobre", 42.1, [1.3, 1.5, 4.2], [.1, 1.3, 3.2], [0, .85, 0], [*salam("#5A5148"), *cad(.7, -.1, "#6B4830", 1.25), *mesa(-.4, .2, 1.0, .7, .55), *copo(-.4, .58, .3, 1.0), CARTAZ("2003", -.4, 1.35, -1.3, .7, .26, 140, "#3A3F4C", fromMs=k(38.4))], PT, FRIO)
seq(c, ("sete", 45.1, "coleira", *zo(.5, .5, 1.0, 1.15)))
fl(c, "rio", 47.8, "r_centro")
c.tx = [T(.3, 2.6, "E a verdade?", size=56), T(4.7, 7.4, "Antes de depor", size=54), T(11.0, 12.5, "Os quatro fogem", size=54), T(12.9, 15.0, "Barbudo: morto num bar", size=46), T(18.6, 20.3, "Vizinho da polícia", size=50), T(20.7, 22.3, "Fala de futebol", size=52), T(22.5, 23.9, "Ninguém desconfia", size=52), T(30.3, 32.6, "7 quilos de cocaína", size=50), T(33.4, 34.9, "Pela taça: nenhum dia", size=48), T(36.4, 37.8, "Não dá entrevista", size=50), T(38.2, 40.1, "Peralta morre pobre", size=50), T(40.4, 42.0, "“Não roubei nada”", size=50), T(43.2, 45.0, "Londres: 7 dias", size=54), T(45.9, 47.5, "Faltou um cachorro", size=52, color="secondary")]
c.so += [S("impacto", 4.6), S("carimbo", 9.2), S("passagem", 11.0), S("impacto", 13.8), S("toque", 16.9), S("impacto", 25.0), S("toque", 27.6), S("toque", 29.2), S("clique", 30.5), S("impacto", 33.4), S("impacto", 38.4), S("toque", 42.4), S("impacto", 45.9)]
c.salva()

# 10 ================================================================ o pedaço que sobrou
c = Cap(10, 50.0, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("sobrou", 2.0, "museufifa", *A1))
seq(c, ("salao", 3.4, "leilao", *A2))
cena(c, "leilao", 6.9, [-1.5, 1.7, 5.4], [.1, 1.5, 4.2], [0, 1.0, -.2], [*salam("#6E2E36"), *ped(0, -.4, .8, .6), *taca(c, 0, .63, -.4, 1.05), *terno(1.35, -.4, "#17181C", 1.6), *[p for i in range(5) for p in homem(-1.8 + i * .9, 1.2, ("#3A3F4C", "#5A4A3A", "#26324E", "#4A3A46", "#3E4A3E")[i], 1.2)], *[CARTAZ(t, -1.7, .95 + i * .36, -1.3, .9, .3, 130, q, fromMs=k(a)) for i, (t, q, a) in enumerate((("x 1", "#4A4F5A", 3.4), ("x 5", "#8E6A1E", 5.0), ("x 10", "#8E2A2A", 5.8)))]], PM, SALA)
seq(c, ("boato", 10.1, "replica", *zo(.5, .3, 1.0, 1.25)))
cena(c, "testa", 12.4, [1.1, 1.5, 3.6], [.1, 1.35, 2.7], [0, .95, 0], [parede("#4A5A6E"), *mesa(0, .1, 1.8, .8, .6), *taca(c, 0, .64, .1, .95), *homem(-1.1, -.2, "#E9EEF2", 1.6)], PM, MUSEU)
seq(c, ("copia", 14.7, "manch", *zo(.5, .5, 1.0, 1.15)))
fl(c, "susto", 17.2, "w_rainha")
cena(c, "cama", 21.9, [-1.2, 1.3, 3.8], [.1, .95, 2.7], [0, .45, .2], [*salam("#4E4638"), *quartoc(), *taca_deitada(c)], PT, SALA)
cena(c, "porao", 25.1, [1.4, 1.6, 4.6], [.1, 1.3, 3.2], [0, .7, 0], [*porao(), *[bloco([.7, .5, .5], [x, y, -.7], q) for x, y, q in ((-1.7, .27, "#A9834E"), (-1.0, .27, "#8E6B48"), (-1.35, .78, "#B08E5E"), (1.6, .27, "#8E6B48"))], *mesa(0, .1, 1.0, .7, .5), *basea(0, .54, .1, 1.0)], PN, NOTURNO)
seq(c, ("azul", 27.8, "lapis2", *zo(.5, .4, 1.0, 1.2)))
seq(c, ("antiga", 29.3, "coupe", *zo(.5, .92, 1.0, 1.12)))
cena(c, "base", 31.5, [-.7, 1.3, 2.4], [.1, 1.1, 1.6], [0, .85, 0], [*salam("#2E3440"), *ped(0, 0, .8, .6), *basea(0, .64, 0, 1.3, nomes=True)], PM, MUSEU)
cena(c, "unico", 34.8, [1.3, 1.6, 3.8], [.2, 1.35, 2.7], [0, 1.0, 0], [*salam("#2E3440"), *ped(0, 0, .8, .6), *basea(0, .64, 0, 1.0), *anda(taca(c, 0, .9, 0, 1.0, luz=False, untilMs=k(34.0)), (31.8, 0, 0, 0), (34.0, 0, .9, -.4))], PM, MUSEU)
seq(c, ("metal", 37.3, "cadinho", *zo(.5, .5, 1.0, 1.15)))
cena(c, "alguem", 41.3, [-1.3, 1.6, 4.6], [.1, 1.4, 3.5], [0, 1.0, -.4], [*salam("#5E4A3A"), *janela(1.8, 1.75, -1.42, True), *estante(-.2, -1.1), *taca(c, -.2, 1.0, -.9, .95), *cad(1.4, .1, "#8E2A32", 1.3)], PT, SALA)
cena(c, "fim", 50.0, [1.5, 1.6, 5.2], [.5, 1.3, 3.8], [.1, .85, 0], [*salac("#4A4F5A"), *cofrea(0, -.3, 1.05), *taca(c, -.03, .15, -.2, 1.1)], PM, NOTURNO)
c.tx = [T(2.2, 4.8, "Leilão, 1997", size=54), T(5.2, 6.8, "10 vezes o esperado", size=50), T(8.4, 9.9, "Seria a verdadeira?", size=50), T(12.6, 14.6, "Só a cópia inglesa", size=52, color="secondary"), T(17.5, 19.9, "Anos embaixo de uma cama", size=46), T(20.1, 21.7, "De novo, uma cama", size=52), T(22.1, 24.9, "2015, no porão da FIFA", size=48), T(25.3, 27.7, "Pedra azul, 10 cm", size=54), T(28.0, 31.2, "A primeira base", size=54), T(32.0, 34.6, "O único pedaço", size=54), T(35.3, 37.1, "Virou metal?", size=54), T(37.5, 40.9, "Ou na sala de alguém?", size=52), T(41.6, 45.2, "A cópia? Intacta", size=54)]
c.so += [S("clique", 3.4), S("clique", 5.0), S("impacto", 5.8), S("toque", 8.5), S("impacto", 12.6), S("impacto", 20.7), S("impacto", 25.2), S("toque", 29.4), S("subida", 31.9), S("impacto", 35.2), S("toque", 37.5), S("clique", 44.2)]
c.salva()
print("ok")
