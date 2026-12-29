#!/usr/bin/env python3
"""Monta os storyboards de alcatraz-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, i, b, v, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), **x): c.filme(i, b, v, de, ate, **V, **x)
def zo(x, y, a=1.0, b=1.18): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PT = bx(7.6, 4.4, "#7E7468"), bx(9.0, 5.0, "#2A2E38"), bx(8.0, 4.6, "#4A2E22")
PG = bx(9.4, 5.2, "#6E6A60")
LIVRE = ("ROUBOS LIGADOS A ELES", "0")
def cena(c, i, b, p, q, t, o, base=PN, mood=PRIS, **x):
    bad = [s for s in o if not isinstance(s, dict)]; assert not bad, (i, bad[:3])
    """afasta a câmera até as placas do alto caberem no quadro"""
    o = [dict(s, position=[s["position"][0], min(s["position"][1], 2.05), s["position"][2]]) if s.get("text") and s["text"] not in LIVRE and s["position"][2] < -.85 and s["position"][1] > 2.05 else s for s in o]
    if any(isinstance(s.get("size"), list) and len(s["size"]) > 1 and s["size"][1] >= 3 and s["size"][0] >= 3.6 for s in o): o = [dict(s, position=[*s["position"][:2], -1.36]) if s.get("text") and s["text"] not in LIVRE and s["position"][1] > 1.38 and -1.36 < s["position"][2] < -.5 else s for s in o]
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

PC, PM, PA, PR = bx(8.6, 5.0, "#4A4E44"), bx(8.0, 4.8, "#4A2E22"), bx(9.4, 5.2, "#173A52"), bx(8.6, 5.0, "#6A6A5E")
SF, RIO, ALA = [-122.42, 37.8], [-43.2, -22.9], [-85.1, 31.29]
def retr(c, i, b, *q, h=400, **x):
    """retratos impressos lado a lado: q = (foto, legenda, segundo)"""
    n = len(q); c.motion(i, b, *[P("FotoImpressa", .5 + (j - (n - 1) / 2) * h * .00076, .45, 1.0, ini=c.r(a) if a else 0, largura=int(h * .87), altura=h, presa="fita", legenda=l, children=c.fig(f, .5, .5)) for j, (f, l, a) in enumerate(q)], **x)
R3 = (("morris", "FRANK MORRIS"), ("john", "JOHN ANGLIN"), ("clarence", "CLARENCE ANGLIN"))
def guardacela(cai=None, empurra=None):
    g = grd(1.35, .75, 1.55) if empurra is None else mov(grd(1.35, .75, 1.55), empurra - .6, empurra, -.45, 0, -.08)
    return [*cela_(-.2, 3.4), *camac(-.55, -.55, 1.15, cai), *barrasc(-.2, 3.4, .3, 2.4, (.2, 1.1)), *g]

# 1 ================================================================ gancho
c = Cap(1, 35.95, dict(lightAt=[21900, 24600, 27400, 31300]))
seq(c, ("cama", 4.2, "cama", *zo(.5, .34, 1.0, 1.14)))
cena(c, "chama", 8.3, [-1.6, 1.8, 6.0], [-.1, 1.6, 5.0], [0, 1.0, -.2], guardacela(), PC)
cena(c, "empurra", 11.2, [1.2, 1.9, 4.8], [.3, 1.65, 3.9], [-.1, .9, -.2], guardacela(None, 9.8), PC)
cena(c, "cai", 14.1, [-1.7, 1.5, 4.6], [-.7, 1.15, 3.9], [-.6, .7, 0], guardacela(11.5, 9.8), PC)
seq(c, ("real", 17.3, "cabeca", *zo(.45, .42, 1.0, 1.12)))
cena(c, "tres", 21.6, [-1.6, 1.8, 6.6], [.2, 1.6, 5.8], [0, 1.0, -.6], [*[p for i, (n, a) in enumerate((("MORRIS", 17.5), ("JOHN", 19.8), ("CLARENCE", 20.4))) for x in ((i - 1) * 2.0,) for p in (*cela_(x, 1.96, pia=False), *camac(x, -.6, .8), *nm(n, x, .1, .25, a, VM, 1.25))]], PC)
seq(c, ("q1", 24.3, "buraco", *zo(.5, .64, 1.0, 1.22)))
cena(c, "q2", 27.0, [-1.6, 1.6, 6.0], [.1, 1.35, 4.8], [0, .8, -.2], [*aguam(24.3, 27.0), *estrelas_(2, 30), *balanca_(botem(0, .1, .2, 1.15, gente=3, remos=True), 24.3, 27.2)], PA, NOITEA)
seq(c, ("q3", 30.2, "cupim3", *zo(.72, .55, 1.05, 1.35)))
cena(c, "promessa", 35.95, [1.5, 1.9, 5.4], [.1, 1.6, 4.2], [0, 1.15, 0], [*salam("#3E4A5A"), *mesa(0, .1, 2.6, 1.3, .56), *bolov(0, .58, .1, .85, "?", a=34.0), *marshalm(-1.6, -.2, 1.6), *nm("POLÍCIA", -1.55, .3, .7)], PM, SALA)
c.tx = [T(.3, 4.0, "Alcatraz, junho de 1962", size=50), T(5.9, 8.1, "O preso não acorda", size=50), T(14.4, 17.1, "Papel, sabão, cabelo", size=50), T(21.9, 24.1, "Com uma colher?", size=54), T(24.6, 26.8, "Numa capa de chuva?", size=52), T(27.4, 30.0, "E o Brasil?", size=58), T(31.3, 33.8, "A busca tem data para acabar", size=44)]
c.so += [S("impacto", .2), S("toque", 6.0), S("impacto", 12.3), S("impacto", 14.3), S("clique", 17.6), S("clique", 19.8), S("clique", 20.4), S("toque", 21.9), S("toque", 24.6), S("toque", 27.4), S("impacto", 34.0)]
c.salva()

# 2 ================================================================ trinta e seis tentaram
c = Cap(2, 45.5, dict(already=4))
c.globo("onde", 3.4, gc((0, -110, 38, 1.4, .1), (3.4, -122.4, 37.8, .35, .3)), (-150, 15), pins=[pin(SF, "ALCATRAZ", 1.0)], countries=["United States of America"])
seq(c, ("cidade", 5.9, "vista", *zo(.55, .4, 1.05, 1.22)))
cena(c, "dois", 8.5, [-1.2, 2.2, 6.8], [.2, 1.9, 6.0], [0, .9, -.3], [*aguam(5.9, 8.5), *ilhaq(-2.2, -.5, .7), *[dict(q, position=[q["position"][0] * .36 + 2.7, q["position"][1] * .8, q["position"][2] + 1.0], size=[w * v for w, v in zip(q["size"], (.36, .8, 1))]) for q in predios(-1.6, 3, 7) if isinstance(q.get("size"), list) and len(q["size"]) == 3], CARTAZ("2 KM", .35, .75, .5, 1.1, .4, 170, VM)], PA, NOITEA)
fl(c, "federal", 11.0, "p_ilha", desde=1)
fl(c, "fichas", 13.7, "p_ficha")
seq(c, ("capone", 15.6, "capone", *zo(.5, .34, 1.0, 1.1)))
c.motion("trinta", 18.9, P("Gente", .5, .46, 1.25, total=36, acesos=36, colunas=12, durMs=1700, cor="#FF8A4A"))
seq(c, ("pegos", 21.6, "guardaloc", *zo(.5, .55, 1.0, 1.15)))
c.motion("cinco", 23.2, P("Gente", .5, .46, 1.25, total=36, acesos=5, colunas=12, durMs=500, cor="#7FE3F2"))
seq(c, ("nevoa", 26.3, "nevoa", *zo(.75, .7, 1.05, 1.35)))
retr(c, "eles", 28.7, *[(f, l, 0) for f, l in R3], h=380)
cena(c, "etiqueta", 33.4, [-1.3, 1.7, 4.8], [.1, 1.5, 3.8], [0, 1.1, 0], [*salam("#4A4E44"), *mesa(0, .1, 3.2, 1.2, .56), *[bloco([.5, .7, .03], [(i - 2) * .6, 1.05, .1], "#E9DFC2", **inc(0)) for i in range(5)], *[bola(.11, [(i - 2) * .6, 1.2, .12], "#8A8F99") for i in range(5)], *[cil(.1, .18, .17, [(i - 2) * .6, 1.0, .12], "#8A8F99") for i in range(5)], CARTAZ("DESAPARECIDOS", 0, 1.95, .1, 2.2, .36, 150, "#22335C", fromMs=k(30.6)), CARTAZ("PROVAVELMENTE AFOGADOS", 0, .38, .8, 2.9, .34, 130, VM, fromMs=k(31.7))], PM, MUSEU)
c.motion("prov", 35.5, P("TituloTrailer", texto="PROVAVELMENTE", corpo=110))
seq(c, ("jurava", 38.2, "torre", *zo(.45, .3, 1.0, 1.15)))
cena(c, "uniforme", 41.1, [1.4, 1.6, 5.2], [.1, 1.3, 4.0], [0, .7, 0], [*aguam(38.2, 41.1), *balanca_([cil(.62, .3, .5, [0, .62, .2], "#22335C"), cil(.52, .16, .52, [0, .43, .2], "#16213E"), cil(.6, .03, .6, [0, .36, .34], "#0D1428"), bola(.1, [0, .62, .72], "#E2B84A", glow=.8)], 38.2, 41.2, .1)], PA, NOITEA)
fl(c, "agua", 42.7, "p_onda")
fl(c, "corrente", 45.5, "s_mar", desde=2)
c.tx = [T(3.7, 5.7, "A cidade, logo ali", size=50), T(8.8, 10.8, "Prisão federal, 1934", size=50), T(11.3, 13.5, "Só os piores casos", size=50), T(14.0, 15.4, "Al Capone, nº 85", size=52), T(16.4, 18.7, "36 tentaram fugir", size=52), T(19.2, 21.4, "Pegos, ou mortos", size=52), T(21.8, 23.0, "Sobram cinco", size=54), T(23.6, 26.1, "1937: dois na água", size=50), T(26.5, 28.5, "1962: estes três", size=50), T(35.8, 38.0, "“Daqui ninguém sai”", size=50), T(38.5, 40.9, "O melhor guarda", size=54), T(41.4, 42.5, "A água", size=56), T(42.9, 45.2, "Ela puxa para o mar", size=50)]
c.so += [S("toque", 1.0), S("impacto", 7.0), S("toque", 14.0), S("subida", 16.7), S("impacto", 20.4), S("impacto", 21.7), S("toque", 23.6), S("clique", 30.6), S("carimbo", 31.7), S("impacto", 33.8), S("vento", 41.2, durationMs=3800, volume=.6)]
c.salva()

# 3 ================================================================ quatro vizinhos
c = Cap(3, 48.35, dict(already=4))
c.motion("morris", 2.9, P("FotoImpressa", .62, .45, 1.0, largura=440, altura=506, presa="fita", legenda="FRANK MORRIS", children=c.fig("morris", .5, .5)))
cena(c, "treze", 6.0, [-1.3, 1.6, 4.8], [.1, 1.4, 3.9], [0, 1.0, 0], [*salam("#4A4E5A"), *crianca(-.4, .2, "#8E4A3A", 1.15, cab="#17120E"), *grd(.75, 0, 1.7), *nm("MORRIS", -.4, .75, .3), CARTAZ("13 ANOS", -.4, 1.45, .2, .95, .3, 140, VM, fromMs=k(3.1))], PM, MUSEU)
c.motion("teste", 9.9, P("Gente", .56, .47, 1.2, total=50, acesos=1, colunas=10, acendeMs=c.r(8.0), durMs=500, cor="#F2C230"))
cena(c, "fugiu", 12.3, [1.4, 1.7, 5.6], [.1, 1.5, 4.8], [0, 1.0, -.2], [*muro("#6A6A5E", 11, 3.4, -1.0, 1.5, -1.6), *[cil(.03, .9, .03, [-1.6 + d * .3, 1.95, -.9], FERRO, **inc(d * .25)) for d in (-2, -1, 1, 2)], *mov(morr(-1.4, .2, 1.45), 9.9, 12.2, 2.6)], PR, NOITEA)
retr(c, "irmaos", 16.3, ("john", "JOHN ANGLIN", 0), ("clarence", "CLARENCE ANGLIN", 13.2), h=430)
def lagog(a, b): return [*aguam(a, b, n=4), *[p for i, (x, z, w) in enumerate(((-2.6, -.6, .8), (-1.5, .9, .6), (.1, -.9, .9), (1.7, .8, .7), (2.7, -.5, .9), (-.1, 1.3, .5))) for p in balanca_([bloco([w, .2, w * .7], [x, .14, z], "#DDF0F8", glow=.75, rotationY=i * .7)], a, b + .1, .04)], *balanca_([*[dict(q) for q in crianca(-.75, .1, "#F0C6A6", 1.2, cab="#8A5E36", y=-.35)], *[dict(q) for q in crianca(.75, .2, "#F0C6A6", 1.15, cab="#5A3A22", y=-.35)]], a, b + .1, .06), *nm("JOHN", -.75, .75, .3), *nm("CLARENCE", .8, .8, .3)]
FRIOL = dict(key="#DCEBFA", rim="#8FC0E8", background="#0E1A26", ambient=1.0, angle=.85, beam=.05, focus=[0, .6, 0])
cena(c, "lago", 19.7, [-1.4, 1.9, 5.4], [.1, 1.5, 4.2], [0, .6, 0], lagog(16.3, 19.7), PA, FRIOL)
seq(c, ("banco", 21.8, "banco", *zo(.4, .5, 1.0, 1.15)))
cena(c, "assalto", 26.3, [1.4, 1.7, 5.0], [0, 1.5, 3.9], [0, 1.0, 0], [*salam("#4E5A4C"), *balcaov(1.2, -.3, 1.6, .5)[:2], *homem(1.2, -.85, "#E9E4D4", 1.5, 1, gravata="#22335C"), *saco(1.68, .8, -.2, .6), *masc(-1.35, .1, "#5A4632", 1.55), *masc(-.5, .3, "#46505E", 1.5), *[bloco(s, [-.12 + x, y, .55], q, glow=.5) for s, x, y, q in (([.42, .12, .09], .12, .95, "#FF7A2A"), ([.12, .26, .09], 0, .8, "#3FBF6B"), ([.1, .16, .1], .06, 1.06, "#7FD0FF"))], CARTAZ("DE BRINQUEDO", .1, 1.75, .3, 1.5, .34, 140, VM, fromMs=k(25.0))], PM, MUSEU)
seq(c, ("outra", 28.1, "leaven", *zo(.5, .5, 1.05, 1.2)))
cena(c, "caixa", 30.7, [-1.4, 2.0, 4.6], [.1, 1.6, 3.6], [0, .8, 0], [*galpao(), *caixap(0, 0, 1.15), dict(type="light", position=[0, .95, .75], color="#FFE2B0", intensity=3, distance=2.4), *nm("JOHN", 0, .75, .08)], PM, MUSEU)
cena(c, "passou", 35.2, [1.5, 1.9, 5.4], [.2, 1.65, 4.4], [.2, .95, 0], [*galpao(), *caixap(-.9, 0, 1.05), dict(type="light", position=[-.9, .9, .7], color="#FFE2B0", intensity=3, distance=2.2), *[p for j in range(4) for p in mov(pao(-1.5 + j * .36, 1.45, .1, .9), 30.8 + .15 * j, 32.0 + .15 * j, 3.6, .1, -.5)], *mov(grd(3.0, .1, 1.65), 32.0, 33.4, -1.7), CARTAZ("GRANDE DEMAIS?", 1.3, 1.95, .1, 1.7, .34, 140, VM, fromMs=k(33.9))], PM, MUSEU)
cena(c, "west", 38.2, [-1.2, 1.6, 4.4], [.1, 1.45, 3.4], [0, 1.0, 0], [*salam("#4A4E5A"), *[bloco([5, .03, .02], [0, .5 + i * .3, -1.4], "#8A8F99") for i in range(8)], *west(0, 0, 1.65), CARTAZ("ALLEN WEST", 0, .5, .5, 1.3, .3, 130, "#22335C"), CARTAZ("+20 PRISÕES", 1.35, 1.55, -.2, 1.4, .34, 140, VM, fromMs=k(36.3))], PC, MUSEU)
cena(c, "quatro", 40.8, [1.3, 1.6, 5.4], [0, 1.45, 4.6], [0, .95, 0], [*paredeu("#4E564A"), *[p for i, (F, n) in enumerate(((morr, "MORRIS"), (john_, "JOHN"), (clar, "CLARENCE"), (west, "WEST"))) for p in (*F((i - 1.5) * 1.05, 0, 1.55), *nm(n, (i - 1.5) * 1.05, .45, .35, w=.95))]], PC)
seq(c, ("corr", 42.5, "corred1912", *zo(.5, .5, 1.0, 1.15)))
cena(c, "vizinhas", 44.7, [-1.6, 1.8, 6.8], [.1, 1.5, 6.0], [0, 1.2, -.8], celas4(tn=42.6), PC)
cena(c, "serra", 48.35, [1.2, 1.7, 3.6], [.1, 1.3, 2.4], [0, .3, .2], [*[bloco([1.1, .02, .16], [x, .06 + .02 * i, z], "#C6CCD4", glow=.7, rotationY=r) for i, (x, z, r) in enumerate(((0, .45, 0), (-.25, -.05, .25), (.3, -.45, -.2)))], *[bloco([.07, .02, .07], [round(-.5 + i * .1, 2), .06, .53], "#C6CCD4", glow=.7, rotationY=.785) for i in range(11)], *[bola(r_, [x, .06, z], "#5E584C") for x, z, r_ in ((-1.2, -.3, .1), (1.2, .1, .13), (.9, -.6, .08), (-.9, .8, .07))]], bx(5, 3.6, "#6E6A5A"), PRIS)
c.tx = [T(.3, 2.7, "Órfão aos 11", size=56), T(6.3, 9.7, "Os 2% do topo", size=52), T(10.2, 12.1, "Já tinha fugido", size=52), T(12.6, 16.1, "Irmãos", size=58), T(17.2, 19.5, "Nadavam no gelo", size=52), T(20.0, 21.6, "O banco de verdade", size=48), T(22.0, 24.7, "Uma arma, uma vez", size=50), T(26.6, 27.9, "Leavenworth", size=54), T(41.1, 44.5, "Celas vizinhas", size=54), T(45.4, 48.1, "Lâminas de serra", size=54)]
c.so += [S("impacto", .3), S("clique", 3.1), S("toque", 8.0), S("passagem", 10.0), S("clique", 12.6), S("clique", 13.3), S("impacto", 25.0), S("passagem", 31.0), S("impacto", 33.9), S("impacto", 36.3), *[S("clique", 42.6 + .25 * i) for i in range(4)], S("impacto", 45.5)]
c.salva()

# 4 ================================================================ a colher e o acordeão
c = Cap(4, 47.0, dict(already=4))
seq(c, ("cela", 2.3, "ventcel", *zo(.5, .4, 1.0, 1.12)), ("grade", 4.4, "ventf", *zo(.4, .5, 1.05, 1.3)))
fl(c, "sal", 6.0, "g_onda")
cena(c, "salgado", 9.3, [-1.3, 1.6, 4.6], [.1, 1.35, 3.4], [.2, .8, -.8], [*cela_(0, 4.0), *[bola(.05 + .02 * (i % 3), [round(-1.6 + i * .29, 2), .08, round(-1.1 + .13 * (i % 3), 2)], "#B5B09A") for i in range(12)], *[bloco([.3, .03, .02], [x, y, -1.42], "#5E6650", **inc(v)) for x, y, v in ((-.9, 1.1, .5), (-.6, .8, -.4), (1.4, .9, .6), (-1.3, .6, -.7), (.1, 1.3, .3))], CARTAZ("50 ANOS DE SAL", -.7, 2.15, -1.36, 1.9, .34, 140, "#2F5C8E", fromMs=k(6.4))], PC)
cena(c, "furos", 17.0, [-.9, 1.6, 4.6], [.1, 1.2, 3.1], [0, 1.0, -.5], furos((9.8, 11.5, 13.3, 13.6), sai=14.9), PC)
cena(c, "colher", 20.3, [1.0, 1.5, 4.9], [.1, 1.35, 4.1], [0, .82, 0], [cil(.6, .3, .7, [0, .17, 0], "#5E584C"), *[dict(q, position=[q["position"][0], 2.22 - q["position"][1], q["position"][2]]) for q in colherm(0, .62, 0, 1.0)], CARTAZ("COLHER", 0, .2, .72, .9, .26, 140, "#22335C", fromMs=k(18.5))], rd(2.6, "#4A4E44"), MUSEU)
cena(c, "furadeira", 22.4, [-1.1, 1.4, 4.0], [.2, 1.2, 3.3], [.1, .66, 0], [cil(.7, .3, .8, [0, .17, 0], "#5E584C"), *furad(-.1, .92, 0, 1.1), CARTAZ("FURADEIRA", 0, .2, .82, 1.2, .26, 140, "#22335C")], rd(2.6, "#4A4E44"), MUSEU)
seq(c, ("aspira", 24.0, "aspira", *zo(.5, .75, 1.0, 1.12)))
c.motion("barulho", 26.1, P("Espectro", .5, .47, 1.4, barras=44, largura=620, altura=220, cor="#FF6A5A"))
seq(c, ("musica", 28.5, "cela", *zo(.6, .25, 1.0, 1.15)), ("acordeao", 31.2, "acord", *zo(.3, .65, 1.05, 1.25)))
def show(a, b, sai=None):
    g = [*grd(1.55, .5, 1.5), *grd(2.4, .3, 1.5)]
    return [*cela_(-1.0, 2.8), *barrasc(-1.0, 2.8, .2, 2.4), *morr(-1.0, -.55, 1.5), *acordm(-1.0, .72, -.22, .75, a, b), *notasm(-.4, 1.35, 0, a, int((b - a) / .6)), *(mov(g, sai, sai + 1.9, 2.6) if sai is not None else g), *nm("MORRIS", -1.0, .3, .28)]
cena(c, "vizinho", 35.7, [-1.6, 1.7, 6.0], [.2, 1.5, 5.0], [.2, 1.0, -.2], show(31.2, 35.7, 33.7), PC)
seq(c, ("papelao", 39.5, "grid", *zo(.5, .5, 1.0, 1.15)), ("lado", 42.4, "celafuga", *zo(.5, .42, 1.1, 1.35)), ("canos", 45.1, "corredor2", *zo(.5, .5, 1.0, 1.15)), ("ninguem", 47.0, "passagem", *zo(.5, .4, 1.0, 1.15)))
pay(c, (1, 18.5))
c.tx = [T(.3, 2.1, "Embaixo da pia", size=54), T(2.6, 4.2, "Uma grade", size=58), T(9.7, 14.6, "Furo ao lado de furo", size=48), T(17.2, 18.3, "A ferramenta?", size=52), T(22.7, 23.8, "O motor era de um destes", size=44), T(24.3, 25.9, "Faz barulho", size=56), T(26.4, 28.3, "Hora da música", size=54), T(29.2, 31.0, "Um acordeão", size=56), T(36.0, 39.3, "A grade falsa, real", size=50), T(39.8, 42.2, "Do outro lado...", size=52), T(42.7, 44.9, "Cheio de canos", size=52), T(45.3, 46.8, "Sem guarda", size=58)]
c.so += [S("toque", 2.5), S("vento", 4.6, durationMs=1600, volume=.5), S("clique", 9.8), S("clique", 11.5), S("clique", 13.3), S("impacto", 15.6), S("impacto", 18.5), S("motor", 20.5, durationMs=1800, volume=.45), S("motor", 24.0, durationMs=1900, volume=.6), S("toque", 29.3), S("toque", 36.0), S("impacto", 41.0), S("impacto", 45.3)]
c.salva()

# 5 ================================================================ a fábrica no teto
c = Cap(5, 45.8, dict(already=4, alreadyPaid=[1]))
cena(c, "sobe", 3.6, [-1.5, 2.2, 7.4], [.3, 2.0, 6.6], [0, 1.7, -.6], tiras(sobe=.3), PC)
seq(c, ("vazio", 5.2, "bloco2", *zo(.5, .3, 1.05, 1.22)), ("oficina", 7.2, "oficina", *zo(.5, .5, 1.0, 1.15)))
cena(c, "cabeca", 9.5, [1.4, 2.2, 7.6], [.1, 2.0, 6.8], [0, 1.6, -.6], [*tiras(oficinat()), CARTAZ("OFICINA", -1.9, 2.78, -.5, 1.1, .3, 140, VM)], PC)
cena(c, "vigia", 12.5, [-1.6, 1.7, 5.0], [.1, 1.5, 4.0], [.1, 1.1, -.2], [parede("#3E4238", 11, 3.4), bloco([4.4, .1, 1.6], [0, .85, -.4], "#C9C6B4"), *peris(.55, .1, .3, 1.75, 1.3), *clar(-.15, -.45, 1.3, y=.9), *grd(1.9, .5, 1.25), CARTAZ("PERISCÓPIO", .55, 2.45, .2, 1.35, .3, 130, "#22335C")], PC, NOITEA)
def costura(a=None): return [parede("#4A4238", 11, 3.4), *[cil(.05, 3.3, .05, [x, 1.65, -1.2], "#A0703E") for x in (-2.4, 2.4)], *morr(-1.05, -.3, 1.5), *john_(1.05, -.3, 1.55), *mesa(0, .4, 2.8, .8, .5), bloco([2.2, .1, .55], [0, .6, .4], OLIVA), *[bloco([.1, .02, .02], [round(-.95 + i * .16, 2), .66, .55], "#F4F1EA", **({} if a is None else {"fromMs": k(a + i * .11)})) for i in range(13)], cil(.012, .2, .012, [.2, .78, .5], "#E9EEF2", glow=.8), bola(.07, [0, 2.6, -.6], "#FFD27A", glow=3)]
cena(c, "costuram", 14.4, [1.2, 1.7, 4.6], [.1, 1.5, 3.8], [0, .95, 0], costura(), PM, SALA)
cena(c, "capas", 18.5, [-1.7, 1.7, 6.6], [.3, 1.5, 5.8], [0, 1.2, -.2], [parede("#4A4E44", 11, 3.4), *arara(7, 14.6, .22), CARTAZ("MAIS DE 50", 0, .4, .5, 1.6, .38, 160, VM, fromMs=k(17.0))], PC)
cena(c, "doadas", 21.7, [1.4, 1.7, 5.0], [0, 1.5, 4.2], [0, 1.0, 0], [parede("#4E564A", 11, 3.4), *mov(capav(-1.5, 1.35, .35, .75, CAPAS[1]), 18.7, 19.4, .9), *prs(-2.0, 0, 1.5, "#6E5236"), CARTAZ("ROUBADA", -1.7, 2.1, -.2, 1.15, .3, 130, VM, untilMs=k(19.6)), CARTAZ("DOADA", 1.7, 2.1, -.2, 1.0, .3, 130, "#1E7A4A", fromMs=k(19.6)), *mov(capav(1.5, 1.35, .35, .75, CAPAS[0]), 19.7, 20.6, -.9), *prs(2.0, 0, 1.45, "#C9A06A"), *morr(0, -.3, 1.55), *nm("MORRIS", 0, .3, .3)], PC)
cena(c, "mao", 23.1, [-1.0, 1.6, 2.9], [.2, 1.3, 2.2], [0, .75, .3], costura(21.7), PM, SALA)
cena(c, "vapor", 26.0, [1.3, 1.6, 4.4], [.1, 1.4, 3.4], [0, 1.05, -.2], [parede("#4A4238", 11, 3.4), deitado(.16, 7, [0, 1.35, -.5], "#A0703E"), deitado(.17, .2, [-1.6, 1.35, -.5], "#6B4A2A"), deitado(.17, .2, [1.6, 1.35, -.5], "#6B4A2A"), bloco([1.6, .5, .04], [0, 1.1, -.3], OLIVA), *[bloco([1.6, .03, .02], [0, q, -.27], "#FF9A4A", glow=1.4, fromMs=k(23.8)) for q in (1.32,)], *[bola(.12, [(i - 3) * .42, 1.6, -.4], "#D9DEE4", moves=[dict(atMs=k(23.1 + .3 * i), position=[(i - 3) * .42, 1.55, -.4]), dict(atMs=k(25.4 + .15 * i), position=[(i - 3) * .5, 2.7, -.5])]) for i in range(7)], *clar(-1.25, .15, 1.5), *john_(1.25, .15, 1.55), CARTAZ("CANO DE VAPOR", 0, 2.3, -1.38, 1.9, .34, 140, "#8E4A1E")], PM, SALA)
cena(c, "bote", 28.5, [-1.7, 1.9, 5.6], [.3, 1.6, 4.6], [0, .7, 0], [parede("#4A4E44", 11, 3.4), *botem(0, .05, 0, 1.35), CARTAZ("4 METROS", 0, 1.2, .95, 1.4, .34, 150, VM, fromMs=k(26.8))], PC, MUSEU)
seq(c, ("colete", 29.9, "colete", *zo(.5, .5, 1.0, 1.12)))
cena(c, "revistas", 33.7, [1.2, 1.7, 4.4], [.1, 1.4, 3.3], [0, .8, -.2], [*cela_(0, 3.6), *camac(-.3, -.5, 1.05, cabeca=False), *[dict(q, position=[q["position"][0], q["position"][1], q["position"][2]]) for i, (x, t, cor) in enumerate(((-.85, "BOIAS", "#2F6FB8"), (0, "BOTES", "#C22A24"), (.85, "COLETES", "#C9862E"))) for q in (bloco([.62, .8, .04], [x, 1.1, .1], cor, fromMs=k(30.2 + .4 * i)), bloco([.5, .34, .02], [x, 1.18, .13], "#DCE8EE", fromMs=k(30.2 + .4 * i)), CARTAZ(t, x, .86, .14, .56, .17, 100, cor, fromMs=k(30.2 + .4 * i)))]], PC)
cena(c, "murcho", 36.3, [-1.3, 1.9, 6.4], [.1, 1.6, 5.7], [0, .75, 0], [parede("#4A4E44", 11, 3.4), *botem(0, .05, .1, 1.3, cheio=False), *morr(-2.4, -.4, 1.5), *john_(2.4, -.4, 1.55), CARTAZ("SEM BOMBA?", 0, 1.3, -.4, 1.6, .36, 150, VM, fromMs=k(35.1))], PC)
seq(c, ("sanfona", 39.4, "concert", *zo(.65, .5, 1.05, 1.25)))
cena(c, "conta", 43.8, [-1.7, 1.8, 6.6], [.2, 1.55, 5.8], [0, 1.1, -.6], [*celas4(gente=False, cama_=False), *mov(grd(-2.7, .5, 1.5), 39.6, 43.6, 4.2), *[CARTAZ("?", (i - 1.5) * 1.25, 1.35, -.2, .4, .4, 200, VM, fromMs=k(41.2 + .5 * i)) for i in range(4)]], PC, PERIGO)
cena(c, "noteto", 45.8, [1.0, 2.2, 7.4], [0, 2.2, 6.3], [0, 1.85, -.6], tiras(oficinat()), PC)
pay(c, (2, 26.3))
c.tx = [T(.4, 3.4, "Subindo pelos canos", size=48), T(3.9, 5.0, "Um andar vazio", size=52), T(5.5, 7.0, "A oficina, em 1962", size=48), T(12.8, 14.2, "Os outros costuravam", size=48), T(28.8, 29.7, "E coletes", size=56), T(36.6, 39.2, "Uma sanfona de soprar ar", size=44), T(39.7, 41.0, "Um problema", size=56), T(44.0, 45.6, "E eles, no teto", size=54)]
c.so += [S("toque", .5), S("impacto", 5.4), S("impacto", 7.5), S("toque", 10.5), *[S("clique", 14.6 + .22 * i, volume=.6) for i in range(7)], S("impacto", 17.0), S("clique", 19.6), S("vento", 23.2, durationMs=2600, volume=.6), S("impacto", 26.8), S("toque", 28.8), *[S("clique", 30.2 + .4 * i) for i in range(3)], S("impacto", 35.1), S("vento", 37.6, durationMs=1500, volume=.7), S("impacto", 41.2), S("impacto", 44.0)]
c.salva()

# 6 ================================================================ a receita da cabeça
c = Cap(6, 38.85, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("cabeca", 2.0, "cabeca2", *zo(.3, .45, 1.15, 1.35)))
ing = [bloco([.42, .2, .28], [-1.35, .72, .3], "#F2E6C2", fromMs=k(3.2)), *[dict(q, fromMs=k(3.8)) for q in (deitado(.09, .5, [-.65, .7, .45], "#7FC8E0"), deitado(.06, .1, [-.35, .7, .45], "#F2F4F6"))], *[dict(q, fromMs=k(4.7)) for q in (cil(.02, .3, .3, [.6, .76, .4], "#A9A595"),)], *[dict(q, fromMs=k(5.9)) for q in (cil(.17, .3, .17, [1.35, .77, .3], "#FFFFFF"), cil(.06, .31, .06, [1.35, .775, .3], "#B08E62"))]]
cena(c, "receita", 7.0, [-1.0, 1.8, 5.2], [.1, 1.6, 4.5], [0, .85, 0], [*salam("#4E5A4C"), *mesa(0, .2, 3.6, 1.2, .58), *ing, *[CARTAZ(t, x, .4, .84, .82, .22, 110, "#22335C", fromMs=k(a)) for t, x, a in (("SABÃO", -1.35, 3.2), ("PASTA", -.45, 3.8), ("CONCRETO", .5, 4.7), ("PAPEL", 1.4, 5.9))], *cabf(0, 1.45, -.2, .9, False, False), cil(.1, .85, .13, [0, 1.02, -.2], "#6B4830"), cil(.3, .06, .3, [0, 1.42, -.2], "#6B4830")], PM, MUSEU)
cena(c, "tinta", 9.5, [1.2, 1.7, 3.6], [.1, 1.5, 2.7], [0, 1.15, 0], [*salam("#4E5A4C"), *mesa(0, .1, 2.6, 1.0, .58), *[dict(q, untilMs=k(7.9)) for q in cabf(0, 1.17, .1, 1.05, False, False)], *[dict(q, fromMs=k(7.9)) for q in cabf(0, 1.17, .1, 1.05, True, False)], cil(.16, .24, .16, [.85, .74, .3], "#8E979F"), cil(.15, .02, .15, [.85, .87, .3], "#E3B894"), *mov([bloco([.04, .5, .04], [.55, 1.2, .5], "#8E6440", **inc(.6)), bloco([.1, .14, .06], [.4, 1.38, .5], "#E3B894", **inc(.6))], 7.1, 8.9, -.5, .1)], PM, MUSEU)
cena(c, "barbearia", 12.8, [-1.4, 1.7, 4.6], [.1, 1.45, 3.6], [0, .8, 0], [*salam("#7A8A7E"), bloco([.75, .1, .7], [.6, .62, -.4], "#8E2A2A"), bloco([.75, .95, .1], [.6, 1.1, -.75], "#8E2A2A"), cil(.07, .56, .2, [.6, .3, -.4], "#C9CCD2"), *mov([*prs(-1.0, .2, 1.5, "#5A3A22"), bloco([.04, 1.3, .04], [-.6, .75, .5], "#8E6440", **inc(-.2)), bloco([.4, .16, .1], [-.46, .1, .5], "#C9A24B")], 9.6, 12.4, .5), *[bola(.045, [round(-.3 + .19 * (i % 9), 2), .05, round(.35 + .17 * (i // 9), 2)], ("#17120E", "#5A3A22", "#8A5E36")[i % 3]) for i in range(36)], CARTAZ("BARBEARIA", 0, 2.25, -1.38, 1.7, .36, 150, "#22335C")], PM, MUSEU)
seq(c, ("cama", 16.5, "cama", *zo(.45, .42, 1.05, 1.28)))
cena(c, "conta", 19.9, [-1.5, 1.8, 6.6], [.2, 1.55, 5.8], [0, 1.05, -.6], [*celas4(gente=False, cama_=True), *mov(grd(-3.0, .5, 1.5), 16.6, 19.8, 6.2), *[CARTAZ(str(i + 1), (i - 1.5) * 1.25, 1.5, -.2, .4, .4, 200, "#1E7A4A", fromMs=k(17.1 + .6 * i)) for i in range(4)]], PC)
seq(c, ("teto", 22.1, "celas86", *zo(.5, .5, 1.0, 1.15)), ("ventilador", 25.1, "teto", *zo(.45, .45, 1.0, 1.18)))
def ventil(tira=None, falso=None):
    n = 10; o = [cil(1.15, .18, 1.25, [0, .5, 0], "#5E6670"), cil(.95, .2, .95, [0, .52, 0], "#17181C"), *[bloco([1.7, .05, .22], [0, .66, 0], "#8A929C", rotationY=i * 1.047) for i in range(3)], cil(.16, .14, .18, [0, .7, 0], "#C9CCD2")]
    for i in range(n):
        q = 6.283 * i / n; x, z = 1.08 * math.cos(q), 1.08 * math.sin(q); o.append(cil(.075, .12, .075, [x, .64, z], "#D9A24A", glow=.3, **({} if tira is None else {"untilMs": k(tira + .22 * i)})))
        if falso is not None and i == 2: o += [cil(.11, .16, .11, [x, .67, z], "#F2E6C2", glow=.5, fromMs=k(falso))]
    return o + [bloco([6, .1, 4], [0, .36, 0], "#4A4E44")]
cena(c, "rebites", 27.8, [-1.3, 2.7, 3.6], [.1, 2.4, 2.9], [0, .5, 0], ventil(25.3), rd(3.4, "#2E3028"), NOITEA)
cena(c, "falso", 32.6, [1.0, 1.7, 4.6], [.1, 1.4, 3.8], [0, .82, 0], [cil(.6, .3, .7, [0, .17, 0], "#5E584C"), cil(.42, .22, .42, [0, 1.35, 0], "#F2E6C2"), cil(.18, .75, .18, [0, .85, 0], "#F2E6C2"), *[cil(.2, .025, .2, [0, .52 + i * .1, 0], "#D9C99A") for i in range(7)], bloco([.5, .04, .08], [0, 1.47, 0], "#C9B888"), CARTAZ("PARAFUSO", 0, .2, .72, 1.1, .26, 140, "#22335C", untilMs=k(31.4)), CARTAZ("SABÃO", 0, .2, .72, 1.1, .26, 140, VM, fromMs=k(31.4))], rd(2.6, "#4A4E44"), MUSEU)
c.motion("meses", 34.5, P("Calendario", .5, .42, 1.0, folhas=["DEZ", "JAN", "FEV", "MAR", "ABR", "MAI", "JUN"], durMs=1500, faixa="1962"))
def quatrob(fica=None): return [parede("#3E4238", 11, 3.4), *[p for i, (F, n) in enumerate(((morr, "MORRIS"), (john_, "JOHN"), (clar, "CLARENCE"), (west, "WEST"))) for x in ((i - 1.5) * 1.15,) for p in (*F(x, -.2, 1.5), *nm(n, x, .75, .04, w=.95), *[dict(q, untilMs=k(fica)) if fica is not None and i == 3 else q for q in coletem(x, .42, .32, .5)])]] + (risco(1.72, .75, .75, 1.0, fromMs=k(fica)) if fica is not None else [])
cena(c, "quatro", 36.8, [-1.4, 1.7, 5.9], [0, 1.5, 5.3], [0, .85, 0], quatrob(), PC)
cena(c, "tres", 38.85, [1.0, 1.7, 5.8], [.2, 1.5, 5.3], [.1, .85, 0], quatrob(37.0), PC, PERIGO)
c.tx = [T(.3, 1.8, "As cabeças", size=60), T(2.1, 3.1, "A receita", size=54), T(7.3, 9.3, "Tinta cor de pele", size=50), T(9.8, 12.6, "Cabelo de gente", size=52), T(13.1, 16.3, "A foto é real", size=52), T(16.8, 19.7, "Um, dois, três, quatro", size=46), T(20.2, 21.9, "Faltava o teto", size=54), T(22.4, 24.9, "Esta era a saída", size=52), T(25.4, 27.6, "Um rebite por vez", size=50), T(35.0, 36.6, "Lugar para quatro", size=50), T(37.1, 38.6, "Só três saem", size=56)]
c.so += [S("impacto", .2), S("clique", 3.2), S("clique", 3.8), S("clique", 4.7), S("clique", 5.9), S("toque", 7.9), S("toque", 13.0), *[S("clique", 17.1 + .6 * i) for i in range(4)], S("impacto", 23.0), *[S("clique", 25.3 + .22 * i, volume=.6) for i in range(10)], S("impacto", 31.4), S("subida", 32.8), S("impacto", 37.0)]
c.salva()

# 7 ================================================================ o homem que ficou
c = Cap(7, 46.35, dict(already=4, alreadyPaid=[1, 2]))
c.motion("data", 2.6, P("CartaoData", .5, .46, 1.3, semana="SEG", dia="11", mes="JUN"))
c.motion("hora", 3.7, P("Relogio", .5, .47, 1.35, de=1275, ate=1290, durMs=700, tamanho=330))
cena(c, "apaga", 5.1, [-1.4, 1.8, 6.6], [0, 1.6, 6.0], [0, 1.1, -.7], celas4(luz_=3.9), PC, dict(NOITEA, ambient=.7))
def fundosc(sai=(), preso_=False, **x):
    """o corredor de serviço: quatro buracos na parede de trás das celas; sai = segundo em que cada um atravessa"""
    o = [bloco([11, 3.4, .1], [0, 1.7, -1.2], "#7A725E"), *[bloco([11, .09, .09], [0, q, -1.05], cor) for q, cor in ((2.5, "#A0703E"), (2.3, "#6B6A64"))], *[cil(.05, 3.3, .05, [x_, 1.65, -1.0], "#8E5A3A") for x_ in (-3.4, 3.4)]]
    for i, (F, n) in enumerate(((morr, "MORRIS"), (john_, "JOHN"), (clar, "CLARENCE"), (west, "WEST"))):
        x_ = (i - 1.5) * 1.5; o += [bloco([.8, .7, .03], [x_, .5, -1.13], "#0C0C0C"), *moldura(x_, .5, -1.12, .8, .7, "#9A917A", .06), *nm(n, x_, -1.05, 1.2, w=1.05)]
        if i < len(sai): o += [dict(q, fromMs=k(sai[i])) for q in mov(F(x_, -.9, 1.4), sai[i], sai[i] + .9, 0, 0, .95)]
        if i == 3: o += [bola(.15, [x_, .62, -1.0], "#F0C6A6"), bola(.155, [x_, .66, -1.04], "#3A2A20"), *[bola(.02, [x_ + d * .055, .63, -.86], PRETO) for d in (-1, 1)], *[bola(.07, [x_ + d * .28, .42, -1.0], "#F0C6A6") for d in (-1, 1)]]
    return o
cena(c, "saem", 9.5, [-1.6, 1.8, 6.4], [0, 1.6, 5.7], [0, .95, -.4], fundosc((5.3, 6.8, 8.2)), PC, NOITEA)
cena(c, "preso", 11.5, [1.2, 1.4, 3.8], [2.1, 1.1, 2.6], [2.2, .75, -.9], [*fundosc((-5, -5, -5)), CARTAZ("NÃO PASSA", 2.25, 1.62, -.95, 1.3, .32, 140, VM, fromMs=k(10.3))], PC, PERIGO)
cena(c, "cimento", 17.0, [-1.2, 1.6, 4.6], [.1, 1.35, 3.5], [.2, .75, -.7], [*cela_(0, 3.8, buraco=True), *west(-.45, -.6, 1.45), *nm("WEST", -.45, -.1, .28), *[bola(.06, [x, 1.0, -1.25], "#B5B09A", untilMs=k(13.6), moves=[dict(atMs=k(11.6 + .3 * i), position=[x, .85, -1.25]), dict(atMs=k(12.2 + .3 * i), position=[x + .05, .08, -1.05])]) for i, x in enumerate((.5, .85, 1.15, .65, 1.0))], *moldura(.84, .55, -1.38, .6, .44, "#C9CCD0", .16, fromMs=k(13.7)), CARTAZ("CIMENTO", .84, 1.62, -1.2, 1.1, .3, 140, "#5E6670", fromMs=k(13.9))], PC)
seq(c, ("grade", 18.8, "ventf", *zo(.4, .5, 1.25, 1.45)))
cena(c, "bem", 21.1, [1.0, 1.6, 3.8], [.1, 1.4, 3.1], [0, .95, 0], [*cela_(0, 3.4), *west(0, 0, 1.6), *[dict(q) for q in (bloco([.3, .02, .16], [.5, 1.0, .35], "#D3D8DE"), bloco([.18, .05, .05], [.3, 1.02, .35], "#8E6440"))], *nm("WEST", 0, .5, .4), CARTAZ("BEM DEMAIS", 0, 1.75, .1, 1.3, .32, 140, VM, fromMs=k(19.6))], PC, MUSEU)
seq(c, ("sobem", 24.1, "vent2", *zo(.5, .4, 1.05, 1.22)))
cena(c, "cano", 25.8, [-1.5, 2.0, 6.6], [.1, 1.8, 6.0], [0, 1.6, -.4], [bloco([5.5, 3.6, .8], [0, 1.8, -1.0], "#DAD4C2"), *[bloco([.45, .7, .03], [x, 2.2, -.58], "#2A3240") for x in (-2.0, -1.0, 1.4, 2.2)], cil(.1, 3.7, .1, [.3, 1.85, -.4], "#6E767E"), *[p for j, F in enumerate((morr, john_, clar)) for p in mov(F(.3, -.15, .85, y=2.75 + .35 * j), 24.1 + .2 * j, 25.7 + .1 * j, 0, -2.2, 0)], CARTAZ("15 METROS", -1.0, 1.2, -.3, 1.4, .32, 140, VM)], PC, NOITEA)
cena(c, "cerca", 28.4, [1.6, 1.7, 5.6], [.1, 1.5, 4.8], [0, 1.0, 0], [*aramef(-.1), *aramef(-1.1), *[p for j, F in enumerate((morr, john_, clar)) for b0 in (F(-2.6 + j * .75, .5, 1.25),) for p in anda(b0, (25.8, 0, 0, 0), (26.4 + .45 * j, 0, 0, 0), (26.8 + .45 * j, .35, 1.0, -.55), (27.2 + .45 * j, .7, 0, -1.1), (28.3, .9, 0, -1.2))]], PC, NOITEA)
seq(c, ("aviso", 29.6, "aviso", *zo(.62, .62, 1.05, 1.3)))
cena(c, "ponta", 31.1, [-1.2, 2.6, 8.2], [.3, 2.3, 7.4], [.3, .9, -.2], [*aguam(28.4, 31.2), *ilhaq(0, -.6, 1.15, (28.4, 31.4)), cil(.12, .05, .12, [2.35, .12, 1.0], "#FF5A3A", glow=2.5), CARTAZ("PONTO CEGO", 2.45, .5, 1.05, 1.25, .28, 130, VM, fromMs=k(30.0))], PA, NOITEA)
cena(c, "enche", 32.6, [1.2, 1.7, 6.6], [.1, 1.45, 5.9], [0, .75, 0], [*[dict(q, untilMs=k(31.8)) for q in botem(0, .05, .1, 1.25, cheio=False)], *[dict(q, fromMs=k(31.8)) for q in botem(0, .05, .1, 1.25)], *clar(-2.3, .1, 1.45), *acordm(-1.85, .75, .45, .42, 31.1, 32.7), *morr(2.3, -.2, 1.45), *john_(1.5, -1.0, 1.5)], PR, NOITEA)
c.motion("dez", 35.1, P("Relogio", .5, .47, 1.35, de=1290, ate=1320, durMs=1300, tamanho=330))
cena(c, "agua", 36.6, [-1.7, 1.6, 6.0], [.4, 1.4, 5.0], [0, .7, -.2], [*aguam(35.1, 36.7), *estrelas_(3, 40), *mov(botem(-.7, .1, .2, 1.15, gente=3, remos=True), 35.1, 36.7, .8)], PA, NOITEA)
def telhado(perto=False): return [*estrelas_(5, 40), bloco([9, .1, 5], [0, .05, 0], "#5E6058"), cil(.75, .5, .8, [-1.6, .32, -.7], "#6E767E"), cil(.6, .52, .6, [-1.6, .33, -.7], "#101216"), *west(-.35, .1, 1.5), *coletem(.95, .42, .5, .75), bloco([.7, .06, .12], [1.5, .15, .9], "#A87A4E"), bloco([.24, .05, .3], [1.9, .15, .9], "#A87A4E"), *capav(1.95, .95, -.3, .7, CAPAS[1]), *nm("WEST", -.35, .5, .4)]
cena(c, "tarde", 42.0, [-1.4, 1.7, 5.4], [.6, 1.3, 3.4], [.4, .7, .1], [*telhado(), CARTAZ("O DELE", 1.25, 1.45, .3, 1.0, .34, 160, VM, fromMs=k(40.9))], PC, NOITEA)
cena(c, "contou", 46.35, [1.5, 1.7, 5.0], [.1, 1.5, 3.9], [0, 1.05, 0], [*salam("#4A4E5A"), *mesa(0, .35, 1.8, .8, .56), *west(-1.1, -.05, 1.6), *agente(1.1, -.05, 1.6), *deitada(.45, .6, .4), *nm("WEST", -1.1, .3, .72), *nm("FBI", 1.1, .3, .72), bola(.07, [0, 2.6, -.2], "#FFD27A", glow=3)], PM, SALA)
c.tx = [T(3.8, 4.9, "Luzes apagadas", size=52), T(5.4, 9.3, "Um por um", size=56), T(17.3, 18.6, "Endureceu", size=58), T(21.4, 22.8, "Os outros não esperam", size=48), T(23.0, 23.9, "Telhado", size=56), T(26.1, 28.2, "Duas cercas de arame", size=48), T(28.6, 29.9, "A ponta da ilha", size=50), T(32.9, 34.9, "Cerca de 22h", size=54), T(37.0, 38.5, "Horas depois", size=52), T(42.4, 46.0, "Ele contou o plano todo", size=46)]
c.so += [S("carimbo", .3), S("impacto", 3.9), S("passagem", 5.3), S("passagem", 6.8), S("passagem", 8.2), S("impacto", 10.3), S("impacto", 13.7), S("impacto", 17.3), S("toque", 19.6), S("vento", 24.1, durationMs=1700, volume=.6), S("clique", 26.8), S("clique", 27.2), S("clique", 27.7), S("toque", 30.0), S("vento", 31.2, durationMs=1300, volume=.7), S("vento", 35.2, durationMs=1500, volume=.6), S("impacto", 40.9)]
c.salva()

# 8 ================================================================ a água
c = Cap(8, 73.25, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("busca", 3.6, "mar62", *zo(.5, .5, 1.03, 1.2)))
seq(c, ("remo", 4.7, "remo", *zo(.45, .5, 1.0, 1.1)), ("angel", 7.5, "angel", *zo(.5, .5, 1.03, 1.2)))
cena(c, "carteira", 11.4, [-1.0, 1.8, 4.8], [.1, 1.45, 3.9], [.1, .75, .1], [parede("#4A4E5A", 11, 3.4), *mesa(0, .2, 2.6, 1.0, .56), bloco([1.0, .05, .7], [-.55, .62, .2], "#BFE0EA", glow=.55), bloco([.8, .1, .5], [-.55, .69, .2], "#17181C"), bloco([.03, .11, .5], [-.55, .69, .21], "#C9A24B"), CARTAZ("CARTEIRA", -.55, .33, .75, .95, .28, 130, "#22335C"), *[p for i, (x, cor) in enumerate(((.4, "#8A5E36"), (.8, "#C9803A"), (1.2, "#5A3A22"))) for p in (dict(bloco([.34, .44, .02], [x, .98, .2], "#F4F1EA"), fromMs=k(9.4 + .3 * i)), dict(bola(.07, [x, 1.05, .22], "#F0C6A6"), fromMs=k(9.4 + .3 * i)), dict(bola(.072, [x, 1.075, .205], cor), fromMs=k(9.4 + .3 * i)), dict(cil(.05, .13, .1, [x, .9, .22], ("#2F6FB8", "#D8707E", "#3F8A5A")[i]), fromMs=k(9.4 + .3 * i)))], CARTAZ("FAMÍLIA ANGLIN", .9, .33, .75, 1.6, .28, 130, "#22335C", fromMs=k(9.9))], PC, SALA)
seq(c, ("coletes", 13.1, "colete", *zo(.55, .5, 1.05, 1.18)))
cena(c, "no", 17.7, [1.6, 1.8, 6.0], [.2, 1.3, 3.8], [.2, .6, .2], [*aguam(13.1, 17.8), *ilhaq(-1.9, -1.2, .8), *balanca_(coletem(.8, .42, .8, .85), 13.1, 17.8, .07), CARTAZ("AINDA COM O NÓ", .8, 1.35, .7, 1.7, .32, 140, VM, fromMs=k(15.8))], PA, NOITEA)
fl(c, "nenhum", 19.7, "p_onda")
seq(c, ("carro", 22.1, "chevy2", *zo(.55, .55, 1.0, 1.12)))
cena(c, "roubos", 25.5, [-1.2, 1.7, 4.8], [.1, 1.5, 3.9], [0, 1.1, 0], [parede("#4A4E5A", 11, 3.4), bloco([2.4, 1.5, .06], [.55, 1.65, -1.36], "#8E6B48"), *agente(-1.3, 0, 1.65), CARTAZ("ROUBOS LIGADOS A ELES", .55, 2.05, -1.3, 2.2, .26, 110, "#22335C"), CARTAZ("0", .55, 1.1, -1.3, .9, .9, 420, VM, fromMs=k(24.0)), *nm("FBI", -1.3, .5, .4)], PC, MUSEU)
cena(c, "fecha", 30.7, [1.3, 1.8, 4.4], [.1, 1.4, 3.2], [0, .85, 0], [parede("#4A4E5A", 11, 3.4), *mesa(0, .2, 2.6, 1.0, .56), bloco([1.5, .16, .9], [0, .68, .2], "#C9A86A"), bloco([.5, .05, .2], [-.4, .74, -.32], "#C9A86A"), CARTAZ("CASO ALCATRAZ", 0, 1.1, .1, 1.7, .34, 150, "#22335C"), CARTAZ("1979: FECHADO", 0, 1.5, .1, 1.7, .34, 150, "#5E6670", fromMs=k(27.6)), CARTAZ("PROVAVELMENTE", 0, .38, .75, 1.7, .3, 140, VM, fromMs=k(28.7))], PC, SALA)
c.motion("dezembro", 32.9, P("CartaoData", .5, .46, 1.3, semana="DOM", dia="16", mes="DEZ"))
seq(c, ("mesma", 35.2, "nevoa", *zo(.7, .7, 1.05, 1.3)))
def scott(x, z, e=1.6, y=.02, luvas=None, **a): return [dict(i, **a) for i in prs(x, z, e, "#C9A06A", y=y)] + ([] if luvas is None else [q for d in (-1, 1) for q in luvam(x + d * .24 * e, y + .42 * e, z + .06, .85, fromMs=k(luvas))])
cena(c, "scott", 41.8, [-1.0, 1.6, 5.2], [.1, 1.45, 4.4], [0, 1.0, 0], [parede("#4E564A", 11, 3.4), *scott(0, 0, 1.7, luvas=38.6), CARTAZ("JOHN PAUL SCOTT", 0, .42, .55, 1.9, .3, 130, "#22335C"), CARTAZ("SEM BOTE", -1.2, 1.6, -.2, 1.2, .32, 140, VM, fromMs=k(37.1)), CARTAZ("LUVAS COM AR", 1.25, 1.6, -.2, 1.45, .32, 140, "#8E4A1E", fromMs=k(38.6))], PC)
cena(c, "nada", 43.6, [1.4, 1.5, 5.0], [-.1, 1.2, 4.2], [0, .6, 0], [*aguam(41.8, 43.7), *mov([deitado(.16, .9, [-.9, .24, .2], JEANS), bola(.17, [-.3, .34, .2], "#F0C6A6"), bola(.175, [-.33, .38, .19], "#C9A06A"), *luvam(-.8, .4, .5, .75), *luvam(-1.0, .4, -.15, .75)], 41.8, 43.7, 1.0)], PA, NOITEA)
fl(c, "ponte", 46.0, "g_ponte")
cena(c, "jovens", 50.0, [-1.2, 1.7, 6.0], [.2, 1.45, 5.3], [.2, .8, 0], [*aguam(46.0, 50.1, n=2), bloco([8, .16, 3.0], [0, .1, .9], "#6E675A"), *scott(0, .7, 1.45, y=.18, luvas=45), *crianca(-1.5, .5, "#C9486E", 1.4, cab="#C9803A", y=.18), *crianca(1.5, .5, "#3F8A5A", 1.45, cab="#17120E", y=.18), *crianca(2.2, .2, "#D9A63A", 1.4, y=.18), CARTAZ("SCOTT", 0, .42, 1.25, .8, .26, 130, "#22335C")], PA, FRIOL)
seq(c, ("vivo", 51.4, "horse2", *zo(.5, .55, 1.05, 1.18)))
cena(c, "gelo", 54.7, [1.3, 1.9, 5.0], [0, 1.5, 4.0], [0, .6, 0], lagog(51.4, 54.7), PA, FRIOL)
BA = dict(key="#FFF0D0", rim="#8FC0E8", background="#08121C", ambient=.95, angle=.9, beam=.03, focus=[0, .2, 0])
def mapab(i, b, o, t=(0, .1, .1)): cena(c, i, b, [.5, 5.6, 5.0], [.1, 5.3, 4.4], list(t), o, bx(7.8, 4.8, "#12303F"), BA)
mapab("estudo", 59.3, [*baia(), *[p for j in range(4) for p in mov([bloco([.5, .03, .05], [2.6 - j * .3, .08, -.5 + .32 * j], "#8FD0F0", glow=.9)], 54.9 + .2 * j, 59.2, -3.6, 0, .1)]])
mapab("dez", 63.0, [*baia(SAIDA, "#FF5A50", 59.8, 62.8), CARTAZ("SAINDO ÀS 22h", 1.2, .5, -.45, 1.7, .28, 130, VM)])
mapab("onze", 66.6, [*baia(CHEGA, "#5BE58A", 64.0, 66.2), CARTAZ("SAINDO ÀS 23h30", 1.5, .5, -.35, 1.8, .28, 130, "#1E7A4A")])
mapab("remo", 69.6, [*baia(CHEGA, "#5BE58A", 60, 61, 66.8), CARTAZ("REMO", 1.05, .3, -.42, .7, .24, 120, "#8E4A1E", fromMs=k(68.6))])
seq(c, ("hora", 73.25, "porsol", *zo(.35, .5, 1.03, 1.2)))
c.tx = [T(.3, 1.8, "10 dias de busca", size=54), T(2.0, 3.4, "Mar, terra e ar", size=52), T(3.7, 4.65, "O remo", size=56), T(5.0, 7.3, "Achado na ilha Angel", size=48), T(11.6, 12.9, "Dois coletes", size=54), T(18.0, 19.5, "Nenhum corpo", size=58), T(20.0, 21.9, "Roupas e um carro", size=50), T(33.2, 35.0, "Outro preso, a mesma água", size=44), T(43.9, 45.8, "Mais de 4 km", size=56), T(46.4, 48.2, "Adolescentes o acharam", size=46), T(50.2, 51.2, "Vivo", size=56), T(51.7, 54.5, "E os irmãos Anglin?", size=50), T(55.2, 59.0, "Holanda, 2014: as correntes", size=44), T(60.8, 62.8, "Quase sem chance", size=50), T(65.2, 66.4, "Dava", size=56), T(69.9, 71.6, "Que horas o bote saiu?", size=46)]
c.so += [S("toque", .3), S("impacto", 3.8), S("clique", 9.4), S("clique", 9.7), S("clique", 10.0), S("impacto", 15.8), S("impacto", 18.0), S("impacto", 24.0), S("carimbo", 27.6), S("impacto", 28.7), S("carimbo", 31.3), S("impacto", 37.1), S("impacto", 38.6), S("vento", 41.9, durationMs=1700, volume=.5), S("impacto", 50.2), S("toque", 55.0), S("impacto", 60.8), S("impacto", 65.2), S("clique", 68.6), S("impacto", 71.8, volume=.7)]
c.salva()

# 9 ================================================================ a foto do Brasil
c = Cap(9, 65.6, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("cidade", 2.9, "donal", *zo(.5, .5, 1.05, 1.2)))
def maef(a): return [*salam("#6E5A6A"), *porta(-1.7, letreiro=None, cor="#8E6440"), *homem(.2, 0, "#7A5E8E", 1.5, 1, cab="#C9C4B8"), cil(.12, .5, .4, [.2, .28, 0], "#7A5E8E"), bola(.11, [.2, 1.22, -.08], "#C9C4B8"), *mesa(1.5, .1, 1.1, .8, .56, "#F2EFE8"), *[dict(q, position=[q["position"][0], q["position"][1] + .56, q["position"][2]], fromMs=k(a + .35 * (i // 2))) for i, q in enumerate([p for j in range(6) for p in flor(1.2 + .13 * j, .1 + .1 * (j % 2), ("#F08DB0", "#F2C230", "#FFFFFF")[j % 3])])], cil(.2, .2, .15, [1.5, .7, .15], "#4C8FD6"), *nm("A MÃE", .2, .45, .35)]
cena(c, "flores", 6.9, [-1.3, 1.7, 4.8], [.3, 1.5, 3.8], [.4, .95, 0], maef(4.6), PM, QUENTE)
cena(c, "cartao", 8.6, [1.9, 1.6, 3.0], [1.5, 1.35, 2.1], [1.4, .9, .1], [*[q for q in maef(0) if q.get("text") != "A MÃE"], bloco([.5, .32, .03], [1.35, .82, .5], "#FBF8EE"), CARTAZ("DE: ?", 1.35, .72, .53, .42, .2, 120, "#22335C")], PM, QUENTE)
def enterro(): return [bloco([9, 3.2, .1], [0, 1.6, -1.8], "#6E7E8E"), *[p for x in (-3.4, 3.3) for p in (cil(.1, 1.2, .14, [x, .6, -1.3], "#5A3E2A"), bola(.6, [x, 1.6, -1.3], "#3F5E3A"))], bloco([1.5, .4, .7], [0, .22, .1], "#6B4830"), bloco([1.56, .08, .76], [0, .46, .1], "#7A5638"), *[bola(.07, [(i - 3) * .18, .54, .1 + .1 * (i % 2)], ("#FFFFFF", "#F08DB0")[i % 2]) for i in range(7)], *[p for i, x in enumerate((-2.7, -2.1, -1.5)) for p in civil(x, -.5 + .1 * (i % 2), "#22252B", 1.3, 1)]]
cena(c, "enterro", 12.9, [-1.6, 1.8, 6.0], [.2, 1.6, 5.0], [.1, 1.05, -.3], [*enterro(), *alta(1.0, -.6, 2.0), *alta(1.9, -.5, 2.05, "#5E2A3E", "#E0B04A")], bx(9, 5, "#5E7A4E"), MUSEU)
cena(c, "altas", 16.3, [2.0, 1.7, 3.6], [1.5, 1.75, 2.4], [1.45, 1.5, -.5], [*enterro(), *alta(1.0, -.6, 2.0), *alta(1.9, -.5, 2.05, "#5E2A3E", "#E0B04A")], bx(9, 5, "#5E7A4E"), MUSEU)
c.globo("boato", 21.2, gc((16.3, -90, 20, 1.6, .1), (21.2, -58, -8, 1.35, .1)), (-60, 5), pins=[pin([-77.04, 38.9], "FBI", 16.6, side="left"), pin([-50, -14], "BRASIL, 1965", 18.0)], routes=[dict(rota(16.8, 18.8, [-77.04, 38.9], [-62, 14], [-50, -14]), airplane=True)], countries=["Brazil"])
cena(c, "nada", 22.8, [-1.0, 1.6, 4.0], [0, 1.45, 3.3], [0, 1.05, 0], [*salam("#5E6A4C"), *agente(0, 0, 1.7), CARTAZ("NADA", 0, .45, .55, 1.0, .34, 170, VM, fromMs=k(21.4)), *cacto(-2.2, -.8, .1)[:0]], PM, SOL)
seq(c, ("rio", 26.6, "rio70", *zo(.35, .45, 1.03, 1.2)), ("copa", 28.7, "rio71", *zo(.5, .6, 1.05, 1.2)))
def dupla(): return [bloco([9, 3.4, .1], [0, 1.7, -2.0], "#A9C8DE"), bloco([9, .9, .2], [0, .3, -1.8], "#7E8A4E"), *cupinz(1.25, -.2, 1.15), *homem(-1.0, .1, "#E9E4D4", 1.6, 1, cab="#6E4A2A"), *homem(-.1, .1, "#5E8AB0", 1.6, 1, cab="#4A3220"), *oculos(-1.0, .1, 1.6), *oculos(-.1, .1, 1.6)]
PT_ = bx(9, 5, "#A5653E")
cena(c, "foto", 30.5, [1.5, 1.8, 4.6], [.2, 1.5, 3.6], [0, 1.1, 0], [*salam("#5A4E44"), *mesa(0, .1, 2.8, 1.0, .56), bloco([1.7, 1.25, .04], [0, 1.25, .1], "#F7F2E4"), bloco([1.5, 1.0, .02], [0, 1.3, .13], "#6E7A5A"), CARTAZ("?", 0, .95, .15, .7, .7, 420, "#5E6A4C"), CARTAZ("1975", 0, .4, .7, .8, .3, 150, VM)], PM, SALA)
cena(c, "dois", 34.8, [-1.5, 1.7, 5.4], [.2, 1.5, 4.2], [.1, 1.0, 0], dupla(), PT_, SOL)
seq(c, ("fazenda", 37.0, "cupim3", *zo(.72, .55, 1.1, 1.4)))
def perito(nome, t, a, cor, F, **x): return [*salam("#46505E"), *F, bloco([1.0, .75, .04], [.95, 1.35, -.2], "#F7F2E4"), bloco([.88, .6, .02], [.95, 1.38, -.17], "#A9B88A"), *[p for d in (-.18, .1) for p in (bola(.07, [.95 + d, 1.42, -.15], "#F0C6A6"), cil(.05, .24, .09, [.95 + d, 1.24, -.15], "#4E5A6E"), bloco([.11, .03, .02], [.95 + d, 1.43, -.08], PRETO))], cil(.14, .4, .2, [1.24, 1.28, -.15], "#9A5A36"), CARTAZ(nome, -.75, .42, .5, 1.9, .28, 120, "#22335C"), CARTAZ(t, .95, .72, .1, 1.6, .34, 150, cor, fromMs=k(a))]
lup = lambda x, y, z: [disco(.2, .05, [x, y, z], "#C9A24B"), disco(.16, .06, [x, y, z + .005], "#CFE8F4", glow=.3), bloco([.05, .34, .05], [x - .17, y - .27, z], "#5B3B26", **inc(-.5))]
cena(c, "sim", 41.0, [-1.2, 1.7, 4.6], [.1, 1.5, 3.7], [.1, 1.05, 0], [*perito("PERITOS DA FAMÍLIA", "PROVAVELMENTE", 39.2, "#1E7A4A", homem(-.75, 0, "#E9E4D4", 1.65, 1, cab="#8A8580")), *lup(-.15, 1.15, .3)], PM, MUSEU)
cena(c, "nao", 43.3, [1.4, 1.7, 4.4], [.2, 1.5, 3.7], [.1, 1.05, 0], perito("PERITO DA POLÍCIA", "NÃO", 42.4, VM, marshalm(-.75, 0, 1.65)), PM, MUSEU)
cena(c, "viuva", 47.1, [-1.2, 1.6, 4.4], [.1, 1.5, 3.4], [0, 1.05, 0], [*salam("#6E5A6A"), *dama(0, 0, 1.65, cor="#26222E", cab="#B9B4AC"), CARTAZ("A VIÚVA", 0, .42, .6, 1.1, .3, 140, "#22335C"), CARTAZ("“ELE INVENTAVA”", 0, 1.95, -.2, 2.0, .36, 140, VM, fromMs=k(45.4))], PM, QUENTE)
cena(c, "carta", 49.9, [1.0, 1.6, 3.8], [.1, 1.4, 2.8], [0, .95, 0], [parede("#46505E", 11, 3.4), *mesa(0, .1, 2.6, 1.0, .56), *mov(envelope_(0, 2.6, .2, 1.5), 47.0, 47.7, 0, -1.55), CARTAZ("2013", 0, .38, .7, .8, .3, 150, "#22335C")], PC, SALA)
def cartaf(a=None): return [parede("#46505E", 11, 3.4), *mesa(0, .0, 2.8, .9, .5), *folha(0, 1.25, .1, 1.25, 1.45, 6), CARTAZ("JOHN ANGLIN?", 0, .72, .14, 1.05, .24, 120, "#22335C", **({"fromMs": k(a)} if a is not None else {}))]
cena(c, "assina", 52.2, [-.9, 1.6, 3.6], [.1, 1.35, 2.7], [0, 1.1, .1], cartaf(50.4), PC, SALA)
c.motion("troca", 57.6, P("ListaRiscada", .5, .47, 1.3, itens=[dict(texto="Morris morreu", emMs=c.r(52.5)), dict(texto="Clarence morreu", emMs=c.r(53.1)), dict(texto="Eu tenho câncer", emMs=c.r(54.3)), dict(texto="Me entrego, se me tratarem", emMs=c.r(55.6))], largura=700), reconstruction=True)
cena(c, "letra", 60.4, [1.0, 1.6, 3.4], [.1, 1.35, 2.5], [0, 1.1, .1], [*cartaf(), *mov(lup(-.6, 1.5, .4), 57.7, 60.2, 1.0, -.5)], PC, SALA)
c.motion("inconc", 61.8, P("Carimbo", texto="INCONCLUSIVO", cor="#FF5A50", corpo=110, giro=-6))
c.motion("quem", 65.6, P("Suspeitos", qtd=5))
pay(c, (3, 29.0))
c.tx = [T(.4, 2.7, "A cidade dos Anglin", size=48), T(4.0, 6.7, "Todo Dia das Mães", size=50), T(7.1, 8.4, "Sem assinatura", size=52), T(9.2, 12.7, "No enterro dela, 1973", size=48), T(13.2, 16.1, "Altas demais", size=54), T(23.1, 26.4, "Um amigo diz que os viu", size=46), T(26.9, 28.5, "Rio, 1975", size=58), T(30.8, 34.6, "O que a foto mostra", size=48), T(35.1, 36.8, "Seria a fazenda deles", size=46), T(57.9, 60.2, "A letra é dele?", size=54), T(62.0, 65.2, "Ele, ou qualquer um", size=52)]
c.so += [S("clique", 4.6), S("clique", 5.0), S("clique", 5.4), S("impacto", 7.2), S("impacto", 13.0), S("toque", 18.0), S("impacto", 21.4), S("impacto", 29.0), S("toque", 30.8), S("impacto", 39.2), S("impacto", 42.4), S("impacto", 45.4), S("passagem", 47.3), S("impacto", 50.4), S("clique", 52.5), S("clique", 53.1), S("clique", 54.3), S("clique", 55.6), S("carimbo", 60.5)]
c.salva()

# 10 ================================================================ o aniversário
c = Cap(10, 54.2, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("fecha", 3.0, "l6083", *zo(.45, .55, 1.05, 1.25)), ("sal", 5.7, "jul25b", *zo(.6, .5, 1.05, 1.2)), ("colher", 8.2, "celafuga", *zo(.5, .42, 1.15, 1.35)))
seq(c, ("marshal", 11.4, "marshal", *zo(.5, .47, 1.0, 1.1)))
cena(c, "provav", 14.0, [-1.2, 1.7, 4.6], [.1, 1.5, 3.7], [0, 1.15, 0], [*salam("#4A4238"), *marshalm(-1.0, 0, 1.7), CARTAZ("PROVAVELMENTE", .75, 1.45, .1, 1.9, .4, 150, "#5E6670"), *[dict(q) for q in risco(.75, 1.45, .25, 1.3, fromMs=k(13.0))]], PM, MUSEU)
fl(c, "busca", 16.6, "s_baia3")
cena(c, "cem", 22.2, [1.5, 1.9, 5.2], [.1, 1.6, 3.8], [0, 1.15, 0], [*salam("#3E4A5A"), *mesa(0, .1, 2.6, 1.3, .56), *bolov(0, .58, .1, .95, "100", a=21.0), *marshalm(-1.8, -.2, 1.6)], PM, SALA)
def prazo(i, b, f, n, a, t, cor): c.motion(i, b, P("FotoImpressa", .62, .45, 1.0, largura=400, altura=460, presa="fita", legenda=n, children=c.fig(f, .5, .5)), P("Carimbo", .3, .5, texto=t, cor=cor, corpo=64, giro=-7, ini=c.r(a)))
prazo("morris", 27.8, "morris", "FRANK MORRIS", 24.4, "SET 2026", "#FF5A50")
prazo("john", 30.0, "john", "JOHN ANGLIN", 28.9, "2030", "#F2C230")
prazo("clarence", 32.5, "clarence", "CLARENCE ANGLIN", 31.0, "2031", "#F2C230")
seq(c, ("mar", 36.0, "gldn", *zo(.45, .6, 1.05, 1.2)))
cena(c, "velho", 39.3, [-1.2, 1.7, 4.8], [.1, 1.5, 3.8], [0, 1.1, 0], [*salam("#6E5A4A"), *mesa(0, .3, 2.4, 1.0, .56), *bolov(.55, .58, .3, .6, None, 8, 38.2), *homem(-.6, -.45, "#5E6A78", 1.75, 1, cab="#E9E6DE"), *oculos(-.6, -.45, 1.75), CARTAZ("NOME: ?", 0, .35, .85, 1.0, .28, 140, "#22335C", fromMs=k(38.0))], PM, QUENTE)
seq(c, ("museu", 41.6, "lancha", *zo(.35, .6, 1.03, 1.18)), ("cama", 46.6, "celafuga", *zo(.42, .93, 1.0, 1.22)), ("final", 54.2, "cabeca", *zo(.45, .42, 1.0, 1.2)))
c.tx = [T(.3, 2.8, "Março de 1963", size=54), T(3.3, 5.5, "O sal venceu", size=54), T(8.5, 11.2, "Os Marshals", size=56), T(14.3, 16.4, "Sem corpo, a busca segue", size=46), T(18.6, 20.8, "O mandado vale até os...", size=46), T(26.3, 27.6, "Sem resposta", size=52), T(33.0, 35.8, "Naquela noite?", size=54), T(36.3, 37.8, "Ou muitas velinhas?", size=50)]
c.so += [S("impacto", .3), S("toque", 6.0), S("impacto", 10.2), S("impacto", 13.0), S("impacto", 21.0), S("carimbo", 24.4), S("carimbo", 28.9), S("carimbo", 31.0), S("vento", 38.0, durationMs=900, volume=.7), S("impacto", 46.9, volume=.7)]
c.salva()
