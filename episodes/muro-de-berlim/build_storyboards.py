#!/usr/bin/env python3
"""Monta os storyboards de muro-de-berlim-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, i, b, v, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), **x): c.filme(i, b, v, de, ate, **V, **x)
def zo(x, y, a=1.0, b=1.18): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PT = bx(7.6, 4.4, "#7E7468"), bx(9.0, 5.0, "#2A2E38"), bx(8.0, 4.6, "#4A2E22")
PG = bx(9.4, 5.2, "#6E6A60")
BERLIM, HUN, BUD = [13.4, 52.5], [16.6, 47.75], [19.0, 47.5]
def cena(c, i, b, p, q, t, o, base=PN, mood=NOVEMB, **x):
    """afasta a câmera até as placas do alto caberem no quadro"""
    o = [dict(s, position=[s["position"][0], min(s["position"][1], 2.05), s["position"][2]]) if s.get("text") and s["position"][2] < -.85 and s["position"][1] > 2.05 else s for s in o]
    if any(isinstance(s.get("size"), list) and len(s["size"]) > 1 and s["size"][1] >= 3 and s["size"][0] >= 3.6 for s in o): o = [dict(s, position=[*s["position"][:2], -1.36]) if s.get("text") and s["position"][1] > 1.38 and -1.36 < s["position"][2] < -.5 else s for s in o]
    al = [(max(m["position"][1] for m in s.get("moves", [s])), s["position"][2], s.get("height", .4)) for s in o if s.get("type") == "sign" or s.get("text")]
    p, q = list(p), list(q)
    for _ in range(40):
        def cabe(v):
            d = v[2] - t[2]; m = (t[1] - v[1]) / d
            return all(y + h / 2 <= v[1] + m * (v[2] - z) + .222 * (v[2] - z) for y, z, h in al)
        if cabe(q) and cabe(p): break
        for v in (p, q):
            if not cabe(v): v[2] += .1; v[1] += .015
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def gab(cor="#4A5548"): return [*salam(cor), *janela(-2.5, 1.75, -1.42, True, 1.0), bloco([.7, .9, .04], [2.5, 1.85, -1.42], "#D9D4C6"), bloco([.5, .06, .02], [2.5, 2.1, -1.39], "#8A8270"), bloco([.5, .06, .02], [2.5, 1.9, -1.39], "#8A8270")]
LADO = [(-1.4, 1.6, 4.2), (0, 1.4, 3.2)]

# 1 ================================================================ gancho
c = Cap(1, 36.4, dict(lightAt=[23700, 26100, 29600, 31700]))
fl(c, "noite", 4.0, "r_portao")
c.motion("hora", 6.0, P("Relogio", .6, .46, 1.15, de=1080, ate=1133, durMs=1500))
seq(c, ("coletiva", 9.0, "coletiva", *zo(.5, .45, 1.03, 1.2)))
cena(c, "hesita", 13.7, [-1.6, 1.7, 5.2], [.1, 1.5, 3.9], [0, 1.15, 0], coletivab(c, 0), PT, SALA)
cena(c, "papel", 15.9, [.9, 1.5, 2.6], [.4, 1.35, 1.9], [.22, 1.15, 0], coletivab(c, papel=True), PT, SALA)
cena(c, "resposta", 19.5, [1.5, 1.7, 5.4], [0, 1.6, 4.4], [0, 1.4, 0], [*coletivab(c, papel=True), CARTAZ("IMEDIATAMENTE", 0, 2.5, -.9, 2.6, .5, 150, VM, fromMs=k(16.0))], PT, SALA)
fl(c, "sobe", 23.6, "r_sobe", desde=.3)
cena(c, "q1", 26.0, [-.9, 1.7, 5.0], [.1, 1.6, 4.1], [0, 1.45, 0], [parede("#3A3E46"), *papelg(), CARTAZ("?", 1.7, 1.0, -.2, .5, .6, 260, VM)], PN, NOTURNO)
cena(c, "q2", 29.5, [1.2, 1.5, 3.6], [.2, 1.3, 2.5], [0, .8, .1], [*gab(), *mesa(0, .1, 1.5, .8, .56, "#7A7468"), *telef(0, .59, .15, 1.5), CARTAZ("COVARDE?", 0, 1.6, -1.38, 1.6, .42, 150, VM)], PT, NOTURNO)
cena(c, "q3", 31.6, [-1.5, 1.6, 5.6], [0, 1.5, 4.6], [0, 1.0, -.4], [*passagem(), *[p for x in (-1.2, 0, 1.2) for p in fardado(x, .75, 1.45)]])
seq(c, ("jager", 36.4, "jager", *zo(.45, .2, 1.0, 1.14)))
c.tx = [T(.3, 3.8, "9 de novembro de 1989", size=52), T(6.3, 8.8, "Ao vivo na televisão", size=50), T(10.6, 12.3, "Quando começa a valer?", size=48), T(17.6, 19.4, "Resposta errada", size=54, color="secondary"), T(20.1, 23.4, "Antes da meia-noite", size=52), T(23.8, 25.9, "O que dizia o papel?", size=48), T(26.3, 29.3, "Um insulto, por telefone", size=46), T(29.7, 31.5, "Por que ninguém atirou?", size=48), T(31.9, 36.1, "Harald Jäger: “não fui eu”", size=48)]
c.so += [S("impacto", .1), S("clique", 4.2), S("toque", 6.2), S("toque", 10.5), S("clique", 13.9), S("impacto", 16.0), S("impacto", 17.7), S("subida", 20.0), S("toque", 23.7), S("toque", 26.1), S("toque", 29.6), S("impacto", 31.7)]
c.salva()

# 2 ================================================================ ninguém quer construir um muro
c = Cap(2, 42.4, dict(already=4))
cena(c, "outra", 4.0, [1.6, 1.7, 5.0], [.1, 1.5, 3.9], [0, 1.1, 0], [*salam("#5E5A4E"), bloco([2.8, .8, .7], [0, .42, .1], "#5B3B26"), bloco([3.0, .06, .85], [0, .84, .1], "#8E6440"), *homem(0, -.5, "#8A8E92", 1.55, 1, .1, "#8A8580", "#3A3E5E"), *bigode(0, 1.0, -.33, 1.3), *[p for x in (-.8, -.4, .4, .8) for p in micro(x, .87, .25, 1.1)], CARTAZ("1961", 0, 2.4, -1.38, 1.4, .5, 200, "#22335C")], PT, PB_ := dict(SALA, ambient=.75))
seq(c, ("setores", 7.0, "setores", (.2, .75, 1.0), (.2, .7, 1.08)))
def lados(anda_=None):
    g = [*predios(-1.6, 2, 4, .85, (1.0, 1.8), CINZAS)]; g = [dict(i, position=[i["position"][0] - 2.5, *i["position"][1:]]) for i in g]
    h = [*predios(-1.6, 6, 4, .85, (1.0, 1.9), ("#C98A5E", "#4C8FD6", "#D9B45E", "#A8504A"))]; h = [dict(i, position=[i["position"][0] + 2.5, *i["position"][1:]]) for i in h]
    o = [*g, *h, bloco([.08, .03, 4.6], [0, .03, .2], "#F4F1EA"), *bandeira_(-3.6)]
    if anda_: o += [p for j, (x, cor) in enumerate(((-1.5, "#7A3A34"), (-2.1, "#3E4A5E"), (-2.7, "#4A6A4E"))) for p in mov(civil(x, .3 + .35 * j, cor, 1.2, j), anda_[0], anda_[1] + .3 * j, 3.2)]
    return o
def bandeira_(x): return [cil(.02, 1.9, .02, [x, .95, -.6], "#C9CCD2"), bloco([.6, .68, .02], [x + .32, 1.68, -.6], "#C22A24")]
cena(c, "lados", 11.5, [-1.6, 2.2, 7.0], [.4, 1.9, 6.0], [0, .9, -.4], [*lados(), CARTAZ("COMUNISTA", -1.9, .45, 1.0, 1.7, .4, 140, "#8E2A2A", fromMs=k(7.7)), CARTAZ("CAPITALISTA", 1.9, .45, 1.0, 1.7, .4, 140, "#2F5C8E", fromMs=k(10.1))], PG, MUSEU)
cena(c, "rua", 15.9, [1.8, 1.8, 6.0], [.2, 1.6, 5.0], [0, .8, -.2], lados((12.0, 15.2)), PG, MUSEU)
fl(c, "fila", 19.2, "u_fila2")
c.motion("cinco", 20.9, P("Gente", .5, .46, 2.4, total=5, acesos=1, colunas=5, acendeMs=250, durMs=700, cor="#FF5A50"))
c.motion("junho", 23.0, P("CartaoData", .5, .46, 1.25, semana="QUI", dia="15", mes="JUN"))
seq(c, ("ulbricht", 26.6, "ulbricht", *zo(.5, .2, 1.0, 1.14)))
cena(c, "frase", 30.1, [-1.4, 1.7, 5.2], [0, 1.55, 4.3], [0, 1.35, 0], [*salam("#5E5A4E"), bloco([2.8, .8, .7], [0, .42, .1], "#5B3B26"), bloco([3.0, .06, .85], [0, .84, .1], "#8E6440"), *homem(0, -.5, "#8A8E92", 1.55, 1, .1, "#8A8580", "#3A3E5E"), *bigode(0, 1.0, -.33, 1.3), *[p for x in (-.8, -.4, .4, .8) for p in micro(x, .87, .25, 1.1)], CARTAZ("NINGUÉM QUER UM MURO", 0, 2.35, -1.38, 3.4, .5, 140, "#8E2A2A", fromMs=k(26.7)), CARTAZ("ULBRICHT", 0, .56, .58, 1.1, .28, 120, "#22335C")], PT, PB_)
cena(c, "que_muro", 33.0, [1.3, 1.6, 4.4], [.1, 1.5, 3.6], [0, 1.1, 0], [*salam("#4E4A44"), *[p for x, cor, q in ((-1.1, "#5A4A3A", 0), (0, "#3E4A5E", 1), (1.1, "#4A5A4A", 3)) for p in civil(x, 0, cor, 1.5, q)], CARTAZ("QUE MURO?", 0, 1.9, -1.2, 1.9, .46, 160, "#22335C", fromMs=k(30.9))], PT, SALA)
seq(c, ("agosto", 35.0, "tropa61", *A1))
fl(c, "arame", 37.8, "c_arame")
fl(c, "pedreiro", 40.9, "c_pedreiro")
fl(c, "chora", 42.4, "c_chora")
c.tx = [T(.3, 3.8, "28 anos antes", size=52), T(4.3, 6.8, "Berlim, dividida em quatro", size=46), T(12.0, 15.6, "Dava para atravessar", size=50), T(16.2, 19.0, "3,5 milhões foram embora", size=46), T(19.3, 20.8, "1 em cada 5", size=58, color="secondary"), T(23.4, 26.4, "Walter Ulbricht", size=52), T(33.2, 34.9, "Dois meses depois", size=52), T(35.2, 37.6, "13 de agosto de 1961", size=50), T(38.0, 40.7, "Começou com uma mentira", size=46, color="secondary")]
c.so += [S("toque", 2.0), S("clique", 7.7), S("clique", 10.1), S("vento", 12.0, durationMs=3000, volume=.4), S("clique", 19.4), S("impacto", 20.0), S("impacto", 26.7), S("toque", 30.9), S("impacto", 35.1), S("impacto", 38.0)]
c.salva()

# 3 ================================================================ a faixa da morte
def faixa(cam_=False, pegada=None, cao=False):
    o = [*murob(-1.7, 9, 1.1, 1.5, cor="#D9D6CC"), *murob(1.7, 9, 1.1, .62, cor=CONC), bloco([9.6, .04, 2.6], [0, .03, 0], "#D9C08A"), *[bloco([9.4, .015, .03], [0, .055, -1.0 + i * .28], "#B99E68") for i in range(8)], *torreb(2.6, -.5, 1.0)]
    if pegada is not None: o += [bloco([.14, .02, .24], [-3 + i * .48, .07, .25 if i % 2 else -.05], "#7A6238", rotationY=.9, fromMs=k(pegada + i * .14)) for i in range(11)]
    return o + (cachorro(-.6, .2, 1.3) + [cil(.012, .02, .012, [0, .1, 0], "#17181C")] if cao else [])
c = Cap(3, 55.9, dict(already=4))
fl(c, "bloco", 1.9, "c_bloco")
seq(c, ("obra", 4.0, "obra61", *A1))
cena(c, "corredor", 6.8, [-2.4, 3.6, 6.6], [-.4, 3.2, 5.8], [0, .5, 0], faixa(), PG, NOVEMB)
cena(c, "areia", 9.7, [-1.8, 2.4, 4.4], [-.3, 2.0, 3.5], [0, .2, 0], faixa(pegada=7.4), PG, NOVEMB)
cena(c, "caes", 11.1, [1.3, 2.6, 4.4], [.2, 2.3, 3.7], [-.2, .5, 0], faixa(cao=True), PG, NOVEMB)
seq(c, ("torre", 13.2, "torre", *zo(.5, .4, 1.0, 1.15)))
cena(c, "guardas", 15.7, [-1.4, 1.5, 4.4], [.1, 1.4, 3.5], [0, 1.0, 0], [*murob(-1.2, 9, 1.1, 1.8), *torreb(2.7, -.6, .95), *fardado(-.8, .1), *fardado(.3, -.1)])
fl(c, "teve", 17.4, "c_guarda")
seq(c, ("salto", 22.1, "salto", (.25, .25, 1.7), (.75, .25, 1.7)))
cena(c, "tunel", 25.0, [-1.3, 1.5, 5.6], [.3, 1.2, 4.6], [0, 1.0, -.4], [*tunelb(), *mov(rastej(-2.6), 22.2, 25.4, 2.6), *mov(rastej(-3.7, cor="#7A3A34"), 22.2, 25.4, 2.6)])
c.motion("dezenove", 27.1, P("Gente", .5, .47, 1.0, total=70, acesos=19, colunas=14, acendeMs=100, durMs=1000, cor="#F2C230"))
def carrob(x): return [bloco([2.3, .26, .95], [x, .31, .15], "#C22A24"), bloco([1.9, .1, .9], [x - .05, .48, .15], "#C22A24"), *rodas((x - .72, x + .72), .62, .2), *[bola(.06, [x + 1.15, .68, .15 + d * .3], "#FFE9A8", glow=2) for d in (-1, 1)], deitado(.09, .5, [x - .3, .56, .15], "#3E4A5E"), bola(.11, [x + .05, .6, .15], "#F0C6A6"), bola(.11, [x + .03, .64, .13], "#3A2A1C")]
cena(c, "carro", 33.1, [4.6, 2.3, 5.2], [3.4, 1.9, 4.6], [.2, .6, 0], [*guarita(-2.9, -1.0), *fardado(2.4, -.8), bloco([.24, 1.05, .24], [.9, .53, -.9], "#E9E4D4"), bloco([.24, 1.05, .24], [.9, .53, 1.2], "#E9E4D4"), *[bloco([.1, .13, .24], [.9, .92, -.8 + i * .24], "#D3342B" if i % 2 == 0 else "#F4F1EA") for i in range(9)], *murob(-1.8, 9, 1.1, 1.7), *mov(carrob(-3.0), 29.0, 32.9, 5.4)])
seq(c, ("naopassou", 35.1, "faixa84", *A2))
seq(c, ("fechter", 38.8, "fechter", *zo(.5, .5, 1.0, 1.1)))
seq(c, ("faixa", 41.7, "faixa77", *zo(.5, .7, 1.1, 1.3)), ("gente", 45.2, "pedaco", *A1))
seq(c, ("cruz", 49.9, "fechtermem", *zo(.52, .55, 1.0, 1.25)))
cena(c, "ordem", 55.9, [1.5, 1.6, 5.4], [0, 1.45, 4.2], [0, 1.0, -.2], [*passagem(gente=False), *[p for x in (-1.2, 0, 1.2) for p in fardado(x, .8, 1.45)]])
c.tx = [T(2.2, 3.9, "E o concreto, máquina", size=48), T(4.3, 6.6, "Dois muros", size=56), T(7.0, 9.5, "Areia, para marcar pegadas", size=44), T(11.3, 13.0, "302 torres", size=60), T(13.5, 15.5, "Podiam atirar", size=52, color="accent"), T(18.0, 20.4, "Schumann foge, 1961", size=46), T(23.3, 24.9, "Mais de 70 túneis", size=50), T(25.3, 27.0, "19 de 70 deram certo", size=50), T(28.0, 32.8, "Sem para-brisa", size=54), T(35.4, 38.6, "Peter Fechter, 18 anos", size=48), T(42.0, 45.0, "Gritou por socorro", size=50), T(47.0, 49.7, "17 de agosto de 1962", size=46), T(50.2, 53.6, "9 de novembro de 1989", size=46), T(53.9, 55.7, "A ordem é a mesma", size=50, color="accent")]
c.so += [S("impacto", .2), S("clique", 4.2), S("toque", 7.4), S("impacto", 11.3), S("impacto", 13.4), S("passagem", 20.6), S("clique", 23.2), S("impacto", 25.2), S("motor", 29.0, durationMs=3600, volume=.5), S("impacto", 38.9, volume=.6), S("vento", 45.3, durationMs=4000, volume=.4), S("impacto", 54.0)]
c.salva()

# 4 ================================================================ o piquenique
c = Cap(4, 43.5, dict(already=4))
seq(c, ("grafite", 2.7, "grafite", *A1), ("portao", 4.7, "portao84", *zo(.5, .5, 1.03, 1.15)))
c.globo("hungria", 8.6, gc((4.7, 13.4, 52.5, .5, .2), (6.6, 15.5, 50, .55, .2), (8.6, 16.8, 47.9, .32, .3)), (10, 20), pins=[pin(BERLIM, "BERLIM", 4.8), pin(HUN, "HUNGRIA", 7.3)], routes=[rota(5.4, 8.0, BERLIM, [14.4, 50.1], [17.1, 48.6], HUN)])
seq(c, ("fronteira", 11.0, "picfron", *zo(.65, .5, 1.03, 1.25)))
def campo(): return [*[bola(.5, [x, .45, -1.9], "#3F6A44") for x in (-3.6, -2.8, -2.0, 2.0, 2.8, 3.6)], *aramef(-1.1, -3.6, -1.0), *aramef(-1.1, 1.0, 3.6), *[bloco([.12, 1.7, .12], [x, .85, -1.1], "#8E6440") for x in (-.95, .95)]]
cena(c, "piquenique", 12.5, [1.4, 1.9, 4.6], [.2, 1.5, 3.6], [0, .45, 0], [*campo(), bloco([1.9, .02, 1.3], [0, .04, .5], "#F4F1EA"), *[bloco([.3, .025, 1.3], [-.8 + i * .53, .045, .5], "#D3342B") for i in range(4)], *lanche(-.3, .05, .4, .9), *garrafa(.35, .05, .3, .8), *civil(-1.3, .3, "#C9A24B", 1.2, 1), *civil(1.35, .3, "#4C8FD6", 1.2, 3), CARTAZ("PIQUENIQUE", 0, 1.95, -1.05, 1.9, .4, 140, "#1E7A4A")], bx(9, 5, "#5E8A54"), SOL)
cena(c, "correm", 15.9, [-1.6, 1.8, 6.0], [.1, 1.6, 4.8], [0, .8, -.4], [*campo(), *[p for i in range(9) for p in mov(civil(-.55 + .55 * (i % 3), .9 + .45 * (i // 3), ROUPAS[i % 7], 1.25, i % 4), 12.6 + .12 * i, 15.6 + .1 * i, 0, 0, -3.2)]], bx(9, 5, "#5E8A54"), SOL)
seq(c, ("trabi", 18.2, "trabi", *zo(.5, .5, 1.03, 1.18)))
cena(c, "fundos", 22.9, [4.6, 2.0, 3.6], [-4.0, 2.0, 4.2], [0, .9, -.4], casax(), PG, dict(MUSEU, ambient=1.3))
seq(c, ("rua", 24.5, "demo3", *zo(.55, .2, 1.05, 1.2)), ("praca", 26.1, "demo1", *A2))
seq(c, ("krenz", 28.4, "krenz", *zo(.45, .35, 1.05, 1.25)))
cena(c, "regra", 35.6, [-1.5, 1.7, 5.0], [.1, 1.5, 4.2], [0, 1.0, 0], [*gab("#4E4A5A"), *krenzb(-1.25, .1, nome=0), *[p for i, (t, a) in enumerate((("COM PEDIDO", 32.9), ("COM CARIMBO", 33.7), ("COM CALMA", 34.5))) for p in CARTAZ_(t, .95, 2.0 - i * .48, -.6, 1.7, .38, 130, "#2F5C8E", a)]], PT, SALA)
c.motion("amanha", 39.1, P("CartaoData", .5, .46, 1.25, semana="SEX", dia="10", mes="NOV"))
cena(c, "furo", 43.5, [1.3, 1.6, 4.2], [.1, 1.45, 3.2], [0, 1.1, 0], [*gab("#4E4A5A"), *schabb(0, 0, nome=0), CARTAZ("?", .85, 1.55, .1, .42, .52, 240, VM, fromMs=k(41.2))], PT, SALA)
c.tx = [T(.3, 2.6, "Agosto de 1989", size=54), T(5.0, 7.0, "Vaza pelos lados", size=52), T(8.9, 10.8, "Fronteira Hungria–Áustria", size=44), T(11.2, 12.4, "Por 3 horas", size=54), T(12.8, 15.7, "Mais de 600 pessoas", size=50), T(16.2, 18.0, "O carro fica", size=52), T(18.6, 20.0, "Porta trancada", size=50), T(20.3, 22.7, "Sem parede nos fundos", size=46), T(23.8, 26.0, "“Sem violência”, nas ruas", size=44), T(26.5, 28.2, "Egon Krenz", size=54), T(28.8, 32.6, "Quem quiser viajar, pode", size=46), T(36.0, 38.9, "Começando amanhã", size=52, color="secondary"), T(39.4, 41.0, "O plano tem um furo", size=48)]
c.so += [S("impacto", 4.9), S("vento", 5.2, durationMs=3000, volume=.4), S("toque", 7.3), S("passagem", 12.7), S("motor", 16.1, durationMs=1500, volume=.35), S("clique", 18.8), S("impacto", 20.2), S("clique", 32.9), S("clique", 33.7), S("clique", 34.5), S("toque", 35.8), S("impacto", 41.3)]
c.salva()

# 5 ================================================================ o papel
c = Cap(5, 69.3, dict(already=4))
seq(c, ("schab", 2.7, "schab82", *zo(.5, .22, 1.0, 1.13)))
cena(c, "ausente", 5.3, [1.5, 1.8, 5.0], [.1, 1.6, 4.2], [0, .9, 0], [*gab("#4E4A5A"), *mesa(0, .2, 3.0, .9, .6), *krenzb(-1.1, -.55), *homem(0, -.6, "#3A4250", 1.5, 1, .02, "#8A8580", "#26324E"), *cad(1.1, -.35, "#8E2A2A", 1.25), CARTAZ("SCHABOWSKI", 1.1, .68, .75, 1.15, .26, 120, "#22335C"), *deitada(-.9, .64, .3)], PT, SALA)
seq(c, ("krenz", 6.9, "krenz84", *zo(.5, .22, 1.0, 1.1)))
cena(c, "entrega", 10.8, [-1.3, 1.6, 4.4], [.1, 1.45, 3.4], [0, 1.0, 0], [*gab("#4E4A5A"), *krenzb(-.85, 0, nome=0), *schabb(.85, 0, nome=0), *mov(folha(-.35, 1.05, .32, .3, .4, 4), 7.2, 8.6, .7)], PT, SALA)
seq(c, ("coletiva", 13.4, "coletiva", *zo(.5, .5, 1.02, 1.14)))
cena(c, "tedio", 14.9, [1.2, 1.9, 5.2], [0, 1.7, 4.5], [0, 1.0, 0], [*salap(), *plateia(-.2, 7), CARTAZ("Z z z", 0, 1.95, -.6, .9, .34, 160, "#2F5C8E")], PT, SALA)
c.motion("minutos", 16.6, P("Relogio", .6, .46, 1.15, de=1080, ate=1133, durMs=1200))
seq(c, ("pergunta", 18.8, "coletiva", (.25, .6, 1.5), (.35, .55, 1.7)))
cena(c, "le", 21.5, [-1.2, 1.7, 4.4], [.1, 1.45, 3.2], [.05, 1.15, 0], coletivab(c, 0, papel=True), PT, SALA)
cena(c, "acorda", 24.8, [-1.2, 1.9, 5.2], [0, 1.7, 4.3], [0, 1.0, 0], [*salap(), *plateia(-.2, 7), *[CARTAZ("!", -2.16 + i * .72, 1.5, -.5, .24, .34, 200, VM, fromMs=k(21.7 + .12 * i)) for i in range(7)], CARTAZ("A PARTIR DE QUANDO?", 0, 2.35, -1.3, 2.9, .44, 140, "#22335C", fromMs=k(23.2))], PT, SALA)
cena(c, "ofolha", 28.0, [-1.0, 1.7, 5.2], [0, 1.6, 4.5], [0, 1.5, 0], [parede("#3A3E46"), *papelg()], PN, NOTURNO)
cena(c, "dentro", 35.2, [.9, 1.7, 5.0], [-.1, 1.55, 4.4], [0, 1.5, 0], [parede("#3A3E46"), *papelg(28.9, 31.9)], PN, NOTURNO)
cena(c, "primeira", 36.9, [1.0, 2.3, 4.0], [.6, 2.3, 3.5], [.6, 2.2, -.2], [parede("#3A3E46"), *papelg(0, 0)], PN, NOTURNO)
cena(c, "diz", 40.8, [1.3, 1.7, 4.8], [0, 1.55, 3.9], [0, 1.4, 0], [*coletivab(c, 0, papel=True), CARTAZ("IMEDIATAMENTE", 0, 2.4, -.95, 2.4, .46, 150, VM, fromMs=k(38.0))], PT, SALA)
cena(c, "pedir", 47.3, [-1.1, 1.9, 3.6], [.1, 1.6, 2.6], [0, .7, .2], [*gab("#4E4A5A"), *mesa(0, .2, 1.9, .95, .58), *passap(-.25, .63, .25, .9), *anda(carimb(.65, .61, .2, .9), (43.0, 0, 0, 0), (43.8, -.7, .25, .15), (44.4, -.7, .02, .15), (45.0, -.7, .3, .15)), CARTAZ("PRECISA PEDIR", 0, 1.55, -1.38, 2.0, .42, 150, "#2F5C8E", fromMs=k(43.4))], PT, SALA)
cena(c, "ingles", 51.3, [1.3, 1.7, 4.4], [.2, 1.5, 3.4], [0, 1.0, 0], [*salap(), *plateia(-.6, 5), *civil(.1, .45, "#7A6A4A", 1.5, 1), CARTAZ("JORNALISTA INGLÊS", .1, .68, .95, 1.5, .26, 110, "#22335C")], PT, SALA)
seq(c, ("omuro", 54.0, "muro90", *zo(.4, .5, 1.05, 1.3)))
cena(c, "trava", 58.4, [-.9, 1.6, 3.4], [0, 1.45, 2.4], [0, 1.25, -.3], [*coletivab(c), CARTAZ("...", .62, 1.75, -.5, .6, .34, 220, "#22335C", fromMs=k(54.3))], PT, SALA)
seq(c, ("quem", 61.4, "coletiva", (.2, .75, 1.9), (.4, .7, 1.6)))
cena(c, "dois", 64.6, [-1.2, 1.6, 4.4], [0, 1.45, 3.5], [0, 1.1, 0], [*salap(), *civil(-.8, 0, "#6A4A3A", 1.55, 1), *civil(.8, 0, "#3E4A5E", 1.55, 1), CARTAZ("FUI EU!", -.8, 1.7, -.3, 1.0, .34, 150, "#8E2A2A", fromMs=k(62.4)), CARTAZ("FUI EU!", .8, 1.7, -.3, 1.0, .34, 150, "#2F5C8E", fromMs=k(63.2))], PT, SALA)
cena(c, "encerra", 67.1, [1.4, 1.7, 4.8], [.2, 1.5, 4.0], [0, 1.0, 0], [*coletivab(c, 0), CARTAZ("19:00", 0, 2.4, -.95, 1.3, .46, 190, "#17181C")], PT, SALA)
cena(c, "correm", 69.3, [-1.4, 1.6, 5.0], [.1, 1.5, 4.2], [0, .9, 0], [*salap(), *[p for i in range(5) for p in mov(civil(-2.2 + i * .75, .1 + .3 * (i % 2), ROUPAS[i], 1.4, i % 4), 67.2, 69.6, 2.4, 0, .5)]], PT, SALA)
pay(c, (1, 28.9))
c.tx = [T(.4, 2.6, "Günter Schabowski", size=52), T(3.0, 5.2, "Ele não estava na sala", size=48), T(9.1, 10.7, "Sem nenhuma instrução", size=48), T(11.1, 13.2, "18 horas", size=58), T(13.6, 14.8, "Um tédio", size=56), T(17.0, 18.7, "E as viagens?", size=52), T(19.1, 21.3, "Ele acha o papel", size=46), T(25.7, 27.8, "O que estava escrito?", size=48), T(32.2, 35.0, "Isto é: amanhã", size=52, color="secondary"), T(35.4, 36.8, "Ele viu a primeira", size=48), T(47.6, 51.0, "A pergunta de todos", size=50), T(51.5, 53.8, "E o Muro?", size=60), T(56.0, 58.2, "Ele se enrola", size=54), T(58.7, 61.2, "Quem perguntou primeiro?", size=46), T(61.6, 64.5, "Dois repórteres", size=52), T(67.4, 69.1, "E a notícia sai", size=52)]
c.so += [S("toque", 3.0), S("clique", 8.6), S("toque", 13.6), S("clique", 15.1), S("toque", 19.0), S("impacto", 21.7), S("toque", 23.2), S("impacto", 28.9), S("impacto", 31.9), S("impacto", 38.0), S("carimbo", 44.4), S("toque", 47.9), S("impacto", 51.5), S("clique", 62.4), S("clique", 63.2), S("passagem", 67.2)]
c.salva()

# 6 ================================================================ a fronteira ouve pela televisão
c = Cap(6, 54.1, dict(already=4, alreadyPaid=[1]))
seq(c, ("passagem", 2.7, "born3", *zo(.6, .5, 1.03, 1.2)))
def posto(c, cai=None, img_="coletiva", fone=False, j=True, liga=True):
    return [*gab(), *(jagerb(-.75, -.1, 1.55) if j else []), *(mao_fone(-.75, -.1, 1.55) if fone else []), *[dict(i, position=[i["position"][0] - .75, *i["position"][1:]]) if "moves" not in i else dict(i, position=[i["position"][0] - .75, *i["position"][1:]], moves=[dict(m, position=[m["position"][0] - .75, *m["position"][1:]]) for m in i["moves"]]) for i in jantar(c, cai)], *(tvv(c, 1.75, -.5, img_) if liga else [])]
cena(c, "janta", 4.7, [1.5, 1.7, 5.4], [.2, 1.5, 4.4], [.2, .95, 0], posto(c), PT, SALA)
seq(c, ("jager", 7.8, "jager", *zo(.45, .2, 1.0, 1.12)))
cena(c, "nunca", 10.0, [-1.2, 1.6, 4.0], [-.2, 1.45, 3.0], [-.1, 1.05, 0], [*gab(), *jagerb(0, 0, nome=0), CARTAZ("NUNCA DESOBEDECEU", 0, 2.35, -1.38, 3.3, .42, 125, "#2F5C8E")], PT, SALA)
cena(c, "tv", 14.3, [-.8, 1.4, 3.6], [1.2, 1.2, 2.2], [1.6, .95, -.4], posto(c), PT, SALA)
cena(c, "engasga", 18.8, [1.1, 1.5, 3.8], [-.2, 1.35, 2.9], [-.5, 1.0, 0], [*posto(c, cai=14.6), CARTAZ("!?", -.05, 1.62, .1, .5, .4, 220, VM, fromMs=k(14.6))], PT, SALA)
cena(c, "liga", 20.7, [-1.4, 1.5, 3.6], [-.8, 1.35, 2.6], [-.6, 1.1, 0], posto(c, fone=True), PT, SALA)
cena(c, "chefe", 24.0, [1.3, 1.6, 4.2], [.1, 1.45, 3.3], [0, 1.1, 0], [*gab("#4A4050"), *fardado(0, -.1, 1.6, chefe=True, cor="#4E5648"), *mao_fone(0, -.1), CARTAZ("CHEFE", 0, .68, .4, .8, .26, 130, "#22335C"), CARTAZ("“POR ESSA BOBAGEM?”", 0, 2.3, -1.38, 2.9, .42, 135, "#8E2A2A", fromMs=k(21.7))], PT, NOTURNO)
seq(c, ("telex", 26.7, "dpa", *zo(.45, .35, 1.0, 1.2)))
c.motion("manchete", 30.1, P("Relogio", .6, .46, 1.15, de=1140, ate=1200, durMs=1300))
cena(c, "antenas", 33.1, [-1.8, 2.0, 6.0], [.3, 1.9, 5.0], [0, 1.4, -.8], antenado(), PN, NOVEMB)
cena(c, "noticia", 35.8, [1.0, 1.4, 4.0], [.1, 1.25, 3.0], [0, 1.05, -.3], [*salam("#5A4A3E"), *tvv(c, 0, -.4, "coletiva"), CARTAZ("ABRE AS FRONTEIRAS", 0, 2.1, -1.3, 2.7, .42, 140, VM)], PT, SALA)
cena(c, "detalhe", 38.7, [-1.0, 1.9, 3.6], [.1, 1.6, 2.7], [0, .75, .1], [*salam("#5A4A3E"), *mesa(0, .2, 1.9, .95, .58), *folha(-.5, 1.0, .1, .55, .72, 5), *carimb(.5, .61, .2, 1.0), *risco(-.5, 1.0, .2, .7, fromMs=k(36.4)), *risco(.5, .95, .45, .6, fromMs=k(37.6))], PT, SALA)
cena(c, "apresenta", 44.3, [1.1, 1.6, 4.4], [0, 1.45, 3.4], [0, 1.15, 0], [parede("#22335C"), bloco([2.6, .8, .7], [0, .42, .2], "#2F4C6E"), bloco([2.8, .06, .8], [0, .84, .2], "#C9CCD2"), *homem(0, -.45, "#4A4E58", 1.6, 1, .1, "#B9B4AC", "#8E2A32"), CARTAZ("PORTÕES ABERTOS", 0, 2.3, -1.38, 2.6, .46, 150, VM, fromMs=k(42.1)), CARTAZ("TV OCIDENTAL", 0, .56, .66, 1.5, .28, 120, "#17181C")], PT, SALA)
cena(c, "fechado", 47.3, [-1.5, 1.6, 5.4], [0, 1.4, 4.2], [0, .9, -.2], [*passagem(gente=False), *[p for x in (-1.0, 1.0) for p in fardado(x, .75, 1.45)]])
cena(c, "casa", 49.0, [.9, 1.4, 4.4], [0, 1.25, 3.6], [0, .9, 0], [*salam("#5A4A3E"), *tvv(c, 1.3, -.6, "coletiva"), *civil(-.9, 0, "#7A3A34", 1.5, 1), *civil(-.2, -.1, "#3E4A5E", 1.5, 0)], PT, SALA)
cena(c, "vao", 54.1, [1.7, 1.7, 6.0], [.2, 1.5, 5.0], [0, .8, -.2], [*predios(-1.8, 9, 9, .85, (1.1, 2.1), CINZAS), *[p for i in range(7) for p in mov(civil(-3.6 + i * .62, .1 + .4 * (i % 3), ROUPAS[i], 1.3, i % 4), 49.4, 54.6, 2.6)]], PN, NOVEMB)
c.tx = [T(.4, 2.6, "Rua Bornholmer", size=52), T(5.1, 7.6, "Harald Jäger", size=54), T(10.4, 11.8, "A TV está ligada", size=48), T(12.0, 14.2, "“Imediatamente”", size=54, color="secondary"), T(14.8, 16.5, "Quase engasga", size=54), T(19.1, 20.6, "Liga para o chefe", size=50), T(24.3, 26.6, "A notícia corre mais", size=48), T(27.0, 30.0, "20h: é manchete", size=52), T(30.4, 33.0, "O leste vê a TV do oeste", size=44), T(36.1, 38.5, "Ninguém falou disso", size=50), T(44.6, 45.9, "Não estavam", size=56, color="secondary"), T(49.4, 51.5, "Seria verdade?", size=50), T(51.8, 53.8, "Foram ver", size=58)]
c.so += [S("clique", 10.2), S("impacto", 12.1), S("impacto", 14.6), S("clique", 19.0), S("impacto", 21.7), S("passagem", 24.3), S("clique", 27.0), S("impacto", 33.3), S("clique", 36.4), S("clique", 37.6), S("impacto", 42.1), S("impacto", 44.5), S("subida", 49.3)]
c.salva()

# 7 ================================================================ o insulto
c = Cap(7, 45.4, dict(already=4, alreadyPaid=[1]))
cena(c, "centenas", 2.6, [-1.8, 1.7, 6.0], [-.1, 1.5, 4.9], [0, .9, -.6], passagem())
seq(c, ("rua", 5.0, "born2", *zo(.45, .7, 1.05, 1.25)))
cena(c, "deixem", 6.9, [1.4, 1.6, 5.2], [.1, 1.5, 4.2], [0, 1.1, -.8], [*passagem(), CARTAZ("DEIXEM A GENTE SAIR!", 0, 2.1, -1.2, 3.1, .44, 145, VM)])
cena(c, "denovo", 10.0, [-1.3, 1.5, 3.8], [-.3, 1.35, 2.8], [0, 1.1, 0], [*gab(), *jagerb(0, 0, nome=0), *mao_fone(0, 0, 1.62)], PT, SALA)
c.motion("trinta", 13.7, P("Contador", .5, .47, 1.4, valor=30, rotulo="ligações, pelas contas dele", durMs=1500))
cena(c, "semordem", 17.0, [1.2, 1.6, 4.2], [.1, 1.45, 3.3], [0, 1.15, 0], [*gab("#4A4050"), *fardado(0, -.1, 1.6, chefe=True, cor="#4E5648"), *mao_fone(0, -.1), CARTAZ("CHEFE", 0, .68, .4, .8, .26, 130, "#22335C"), CARTAZ("NÃO HÁ ORDEM", 0, 2.3, -1.38, 2.2, .42, 150, "#2F5C8E", fromMs=k(15.3))], PT, NOTURNO)
def dupla(a=None): return [bloco([.1, 3.0, 2.4], [-.4, 1.5, -.3], "#17181C"), bloco([3.6, 3.0, .1], [-2.3, 1.5, -1.5], "#4A5548"), bloco([4.4, 3.0, .1], [1.9, 1.5, -1.5], "#4A3A46"), *jagerb(-1.7, 0, 1.5), *mao_fone(-1.7, 0, 1.5), CARTAZ("JÄGER, ESCONDIDO", -1.75, .68, .5, 1.6, .26, 115, "#22335C"), *mesa(1.8, .3, 2.2, .8, .58), *[p for x in (1.1, 1.8, 2.5) for p in fardado(x, -.35, 1.4, chefe=True, cor="#4E5648")], *telef(1.8, .61, .4, .9), CARTAZ("SUPERIORES", 1.8, .68, .8, 1.3, .26, 120, "#8E2A2A")]
cena(c, "escuta", 23.6, [-1.0, 1.9, 6.6], [.1, 1.7, 5.7], [.1, 1.1, 0], dupla(), PT, SALA)
cena(c, "avaliar", 27.4, [1.0, 1.7, 5.2], [1.5, 1.5, 3.9], [1.8, 1.05, 0], dupla(), PT, SALA)
cena(c, "covarde", 30.4, [-1.0, 1.55, 3.6], [-.1, 1.4, 2.5], [0, 1.2, 0], [*gab(), *jagerb(0, 0), *mao_fone(0, 0, 1.62), CARTAZ("“COVARDE?”", 0, 2.1, -1.0, 1.9, .46, 170, VM, fromMs=k(28.2))], PT, NOTURNO)
c.motion("servico", 33.2, P("Relogio", .6, .46, 1.15, de=480, ate=1290, durMs=2000))
cena(c, "exame", 37.0, [1.1, 1.7, 3.8], [.1, 1.45, 2.8], [0, .95, .1], [*salam("#5E7A7A"), *mesa(0, .2, 1.7, .8, .58), *folha(-.05, 1.05, .15, .6, .78, 5, "EXAME"), CARTAZ("CÂNCER?", .85, 1.4, -.2, .9, .34, 140, VM, fromMs=k(35.4))], PT, SALA)
seq(c, ("vinteecinco", 40.7, "jager", *zo(.45, .2, 1.05, 1.2)))
cena(c, "fio", 45.4, [-1.2, 1.4, 3.4], [.1, 1.15, 2.2], [0, .75, .2], [*gab(), *mesa(0, .2, 1.7, .8, .56, "#7A7468"), *telef(0, .59, .25, 1.5), *jagerb(-1.3, -.7, 1.6)], PT, NOTURNO)
pay(c, (2, 28.2))
c.tx = [T(.3, 1.9, "20h30", size=60), T(2.8, 4.8, "21h: a rua, tomada", size=48), T(7.2, 9.8, "Ele liga de novo", size=46), T(18.0, 20.9, "Escondido na linha", size=50), T(21.7, 23.4, "Fique quieto", size=54), T(25.0, 27.2, "Ele sabe avaliar?", size=50), T(29.3, 30.3, "A linha cai", size=52), T(30.7, 33.0, "Desde as 8 da manhã", size=48), T(33.5, 35.3, "Amanhã, um exame", size=50), T(37.5, 40.5, "25 anos, e covarde", size=50, color="secondary"), T(41.2, 45.1, "Tudo muda aqui", size=52)]
c.so += [S("impacto", .2), S("impacto", 5.2), S("clique", 7.1), S("clique", 8.9), S("impacto", 15.3), S("toque", 21.6), S("impacto", 28.2), S("clique", 29.3), S("toque", 34.4), S("impacto", 39.1)]
c.salva()

# 8 ================================================================ o carimbo
def casal(x, z, e=1.45): return [*homem(x, z, "#3E4A5E", e, 1, .02, "#8E6440"), *dama(x + .5, z + .05, e * .95, cor="#8E3A4A", cab="#C9A24B")]
c = Cap(8, 44.0, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "ideia", 2.8, [1.2, 1.5, 3.8], [.2, 1.35, 2.9], [0, 1.1, 0], [*gab(), *jagerb(0, 0, nome=0), *mao_fone(0, 0, 1.62), CARTAZ("UMA IDEIA DE CIMA", 0, 2.3, -1.38, 2.4, .42, 140, "#2F5C8E", fromMs=k(1.2))], PT, SALA)
cena(c, "carimba", 5.6, [-1.0, 1.8, 3.4], [.1, 1.5, 2.3], [0, .7, .2], [*gab(), *mesa(0, .2, 1.9, .95, .58), *passap(0, .63, .25, 1.2, 5.0), *anda(carimb(.8, .61, .3, .9), (3.0, 0, 0, 0), (4.4, -.53, .35, .2), (5.0, -.53, .04, .2), (5.5, -.45, .45, .1))], PT, SALA)
seq(c, ("carimbo", 6.8, "carimbo", *zo(.5, .6, 1.0, 1.15)))
cena(c, "ida", 10.4, [2.6, 1.5, 4.4], [1.6, 1.4, 3.8], [0, 1.1, .4], [*passagem(), *casal(-.4, .8, 1.3), CARTAZ("SÓ IDA", 0, 2.05, -1.2, 1.4, .46, 180, VM, fromMs=k(7.4))])
cena(c, "grita", 15.9, [-3.0, 3.4, 4.6], [-1.4, 2.7, 4.0], [0, 1.1, -1.0], [*passagem(), *[CARTAZ("EI!", x, y, -1.0 + .02 * j, .56, .3, 160, VM, fromMs=k(14.5 + .16 * j)) for j, (x, y) in enumerate(((-1.5, 1.8), (-.5, 2.1), (.6, 1.85), (1.6, 2.15), (0, 1.6)))]])
cena(c, "voltam", 19.5, [1.3, 1.6, 4.8], [.1, 1.4, 3.6], [0, .95, .2], [*passagem(gente=False), *mov(casal(-1.4, .8), 16.2, 18.4, 1.2)])
seq(c, ("oeste", 22.0, "charlie", *A1))
cena(c, "denovo", 26.0, [-3.2, 1.6, 3.6], [-2.4, 1.5, 3.4], [.1, 1.1, .5], [*passagem(gente=False), *casal(-.9, .8), *fardado(1.0, .7, 1.5), CARTAZ("NÃO ENTRA", 1.0, 1.95, .2, 1.3, .36, 150, VM, fromMs=k(24.2))])
cena(c, "filhos", 29.2, [1.1, 1.7, 4.0], [.1, 1.4, 3.0], [0, .75, 0], [*salam("#3A4260"), *janela(1.9, 1.8, -1.42, True), *criancas()], PT, FRIO)
fl(c, "familia", 31.8, "c_varanda")
cena(c, "chamam", 35.9, [-1.6, 1.6, 5.2], [-.1, 1.5, 4.0], [0, 1.05, .1], [*passagem(gente=False), *casal(-1.1, .75), *mov(jagerb(2.4, .75), 32.0, 33.6, -1.4), CARTAZ("NINGUÉM VOLTA", 0, 2.1, -1.0, 2.1, .4, 150, "#2F5C8E", fromMs=k(34.4))])
cena(c, "olha", 37.7, [.2, 1.5, 3.4], [.7, 1.4, 2.4], [.9, 1.2, .7], [*passagem(gente=False), *casal(-1.1, .75), *jagerb(1.0, .75)])
cena(c, "deixa", 41.5, [3.0, 2.8, 4.4], [2.0, 2.4, 4.0], [0, .85, .4], [*passagem(gente=False), *jagerb(1.3, .5), *mov(casal(-1.2, .8), 38.0, 41.4, 1.4, 0, .9), CARTAZ("PODE VOLTAR", 0, 2.1, -1.0, 1.9, .4, 150, "#1E7A4A", fromMs=k(38.0))])
seq(c, ("primeira", 44.0, "born4", *zo(.6, .35, 1.05, 1.25)))
c.tx = [T(3.2, 5.4, "Só os mais exaltados", size=48), T(8.9, 10.3, "Ninguém avisa", size=54), T(10.7, 13.6, "Quem grita, passa", size=52), T(16.3, 19.3, "Voltam, sorrindo", size=52), T(19.8, 21.8, "Só uma olhadinha", size=52), T(22.3, 23.9, "“Olha a gente aqui!”", size=48), T(26.3, 29.0, "Os filhos, em casa", size=50), T(29.6, 31.6, "Famílias separadas, 1961", size=44), T(36.1, 37.6, "Ele olha para os pais", size=46), T(41.8, 43.8, "1ª ordem desobedecida", size=48, color="secondary")]
c.so += [S("toque", 1.2), S("carimbo", 5.0), S("carimbo", 5.8), S("impacto", 7.4), S("impacto", 14.5), S("toque", 17.2), S("impacto", 24.2), S("vento", 29.4, durationMs=2200, volume=.4), S("impacto", 34.4), S("impacto", 38.0), S("impacto", 41.8)]
c.salva()

# 9 ================================================================ abram o portão
c = Cap(9, 46.9, dict(already=4, alreadyPaid=[1, 2]))
c.motion("onze", 1.5, P("Relogio", .6, .46, 1.2, de=1350, ate=1395, durMs=900))
cena(c, "milhares", 4.7, [-3.2, 4.4, 4.6], [-1.6, 3.9, 4.2], [0, .6, -.8], [*passagem(), *multi(2, 9, -.95, .4, .46, 1.3)])
cena(c, "sessenta", 10.2, [4.6, 1.5, 3.4], [3.6, 1.35, 2.9], [0, .95, .6], [*passagem(), *[p for l in range(2) for i in range(6) for p in fardado(-1.9 + i * .76 + .3 * l, .65 + .55 * l, 1.35)]])
cena(c, "dilema", 14.7, [-1.3, 1.6, 4.6], [0, 1.5, 3.6], [0, 1.2, .2], [*passagem(), *fardado(-1.2, .7), *fardado(1.2, .7), *jagerb(0, .8, nome=0), CARTAZ("ATIRA?", -1.25, 2.1, .1, 1.3, .4, 170, VM, fromMs=k(12.0)), CARTAZ("ABRE?", 1.25, 2.1, .1, 1.3, .4, 170, "#1E7A4A", fromMs=k(13.6))])
fl(c, "ninguem", 16.6, "r_guardas2")
cena(c, "assinar", 20.0, [1.1, 1.8, 4.0], [.1, 1.55, 3.0], [0, 1.1, 0], [*gab("#4A4050"), *mesa(0, .2, 1.9, .85, .58), *folha(0, 1.15, .1, .8, 1.0, 5, "ORDEM"), bloco([.5, .02, .02], [0, .78, .14], VM), CARTAZ("SEM ASSINATURA", 0, 2.25, -1.38, 2.3, .4, 145, VM, fromMs=k(18.3))], PT, NOTURNO)
fl(c, "escolha", 23.2, "r_guardas")
cena(c, "ultima", 29.1, [1.3, 1.5, 3.8], [.1, 1.35, 2.6], [0, 1.15, 0], [*gab(), *jagerb(0, 0, nome=0), *mao_fone(0, 0, 1.62)], PT, SALA)
cena(c, "discorda", 30.9, [-1.2, 1.6, 4.0], [-.1, 1.45, 3.2], [0, 1.15, 0], [*gab("#4A4050"), *fardado(0, -.1, 1.6, chefe=True, cor="#4E5648"), *mao_fone(0, -.1), CARTAZ("CHEFE", 0, .68, .4, .8, .26, 130, "#22335C"), CARTAZ("NÃO!", 0, 2.25, -1.38, 1.2, .46, 190, VM)], PT, NOTURNO)
cena(c, "desliga", 32.6, [.8, 1.5, 3.2], [.1, 1.2, 2.3], [0, .75, .2], [*gab(), *mesa(0, .2, 1.7, .8, .56, "#7A7468"), *telef(0, .59, .25, 1.5)], PT, NOTURNO)
cena(c, "abram", 34.2, [-1.0, 1.6, 4.2], [0, 1.5, 3.3], [0, 1.3, .3], [*passagem(), *jagerb(0, .8, nome=0), CARTAZ("ABRAM O PORTÃO!", 0, 2.25, .1, 2.6, .46, 160, VM, fromMs=k(32.7))])
cena(c, "parados", 38.6, [-1.6, 1.4, 3.9], [.6, 1.35, 3.5], [0, 1.15, .7], [*passagem(), *[p for x in (-1.3, 0, 1.3) for p in fardado(x, .75, 1.45)]])
cena(c, "cancela", 40.3, [-3.6, .7, 3.6], [-3.0, .9, 3.4], [-1.1, 1.35, 0], [*ponte(-2.6), *guarita(-2.75, -.2), *guarita(2.75, -.2), *cancela(0, .15, 3.6, (38.7, 40.3)), *[p for l in range(4) for i in range(6) for p in mov(civil(-1.35 + i * .52 + .2 * (l % 2), -1.6 + l * .42 - .6, ROUPAS[(i + 2 * l) % 7], 1.3, (i + l) % 4), 40.2 + .15 * (3 - l), 43.0, 0, 0, 2.4)], dict(type="light", position=[-2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6), dict(type="light", position=[2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6)])
cena(c, "sobe", 42.5, [2.6, 2.6, 6.2], [.2, 1.7, 5.4], [0, 1.0, -.2], [*ponte(-2.6), *guarita(-2.75, -.2), *guarita(2.75, -.2), *cancela(0, .15, 3.6, (38.7, 40.3)), *[p for l in range(4) for i in range(6) for p in mov(civil(-1.35 + i * .52 + .2 * (l % 2), -1.6 + l * .42 - .6, ROUPAS[(i + 2 * l) % 7], 1.3, (i + l) % 4), 40.2 + .15 * (3 - l), 43.0, 0, 0, 2.4)], dict(type="light", position=[-2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6), dict(type="light", position=[2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6)])
seq(c, ("vinteoito", 44.6, "born1", *zo(.5, .4, 1.03, 1.2)))
fl(c, "acabou", 46.9, "r_abre", desde=.5)
pay(c, (3, 20.2))
c.tx = [T(.2, 1.4, "23h15", size=62), T(1.8, 4.5, "Milhares de pessoas", size=52), T(5.1, 7.6, "Uns 60 guardas", size=54), T(7.9, 10.0, "Armados", size=56, color="accent"), T(15.0, 16.5, "Por que ninguém atirou?", size=46), T(20.4, 23.0, "Eles escolheram não atirar", size=44), T(23.6, 25.8, "O último telefonema", size=48), T(26.1, 28.9, "Deixar todos saírem", size=48), T(31.1, 32.5, "Ele desliga", size=54), T(35.0, 37.0, "Ninguém acredita", size=52), T(40.5, 42.4, "A ponte é deles", size=52), T(42.8, 44.4, "28 anos de concreto", size=50), T(44.8, 46.6, "E uma cancela", size=52, color="secondary")]
c.so += [S("clique", .3), S("impacto", 1.7), S("impacto", 8.0), S("impacto", 12.0), S("impacto", 13.6), S("toque", 18.3), S("impacto", 20.2), S("clique", 23.4), S("impacto", 29.3), S("clique", 31.1), S("impacto", 32.7), S("subida", 38.4), S("impacto", 40.4), S("vento", 40.6, durationMs=2200, volume=.5), S("impacto", 44.8)]
c.salva()

# 10 =============================================================== quem derrubou o muro?
c = Cap(10, 84.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("meianoite", 4.7, P("Relogio", .6, .46, 1.2, de=1395, ate=1442, durMs=1700))
fl(c, "topo", 6.7, "r_topo")
cena(c, "outro", 12.2, [-1.4, 1.7, 5.0], [0, 1.5, 4.0], [0, 1.05, 0], [*murob(-1.3, 9, 1.1, 1.8), *fardado(-.7, .1, 1.55, cor="#6E6A5C"), CARTAZ("OUTRO OFICIAL", -.7, .68, .5, 1.3, .26, 120, "#22335C"), CARTAZ("“ABRI ANTES”", .95, 1.55, 0, 1.6, .4, 150, "#2F5C8E", fromMs=k(9.2))])
seq(c, ("cameras", 17.0, "born1", *zo(.4, .5, 1.05, 1.3)))
cena(c, "irma", 24.6, [-1.2, 1.7, 5.8], [.1, 1.55, 4.8], [0, 1.1, 0], [bloco([.1, 3.0, 2.4], [0, 1.5, -.3], "#17181C"), bloco([4.2, 3.0, .1], [-2.1, 1.5, -1.5], "#5A6A62"), bloco([4.2, 3.0, .1], [2.1, 1.5, -1.5], "#8E6A4E"), *jagerb(-1.2, 0, 1.55), *mao_fone(-1.2, 0, 1.55), CARTAZ("JÄGER", -1.2, .68, .45, .8, .26, 130, "#22335C"), *dama(1.2, 0, 1.5, cor="#7A4A5E", cab="#8A6A4A"), *mao_fone(1.2, 0, 1.5), CARTAZ("A IRMÃ", 1.2, .68, .5, .9, .26, 130, "#8E3A4A"), CARTAZ("VOCÊ FEZ BEM", 1.2, 2.2, -1.38, 1.8, .38, 140, "#1E7A4A", fromMs=k(23.3))], PT, SOL2 := dict(SALA, ambient=.8))
cena(c, "exame", 27.4, [1.1, 1.7, 3.8], [.1, 1.45, 2.9], [0, 1.0, .1], [*salam("#5E7A7A"), *mesa(0, .2, 1.7, .8, .58), *folha(-.05, 1.05, .15, .6, .78, 5, "EXAME"), CARTAZ("NÃO ERA CÂNCER", 0, 2.0, -1.38, 2.2, .4, 145, "#1E7A4A", fromMs=k(25.9))], PT, SOL2)
cena(c, "emprego", 29.5, [-1.2, 1.7, 4.4], [0, 1.4, 3.5], [0, .8, 0], [*gab(), *mesa(0, .3, 1.6, .8, .56, "#7A7468"), *telef(.4, .59, .3, .9), *cad(0, -.5, "#5B3B26", 1.3)], PT, NOTURNO)
seq(c, ("schabdemo", 31.8, "schabdemo", *zo(.5, .03, 1.0, 1.1)), ("schab", 37.3, "schab", *zo(.45, .25, 1.02, 1.18)))
fl(c, "promessa", 39.2, "r_blick")
seq(c, ("jager", 42.8, "jager", *zo(.45, .2, 1.0, 1.12)))
fl(c, "foram", 47.8, "r_sobe")
seq(c, ("meses", 49.7, "demo2", *A1))
fl(c, "hora", 51.5, "r_martelo")
cena(c, "nona", 56.3, [1.7, 1.8, 6.2], [.1, 1.6, 5.0], [0, 1.0, -.4], [parede("#4A2A2E", 11, 3.6, -2.3), CARTAZ("NONA DE BEETHOVEN", 0, 2.45, -2.2, 2.7, .42, 140, "#22335C"), *coro(), *maestro(0, .7), dict(type="light", position=[0, 2.6, 1.0], color="#FFD98A", intensity=5, distance=6)], PT, SALA)
c.motion("palavra", 59.4, P("ListaRiscada", .5, .46, 1.35, itens=[dict(texto="Alegria", emMs=c.r(56.4), riscaMs=c.r(57.3)), dict(texto="Liberdade", emMs=c.r(57.7))], largura=560))
seq(c, ("pais", 62.9, "guindaste", *zo(.4, .5, 1.03, 1.2)))
seq(c, ("ulb", 66.2, "ulbricht", *zo(.5, .2, 1.05, 1.18)))
fl(c, "subiu", 70.8, "c_pedreiro")
seq(c, ("coletiva", 75.0, "coletiva", *zo(.55, .3, 1.1, 1.35)))
fl(c, "caiu", 79.5, "r_abre")
seq(c, ("voce", 84.4, "portao89", *zo(.5, .4, 1.03, 1.18)))
c.tx = [T(.4, 2.0, "0h02", size=62), T(2.2, 4.5, "Todas abertas", size=54), T(7.0, 9.0, "Ele diz que abriu antes", size=46), T(12.5, 13.5, "Talvez", size=56), T(13.8, 16.8, "Mas esta foi filmada", size=48), T(17.6, 19.5, "De manhã, um telefonema", size=44), T(27.7, 29.4, "Perdeu o emprego", size=52), T(29.8, 31.7, "Schabowski", size=54), T(32.0, 34.3, "Condenado", size=56), T(34.7, 37.1, "Admite, e é perdoado", size=48), T(37.6, 39.1, "E a promessa?", size=54), T(39.4, 41.3, "O homem que abriu o Muro?", size=44), T(42.9, 44.1, "“Não fui eu”", size=58, color="secondary"), T(44.4, 47.6, "“Foram os que estavam lá”", size=44), T(48.0, 49.6, "Meses de protesto", size=52), T(49.9, 51.4, "O erro marcou a hora", size=48), T(51.8, 54.5, "Berlim, Natal de 1989", size=48), T(54.8, 56.2, "Uma palavra trocada", size=48), T(60.2, 62.7, "Um país só: 1990", size=52), T(63.2, 66.0, "1961: uma mentira", size=52), T(68.6, 70.6, "E o Muro subiu", size=54), T(71.1, 74.8, "1989: um engano", size=52), T(76.6, 79.3, "E o Muro caiu", size=56, color="secondary"), T(80.0, 84.1, "Você iria até o portão?", size=56)]
c.so += [S("clique", .3), S("impacto", 2.0), S("toque", 9.2), S("clique", 18.0), S("impacto", 23.3), S("impacto", 25.9), S("toque", 28.3), S("impacto", 32.0), S("toque", 37.5), S("impacto", 42.9), S("impacto", 49.9), S("passagem", 56.4), S("impacto", 57.7), S("subida", 60.0), S("impacto", 68.5), S("impacto", 73.6), S("impacto", 76.6)]
c.salva()
