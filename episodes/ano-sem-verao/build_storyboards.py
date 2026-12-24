#!/usr/bin/env python3
"""Monta os storyboards de ano-sem-verao-c01..c09 (python3 episodes/ano-sem-verao/build_storyboards.py). Kit em kit.py."""
import math, random
from kit import *
from doc_kit import casa as casinha

TINTA, NEVE, GELO, TERRA, GRAMA, CINZA = "#0D1117", "#CCD8E4", "#BFD6E8", "#5A4A34", "#4C6B38", "#8C8A86"
AZ, VM, VD = "#2B4A6B", "#8E2B2B", "#0F4A2C"
ALBANY, TAMB, JAVA, TRUMON, GENEBRA, NY = [-73.75, 42.65], [118.0, -8.25], [110.4, -7.6], [97.6, 2.8], [6.15, 46.2], [-74, 40.7]
CLARO = dict(ambient=.5, beam=.12, focus=[0, .5, 0], angle=.66)
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .5, 0])
FOGO = dict(key="#FF9A5A", rim="#6E8AC4", background="#0B0708", ambient=.45, focus=[0, 1, 0], angle=.7)
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
def pista(c, px, py, f, a, leg=None, giro=0, w=270, h=200, **z): return dict(x=px, y=py, giro=giro, emMs=c.r(a), conteudo=imp(c, f, w, h, leg, **z))
def MILHO(xs, z, branco=None, e=1.0, cresce=None):
    o = []
    for i, x in enumerate(xs):
        for q, (dx, h, cor) in enumerate(((0, .42, "#5E9A43"), (-.07, .26, "#73B050"), (.07, .3, "#4E8638"))):
            base = dict(fromMs=k(cresce + i * .06)) if cresce else {}
            v = cil(.008, h * e, .035, [x + dx * e, .04 + h * e / 2, z], cor, **base)
            o += [dict(v, **({"untilMs": k(branco)} if branco else {}))]
            if branco is not None and branco: o.append(cil(.012, h * e, .045, [x + dx * e, .04 + h * e / 2, z], NEVE, fromMs=k(branco)))
    return o
def CAMPO(neve=None):  # chão que fica branco
    o = [bloco([6.2, .05, 3.2], [0, .03, 0], GRAMA)] + [bloco([5.0, .03, .16], [.2, .065, .2 + i * .42], TERRA) for i in range(3)]
    return o + ([bloco([6.2, .05, 3.2], [0, .055, 0], NEVE, **({"fromMs": k(neve)} if neve else {}))] if neve is not None else [])
def FAZENDA(neve=None):
    o = [bloco([1.3, .85, 1.0], [-1.7, .46, -.7], "#8E3B2E"), cil(.02, .55, 1.0, [-1.7, 1.15, -.7], "#5B2A22"), bloco([.34, .56, .04], [-1.7, .33, -.18], "#F0E2C4"), modelo("lp.tree_oak", [1.9, .02, -1.0], 1.7), modelo("lp.tree_pine", [2.5, .02, -.6], 1.5)]
    return o + ([cil(.02, .46, .86, [-1.7, 1.24, -.7], NEVE, **({"fromMs": k(neve)} if neve else {}))] if neve is not None else [])
def RODA(x, z, r=.27): return [bola(.045, [x + r * math.cos(i * math.tau / 24), .3 + r * math.sin(i * math.tau / 24), z], "#2E2018") for i in range(24)] + [bola(.08, [x, .3, z], "#5A3E28"), bloco([2 * r, .035, .03], [x, .3, z], "#4A3022"), bloco([.035, 2 * r, .03], [x, .3, z], "#4A3022")]
def CARROCA(): return [bloco([1.5, .38, .8], [0, .6, 0], "#7A5236"), *[bloco([1.44, h, w], [0, y, 0], "#D8CFBC") for w, h, y in ((.86, .34, .96), (.74, .16, 1.2), (.52, .1, 1.32))], *[o for x in (-.5, .5) for z in (-.5, .5) for o in RODA(x, z)]]
def FLOCOS(a, b, n=26, cor="#FFFFFF", alto=2.6, sem=1, r=.022):
    g = random.Random(sem); o = []
    for i in range(n):
        x, z, t, d = g.uniform(-2.8, 2.8), g.uniform(-1.2, 1.3), g.uniform(a, b - .5), g.uniform(1.8, 2.8)
        o.append(bola(r, [x, alto, z], cor, fromMs=k(t), untilMs=k(min(b, t + d)), moves=[dict(atMs=k(t), position=[x, alto, z]), dict(atMs=k(t + d), position=[x + .25, .06, z])]))
    return o
def VULCAO(topo=None, lava=False, x=0, e=1.0, some=None):
    """montanha em anéis; `some` = segundo em que o topo desaparece"""
    o = [cil(1.35 * e, .8 * e, 2.1 * e, [x, .02 + .4 * e, 0], "#3F5A3A"), cil(.86 * e, .62 * e, 1.35 * e, [x, .02 + 1.1 * e, 0], "#5B5F48")]
    t = [cil(.42 * e, .55 * e, .86 * e, [x, .02 + 1.68 * e, 0], "#6E675C"), cil(.14 * e, .42 * e, .42 * e, [x, .02 + 2.16 * e, 0], "#7E766B")]
    if some == 0: t = []
    elif some: t = [dict(i, untilMs=k(some)) for i in t]
    if some is not None: o.append(cil(.7 * e, .04, .7 * e, [x, .02 + 1.42 * e, 0], "#1A1210", **({"fromMs": k(some)} if some else {})))
    if lava: o += [cil(.12 * e, .06, .13 * e, [x, .02 + 2.38 * e, 0], "#FF7A2E", glow=4), lz(0, x, 2.7 * e, .5, 9, 5, "#FF6A2A")]
    return o + t
def COLUNAS(a, b, e=1.0):
    o = []
    for j, dx in enumerate((-.22, 0, .22)):
        for i in range(20):
            t = a + i * .28 + j * .1
            if t + .3 < b: o.append(bola((.12 + (i % 9) * .02) * e, [dx, 2.4 * e, 0], ["#FF7A2E", "#FFB347", "#8C5A48"][(i + j) % 3], glow=2.2, fromMs=k(t), untilMs=k(min(b, t + 2.2)), moves=[dict(atMs=k(t), position=[dx * e, 2.4 * e, 0]), dict(atMs=k(t + 2.2), position=[dx * .4 * e, 4.6 * e, 0])]))
    return o
def PEDRAS(a, b, n=16, e=1.0):
    g = random.Random(4); o = []
    for i in range(n):
        t, x, z = g.uniform(a, b - .4), g.uniform(-2.8, 2.8), g.uniform(-.2, 1.5)
        o.append(bola(.05, [0, 2.4 * e, 0], "#FF8A3C", glow=1.6, fromMs=k(t), untilMs=k(min(b, t + 1.1)), moves=[dict(atMs=k(t), position=[0, 2.5 * e, 0]), dict(atMs=k(t + .5), position=[x * .55, 3.3 * e, z * .5]), dict(atMs=k(t + 1.1), position=[x, .1, z])]))
    return o
def ALDEIA(cor="#C9A877"): return [o for x, z, h, r in [(-1.5, -.2, .42, .2), (-.7, -.7, .46, -.1), (.2, -.4, .4, .3), (1.1, -.6, .42, -.3), (.7, .4, .4, .1), (-.9, .55, .38, -.2), (1.8, .1, .4, .2)] for o in casinha(x, z, h, r=r, cor=cor)]
def SOL(x, y, z, r=.42, cor="#FFB347", g=3, **a): return bola(r, [x, y, z], cor, glow=g, **a)
def GALINHA(x, y, z, cor="#F2EEE4", d=1):
    return [bola(.15, [x, y + .15, z], cor), bola(.085, [x + d * .13, y + .27, z + .02], cor), cil(.0, .08, .03, [x + d * .23, y + .26, z + .02], "#F0A030"), bloco([.06, .05, .02], [x + d * .13, y + .37, z + .02], "#C8322B"), bloco([.12, .1, .05], [x - d * .16, y + .24, z], cor)]
