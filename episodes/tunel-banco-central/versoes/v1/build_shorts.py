#!/usr/bin/env python3
"""Shorts derivados do túnel do Banco Central (python3 episodes/tunel-banco-central/build_shorts.py).
Mesmas peças do longo (kit.py), enquadramento vertical 720×1280. Tempos em SEGUNDOS da narração de cada Short."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "scripts")]
from kit import *
from doc_kit import Short

LONGO = EP
NG = (110, 10)
class V(Short):
    def m(s, i, b, p, q, t, o, base=None, mood=None, **x): s.maq(i, k(b), p, q, t, o, base, mood, **{"fov": 38, "blur": .9, **x})
    def f(s, i, b, *a, **x): s.foto(i, k(b), *a, **x)
    def g(s, i, b, *a, **x): s.globo(i, k(b), *a, **x)
def topo(a, b, t, **x): return T(a, b, t, position="top", **x)
CHAMA = lambda a, b: topo(a, b, "4 de janeiro", eyebrow="Vídeo completo", size=56)
LANT = lambda *ch, i=3: dict(lz(0, 0, .6, 5, i, 5, "#EAF2FF"), moves=[dict(atMs=k(a), position=[x, y, z]) for a, x, y, z in ch])
COFRE = lambda: [bloco([4.4, .12, 3.8], [0, .06, .1], "#7C8288"), bloco([4.4, 3.4, .16], [0, 1.8, -1.75], "#59626D"), *[disco(r, e, [.6, 1.95, -1.6], c) for r, e, c in ((1.0, .16, "#8C97A3"), (.82, .22, "#A9B4BF"), (.2, .34, "#39424E"))], *[bloco([1.1, .07, .07], [.6, 1.95, -1.4], "#D7DDE3", tilt=[dict(atMs=0, value=v)]) for v in (.5, 1.55, 2.6)], *pilha(-1.75, -.9, 3, 6, 2, .12)]
RUAV = [bloco([4.6, .04, 1.1], [0, .03, 1.6], "#30353C"), bloco([.4, .012, .05], [-1.8, .056, 1.6], "#E7DFC6", repeat=dict(count=5, step=[.85, 0, 0]))]
BL = dict(shape="box", size=[4.8, 4.2], color="#2A313B")

# ================================================================== prévia: a lanterna na boca
c = V(LONGO + "-previa", "Duas mãos, três coisas: onde vai a lanterna?", longo=LONGO, arco="cronologico", bgm="bgm_mystery", emphasis=[("lanterna", "accent"), ("boca", "accent"), ("buraco", "primary"), ("ladrões", "primary"), ("ninguém", "primary"), ("cinquenta", "accent"), ("grama", "accent")])
def item(t, x, y, a): return placa(t, [x, y, .5], 1.95, .5, 66, "#0D1117", "#F4EFE6", glow=.7, fromMs=k(a))
c.m("maos", 7.1, [-.8, 1.7, 9.4], [.3, 1.8, 7.8], [0, 1.45, 0], [gente("lp.soldier", 0, 0, 2.0), item("METRALHADORA", -.3, 3.0, 1.35), item("PISTOLA", .3, 2.42, 2.85), item("LANTERNA", 0, .98, 4.25), lz(0, 0, 2.6, 1.8, 5, 4)], dict(radius=2.1, color="#242A33"), dict(level=lv((0, .9)), ambient=.35, focus=[0, 1.2, 0], angle=.6), reconstruction=True)
c.g("fortaleza", 9.7, gc((6.8, -42, -9, 1.0, .05), (9.9, FORT[0], FORT[1], .26, .3)), NG, clouds=lv((0, .2)), exposure=1.5, countries=["Brazil"], pins=[pin(FORT, "Fortaleza", 7.4, size=32, side="left")])
c.f("banco", 12.9, "bc_placa", (.86, .5, 1.02), (.84, .45, 1.25))
c.m("buraco", 15.4, [-1.0, 3.2, 9.6], [.3, 3.4, 7.2], [0, .9, 0], [*COFRE(), *buraco(0, .8, .62, .12, 3)], BL, dict(DIA, focus=[0, .5, .5]), u=[0, .45, .5], reconstruction=True)
c.f("pf", 18.8, "pf_placa", (.5, .55, 1.02), (.3, .6, 1.3))
c.m("boca", 21.4, [.5, 1.7, 5.4], [-.1, 1.75, 4.0], [0, 1.45, 0], [gente("lp.soldier", 0, 0, 2.0), bola(.06, [0, 1.5, .36], "#F2F7FF", glow=4, fromMs=k(20.3)), lz(0, 0, 1.5, 1.0, 7, 2.6, "#EAF2FF", fromMs=k(20.3))], dict(radius=2.1, color="#242A33"), dict(level=lv((18.5, .35)), ambient=.25, focus=[0, 1.2, 0]), reconstruction=True)
c.m("mesa", 26.2, [-.9, 1.7, 8.6], [.4, 1.5, 7.2], [0, 1.0, 0], [modelo("furn.table", [-.85, .02, 0], .78), *[bloco([.08, .7, .5], [d, .37, 0], "#C99557") for d in (.42, 1.2)], bloco([.88, .08, .5], [.81, .74, 0], "#C99557"), bloco([.72, .66, .04], [.81, .36, -.22], "#0B0806"), bloco([3.4, .02, .02], [0, .8, .35], "#FF5A50", glow=1.8, fromMs=k(24.0)), host("explorador", [0, .02, -.9], (0, "parado"), (24.2, "apontando"), scale=.95, lit=.16)], dict(radius=2.1, color="#2A313B"), dict(level=lv((21, .9)), focus=[0, .8, 0]), reconstruction=True)
c.m("escuro", 30.8, [0, .62, 6.9], [.05, .55, 3.2], [0, .55, 0], [*tunel(False), LANT((26, -.1, .62, 5.4), (28.4, .2, .5, 3.4), (31, -.1, .6, 1.4))], bx(2.4, 14.6), dict(ESC, level=lv((26, .05))), u=[0, .5, -3], fov=46, reconstruction=True)
c.m("rasteja", 33.2, [.08, .5, 5.4], [-.06, .5, 1.6], [0, .5, -2], [*tunel(False), dict(type="fan", position=[.34, .1, -.6], rotationY=.4, scale=.42, power=lv((0, 1))), LANT((30.5, .1, .55, 3.8), (33.5, -.1, .55, .2))], bx(2.4, 14.6), dict(ESC, level=lv((30, .05))), u=[0, .48, -5], fov=46, reconstruction=True)
def colchao(x, y=1.6): return [bloco([1.15, 1.7, .16], [x, y, -1.55], "#B7B0A2"), *[bloco([.06, 1.71, .17], [x + d, y, -1.55], "#7E8FA8") for d in (-.42, -.14, .14, .42)]]
QTO = lambda *q: [bloco([4.4, .1, 3.8], [0, .07, 0], "#7F6B52"), bloco([4.4, 3.3, .12], [0, 1.75, -1.75], "#A08E74"), *q]
c.m("tampa", 36.5, [-.8, 2.6, 7.8], [.4, 2.1, 6.4], [0, .7, 0], QTO(*colchao(-1.0), cil(.42, .02, .42, [0, .125, .6], "#050403"), *anda([bloco([.95, .06, .95], [0, .16, .6], "#8A5F3C")], (33.7, 0, 0, 0), (34.7, 1.15, .12, 0)), dict(lz(0, 0, .3, .7, 8, 4.5, "#EAF2FF", fromMs=k(34.0)), moves=[dict(atMs=k(34.0), position=[0, .3, .7]), dict(atMs=k(36), position=[-.3, 1.5, .7])])), BL, dict(ESC, level=lv((33, .06))), reconstruction=True)
c.m("colchoes", 38.7, [-.9, 1.9, 6.6], [.7, 1.9, 6.0], [-.4, 1.4, -1], QTO(*colchao(-1.1), *colchao(.55), LANT((36, -1.4, 1.6, .4), (39, 1.0, 1.7, .4), i=8)), BL, dict(ESC, level=lv((36, .06))), u=[.4, 1.4, -1], reconstruction=True)
c.m("areia", 41.7, [.9, 1.9, 6.8], [-.5, 1.6, 5.8], [0, .9, -.5], QTO(*[y for j in range(5) for y in sacos(-1.5 + .15 * (j % 2), -.9, 7 - j // 2, .48, .12 + j * .3, 1.1)], *[y for j in range(2) for y in sacos(-1.2, -.3, 6, .48, .12 + j * .3, 1.1)], LANT((38.5, 1.4, 1.4, .9), (42, -1.0, 1.3, .9), i=8)), BL, dict(ESC, level=lv((38, .06))), reconstruction=True)
c.m("notas", 44.8, [-.6, 2.4, 5.6], [.3, 2.1, 4.4], [0, .2, .3], QTO(*[nota(-1.5 + (i * .53) % 3.0, -.4 + (i * .37) % 1.9, i * .9, .14) for i in range(18)], lz(0, 0, 1.4, 1.0, 7, 3.8, "#EAF2FF")), BL, dict(ESC, level=lv((41, .1))), reconstruction=True)
c.m("loja", 48.4, [.9, 1.5, 9.2], [-.3, 1.5, 7.8], [0, 1.35, 0], [*RUAV, *loja(0, -.4), *rolo(-1.5, .75), *rolo(1.5, .75), lz(0, 0, 2.6, 1.8, 4, 4, "#FFF2D0")], BL, dict(DIA, level=lv((44.5, .4), (45.4, 1.1))), reconstruction=True)
c.tx = [topo(7.2, 9.5, "Agosto de 2005", size=50), topo(9.9, 12.7, "Banco Central", eyebrow="3,5 toneladas a menos", size=54), topo(15.6, 18.6, "Enéas Martins", eyebrow="Polícia Federal", size=56), topo(20.3, 21.3, "Na boca", size=62, color="accent"), topo(21.7, 26.0, "70 cm", eyebrow="Altura do túnel, cerca de", size=84),
        topo(28.3, 30.6, "Tem alguém aí?", size=54, color="primary"), topo(31.0, 33.0, "{n} minutos", size=66, counter=dict(**{"from": 0, "to": 50}, startMs=k(31.0), endMs=k(32.6))), topo(43.7, 45.1, "Ninguém", size=62, color="primary"), CHAMA(45.3, 48.4)]
c.so = [S("impacto", 0, volume=.8), S("clique", 1.4), S("clique", 2.9), S("clique", 4.3), S("impacto", 5.8), S("passagem", 7.0), S("impacto", 13.4), S("clique", 20.3), S("impacto", 24.1, volume=.7), S("vento", 26.2, durationMs=7000, volume=.8), S("impacto", 34.0), S("impacto", 44.0), S("toque", 45.4)]
c.salva()

# ================================================================== Short do longo: o aniversário falso
c = V(LONGO + "-bones", "O aniversário falso que virou o dia do furto", longo=LONGO, arco="investigacao", bgm="bgm_quirky", emphasis=[("falso", "primary"), ("falsa", "primary"), ("crime", "primary"), ("boné", "accent"), ("cavando", "primary"), ("cofre", "accent"), ("agosto", "accent"), ("algema", "primary")])
def rg(data=None, falso=(), **x):
    o = [bloco([3.1, 2.3, .06], [0, 1.9, 0], "#DCE7DA"), bloco([3.1, .36, .07], [0, 2.87, 0], "#2E7D3A"), placa("IDENTIDADE", [0, 2.73, .05], 1.9, .28, 50, "#2E7D3A", "#FFFFFF", glow=.4, border=False),
         bloco([.95, 1.15, .07], [-.92, 1.95, .01], "#B9C6D2"), cil(.24, .42, .36, [-.92, 1.6, .06], "#39424E"), bola(.24, [-.92, 2.05, .07], "#B9835C"), *bone(-.92, 2.22, .1, 1.35),
         placa("PAULO SÉRGIO", [.58, 2.3, .06], 1.75, .34, 52, "#DCE7DA", "#1A212B", glow=.25, border=False), placa("NASCIMENTO", [.58, 1.86, .06], 1.2, .22, 38, "#DCE7DA", "#5B665E", glow=.2, border=False)]
    t = {} if data is None else dict(untilMs=k(data))
    o.append(placa("05 / 08", [.58, 1.45, .06], 1.6, .42, 84, "#DCE7DA", "#1A212B", glow=.25, border=False, **t))
    if data is not None: o.append(placa("05 / 08", [.58, 1.45, .09], 1.6, .42, 84, "#B3261E", "#FFFFFF", glow=.7, border=False, fromMs=k(data)))
    for j, a in enumerate(falso): o.append(placa("FALSO", [[.75, .3][j], [2.02, .98][j], .2], 1.15, .42, 70, "#B3261E", "#FFFFFF", glow=.7, fromMs=k(a), tilt=[dict(atMs=0, value=[.12, -.1][j])]))
    return o + [bloco([1.6, .7, .8], [0, .37, -.1], "#20262E")]
MUS = dict(radius=2.2, color="#242A33"), dict(level=lv((0, 1)), ambient=.4, focus=[0, 1.8, 0], angle=.6)
c.m("rg", 5.8, [-.8, 1.9, 9.8], [.4, 1.9, 8.0], [0, 1.75, 0], rg(4.6, (1.0, 2.3)), *MUS, reconstruction=True)
c.g("fortaleza", 8.2, gc((5.5, -42, -9, 1.0, .05), (8.4, FORT[0], FORT[1], .26, .3)), NG, clouds=lv((0, .2)), exposure=1.5, countries=["Brazil"], pins=[pin(FORT, "Fortaleza", 6.2, size=32, side="left")])
c.m("loja", 12.3, [-1.0, 1.4, 9.6], [.3, 1.4, 7.6], [0, 1.3, 0], [*RUAV, *loja(0, -.6), gente("lp.mini_male_c", 0, .5, 1.25), *bone(0, 1.33, .52, 1.1), *[y for i, t in enumerate((10.7, 11.3)) for y in anda(bone(.1, 1.0, .9, 1.1, fromMs=k(t)), (t, 0, 0, 0), (t + .9, [-1.0, .9][i], .75, 1.4))], lz(0, 0, 2.5, 1.8, 5, 4, "#FFF2D0")], BL, DIA, reconstruction=True)
c.m("bar", 14.7, [.9, 1.6, 7.8], [-.3, 1.5, 6.6], [0, 1.15, 0], [bloco([3.6, .95, .6], [0, .49, -.4], "#6B4630"), bloco([3.8, .08, .76], [0, 1.0, -.4], "#A97B4F"), bloco([4.2, 2.9, .1], [0, 1.47, -1.4], "#3C5A55"), placa("BAR", [0, 2.45, -1.3], 1.3, .5, 70, "#B3261E", glow=.7), *[cil(.05, .3, .07, [-1.5 + i * .3, 1.2, -.55], ["#3F8F4E", "#B8742E", "#8FB9C9"][i % 3]) for i in range(5)], gente("lp.mini_female_d", -.75, -.85, 1.75), gente("lp.mini_male_c", .65, .55, 1.35, -.4), *bone(.65, 1.43, .57, 1.15), lz(0, 0, 2.2, .8, 5, 4)], BL, QUENTE, reconstruction=True)
IGR = [bloco([1.3, 1.2, 1.4], [.5, .62, -.6], "#EDE6D6"), cil(.02, .65, 1.05, [.5, 1.52, -.6], "#A34A32"), bloco([.55, 2.3, .55], [-.45, 1.17, -.1], "#F4EFE6"), cil(.01, .65, .42, [-.45, 2.62, -.1], "#A34A32"), bloco([.05, .45, .05], [-.45, 3.1, -.1], "#E2C27A"), bloco([.26, .05, .05], [-.45, 3.16, -.1], "#E2C27A"), bloco([.34, .7, .04], [.5, .38, .12], "#5A3A22")]
c.m("terreno", 18.5, [-.9, 1.5, 8.2], [.4, 1.4, 6.8], [0, 1.1, 0], [bloco([3.4, .06, 2.4], [0, .05, 0], "#7D6A44"), *[modelo("lp.bush", [x, .06, z], .45) for x, z in ((-1.3, .5), (1.1, -.4), (-.5, -.8), (1.4, .7))], modelo("lp.rock_small", [.7, .06, .8], .25), bloco([.07, 1.5, .07], [0, .78, 0], "#7A5236"), placa("SEDE DA EMPRESA", [0, 1.7, .05], 2.2, .5, 54, "#2E7D3A", "#FFFFFF", glow=.5)], dict(radius=2.2, color="#343A42"), DIA, reconstruction=True)
c.m("igreja", 20.0, [.9, 1.7, 9.2], [-.1, 1.7, 8.2], [0, 1.5, 0], [*IGR, placa("SEDE TAMBÉM", [.45, 1.15, .35], 1.55, .4, 54, "#2E7D3A", "#FFFFFF", glow=.5), lz(0, .3, 1.8, 1.4, 4, 4)], dict(radius=2.2, color="#343A42"), DIA, reconstruction=True)
c.m("cavando", 23.8, [-2.0, 2.0, 7.4], [2.0, 2.0, 7.0], [-2.1, 1.75, 0], corte((20.2, 23.4)), bx(7.5, 2.4), dict(DIA, focus=[0, 1.6, 0]), u=[2.1, 1.85, 0], reconstruction=True)
c.f("banco", 25.7, "bc_torre", (.5, .6, 1.02), (.5, .4, 1.25))
CAL = lambda m, a=None: [bloco([2.5, 2.4, .1], [0, 1.75, 0], "#F2EFE8"), bloco([2.5, .6, .12], [0, 2.75, 0], "#B3261E"), placa(m, [0, 2.54, .08], 1.9, .42, 74, "#B3261E", "#FFFFFF", glow=.4, border=False)]
c.m("julho", 27.5, [.8, 1.9, 8.4], [-.2, 1.8, 7.4], [0, 1.6, 0], [*CAL("JULHO"), *[bloco([.24, .2, .03], [-.9 + (i % 7) * .3, 2.2 - (i // 7) * .3, .07], "#C9C3B5") for i in range(28)], disco(.17, .04, [.6, 1.3, .08], "#FF5A50", glow=.6)], *MUS)
c.m("apaga", 31.0, [0, .62, 6.9], [.05, .55, 4.2], [0, .55, 0], ate(tunel(), None, 28.6) + ate(tunel(False), 28.6), bx(2.4, 14.6), dict(ESC, level=lv((27, .35), (28.5, .35), (28.6, .05), (31, .1))), fov=46, reconstruction=True)
c.m("agosto", 33.2, [-.8, 1.9, 8.2], [.2, 1.8, 7.0], [0, 1.65, 0], [*CAL("AGOSTO"), placa("5", [0, .98, .08], 1.4, 1.3, 300, "#F2EFE8", "#B3261E", glow=.4, border=False)], *MUS)
c.m("rg2", 35.8, [.3, 1.8, 8.2], [.6, 1.6, 5.2], [.1, 1.75, 0], rg(34.6), MUS[0], MUS[1], u=[.58, 1.5, 0], reconstruction=True)
BOLO = [cil(.62, .4, .62, [0, .22, 0], "#F2EFE8"), cil(.64, .08, .64, [0, .42, 0], "#4FA94E"), cil(.38, .32, .38, [0, .6, 0], "#F2EFE8"), *[cil(.02, .22, .02, [.24 * math.cos(i * 1.26), .86, .24 * math.sin(i * 1.26)], "#58A9DB") for i in range(5)], *[bola(.04, [.24 * math.cos(i * 1.26), 1.0, .24 * math.sin(i * 1.26)], "#FFC560", glow=4) for i in range(5)]]
c.m("bolo", 39.8, [-.8, 1.8, 7.6], [.3, 1.6, 6.2], [0, .95, 0], [*[y for x in (-1.0, 0, 1.0) for y in pilha(x, -.7, 2, 12, 2)], *sobe(BOLO, 0), *bone(.95, .1, .8, 1.3), lz(0, 0, 1.6, .9, 5, 3)], dict(radius=2.1, color="#2A2620"), dict(QUENTE, level=lv((35.5, .8)), focus=[0, .8, 0]))
c.m("algema", 44.6, [.9, 1.5, 8.8], [-.2, 1.5, 7.4], [0, 1.2, 0], [gente("lp.mini_male_c", 0, .5, 1.7), *bone(0, 1.8, .52, 1.4), modelo("lp.police_car", [.9, .02, -.7], .95, -2.4), *giro(40, 44.8, .9, 1.6, -.4), *[disco(r, e, [x, .95, 1.15], co, fromMs=k(42.9)) for x in (-.36, .36) for r, e, co in ((.27, .06, "#D7DDE3"), (.18, .08, "#0E131B"))], bloco([.24, .07, .07], [0, .95, 1.17], "#C9CDD2", fromMs=k(42.9))], dict(radius=2.2, color="#242A33"), dict(NOITE, level=lv((39.5, .7)), focus=[0, 1, 0]), reconstruction=True)
c.tx = [topo(3.4, 5.6, "O dia do crime", size=54, color="primary"), topo(6.0, 8.0, "2005", size=84), topo(10.5, 12.1, "Brinde!", size=56, color="accent"), topo(15.3, 18.3, "Endereço nº 1", size=48), topo(18.7, 19.9, "Endereço nº 2", size=48), topo(20.3, 22.6, "Nos fundos", size=54), topo(23.9, 25.6, "Banco Central", size=54, color="accent"), topo(26.0, 27.3, "O plano", size=54), topo(28.6, 30.8, "Sem luz", size=56, color="primary"),
        topo(37.2, 39.6, "R$ {n} milhões", size=60, counter=dict(**{"from": 0, "to": 164}, startMs=k(37.2), endMs=k(38.8))), topo(40.0, 41.4, "Setembro de 2008", size=50), topo(41.6, 44.6, "No canal", eyebrow="Vídeo completo", size=60)]
c.so = [S("impacto", 0, volume=.8), S("carimbo", 1.0), S("carimbo", 2.3), S("impacto", 4.6), S("passagem", 5.8), S("clique", 10.7), S("clique", 11.3), S("impacto", 15.8, volume=.7), S("impacto", 18.9, volume=.8), S("subida", 22.6, durationMs=1700), S("impacto", 23.9), S("impacto", 28.6), S("impacto", 31.6), S("impacto", 34.6), S("impacto", 38.0, volume=.8), S("passagem", 39.8), S("clique", 42.9), S("impacto", 43.1)]
c.salva()