def MESA(x, z, w=1.0): return [bloco([w, .05, .6], [x, .56, z], "#6B4830")] + [cil(.03, .54, .03, [x + a, .28, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-.22, .22)]
def LIVRO(x, y, z): return [bloco([.17, .02, .24], [x - .09, y, z], "#F4EEDD"), bloco([.17, .02, .24], [x + .09, y, z], "#F4EEDD")]
def SALA(chuva=(0, 9)):
    o = [bloco([5.4, 2.6, .1], [0, 1.3, -1.35], "#3A2A2E"), bloco([1.0, 1.35, .04], [1.35, 1.45, -1.28], "#8FB3D6", glow=.5), bloco([.05, 1.35, .06], [1.35, 1.45, -1.25], "#22181A"), bloco([1.0, .05, .06], [1.35, 1.45, -1.25], "#22181A"), bloco([1.1, .95, .3], [-1.6, .5, -1.2], "#6A5B50"), bloco([.62, .5, .32], [-1.6, .32, -1.17], "#1A0F0B"), bola(.14, [-1.6, .2, -.98], "#FF8A3C", glow=3), luz([-1.6, .5, -.5], "#FF9A4A", 6, 3.5)]
    g = random.Random(2); a, b = chuva; t = a
    while t < b - .3:
        x = g.uniform(.9, 1.8); o.append(bloco([.012, .14, .01], [x, 2.05, -1.23], "#E6F2FF", glow=.8, fromMs=k(t), untilMs=k(t + .45), moves=[dict(atMs=k(t), position=[x, 2.05, -1.23]), dict(atMs=k(t + .45), position=[x - .06, .85, -1.23])])); t += .16
    return o
def EXPL(pos, *poses, e=.82, **a): return host("explorador", pos, *poses, scale=e, lit=.14, **a)

# 1 ================================================================ gancho
c = Cap(1, 56.6, dict(lightAt=[16600, 21000, 24200, 27000]))
c.foto("neve", 3.2, "milhoneve_frio", (.5, .55, 1.05), (.5, .6, 1.3), look="vivo")
c.globo("norte", 5.6, gc((0, -60, 40, 1.6, .05), (5.8, -73, 43, .5, .1)), (-50, 20), clouds=lv((0, .3)), exposure=1.1)
c.foto("cidade", 10.4, "woodstock", (.5, .5, 1.05), (.5, .55, 1.3))
c.maq("porta", 16.4, [-3.2, 1.7, 5.8], [-1.0, 1.35, 4.6], [-.4, .5, 0], [*CAMPO(13.6), *FAZENDA(13.6), *[m for z in (.2, .62, 1.04) for m in MILHO([-.6 + i * .45 for i in range(6)], z, branco=13.6)], *pessoa(-1.25, .1, "#B98A4A", 3, 1.25), *FLOCOS(10.4, 16.4)], bx(6.4, 3.6, "#1C1E22"), FRIO, fov=31, blur=1.2, reconstruction=True)
c.foto("q_sol", 20.8, "fumaca", (.5, .5, 1.05), (.5, .5, 1.35), look="vivo")
c.foto("q_fim", 24.0, "martin", (.5, .5, 1.05), (.45, .5, 1.25))
c.foto("q_frank", 26.8, "frank", (.5, .6, 1.02), (.5, .55, 1.2))
c.motion("promessa", 32.8, P("Suspeitos", qtd=5, alvo=3, alvoMs=c.r(30.8)))
c.motion("cem", 36.5, P("Contador", .5, .5, 1.5, valor=98, rotulo="anos até a resposta", durMs=2300, largura=560))
c.motion("ano", 40.6, P("AnoGigante", ano="1816", frase="O ano sem verão", foto=c.fig("hampstead", .5, .5, 1.1)))
c.foto("estrago", 43.0, "fome1817", (.5, .4, 1.05), (.5, .45, 1.25))
c.motion("erraram", 47.0, P("ListaRiscada", y=.5, s=1.45, largura=560, itens=[dict(texto="O Sol", emMs=c.r(43.3), riscaMs=c.r(45.5)), dict(texto="O fim do mundo", emMs=c.r(44.0), riscaMs=c.r(46.0))]), fundo="papel")
c.motion("pistas", 52.4, P("Investigacao", pistas=[pista(c, 280, 260, "fumaca", 47.3, "o Sol", -4), pista(c, 640, 400, "frank", 48.2, "o monstro", 3, y=.6), pista(c, 1000, 260, "milhoneve_frio", 49.1, "a neve", 4)], fios=[dict(de=0, ate=1, emMs=c.r(50.5)), dict(de=1, ate=2, emMs=c.r(51.0))]))
c.foto("telhado", 56.6, "pingente", (.5, .4, 1.05), (.5, .5, 1.35))
c.tx = [T(.3, 3.0, "6 de junho", eyebrow="1816", size=60), T(3.5, 5.4, "Quase verão", size=48), T(7.6, 9.9, "Está nevando", size=48), T(16.8, 20.6, "Por que o Sol tinha manchas?", position="top", size=36), T(21.1, 23.8, "Por que o fim do mundo?", position="top", size=38), T(24.4, 26.6, "E o Frankenstein?", position="top", size=40), T(28.2, 32.5, "O culpado", eyebrow="Agiu um ano antes", size=52, color="secondary"), T(52.7, 56.2, "Pista nº 1", size=52)]
c.so += [S("impacto", 0), S("vento", .4, durationMs=5000, volume=.7), S("vento", 10.5, durationMs=5500, volume=.6), S("impacto", 13.6, volume=.6), S("toque", 16.8), S("toque", 21.1), S("toque", 24.4), S("subida", 25.2, durationMs=1700), S("impacto", 27.0), S("impacto", 36.7), S("clique", 45.5), S("clique", 46.0), *[S("passagem", a, volume=.5) for a in (47.3, 48.2, 49.1)], S("impacto", 52.6, volume=.6)]
c.salva()

# 2 ================================================================ gelo ao meio-dia
c = Cap(2, 58.7, dict(already=4))
c.globo("ne", 3.6, gc((-2, -72, 41, .7, .1), (3.8, -71.5, 43.8, .32, .2)), (-80, 20), clouds=lv((0, .15)), exposure=1.1, pins=[pin([-71.7, 44.2], "Nova Inglaterra", .4)])
c.foto("medico", 9.9, "cottage", (.5, .5, 1.05), (.5, .5, 1.25))
c.motion("diario", 14.8, P("Trecho", antes="7 de junho de 1816. Frio extremo.", frase="Chão congelado, neve o dia todo.", depois="Pingentes de gelo na sombra, ao meio-dia.", marcaMs=c.r(11.5)), reconstruction=True)
c.foto("pingentes", 18.0, "pingente2", (.5, .4, 1.05), (.5, .5, 1.3))
c.motion("meiodia", 20.2, P("Relogio", .5, .5, 1.05, de=560, ate=720, durMs=1500))
c.foto("maio", 24.3, "milho", (.5, .5, 1.05), (.5, .6, 1.25), look="escuro")
c.maq("replanta", 29.5, [2.8, 1.6, 5.4], [1.0, 1.2, 4.2], [.2, .4, .2], [*CAMPO(27.9), *FAZENDA(27.9), *[m for z in (.2, .62, 1.04) for m in MILHO([-.9 + i * .45 for i in range(7)], z, branco=27.9, cresce=24.5)], *pessoa(2.2, .4, "#B98A4A", 3, 1.25), *FLOCOS(27.0, 29.5, 20)], bx(6.4, 3.6, "#1C1E22"), FRIO, fov=31, blur=1.2, reconstruction=True)
c.motion("meses", 32.9, P("Calendario", .5, .56, 1.25, folhas=["JUN", "JUL", "AGO"], durMs=c.r(32.0), faixa="GEADA"))
c.motion("queda", 40.7, P("Rolagem", .5, .5, 1.7, valores=["20°", "35°", "0°"], em=[100, c.r(35.8), c.r(39.3)], rotulo="no mesmo dia", tamanho=200, cor="#FF5A50"))
c.maq("amigo", 45.5, [-2.2, 1.5, 6.2], [.4, 1.4, 5.4], [.1, .8, 0], [*MESA(.4, 0, 1.5), modelo("lp.cake", [.4, .59, 0], .42), *pessoa(-.75, -.45, "#4A6B7A", 3, 1.35), *pessoa(1.55, -.35, "#8A5B7A", 0, 1.35), *pessoa(.4, -.75, "#C9943A", 1, 1.35), host("padrao", [-3.4, .02, .7], (0, "andando"), (42.7, "parado"), (43.4, "andando"), scale=.9, lit=.16, moves=mv((40.8, -3.4, .02, .7), (42.7, -1.0, .02, .7), (43.4, -1.0, .02, .7), (45.2, -3.6, .02, .7))), placa("FESTA DO VERÃO", [.4, 1.75, -1.1], 2.2, .42, 60, VM, glow=.6), luz([.4, 1.7, .8], "#FFC27A", 6, 4)], bx(5.6, 3.2), QUENTE, fov=31, blur=1.3)
c.foto("colheu", 48.0, "feno", (.45, .5, 1.05), (.55, .5, 1.25))
c.motion("quarto", 51.7, P("AnelBrilho", .5, .5, 1.4, ate=25, durMs=1500, sufixo="%", rotulo="do milho"))
c.foto("some", 54.2, "hampstead", (.4, .5, 1.05), (.6, .45, 1.2))
c.foto("sol", 58.7, "solhang", (.5, .5, 1.05), (.5, .5, 1.4), look="vivo")
c.tx = [T(3.9, 5.3, "7 de junho", size=52), T(5.7, 9.6, "Edward Holyoke", eyebrow="O médico do diário", size=46), T(15.1, 17.8, "30 cm", eyebrow="De gelo", size=60), T(20.5, 24.1, "Perdeu quase tudo", eyebrow="Maio", size=46), T(24.8, 27.6, "Segunda tentativa", size=44), T(43.0, 45.2, "Já vai?", size=46), T(52.0, 54.0, "Quem levou?", size=46), T(56.4, 58.5, "Ali em cima", size=48)]
c.so += [S("vento", 10.0, durationMs=4500, volume=.6), S("impacto", 15.1, volume=.6), S("clique", 19.8), S("impacto", 20.4, volume=.5), S("vento", 27.0, durationMs=2500, volume=.7), S("impacto", 27.9, volume=.7), *[S("clique", a) for a in (30.2, 31.0, 31.9)], S("impacto", 36.1, volume=.6), S("impacto", 39.3), S("toque", 42.7), S("passagem", 43.6), S("subida", 55.5, durationMs=1700), S("impacto", 57.3)]
c.salva()

# 3 ================================================================ o primeiro suspeito
c = Cap(3, 69.8, dict(already=4)); pay(c, (1, 56.0))
c.foto("nevoa", 6.1, "fumaca2", (.5, .5, 1.05), (.5, .5, 1.25))
c.foto("comum", 9.1, "lucerna", (.4, .5, 1.05), (.6, .5, 1.2))
c.motion("seca", 14.7, P("ListaRiscada", y=.5, s=1.5, largura=560, itens=[dict(texto="Chuva limpa?", emMs=c.r(9.5), riscaMs=c.r(12.0)), dict(texto="Vento leva?", emMs=c.r(10.3), riscaMs=c.r(13.9))]), fundo="papel")
c.foto("vermelho", 19.8, "solverm", (.5, .5, 1.05), (.5, .5, 1.4), look="vivo")
c.foto("manchas", 24.8, "fumaca", (.5, .5, 1.2), (.5, .5, 1.75), look="vivo")
c.motion("aviso", 30.9, P("Olho", .5, .44, 1.25, pisca=[900, 2600, 4300], cor="#FF5A50"))
c.motion("conta", 36.7, P("Fluxo", y=.5, s=1.45, largura=860, altura=220, nos=[dict(id="a", x=130, y=110, texto="Manchas", emMs=c.r(31.2)), dict(id="b", x=430, y=110, texto="Frio", emMs=c.r(32.3)), dict(id="c", x=730, y=110, texto="Caso fechado", emMs=c.r(34.8), cor=OURO)], ligacoes=[["a", "b"], ["b", "c"]]))
c.maq("doente", 41.1, [-1.8, 1.7, 5.2], [.8, 1.5, 4.2], [0, .7, 0], [modelo("furn.bedDouble", [0, .02, -.2], .95), SOL(0, .95, -.45, .36, "#FF8A3C", 2.2), bloco([.5, .04, .03], [.32, 1.0, -.05], "#F4F4F4", rotationY=.5), bola(.05, [.55, 1.0, .1], "#D3342B"), modelo("furn.cabinetBedDrawerTable", [1.35, .02, -.5], .5), cil(.07, .2, .06, [1.35, .64, -.5], "#CFE6F5"), luz([0, 1.5, .8], "#FFB36A", 5, 4)], rd(2.4), QUENTE, fov=32, blur=1.3)
c.foto("normais", 44.7, "fumaca", (.52, .5, 2.6), (.5, .5, 2.2), look="vivo")
c.motion("maio", 48.2, P("Calendario", .5, .56, 1.25, folhas=["MAR", "ABR", "MAI"], durMs=1500, faixa="1816"))
c.motion("ver", 52.7, P("Lupa", children=c.fig("fumaca", .5, .5, 1.15), onde=caminho((0, [260, 520]), (1600, [560, 330]), (2600, [640, 360]), (4500, [660, 350])), zoom=2.1, raio=190))
c.maq("caminho", 61.4, [-3.6, 1.7, 6.4], [-2.4, 1.5, 6.0], [.1, 1.0, 0], [SOL(-2.1, 1.2, 0, .5, "#FFC04A", 3.2), bola(.42, [2.1, 1.1, 0], "#2F6FB0"), *[bola(r, [2.1 + a, 1.1 + b, d], "#4C8A45") for r, a, b, d in ((.2, -.12, .16, .26), (.16, .16, -.1, .3), (.12, -.2, -.18, .25))], placa("SOL", [-2.1, .4, .3], .9, .36, 70, TINTA, glow=.5), placa("TERRA", [2.1, .4, .3], .9, .36, 70, TINTA, glow=.5),
      *[bloco([.08, 1.9, .34], [0, 3.4, -.5 + i * .34], "#A9A39A", moves=[dict(atMs=k(56.0 + i * .12), position=[0, 3.6, -.5 + i * .34]), dict(atMs=k(57.6 + i * .12), position=[0, 1.05, -.5 + i * .34])]) for i in range(4)], EXPL([-.95, .02, .9], (0, "parado"), (56.0, "apontando")), luz([-1.6, 1.9, -.6], "#FFC060", 3, 4)], bx(6.0, 2.6), CLARO, fov=31, blur=1.0)
c.foto("panico", 64.3, "martin", (.6, .5, 1.3), (.45, .5, 1.05))
c.motion("anuncio", 67.6, P("Jornal", manchete="O SOL VAI SE APAGAR", nome="O Correio", data="Verão de 1816", linhaFina="Profecia assusta a Europa"), reconstruction=True)
c.motion("data", 69.8, P("Calendario", .5, .56, 1.3, folhas=["16", "17", "18"], durMs=1100, faixa="JULHO"))
c.tx = [T(3.2, 5.9, "Névoa seca", eyebrow="Leste dos Estados Unidos", size=52), T(17.7, 19.6, "Vermelho e fraco", size=46), T(20.4, 24.5, "Manchas", eyebrow="Sem telescópio", size=56), T(25.9, 30.6, "Nunca olhe para o Sol", size=44, color="secondary"), T(37.0, 38.6, "O Sol pegou gripe?", position="top", size=40), T(41.5, 44.4, "Sempre existiram", size=46), T(45.2, 47.9, "Quase nenhuma", size=46), T(58.0, 61.1, "Uma cortina", position="top", size=50, color="primary")]
c.so += [S("vento", .2, durationMs=5500, volume=.6), S("clique", 12.0), S("clique", 13.9), S("impacto", 17.4, volume=.6), S("subida", 18.6, durationMs=1700), S("impacto", 20.4), S("toque", 25.9), *[S("toque", a) for a in (31.2, 32.3, 34.8)], S("clique", 45.4), S("subida", 54.4, durationMs=1700), S("impacto", 57.6), S("impacto", 64.5), S("clique", 67.9), S("impacto", 68.8)]
c.salva()

# 4 ================================================================ dezoito de julho
c = Cap(4, 68.0, dict(already=4, alreadyPaid=[1])); pay(c, (2, 46.4))
c.globo("italia", 5.6, gc((-2, 9, 38, 1.0, .1), (5.8, 11.8, 43.5, .38, .25)), (20, 20), clouds=lv((0, .15)), exposure=1.1, pins=[pin([11.3, 44.5], "Itália", .6)])
c.maq("apaga", 12.2, [-2.2, 1.6, 6.8], [.4, 1.5, 5.8], [0, 1.1, 0], [SOL(0, 2.1, -.8, .55, "#FFC04A", 3.6, untilMs=k(8.7)), SOL(0, 2.1, -.8, .55, "#B0442A", 1.2, fromMs=k(8.7), untilMs=k(10.2)), bola(.55, [0, 2.1, -.8], "#1D1A1C", fromMs=k(10.2)), luz([0, 2.0, .3], "#FFC060", 10, 6, untilMs=k(8.7)), luz([0, 2.0, .3], "#C8502E", 5, 5, fromMs=k(8.7), untilMs=k(10.2)), *povo(2, 9, .48, .9, .4, ("#6B5B8A", "#8A5B4A", "#4A6B7A"), e=.95)], bx(6.0, 3.4), dict(FRIO, ambient=.55), fov=31, blur=1.2, reconstruction=True)
c.motion("video", 15.4, P("Celular", .5, .56, 1, altura=640, children=c.fig("martin", .5, .5, 1.1)))
c.motion("jornal", 20.4, P("Jornal", manchete="FIM DO MUNDO TEM DATA", nome="Gazeta da Manhã", data="Julho de 1816", linhaFina="Sol se apagaria no dia 18"), reconstruction=True)
c.maq("reza", 25.0, [2.6, 1.7, 6.0], [.4, 1.4, 4.9], [0, .7, 0], [*povo(3, 8, .5, -.5, .55, ("#6B5B8A", "#8A5B4A", "#4A6B7A", "#7A7462"), e=.95), *[v for i in range(6) for v in vela(-1.9 + i * .76, 1.25, .26)], *[coluna(x, -1.2, 2.5) for x in (-2.2, -.75, .75, 2.2)], luz([0, .9, 1.3], "#FFB35C", 7, 4)], bx(5.6, 3.4), dict(QUENTE, ambient=.4), fov=31, blur=1.2, reconstruction=True)
c.foto("frio", 28.8, "hampstead", (.55, .5, 1.05), (.4, .5, 1.25), look="escuro")
c.foto("chove", 30.6, "dupre", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("brasa", 33.6, "solverm", (.5, .5, 1.5), (.5, .5, 1.1), look="vivo")
c.maq("duasvezes", 38.7, [-1.8, 1.4, 5.6], [.2, 1.4, 4.7], [.1, .9, 0], [placa("17 JUL", [.95, 1.2, -.4], 1.5, .7, 110, "#EFE8D8", color="#15181E"), host("padrao", [-.7, .02, .2], (0, "parado"), (35.8, "em_panico"), scale=.95, lit=.2), luz([.4, 1.8, .9], "#FFC27A", 5, 4)], rd(2.3), QUENTE, fov=32, blur=1.3)
c.maq("dia18", 46.2, [-1.2, 1.4, 7.0], [1.0, 1.4, 6.6], [0, 1.1, 0], [*ALDEIA("#BFB6A6"), SOL(0, 0, 0, .38, "#FFC04A", 3.4, moves=[dict(atMs=k(39.9 + i * .52), position=[-3.0 + i * .6, .25 + 2.3 * math.sin(math.pi * i / 10), -1.6]) for i in range(11)]), modelo("lp.tree_oak", [2.4, .02, -.4], 1.4), modelo("lp.tree_pine", [-2.5, .02, .1], 1.4)], bx(6.4, 3.4, GRAMA), dict(CLARO, background="#4A6C88"), fov=31, blur=1.0, reconstruction=True)
c.foto("acabou", 50.5, "cottage", (.4, .5, 1.05), (.6, .5, 1.2))
c.globo("suica", 53.4, gc((50, 9, 45, .8, .1), (53.6, 6.6, 46.4, .32, .25)), (15, 15), clouds=lv((0, .3)), exposure=1.0, pins=[pin(GENEBRA, "Genebra", 51.2)])
c.maq("galinhas", 57.1, [-1.7, 1.2, 4.4], [.5, 1.1, 3.7], [0, .75, 0], [bloco([4.2, 2.2, .1], [0, 1.1, -.8], "#4A3526"), *[bloco([.03, 2.2, .02], [-2 + i * .42, 1.1, -.74], "#2E2018") for i in range(10)], cil(.045, .02, .045, [0, .62, 0], "#7A5A3C"), bloco([3.4, .07, .1], [0, .62, 0], "#7A5A3C"), *[p for i, (x, cor) in enumerate(((-1.2, "#F2EEE4"), (-.55, "#B5673A"), (.1, "#F2EEE4"), (.75, "#D8B98A"), (1.35, "#8A4B2A"))) for p in GALINHA(x, .65, 0, cor, 1 if i % 2 else -1)], placa("12:00", [0, 1.42, -.6], 1.1, .46, 90, TINTA, glow=.7), lz(0, 1.4, 1.6, 1.2, 3.5, 4, "#8FB3E0")], bx(4.6, 2.6, "#5E4A30"), dict(FRIO, ambient=.75), fov=32, blur=1.2, reconstruction=True)
c.foto("velas", 61.0, "igreja_noite", (.5, .5, 1.05), (.5, .5, 1.25))
c.foto("poeta", 63.7, "villagrav", (.5, .5, 1.05), (.5, .55, 1.3))
c.foto("preso", 68.0, "orage", (.4, .5, 1.05), (.6, .5, 1.25))
c.tx = [T(6.0, 8.4, "18 de julho", eyebrow="O último dia", size=54), T(12.7, 15.2, "00:30", position="top", size=54), T(20.7, 22.0, "Tumulto", size=48), T(26.9, 28.6, "Julho, 1816", size=46), T(31.0, 33.4, "Uma brasa", size=48), T(39.0, 40.5, "18 de julho", position="top", size=46), T(46.5, 49.0, "Nada aconteceu", size=48, color="primary"), T(57.5, 60.7, "Velas ao meio-dia", size=46), T(61.4, 63.5, "Um poeta famoso", size=44)]
c.so += [S("impacto", 6.0, volume=.6), S("impacto", 8.7), S("impacto", 10.2), S("toque", 12.6), S("passagem", 15.5), S("impacto", 17.3, volume=.6), S("vento", 25.2, durationMs=8000, volume=.6), S("impacto", 35.8, volume=.7), S("subida", 40.4, durationMs=1700), S("impacto", 46.4, volume=.8), S("subida", 52.0, durationMs=1700), S("impacto", 53.7, volume=.7), S("toque", 57.4), S("vento", 63.8, durationMs=4000, volume=.8)]
c.salva()

# 5 ================================================================ a casa do lago
c = Cap(5, 80.6, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 63.9))
c.foto("lagoc", 3.9, "orage", (.55, .5, 1.25), (.45, .5, 1.05))
c.foto("byron", 6.1, "byron", (.5, .28, 1.02), (.5, .25, 1.15))
c.foto("casa", 12.3, "villa", (.5, .5, 1.05), (.5, .5, 1.3))
c.foto("chuva", 13.9, "nevasca", (.5, .5, 1.05), (.5, .5, 1.2))
c.motion("amigos", 20.6, P("Investigacao", pistas=[pista(c, 340, 330, "byron", 14.1, "Lord Byron", -4, 250, 290, y=.25), pista(c, 640, 350, "polidori", 16.5, "John Polidori, médico", 2, 250, 290, y=.3), pista(c, 940, 330, "percy", 18.2, "Percy Shelley, poeta", 4, 250, 290, y=.3)]))
c.foto("mary", 25.3, "mary", (.5, .28, 1.02), (.5, .25, 1.2))
c.motion("tres", 27.9, P("Calendario", .5, .56, 1.25, folhas=["1", "2", "3"], durMs=1500, faixa="DIAS PRESOS"), P("Chuva", qtd=120))
c.maq("leem", 34.8, [-2.0, 1.6, 5.4], [.6, 1.35, 4.3], [0, .8, -.3], [*SALA((27.9, 34.8)), *MESA(0, 0, 1.4), *LIVRO(0, .6, .05), *vela(-.45, 0, .2, .58), *vela(.45, -.05, .16, .58), *[o for x, z, cor, p in ((-1.0, .1, "#7A2E3A", 3), (-.45, -.6, "#2E4A6B", 3), (.5, -.6, "#4A4A52", 3), (1.05, .1, "#6B4A7A", 3), (.1, .75, "#2F6B5A", 3)) for o in pessoa(x, z, cor, p, 1.3)], luz([0, 1.1, .3], "#FFB35C", 6, 3)], bx(5.4, 3.2, "#2A1E1C"), dict(QUENTE, ambient=.38), fov=32, blur=1.3, reconstruction=True)
c.maq("menos", 38.2, [2.4, 1.5, 5.0], [.9, 1.2, 3.8], [.3, .7, 0], [*SALA((34.8, 38.2)), *[o for x in (-1.5, -.5, .5, 1.5) for o in MESA(x, .3, .8)], *[o for x, cor in ((-1.5, "#7A2E3A"), (-.5, "#2E4A6B"), (.5, "#4A4A52"), (1.5, "#6B4A7A")) for o in pessoa(x, -.2, cor, 3, 1.3)], *[bloco([.3, .012, .22], [x, .6 + j * .016, .3], "#F4EEDD", fromMs=k(35.0 + j * .3)) for x in (-1.5, -.5, .5) for j in range(6)], bloco([.3, .012, .22], [1.5, .6, .3], "#F4EEDD"), luz([1.5, 1.3, .8], "#FFD9A0", 4, 2.2, fromMs=k(36.8))], bx(5.4, 3.2, "#2A1E1C"), dict(QUENTE, ambient=.4), fov=32, blur=1.2, reconstruction=True)
c.motion("pergunta", 44.1, P("Baloes", .5, .5, 1.35, itens=[dict(texto="E a história?", lado="e", emMs=c.r(38.4)), dict(texto="Ainda não.", lado="d", emMs=c.r(40.2)), dict(texto="E hoje?", lado="e", emMs=c.r(41.5)), dict(texto="Também não.", lado="d", emMs=c.r(42.6))]), fundo="losangos")
c.foto("licao", 48.3, "villagrav", (.5, .55, 1.3), (.5, .5, 1.05))
c.motion("corpo", 54.5, P("Batimento", .5, .5, 1.3, largura=900, altura=260, cor="#7FE3F2", forca=caminho((0, 0), (c.r(52.0), 0), (c.r(52.6), .4), (c.r(53.6), 1))))
c.foto("naodorme", 59.3, "fuseli", (.5, .5, 1.05), (.45, .5, 1.3))
c.foto("visao", 63.7, "frank", (.5, .6, 1.05), (.5, .66, 1.35))
c.foto("nasceu", 65.9, "frankpag", (.5, .3, 1.02), (.5, .3, 1.15))
c.foto("vampiro", 70.9, "vampiro", (.5, .3, 1.02), (.5, .32, 1.2))
c.foto("dois", 73.6, "orage", (.5, .5, 1.05), (.5, .45, 1.2), look="escuro")
c.foto("fora", 80.6, "fome1817", (.5, .5, 1.05), (.5, .4, 1.35), look="escuro")
c.tx = [T(.4, 3.6, "Lago de Genebra", eyebrow="Junho de 1816", size=48), T(4.2, 5.9, "Lord Byron", size=52), T(6.6, 9.6, "Villa Diodati", eyebrow="Alugada para o verão", size=50), T(10.0, 12.1, "Sol, barco, sossego?", size=42), T(20.9, 25.0, "Mary, 18 anos", eyebrow="Mais tarde, Mary Shelley", size=48), T(31.3, 34.5, "Valendo", eyebrow="Uma história cada", position="top", size=46), T(36.9, 38.0, "Página em branco", position="top", size=40), T(45.0, 48.0, "Turma difícil", size=46), T(49.2, 51.5, "De madrugada", position="top", size=40), T(56.3, 59.0, "O pesadelo", eyebrow="Pintura de Fuseli, 1781", size=48), T(59.7, 63.4, "A visão de Mary", eyebrow="Gravura do livro, 1831", size=46), T(64.1, 65.7, "Frankenstein", eyebrow="Publicado em 1818", size=48), T(66.4, 70.5, "O primeiro vampiro moderno", eyebrow="Polidori, 1819", size=40), T(71.2, 73.4, "2 monstros", size=52), T(78.4, 80.3, "Fome", size=60, color="secondary")]
c.so += [S("vento", .2, durationMs=4000, volume=.7), S("impacto", 4.1, volume=.6), S("vento", 12.3, durationMs=2000, volume=.8), *[S("passagem", a, volume=.5) for a in (14.1, 16.5, 18.2)], S("impacto", 20.9, volume=.6), *[S("clique", a) for a in (26.0, 26.7, 27.3)], S("impacto", 32.9, volume=.6), *[S("toque", a) for a in (38.4, 40.2, 41.5, 42.6)], S("subida", 51.0, durationMs=1700), S("impacto", 53.6), S("vento", 54.6, durationMs=5000, volume=.6), S("subida", 62.0, durationMs=1700), S("impacto", 63.9), S("impacto", 66.2, volume=.6), S("impacto", 78.3)]
c.salva()

# 6 ================================================================ o preço da aveia
c = Cap(6, 64.6, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("aveia", 4.8, P("Barras3D", .5, .53, 1.25, altura=300, dados=[dict(v=12, rotulo="1815", texto="12¢", cor="#4C8FD6"), dict(v=92, rotulo="1816", texto="92¢", cor="#FF5A50")]))
c.foto("cavalo", 8.8, "cavalos", (.5, .5, 1.05), (.5, .5, 1.25))
c.motion("gasolina", 13.0, P("Rolagem", .5, .5, 1.7, valores=["R$ 6", "R$ 46"], em=[100, c.r(11.8)], rotulo="o litro, na mesma conta", tamanho=230, cor=OURO))
c.foto("guerra", 17.3, "feridos", (.45, .5, 1.05), (.55, .5, 1.25))
c.maq("padaria", 20.3, [-2.6, 1.8, 6.0], [-.4, 1.5, 5.0], [.1, .7, 0], [bloco([2.2, 1.4, 1.0], [0, .72, -1.0], "#C9A877"), bloco([2.4, .12, 1.2], [0, 1.45, -1.0], "#8E3B2E"), placa("PADARIA", [0, 1.72, -.5], 1.6, .42, 70, VM, glow=.6), bloco([.5, .85, .05], [0, .45, -.48], "#4A3022"), bloco([.55, .5, .05], [-.7, .75, -.48], "#F0D9A0", glow=.6), bloco([.55, .5, .05], [.7, .75, -.48], "#F0D9A0", glow=.6), placa("SEM PÃO", [0, .95, -.42], .7, .24, 60, TINTA, glow=.6), *povo(3, 9, .5, .05, .5, ("#6B5B8A", "#8A5B4A", "#4A6B7A", "#7A7462"), e=.95)], bx(6.0, 3.6), CLARO, fov=31, blur=1.2, reconstruction=True)
c.foto("irlanda", 25.6, "irlanda", (.5, .5, 1.05), (.5, .5, 1.3))
c.maq("malas", 30.5, [-2.6, 1.4, 6.4], [.4, 1.3, 5.6], [0, .7, 0], [*CAMPO(0), *anda(CARROCA(), (25.6, -1.6, 0, .4), (30.5, .5, 0, .4)), *anda([*pessoa(1.15, .5, "#B98A4A", 3, 1.2), *pessoa(1.5, .2, "#7A4A5A", 3, 1.1), *pessoa(1.75, .6, "#5A6B8A", 3, .8)], (25.6, -1.6, 0, .4), (30.5, .5, 0, .4)), modelo("lp.tree_pine", [-2.4, .02, -1.0], 1.6), modelo("lp.tree_pine", [2.4, .02, -1.1], 1.8), *FLOCOS(25.6, 30.5, 18)], bx(6.4, 3.6, "#1C1E22"), FRIO, fov=31, blur=1.2, reconstruction=True)
c.foto("oeste", 33.7, "estrada", (.4, .5, 1.05), (.6, .5, 1.25))
c.globo("mapa", 44.7, gc((33.5, -72, 38, 1.5, .05), (36.6, -60, 42, 1.4, .05), (39.8, 5, 45, 1.3, .05), (41.4, 105, 32, 1.4, .05), (44.9, 82, 24, 1.3, .05)), [(-50, 10, 33.5), (20, 10, 38.5), (95, 10, 41)], clouds=lv((0, .2)), exposure=1.1, pins=[pin(ALBANY, "Estados Unidos", 35.5), pin([-8, 53.3], "Irlanda", 37.3), pin([8.2, 46.8], "Suíça", 38.7), pin([115.9, 28.7], "China", 40.9), pin([85, 25.5], "Índia", 42.4)])
c.motion("tamanho", 48.4, P("ListaRiscada", y=.5, s=1.45, largura=520, itens=[dict(texto="Uma nuvem", emMs=c.r(44.9), riscaMs=c.r(45.9)), dict(texto="Uma região", emMs=c.r(46.6), riscaMs=c.r(47.7))]), fundo="papel")
c.globo("planeta", 51.2, gc((48.2, 60, 15, 2.6, .0), (51.4, 90, 5, 2.2, .0)), (100, 10), clouds=lv((0, .5)), exposure=1.05)
c.motion("quem", 54.7, P("Suspeitos", qtd=5))
c.motion("volta", 59.3, P("Rolagem", .5, .5, 1.8, valores=["1816", "1815"], em=[100, c.r(57.4)], rotulo="volte um ano", tamanho=230, cor="#FF5A50"))
c.motion("barulho", 64.6, P("Espectro", .5, .48, 1.4, barras=48, largura=760, altura=240, cor="#FFB35C"))
c.tx = [T(5.2, 8.5, "Aveia", eyebrow="O combustível de 1816", size=54), T(13.4, 15.6, "Fim das guerras", eyebrow="Napoleão", size=46), T(16.0, 17.1, "Falta pão", size=46), T(21.5, 25.3, "Fome e tifo", eyebrow="Gravura de outra fome, em 1847", size=46), T(28.4, 30.2, "Rumo ao oeste", position="top", size=44), T(30.9, 33.4, "Em busca do verão", size=46), T(48.7, 50.9, "O planeta inteiro", position="top", size=46, color="primary"), T(51.5, 54.4, "Quem alcança tudo isso?", size=42), T(60.0, 64.2, "Um barulho", eyebrow="A pista que falta", size=48)]
c.so += [S("impacto", 1.6, volume=.6), S("impacto", 3.0), S("impacto", 11.8), S("impacto", 15.9, volume=.6), S("vento", 25.7, durationMs=5000, volume=.6), *[S("toque", a) for a in (35.5, 37.3, 38.7, 40.9, 42.4)], S("clique", 45.9), S("clique", 47.7), S("subida", 49.7, durationMs=1700), S("impacto", 51.4), S("impacto", 57.4), S("impacto", 59.6), S("impacto", 62.2)]
c.salva()

# 7 ================================================================ a batalha que não existia
c = Cap(7, 58.7, dict(already=4, alreadyPaid=[1, 2, 3]))
c.globo("java", 5.6, gc((-2, 108, -2, 1.0, .05), (5.8, 110.4, -7.2, .4, .2)), [(120, 0, 0), (45, 0, 5.6)], clouds=lv((0, .2)), exposure=1.1, pins=[pin(JAVA, "Java", .4)])
c.maq("tiros", 8.2, [-1.6, 1.3, 6.4], [.2, 1.2, 5.8], [0, .9, -.6], [cil(.02, 1.3, 1.6, [-1.6, .65, -1.4], "#16202B"), cil(.02, 1.7, 1.9, [.6, .85, -1.7], "#131B25"), cil(.02, 1.0, 1.4, [2.2, .5, -1.2], "#18232F"), *[modelo("lp.tree_palm", [x, .02, z], h) for x, z, h in ((-2.0, .4, 1.6), (1.8, .5, 1.8), (-1.2, .9, 1.2))], *[luz([x, 1.9, -2.6], "#FFB060", 40, 7, fromMs=k(t), untilMs=k(t + .16)) for x, t in ((-1.5, 6.6), (1.2, 7.0), (.2, 7.4), (-.8, 7.75))]], bx(6.4, 3.8, "#1E2A22"), dict(NOITE, ambient=.7), fov=32, blur=1.0, reconstruction=True)
c.foto("ingleses", 13.2, "raffles", (.5, .3, 1.02), (.5, .27, 1.2))
c.maq("tropa", 16.6, [-3.0, 1.3, 5.6], [.2, 1.2, 4.8], [0, .5, 0], [*anda(povo(3, 7, .5, -.4, .42, ("#B5302A",), e=1.05), (13.2, -1.6, 0, 0), (16.6, .5, 0, 0)), *anda([cil(.012, 1.5, .012, [1.9, .77, 0], "#5A3E22"), bloco([.7, .42, .02], [1.55, 1.3, 0], "#C8322B")], (13.2, -1.6, 0, 0), (16.6, .5, 0, 0)), *[modelo("lp.tree_palm", [x, .02, -1.2], h) for x, h in ((-2.4, 1.8), (-.4, 2.0), (1.9, 1.7))]], bx(6.4, 3.4, "#3C4A2E"), dict(QUENTE, ambient=.6), fov=31, blur=1.2, reconstruction=True)
c.foto("barcos", 19.4, "naufragio", (.4, .5, 1.05), (.6, .5, 1.25))
c.motion("nada", 24.2, P("ListaRiscada", y=.5, s=1.45, largura=560, itens=[dict(texto="Batalha", emMs=c.r(19.6), riscaMs=c.r(21.3)), dict(texto="Navio em perigo", emMs=c.r(22.0), riscaMs=c.r(23.4))]), fundo="papel")
c.maq("cinza", 27.7, [2.2, 1.5, 6.0], [.3, 1.3, 5.0], [0, .6, 0], [*ALDEIA("#A79A86"), *[modelo("lp.tree_palm", [x, .02, -1.2], h) for x, h in ((-2.3, 1.8), (2.4, 1.6))], *FLOCOS(24.2, 27.7, 60, "#9A9690", 2.6, 7, .03), *FLOCOS(24.2, 27.7, 40, "#6E6A66", 2.6, 9, .025)], bx(6.4, 3.4, "#57544E"), dict(NOITE, ambient=.8, key="#C9BBA8"), fov=31, blur=1.2, reconstruction=True)
c.motion("cinco", 32.2, P("Calendario", .5, .56, 1.3, folhas=["5", "6", "7", "8", "9", "10"], durMs=c.r(29.6), faixa="ABRIL"))
c.globo("sumatra", 37.8, gc((32, 114, -6, .9, .05), (38, 108, -3, 1.0, .1)), (115, 0), clouds=lv((0, .15)), exposure=1.1, pins=[pin(TAMB, "A explosão", 32.6), pin(TRUMON, "Sumatra", 33.8)], routes=[rota(33.2, 36.0, TAMB, [108, -3.2], TRUMON)])
c.globo("brasil", 41.5, gc((37.5, -48, -22, 1.0, .05), (41.7, -44, -20, .85, .1)), (-45, -10), clouds=lv((0, .1)), exposure=1.1, pins=[pin([-51.2, -30], "Porto Alegre", 38.0), pin([-37.1, -10.9], "Aracaju", 39.9)], routes=[rota(38.5, 40.3, [-51.2, -30], [-44.5, -20.5], [-37.1, -10.9])])
c.maq("montanha", 45.0, [-1.8, 1.8, 8.2], [.2, 2.0, 7.0], [0, 1.4, 0], [*VULCAO(lava=False), cil(.12, .06, .13, [0, 2.4, 0], "#FF7A2E", glow=4, fromMs=k(43.3)), luz([0, 2.9, .5], "#FF6A2A", 14, 6, fromMs=k(43.3)), *COLUNAS(43.3, 45.0)], bx(6.4, 4.0, "#24303A"), dict(FOGO, ambient=.3), fov=32, blur=1.0, reconstruction=True)
c.foto("cortina", 51.3, "fuego", (.5, .6, 1.05), (.5, .45, 1.3), look="vivo")
c.foto("antes", 53.0, "java", (.5, .5, 1.05), (.5, .5, 1.2))
c.globo("ninguem", 58.7, gc((52.8, 112, -5, 1.6, .05), (55.4, 30, 25, 2.2, .0), (58.9, -35, 40, 1.8, .0)), [(80, 0, 52.8), (-20, 10, 57)], clouds=lv((0, .3)), exposure=1.05, pins=[pin(NY, "Nova York", 54.1), pin(GENEBRA, "Genebra", 54.9)])
c.tx = [T(3.0, 5.4, "5 de abril de 1815", eyebrow="Um ano antes", size=48), T(6.0, 8.0, "Canhões?", position="top", size=54, color="secondary"), T(8.7, 12.9, "Thomas Raffles", eyebrow="Governava Java pelos ingleses", size=46), T(13.6, 16.3, "Para onde?", position="top", size=46), T(16.9, 19.1, "Procura no mar", size=44), T(24.6, 27.4, "Cinza", position="top", size=54), T(33.6, 37.5, "{n} km", eyebrow="Dava para ouvir", size=54, counter=dict(**{"from": 0, "to": 2600}, startMs=k(33.9), endMs=k(36.2))), T(43.5, 44.8, "Uma montanha", size=50, color="primary"), T(47.4, 51.0, "A cortina começa aqui", size=44), T(55.3, 58.3, "Nem sinal da notícia", size=42)]
c.so += [*[S("impacto", a, volume=.8) for a in (6.6, 7.0, 7.4, 7.75)], S("passagem", 13.3), S("vento", 16.7, durationMs=2700, volume=.7), S("clique", 21.3), S("clique", 23.4), S("vento", 24.3, durationMs=3500, volume=.8), *[S("clique", a) for a in (28.3, 28.8, 29.3)], S("impacto", 30.8), S("impacto", 33.2, volume=.7), S("impacto", 38.5, volume=.6), S("toque", 39.9), S("subida", 41.7, durationMs=1600), S("impacto", 43.3), S("vento", 45.2, durationMs=6000, volume=.7), S("impacto", 51.4, volume=.6)]
c.salva()

# 8 ================================================================ o culpado
c = Cap(8, 88.6, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("tambora", 3.0, "tespaco", (.5, .5, 1.05), (.5, .5, 1.35))
c.maq("alta", 9.6, [-2.6, 1.6, 8.2], [.4, 1.7, 7.2], [0, 1.2, 0], [*VULCAO(), bloco([.03, 2.35, .03], [2.35, 1.2, .3], "#FF5A50", glow=1), bloco([.2, .03, .03], [2.35, 2.36, .3], "#FF5A50", glow=1), bloco([.2, .03, .03], [2.35, .04, .3], "#FF5A50", glow=1), placa("4.300 m", [2.35, 2.75, .3], 1.2, .38, 76, TINTA, glow=.6, fromMs=k(7.4)), *[modelo("lp.tree_palm", [x, .02, z], .5) for x, z in ((-2.2, .9), (-1.8, 1.4), (1.5, 1.5), (.4, 1.8), (-.7, 1.7))]], bx(6.4, 4.2, "#2A5A78"), CLARO, fov=32, blur=1.0, reconstruction=True)
c.maq("noite", 15.8, [2.2, 1.5, 8.4], [.2, 2.0, 7.2], [0, 1.9, 0], [*VULCAO(lava=True), *COLUNAS(10.9, 15.8), *PEDRAS(14.1, 15.8, 22)], bx(6.4, 4.2, "#1A2A38"), FOGO, fov=34, blur=1.0, reconstruction=True)
c.maq("redemoinho", 19.2, [-2.4, 1.5, 6.4], [.4, 1.5, 5.4], [0, .9, 0], [*ALDEIA("#A79A86")[:8], *[dict(o, moves=[dict(atMs=k(16.2), position=o["position"])] + [dict(atMs=k(16.2 + j * .28), position=[1.0 * math.cos(j * .9 + i // 2 * 2.1) * (.5 + j * .06), .3 + j * .24 + .1 * (i % 2), 1.0 * math.sin(j * .9 + i // 2 * 2.1) * (.5 + j * .06)]) for j in range(1, 11)]) for i, o in enumerate(ALDEIA("#C9A877")[8:14])], *[modelo("lp.tree_palm", [x, .02, z], 1.2, moves=[dict(atMs=k(16.2), position=[x, .02, z])] + [dict(atMs=k(16.3 + j * .3), position=[.9 * math.cos(j + x), .3 + j * .25, .9 * math.sin(j + x)]) for j in range(1, 10)]) for x, z in ((1.6, .6), (-1.9, .9))], *[cil(.08 + i * .07, .16, .06 + i * .07, [0, .12 + i * .26, 0], "#8C8A86") for i in range(9)]], bx(6.4, 3.6, "#3A3A36"), dict(NOITE, ambient=.8, key="#D9A27A"), fov=33, blur=1.2, reconstruction=True)
c.foto("avalanche", 22.7, "mayon", (.5, .4, 1.05), (.5, .55, 1.3))
c.maq("terco", 26.1, [-1.8, 1.9, 8.0], [.2, 2.2, 6.8], [0, 1.2, 0], [*VULCAO(some=24.1), *[bola(.35 + .05 * (i % 3), [-.8 + i * .32, 1.9 + .2 * (i % 2), .3], "#55504C", untilMs=k(24.1)) for i in range(6)], bloco([.03, 2.35, .03], [2.35, 1.2, .3], "#8C8A86"), bloco([.05, .92, .05], [2.35, 1.9, .3], "#FF5A50", glow=1.6, fromMs=k(24.4))], bx(6.4, 4.2, "#2A3A48"), dict(CLARO, key="#FFD0A8"), fov=32, blur=1.0, reconstruction=True)
c.foto("buraco", 29.7, "tcaldeira", (.5, .5, 1.05), (.5, .5, 1.3))
c.foto("maior", 32.9, "tgrav", (.5, .5, 1.02), (.5, .45, 1.2))
c.maq("povo", 38.0, [2.4, 1.5, 6.2], [.4, 1.3, 5.0], [0, .5, 0], [*ALDEIA(), *[modelo("lp.tree_palm", [x, .02, z], h) for x, z, h in ((-2.4, -.9, 1.8), (2.4, -.9, 1.7), (2.6, .8, 1.3))], *[o for x, z, cor in ((-.1, .7, "#B5673A"), (.3, .95, "#3F7A6B"), (-1.7, .9, "#C9943A"), (1.4, .8, "#7A4A8A")) for o in pessoa(x, z, cor, 1, .8)], bloco([.3, .24, .26], [-.55, .14, 1.1], "#8A6238"), bloco([.24, .2, .22], [-.28, .12, 1.22], "#A47A48"), bola(.13, [-.02, .12, 1.12], "#D9C08A"), luz([0, 1.4, .8], "#FFC27A", 4, 4)], bx(6.4, 3.4, "#5A5A38"), dict(QUENTE, ambient=.6), fov=31, blur=1.2, reconstruction=True)
c.motion("lingua", 42.3, P("TituloAreia", texto="UMA LÍNGUA", corpo=130, durMs=1200, saiMs=c.r(40.0)))
c.motion("mortos", 48.4, P("Contador", .5, .5, 1.5, valor=71000, rotulo="mortos, no mínimo", durMs=c.r(46.6), largura=600))
c.foto("fomepos", 53.8, "tcamadas", (.5, .5, 1.05), (.5, .5, 1.3), look="escuro")
c.foto("aqui", 56.1, "tpano", (.35, .5, 1.05), (.65, .5, 1.2))
c.maq("veu", 67.0, [-2.6, 1.6, 7.6], [.6, 2.0, 6.8], [0, 1.6, 0], [*VULCAO(e=.55, x=-1.9, some=0), bloco([6.2, .06, 1.6], [0, .03, 0], "#3E5A3A"), *[bola(.2 + .06 * (i % 3), [-2.4 + i * .5, 1.5 + .06 * (i % 2), .1], "#DDE6EE") for i in range(11)], *FLOCOS(56.1, 59.5, 26, "#6E6A66", 1.6, 5, .03), *[bola(.07, [-1.9, .9, 0], "#E8C85A", glow=1.4, fromMs=k(58.6 + i * .22), moves=[dict(atMs=k(58.6 + i * .22), position=[-1.9, .9, 0]), dict(atMs=k(60.4 + i * .22), position=[-1.9, 2.75, 0]), dict(atMs=k(62.6 + i * .22), position=[-1.9 + .32 * (i + 1), 2.75, 0])]) for i in range(12)],
      bloco([5.8, .05, 1.3], [0, 2.75, 0], "#E8C85A", glow=.7, fromMs=k(64.6)), placa("NUVENS", [2.2, 1.0, .5], 1.0, .32, 60, TINTA, glow=.5), placa("40 KM", [2.2, 2.42, .5], 1.0, .34, 70, VM, glow=.6, fromMs=k(60.4))], bx(6.4, 2.6), dict(CLARO, focus=[0, 1.6, 0]), fov=33, blur=.8, reconstruction=True)
c.globo("voltamundo", 71.7, gc((66.8, 115, -5, 2.0, .0), (71.9, -40, 25, 2.2, .0)), [(110, 0, 66.8), (-40, 0, 71.7)], clouds=lv((0, .3), (71, .8)), exposure=1.0)
c.motion("meio", 77.1, P("Rolagem", .5, .5, 1.8, valores=["0,0°", "0,5°"], em=[100, c.r(73.7)], rotulo="a menos, em média", tamanho=230, cor="#7FE3F2"))
c.foto("europa", 80.9, "verao", (.5, .45, 1.02), (.5, .5, 1.2))
c.foto("l_nevoa", 82.6, "fumaca2", (.5, .5, 1.05), (.5, .5, 1.15))
c.foto("l_sol", 84.3, "fumaca", (.5, .5, 1.3), (.5, .5, 1.5), look="vivo")
c.foto("l_neve", 86.0, "milhoneve_frio", (.5, .55, 1.1), (.5, .55, 1.25), look="vivo")
c.foto("l_veu", 88.6, "pinveu", (.5, .5, 1.05), (.5, .5, 1.2))
c.tx = [T(.3, 2.8, "Tambora", eyebrow="Sumbawa, Indonésia", size=60, color="primary"), T(10.0, 13.8, "10 de abril de 1815", position="top", size=44), T(19.6, 22.4, "Rocha fervendo", eyebrow="Foto: vulcão Mayon", size=46), T(24.5, 25.9, "Sumiu um terço", position="top", size=46, color="secondary"), T(26.4, 29.4, "6 km", eyebrow="A cratera", size=60), T(30.1, 32.6, "A maior já registrada", eyebrow="Gravura do século 19", size=42), T(33.4, 37.6, "O povo de Tambora", position="top", size=44), T(48.7, 53.4, "Fome e doença", eyebrow="A maior parte", size=48), T(54.2, 55.9, "Foi aqui", size=50), T(63.8, 66.7, "Lá em cima, sem chuva", size=42), T(67.4, 71.4, "Um véu", eyebrow="Por anos", size=56, color="primary"), T(77.4, 80.6, "O verão mais frio", eyebrow="Europa, 1816", size=44), T(86.3, 88.3, "O mesmo véu", eyebrow="Visto do espaço em 1991", size=46, color="primary")]
c.so += [S("impacto", .2), S("subida", 9.4, durationMs=1600), S("impacto", 11.1), S("vento", 11.2, durationMs=8000, volume=.9), *[S("impacto", a, volume=.6) for a in (14.4, 15.0, 15.5)], S("impacto", 19.4, volume=.8), S("vento", 19.5, durationMs=4000, volume=.9), S("impacto", 24.1), S("impacto", 27.6, volume=.6), S("vento", 40.0, durationMs=2300, volume=.7), S("impacto", 46.7), S("impacto", 54.0, volume=.7), S("subida", 58.7, durationMs=1800), S("impacto", 64.6, volume=.7), S("impacto", 73.8, volume=.6), S("toque", 81.0), S("toque", 82.7), S("toque", 84.4), S("impacto", 86.1)]
c.salva()

# 9 ================================================================ quem juntou as pistas
c = Cap(9, 97.0, dict(already=4, alreadyPaid=[1, 2, 3]))
c.globo("navio", 4.8, gc((-2, 85, -5, 2.2, .0), (5, 20, 5, 2.2, .0)), [(70, 0, 0), (10, 0, 4)], clouds=lv((0, .25)), exposure=1.05, pins=[pin(TAMB, "Tambora", .2), pin([0, 51.5], "Europa", 3.0)], routes=[rota(.6, 4.6, TAMB, [80, -15], [40, -33], [18, -36], [-12, -5], [-16, 28], [0, 50])])
c.motion("viu", 10.9, P("AntesDepois", camadas=[dict(conteudo=c.fig("fuego", .5, .5, 1.1), rotulo="Viram o fogo"), dict(conteudo=c.fig("milhoneve_frio", .5, .55, 1.1), rotulo="Viram a neve")], cortes=[caminho((0, 1), (c.r(7.6), 1), (c.r(8.6), .5))]))
c.motion("hump", 17.7, P("Dossie", codigo="1913", linhas=[dict(rotulo="NOME:", valor="William Humphreys"), dict(rotulo="PAÍS:", valor="Estados Unidos"), dict(rotulo="SUSPEITO:", valor="vulcões")], carimbo="CASO REABERTO", carimboMs=c.r(16.6)), reconstruction=True)
c.motion("anos", 20.4, P("LinhaDoTempo", paradas=[dict(ano=1815, emMs=100, titulo="Tambora"), dict(ano=1913, emMs=1500, titulo="A explicação")], pxPorAno=14, passo=10))
c.foto("groen", 22.9, "groen3", (.4, .5, 1.05), (.6, .5, 1.2))
c.foto("camada", 26.4, "nucleo2", (.4, .5, 1.05), (.6, .5, 1.3))
c.foto("pico", 33.3, "sulfato_g", (.5, .5, 1.0), (.55, .5, 1.12), look="vivo")
c.foto("pina", 37.0, "pin2", (.5, .5, 1.05), (.5, .45, 1.25))
c.foto("pinb", 39.2, "pin1", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("pinveu", 41.8, "pinveu", (.4, .5, 1.05), (.6, .5, 1.25))
c.globo("pe", 45.1, gc((41.5, -45, -14, 1.2, .05), (45.3, -38, -8.5, .45, .15)), (-45, -10), clouds=lv((0, .1)), exposure=1.1, pins=[pin([-36.5, -8.4], "Pernambuco", 43.4)])
c.foto("seca", 47.2, "seca1", (.5, .5, 1.05), (.5, .6, 1.2))
c.foto("revolucao", 50.8, "bandeiras", (.5, .5, 1.05), (.5, .45, 1.2))
c.motion("prova", 57.0, P("ListaRiscada", y=.5, s=1.5, largura=480, itens=[dict(texto="A data", emMs=c.r(51.2)), dict(texto="A prova", emMs=c.r(52.2), riscaMs=c.r(55.6))]), fundo="papel")
c.foto("voltou", 62.5, "milho", (.5, .5, 1.25), (.5, .5, 1.05), look="vivo")
c.foto("limpou", 67.1, "abril", (.4, .5, 1.05), (.6, .5, 1.2), look="vivo")
c.maq("manha", 71.8, [-3.0, 1.6, 5.8], [-1.2, 1.3, 4.6], [-.4, .5, 0], [*CAMPO(0), *FAZENDA(0), *[cil(.012, h, .045, [-.6 + i * .45 + dx, .06 + h / 2, z], cor) for z in (.2, .62, 1.04) for i in range(6) for dx, h, cor in ((0, .42, NEVE), (-.07, .26, "#73B050"), (.07, .3, NEVE))], *pessoa(-1.25, .1, "#B98A4A", 3, 1.25), *FLOCOS(67.1, 71.8, 24)], bx(6.4, 3.6, "#1C1E22"), FRIO, fov=31, blur=1.2, reconstruction=True)
c.foto("procura", 77.0, "solhang", (.5, .5, 1.05), (.5, .5, 1.3), look="vivo")
c.foto("montanha", 82.9, "tpano", (.65, .5, 1.05), (.35, .5, 1.25))
c.maq("fim", 90.4, [1.2, 1.3, 4.8], [-.6, 1.6, 7.0], [-.2, .5, 0], [*CAMPO(0), *FAZENDA(0), *[cil(.012, h, .045, [-.6 + i * .45 + dx, .06 + h / 2, z], cor) for z in (.2, .62, 1.04) for i in range(6) for dx, h, cor in ((0, .42, NEVE), (-.07, .26, "#73B050"), (.07, .3, NEVE))], *FLOCOS(82.9, 90.4, 44, sem=3)], bx(6.4, 3.6, "#1C1E22"), FRIO, fov=31, blur=1.2, reconstruction=True)
c.foto("tela_final", 97.0, "lucerna", (.5, .5, 1.05), (.5, .45, 1.18))
c.tx = [T(2.6, 4.5, "Meses de viagem", size=44), T(20.8, 22.7, "A prova no gelo", size=46), T(24.2, 26.1, "Cada ano, uma camada", size=40), T(27.0, 30.4, "Depois de 1815", eyebrow="Enxofre no gelo", size=46, color="primary"), T(31.0, 33.0, "Impressão digital", size=46), T(33.7, 36.7, "Pinatubo", eyebrow="Filipinas, 1991", size=54), T(39.6, 41.6, "≈ 0,5 °C a menos", size=46), T(45.4, 47.0, "Seca de 1816", size=46), T(47.6, 50.4, "Revolução de 1817", eyebrow="Pernambuco", size=46), T(58.8, 62.2, "Voltou", eyebrow="O verão", size=56, color="primary"), T(72.2, 74.0, "Em quem pôr a culpa?", size=42), T(77.6, 82.4, "Do outro lado do planeta", size=42, color="primary")]
c.so += [S("passagem", .4), S("impacto", 8.0, volume=.6), S("impacto", 16.6), S("clique", 18.0), S("impacto", 19.4, volume=.6), S("vento", 20.6, durationMs=5500, volume=.6), S("impacto", 28.6), S("impacto", 37.1), S("impacto", 45.2, volume=.6), S("clique", 55.6), S("subida", 57.4, durationMs=1300), S("impacto", 58.7, volume=.6), S("vento", 67.2, durationMs=5000, volume=.6), S("impacto", 80.9, volume=.7), S("vento", 83.2, durationMs=12000, volume=.5)]
c.salva()
