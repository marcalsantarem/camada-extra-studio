"""Peças 3D de operacao-mincemeat. Maquetes simplificadas, fora de escala."""
import random
from kit import *
BANCO = "#5A3A2A"
VM, PRETO, CREME = "#C22A24", "#17181C", "#E9E4D4"
MARM, FERRO, FERRO2, VERDEN = "#E6E0D2", "#8A6242", "#6E4C33", "#4E9A62"
P2 = math.pi / 2
DIA = dict(key="#FFE2B0", rim="#8FC4F0", background="#13202C", ambient=.85, angle=.85, beam=.05, focus=[0, .9, 0])
SALA = dict(key="#FFC98A", rim="#8FA6E0", background="#0F0B0A", ambient=.6, angle=.75, beam=.08, focus=[0, .8, 0])
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .7, 0])
F31 = dict(fov=31, blur=1.1)
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
def deitado(r, l, pos, cor, **x): return cil(r, l, r, pos, cor, tilt=[dict(atMs=0, value=P2)], **x)
def disco(r, esp, pos, cor, **x): return cil(r, esp, r, pos, cor, tilt=[dict(atMs=0, value=P2)], rotationY=P2, **x)
def risco(x, y, z, l=.7, **a): return [bloco([.09, l, .04], [x, y, z], "#FF2216", glow=.8, tilt=[dict(atMs=0, value=v)], **a) for v in (.78, -.78)]
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def predios(z=-1.8, sem=3, n=9, w=.8, alt=(.8, 1.9), cores=("#8A8F99", "#A9927A", "#7A6A5E", "#B0A48E"), acesa="#FFD27A"):
    r = random.Random(sem); o = []
    for i in range(n):
        h = round(r.uniform(*alt), 2); x = round((i - (n - 1) / 2) * w, 2); c = cores[i % len(cores)]; o.append(bloco([w * .94, h, .7], [x, .02 + h / 2, z], c))
        for l in range(int(h / .34)):
            for q in (-.22, 0, .22): o.append(bloco([.1, .16, .02], [round(x + q * w / .8, 2), .26 + l * .34, z + .36], acesa if r.random() > .45 else "#2B3240", **({"glow": .7})))
    return o
def carro(x, z, e=1.0, cor="#1E2A44", *ch):
    """automóvel dos anos 1920, de lado"""
    o = [bloco([1.3 * e, .22 * e, .5 * e], [x, .3 * e, z], cor), bloco([.62 * e, .34 * e, .46 * e], [x - .22 * e, .56 * e, z], cor), bloco([.5 * e, .2 * e, .48 * e], [x - .22 * e, .6 * e, z], "#BFE0EE", glow=.2), bloco([.7 * e, .05 * e, .52 * e], [x - .22 * e, .75 * e, z], PRETO), bloco([.42 * e, .18 * e, .36 * e], [x + .4 * e, .46 * e, z], cor), bola(.06 * e, [x + .66 * e, .44 * e, z + .17 * e], "#FFF0B0", glow=2.4)]
    o += [p for d in (-.42, .42) for p in (disco(.16 * e, .08 * e, [x + d * e, .18 * e, z + .27 * e], PRETO), disco(.08 * e, .09 * e, [x + d * e, .18 * e, z + .28 * e], "#C9CCD2"))]
    return anda(o, *ch) if ch else o
def telefone(x, y, z, e=1.0): return [cil(.13 * e, .06 * e, .16 * e, [x, y + .03 * e, z], PRETO), cil(.025 * e, .5 * e, .03 * e, [x, y + .3 * e, z], PRETO), cil(.11 * e, .12 * e, .04 * e, [x, y + .62 * e, z + .03], "#C9A24B"), cil(.05 * e, .22 * e, .035 * e, [x + .16 * e, y + .38 * e, z], "#26282E"), bloco([.14 * e, .02 * e, .02 * e], [x + .08 * e, y + .46 * e, z], "#C9A24B")]
def fumaca(x, y, z, a, b, n=10, sem=2):
    r = random.Random(sem); return [bola(round(r.uniform(.12, .26), 2), [x, y, z], "#B9B4AC", fromMs=k(a), untilMs=k(b), moves=[dict(atMs=k(a), position=[x, y, z]), dict(atMs=k(b), position=[round(x + r.uniform(-.9, .9), 2), round(y + r.uniform(.2, 1.4), 2), round(z + r.uniform(-.3, .4), 2)])]) for _ in range(n)]
LAB = dict(key="#E9F2E4", rim="#7FC8B8", background="#0B1413", ambient=.8, angle=.8, beam=.05, focus=[0, .9, 0])
ALERTA = dict(key="#FF9A7A", rim="#FF4A3A", background="#150808", ambient=.6, angle=.8, beam=.08, focus=[0, .9, 0])
CARTAZ = lambda t, x, y, z, w=1.6, h=.42, px=150, c=VM, **a: placa(t, [x, y, z], w, h, px, c, glow=.6, border=False, **a)

def civil(x, z, cor, e=1.4, pele=0, y=.02): return pessoa(x, z, cor, pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def gaveta(abre=None, fecha=None, rotulo="1983", papel="DEFEITO"):
    """arquivo de aço com a gaveta que guarda (ou engaveta) o aviso"""
    m, m2 = "#6B7888", "#8392A3"; o = [bloco([1.9, 2.3, 1.0], [0, 1.17, -.5], m)] + [bloco([1.7, .62, .05], [0, y, .02], m2) for y in (1.9, .45)] + [bloco([.4, .06, .06], [0, y, .08], "#D9DED6") for y in (1.9, .45)]
    g = [bloco([1.7, .62, .05], [0, 1.18, .04], "#9AA9BA"), bloco([.4, .06, .06], [0, 1.02, .1], "#D9DED6"), bloco([1.6, .04, .9], [0, .9, -.42], "#4A5563"), *[bloco([.04, .4, .9], [d * .8, 1.08, -.42], "#4A5563") for d in (-1, 1)], CARTAZ(rotulo, 0, 1.3, .08, .8, .26, 130, "#26332E"), *[bloco([1.4, .5, .03], [0, 1.2, -.7 + i * .16], ("#D9C08A", "#C9A96A")[i % 2]) for i in range(4)], bloco([1.3, .62, .02], [0, 1.36, -.18], "#F6F1E2"), CARTAZ(papel, 0, 1.55, -.155, 1.1, .26, 120, VM)]
    ch = [(abre, 0, 0, 0), (abre + 1.1, 0, 0, .95)] if abre is not None else [(0, 0, 0, .95)]
    if fecha is not None: ch += [(fecha, 0, 0, .95), (fecha + .7, 0, 0, 0)]
    return o + anda(g, *ch)

def dict_y(o, h): return [dict(i, position=[i["position"][0], i["position"][1] + h, i["position"][2]]) for i in o]
giro_ = giro

# ---------------------------------------------------------------- Anticítera
MAR = dict(key="#8FD6EE", rim="#3F9CC4", background="#05202E", ambient=.75, angle=.85, beam=.14, focus=[0, .8, 0])
FOGO = dict(key="#FFB06A", rim="#FF6A2A", background="#120805", ambient=.55, angle=.8, beam=.08, focus=[0, .9, 0])
AREIA, VERDIGRIS, BRZ, BRZ2 = "#7F8E7A", "#4E8E78", "#C98F3C", "#8A5E24"
def parede(cor="#5A5F6E", w=6.8, h=3.0, z=-1.5): return bloco([w, h, .1], [0, h / 2, z], cor)
def fundo_mar(): return [modelo("lp.rock_large", [-3.4, .02, -2.0], .7), modelo("lp.rock_small", [2.9, .02, -.3], .4), modelo("lp.rock_large", [3.3, .02, -2.1], .85, 1.2), modelo("lp.rock_small", [-2.7, .02, .9], .32), bloco([11, 4.4, .1], [0, 2.0, -2.45], "#0E4A66"), *[cil(.0, h, .07, [x, h / 2, z], "#3E8E6A", tilt=[dict(atMs=0, value=-.08), dict(atMs=9000, value=.1)]) for x, h, z in ((-2.4, .9, -1.9), (-2.2, .6, -1.8), (2.3, 1.0, -1.9), (2.5, .7, -1.8), (-.9, .5, -2.1))], modelo("lp.fish", [1.7, 1.75, -1.5], .22, -1.57, moves=[dict(atMs=0, position=[3.2, 1.7, -1.5]), dict(atMs=90000, position=[-60, 1.7, -1.5])]), *[p for i, x in enumerate((-2.2, -.4, 1.7)) for p in [bola(.035, [x + .05 * j, .5 + .45 * j, -.6 - .1 * i], "#BFEFFA", glow=.6) for j in range(4)]]]
def mergulhador(x, z, e=1.0, y=.02):
    lona, cobre = "#C9B48A", "#C9753C"
    return [cil(.21 * e, .62 * e, .19 * e, [x, y + .72 * e, z], lona), *[p for d in (-1, 1) for p in (cil(.1 * e, .46 * e, .09 * e, [x + d * .11 * e, y + .25 * e, z], lona), bloco([.17 * e, .1 * e, .26 * e], [x + d * .12 * e, y + .05 * e, z + .04 * e], "#4A3A2A"), cil(.075 * e, .52 * e, .07 * e, [x + d * .3 * e, y + .78 * e, z + .06 * e], lona, tilt=[dict(atMs=0, value=d * .45)]))], cil(.24 * e, .1 * e, .2 * e, [x, y + 1.06 * e, z], cobre), bola(.2 * e, [x, y + 1.26 * e, z], cobre), disco(.1 * e, .06, [x, y + 1.27 * e, z + .19 * e], "#1A2A33"), disco(.12 * e, .04, [x, y + 1.27 * e, z + .18 * e], "#F2C777"), bloco([.025, 3.2, .025], [x - .02, y + 2.95 * e, z - .1], "#2A2420")]
def navio(x=0, z=0, y=.0, e=1.0, vela=True):
    """cargueiro romano"""
    o = [bloco([2.6 * e, .42 * e, .8 * e], [x, y + .3 * e, z], "#7A4E2E"), bloco([2.9 * e, .12 * e, .86 * e], [x, y + .55 * e, z], "#A8703F"), bloco([.5 * e, .5 * e, .7 * e], [x - 1.35 * e, y + .55 * e, z], "#7A4E2E", tilt=[dict(atMs=0, value=.5)]), bloco([.5 * e, .5 * e, .6 * e], [x + 1.35 * e, y + .55 * e, z], "#7A4E2E", tilt=[dict(atMs=0, value=-.5)]), cil(.05 * e, 2.0 * e, .05 * e, [x, y + 1.5 * e, z], "#5A3A22")]
    return o + ([bloco([1.7 * e, 1.1 * e, .05], [x, y + 1.75 * e, z + .06], "#EFE3C8"), bloco([1.8 * e, .06 * e, .08], [x, y + 2.32 * e, z + .06], "#5A3A22"), *[bloco([1.7 * e, .1 * e, .055], [x, y + q * e, z + .065], "#C9583C") for q in (1.5, 1.95)]] if vela else [])
def onda_mar(w=7.4, z0=.2): return [bloco([w, .1, 3.0], [0, .05, z0], "#174F73"), *[bloco([r, .03, .06], [x, .12, z0 + d], "#7FC4E0") for r, x, d in ((.9, -2.4, .9), (.7, -.4, 1.2), (1.0, 1.7, .8), (.6, 2.8, .2), (.8, -2.9, -.3))]]

# ---------------------------------------------------------------- Enigma
MADE, ACO2, LAMP = "#8A5A34", "#23262D", "#FFD76A"
def enigma(x=0, y=.0, z=0, e=1.0, tampa=True, acende=(), cabos=True):
    """a Enigma na caixa de madeira: discos no alto, lâmpadas, teclas e o painel de cabos na frente. acende = [(a, b, coluna, fila)]"""
    o = [bloco([1.3 * e, .34 * e, 1.3 * e], [x, y + .17 * e, z], MADE), bloco([1.2 * e, .05 * e, 1.18 * e], [x, y + .36 * e, z], ACO2), bloco([1.1 * e, .26 * e, .04], [x, y + .17 * e, z + .66 * e], "#14161B")]
    if tampa: o += [bloco([1.3 * e, 1.1 * e, .08 * e], [x, y + .9 * e, z - .66 * e], MADE), bloco([1.14 * e, .94 * e, .04], [x, y + .9 * e, z - .6 * e], "#6B4527"), bloco([.6 * e, .2 * e, .03], [x, y + 1.05 * e, z - .57 * e], "#E9E4D4")]
    o += [deitado(.1 * e, .1 * e, [x + d * .2 * e, y + .42 * e, z - .4 * e], "#C9CCD2") for d in (-1, 0, 1)]
    o += [cil(.045 * e, .02 * e, .045 * e, [x + (i - (n - 1) / 2) * .125 * e, y + .392 * e, z + (-.16 + r * .11) * e], "#4A4D55") for r, n in enumerate((9, 8, 9)) for i in range(n)]
    o += [cil(.05 * e, .05 * e, .05 * e, [x + (i - (n - 1) / 2) * .125 * e, y + .41 * e, z + (.24 + r * .13) * e], "#ECE7DA") for r, n in enumerate((9, 8, 9)) for i in range(n)]
    if cabos: o += [cil(.02 * e, .2 * e, .02 * e, [x + d * e, y + .16 * e, z + .69 * e], "#C22A24" if i % 2 else "#C9A24B", tilt=[dict(atMs=0, value=.5 if i % 2 else -.5)]) for i, d in enumerate((-.4, -.24, -.08, .08, .24, .4))]
    for a, b, c, r in acende: o += [cil(.05 * e, .03 * e, .05 * e, [x + (c - 4) * .125 * e, y + .4 * e, z + (-.16 + r * .11) * e], LAMP, glow=3, fromMs=k(a), untilMs=k(b)), lz(0, x + (c - 4) * .125 * e, y + .7 * e, z + (-.1 + r * .11) * e, 5, 2, LAMP, fromMs=k(a), untilMs=k(b))]
    return o
def militar(x, z, e=1.6, cor="#6B7568", pele=3, y=.02, sentado=False):
    """militar com quepe, sem insígnia"""
    return civil(x, z, cor, e, pele, y) + [cil(.15 * e, .06 * e, .12 * e, [x, y + .8 * e, z], cor), bloco([.2 * e, .02 * e, .1 * e], [x, y + .765 * e, z + .1 * e], PRETO), bloco([.03 * e, .3 * e, .02], [x, y + .34 * e, z + .12 * e], "#C9CCD2")]
def moca(x, z, e=1.55, pele=3, cor="#26324E", y=.02, cab="#5A3A24"):
    """auxiliar da Marinha: farda azul, gola branca, quepe redondo"""
    return pessoa(x, z, cor, pele, e, y) + [bola(.125 * e, [x, y + .68 * e, z - .03 * e], cab), bola(.05 * e, [x - .1 * e, y + .6 * e, z - .02], cab), bola(.05 * e, [x + .1 * e, y + .6 * e, z - .02], cab), cil(.1 * e, .05 * e, .11 * e, [x, y + .79 * e, z], "#1B2338"), bloco([.12 * e, .06 * e, .02], [x, y + .52 * e, z + .1 * e], "#F4F0E4"), *[bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]]
def bombe(x=0, z=-.6, e=1.0, gira=None, para=None, cols=9, lin=6):
    """a máquina de Turing: armário cheio de tambores coloridos; as marcas giram entre `gira` e `para` (segundos)"""
    w = cols * .34 * e; o = [bloco([w + .3 * e, 2.4 * e, .7 * e], [x, .02 + 1.2 * e, z], "#6B4A32"), bloco([w + .14 * e, 2.24 * e, .06], [x, .02 + 1.2 * e, z + .36 * e], "#3A2C22")]
    CT = ("#D9A441", "#C9553C", "#3F8E6A", "#4C7FB0", "#B9B4A8", "#8A5A9E")
    for l in range(lin):
        for c in range(cols):
            px, py = round(x + (c - (cols - 1) / 2) * .34 * e, 3), round(.02 + (2.1 - l * .36) * e, 3)
            o += [disco(.15 * e, .12 * e, [px, py, z + .42 * e], CT[(l + c // 3) % 6]), disco(.05 * e, .14 * e, [px, py, z + .43 * e], "#EDE6D4")]
            if gira is not None:
                v = 9 if l % 3 == 0 else 2.4 if l % 3 == 1 else .7
                o.append(bloco([.03 * e, .25 * e, .02], [px, py, z + .5 * e], "#1A1410", tilt=[dict(atMs=k(gira), value=0), dict(atMs=k(para), value=round(-v * (para - gira) / 2, 2))]))
            else: o.append(bloco([.03 * e, .25 * e, .02], [px, py, z + .5 * e], "#1A1410", tilt=[dict(atMs=0, value=(l + c) % 5 * .6)]))
    return o
def submarino(x=0, y=.3, z=0, e=1.0, cor="#4A545E"):
    return [deitado(.3 * e, 3.2 * e, [x, y, z], cor), bola(.3 * e, [x - 1.6 * e, y, z], cor), bola(.3 * e, [x + 1.6 * e, y, z], cor), bloco([3.0 * e, .06 * e, .34 * e], [x, y + .3 * e, z], "#3A434C"), bloco([.7 * e, .5 * e, .3 * e], [x + .1 * e, y + .55 * e, z], cor), bloco([.8 * e, .05 * e, .36 * e], [x + .1 * e, y + .8 * e, z], "#3A434C"), cil(.02 * e, .5 * e, .02 * e, [x + .2 * e, y + 1.05 * e, z], "#8A939C"), cil(.03 * e, .5 * e, .03 * e, [x - .75 * e, y + .45 * e, z], "#2A3138", tilt=[dict(atMs=0, value=P2 * .9)])]
def cargueiro(x=0, y=.1, z=0, e=1.0, cor="#6E3A30"):
    return [bloco([2.4 * e, .4 * e, .6 * e], [x, y + .2 * e, z], cor), bloco([2.5 * e, .06 * e, .64 * e], [x, y + .42 * e, z], "#D9D2C2"), bloco([.5 * e, .5 * e, .44 * e], [x - .3 * e, y + .68 * e, z], "#E9E4D4"), cil(.1 * e, .5 * e, .1 * e, [x - .3 * e, y + 1.15 * e, z], "#2A2D36"), *[bloco([.34 * e, .22 * e, .4 * e], [x + d * e, y + .54 * e, z], c) for d, c in ((.35, "#C9A24B"), (.8, "#3F8E6A"), (-.95, "#4C7FB0"))]]
def mar(cor="#143E5E", z0=0): return [bloco([8, .1, 4.4], [0, .05, z0], cor), *[bloco([r, .03, .05], [x, .11, z0 + d], "#6FB4D4") for r, x, d in ((.9, -2.4, 1.6), (.7, -.4, 1.9), (1.0, 1.7, 1.4), (.6, 2.9, .9), (.8, -3.0, .5), (.7, 2.4, -.6))]]
def bike(x=0, z=0, e=1.0, *ch):
    """Turing de bicicleta, com a máscara contra o pólen"""
    A = "#2A2D36"; o = [p for d in (-.55, .55) for p in (disco(.36 * e, .05 * e, [x + d * e, .38 * e, z], A), disco(.29 * e, .06 * e, [x + d * e, .38 * e, z], "#C9D3DC"), disco(.05 * e, .08 * e, [x + d * e, .38 * e, z], A))]
    o += [bloco([.8 * e, .05 * e, .05 * e], [x, .78 * e, z], "#B0443A"), bloco([.05 * e, .5 * e, .05 * e], [x - .22 * e, .62 * e, z], "#B0443A", tilt=[dict(atMs=0, value=-.3)]), bloco([.05 * e, .6 * e, .05 * e], [x + .48 * e, .66 * e, z], "#B0443A", tilt=[dict(atMs=0, value=.25)]), bloco([.26 * e, .05 * e, .14 * e], [x - .28 * e, .92 * e, z], A), bloco([.05 * e, .05 * e, .5 * e], [x + .4 * e, 1.0 * e, z], A)]
    o += [cil(.17 * e, .66 * e, .2 * e, [x - .2 * e, 1.26 * e, z], "#5E6A58", tilt=[dict(atMs=0, value=-.12)]), bola(.2 * e, [x - .08 * e, 1.74 * e, z], PELE[3]), bola(.205 * e, [x - .13 * e, 1.8 * e, z], "#3A2A1C"), bloco([.4 * e, .08 * e, .08 * e], [x + .14 * e, 1.28 * e, z + .2 * e], "#5E6A58", tilt=[dict(atMs=0, value=-.45)]), cil(.09 * e, .5 * e, .07 * e, [x - .02 * e, .72 * e, z + .1 * e], "#3E4656", tilt=[dict(atMs=0, value=.35)])]
    o += [bola(.13 * e, [x + .07 * e, 1.7 * e, z + .05 * e], "#3F4A3A"), disco(.06 * e, .05 * e, [x + .1 * e, 1.78 * e, z + .16 * e], "#CFE6EE"), cil(.07 * e, .16 * e, .07 * e, [x + .2 * e, 1.6 * e, z + .06 * e], "#8A939C", tilt=[dict(atMs=0, value=-.9)])]
    return anda(o, *ch) if ch else o
def arvores(z=-1.5): return [modelo("lp.tree_oak" if i % 2 else "lp.tree_fat", [x, .02, z - .2 * (i % 2)], 1.7 + .2 * (i % 3)) for i, x in enumerate((-3.0, -2.0, 2.1, 3.1))]
def mansao(x=0, z=-1.0, e=1.0):
    t, p = "#B0573F", "#E6DCC6"; o = [bloco([3.4 * e, 1.3 * e, .9 * e], [x, .02 + .65 * e, z], t), bloco([3.6 * e, .1 * e, 1.0 * e], [x, 1.36 * e, z], p)]
    for d, c in ((-1.15, t), (1.0, t)): o += [bloco([.8 * e, 1.7 * e, 1.0 * e], [x + d * e, .02 + .85 * e, z + .06], c), cil(.0, .55 * e, .62 * e, [x + d * e, 1.98 * e, z + .06], "#4A5A56")]
    o += [cil(.34 * e, .5 * e, .36 * e, [x - .2 * e, 1.6 * e, z + .1], "#3F8E7A"), bola(.34 * e, [x - .2 * e, 1.84 * e, z + .1], "#4FA08A")]
    return o + [bloco([.2 * e, .32 * e, .03], [x + q * e, h * e, z + (.58 if abs(q) > .7 else .47) * e], "#FFD98A", glow=.8) for h in (.45, 1.0) for q in (-1.32, -.98, -.5, -.1, .3, .84, 1.16)]
def caneca(x, y, z, e=1.0): return [cil(.13 * e, .3 * e, .13 * e, [x, y + .15 * e, z], "#F4F0E4"), bloco([.05 * e, .18 * e, .04 * e], [x + .17 * e, y + .16 * e, z], "#F4F0E4"), cil(.11 * e, .02, .11 * e, [x, y + .305 * e, z], "#5A3A24")]
def papel(x, y, z, w=.5, d=.36, cor="#EFE6D0", linhas=4, **a): return [dict(p, **a) for p in [bloco([w, .015, d], [x, y, z], cor)] + [bloco([w * .74, .006, .018], [x, y + .011, round(z - d * .3 + i * d * .2, 3)], "#5E5244") for i in range(linhas)]]
def fogueira(x=0, z=0, e=1.0): return [p for i in range(7) for p in [cil(.0, (.5 + .16 * (i % 3)) * e, .12 * e, [x + (-.36 + i * .12) * e, .02 + (.28 + .08 * (i % 3)) * e, z + .06 * (i % 2)], ("#FF7A2A", "#FFB03A", "#FFD76A")[i % 3], glow=2.2, tilt=[dict(atMs=j * 260, value=.12 * (-1) ** (i + j)) for j in range(60)])]] + [lz(0, x, .9 * e, z + .5, 9, 5, "#FF9A4A")]
def cama(x, z, e=1.0, y=.02, cor="#8A5A34", **t): return [bloco([1.5 * e, .1 * e, .7 * e], [x, y + .36 * e, z], cor), bloco([1.4 * e, .12 * e, .62 * e], [x, y + .46 * e, z], "#D9CDB2"), bloco([.08 * e, .8 * e, .72 * e], [x - .74 * e, y + .4 * e, z], cor), *[cil(.04 * e, .34 * e, .04 * e, [x + a * e, y + .17 * e, z + b * e], cor) for a in (-.66, .66) for b in (-.28, .28)]]
def poltrona(x, z, e=1.0, cor=BANCO, rot=0): return [bloco([.52 * e, .14 * e, .5 * e], [x, .02 + .34 * e, z], cor), bloco([.52 * e, .72 * e, .12 * e], [x, .02 + .72 * e, z - .24 * e], cor), bloco([.4 * e, .16 * e, .06 * e], [x, .02 + 1.0 * e, z - .17 * e], "#EFE6D2"), bloco([.06 * e, .06 * e, .46 * e], [x - .29 * e, .02 + .52 * e, z], "#3A3E48"), bloco([.06 * e, .06 * e, .46 * e], [x + .29 * e, .02 + .52 * e, z], "#3A3E48"), bloco([.4 * e, .3 * e, .3 * e], [x, .02 + .14 * e, z], "#2A2D34")]
# ---------------------------------------------------------------- Mincemeat
AZUL, KAKI, COURO = "#2E6E8E", "#8A7A52", "#7A4526"
MADRUGA = dict(NOITE, background="#0A1830", ambient=.95, focus=[0, .7, 0])
AURORA = dict(key="#FFC79A", rim="#7FB0E8", background="#27405E", ambient=.85, angle=.85, beam=.06, focus=[0, .7, 0])
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))
def pasta(x, y, z, e=1.0, selo=True):
    """a pasta oficial de couro, em pé, de frente"""
    return [bloco([1.2 * e, .82 * e, .26 * e], [x, y + .41 * e, z], COURO), bloco([1.22 * e, .34 * e, .28 * e], [x, y + .68 * e, z], "#5E331B"), bloco([.14 * e, .16 * e, .04 * e], [x, y + .5 * e, z + .15 * e], OURO, glow=.3), bloco([.4 * e, .06 * e, .08 * e], [x, y + .98 * e, z], "#3E2212"), *[bloco([.06 * e, .16 * e, .08 * e], [x + d * .18 * e, y + .9 * e, z], "#3E2212") for d in (-1, 1)], *([bloco([.34 * e, .2 * e, .02], [x - .34 * e, y + .3 * e, z + .14 * e], "#F2EFE8")] if selo else [])]
def corrente(x0, y0, x1, y1, z, n=9): return [bola(.045, [round(x0 + (x1 - x0) * i / (n - 1), 3), round(y0 + (y1 - y0) * i / (n - 1) - .22 * math.sin(math.pi * i / (n - 1)), 3), z], "#C9CCD2") for i in range(n)]
def envelope(x, y, z, e=1.0, lacre=True, cor="#A8926A"):
    """envelope em pé, com a aba e o lacre de cera"""
    return [bloco([1.6 * e, 1.0 * e, .05 * e], [x, y + .5 * e, z], cor), *[bloco([.95 * e, .03 * e, .02 * e], [x + d * .4 * e, y + .74 * e, z + .03 * e], "#7E6B48", tilt=[dict(atMs=0, value=d * .52)]) for d in (-1, 1)], *([disco(.15 * e, .05 * e, [x, y + .52 * e, z + .05 * e], "#B3261E"), disco(.09 * e, .06 * e, [x, y + .52 * e, z + .055 * e], "#D9443A")] if lacre else [])]
def cilio(x, y, z, e=1.0, **a): return [dict(bloco([.2 * e, .035 * e, .03 * e], [x + (i - 2) * .17 * e, y - .035 * e * (i - 2) ** 2, z], PRETO, tilt=[dict(atMs=0, value=-.21 * (i - 2) * 1.7)]), **a) for i in range(5)]
def tubo(x, y, z, e=1.0, aberto=False): return [deitado(.26 * e, 1.9 * e, [x, y, z], "#9AA3AC"), *[deitado(.28 * e, .07 * e, [x + d * e, y, z], "#6E7780") for d in (-.7, 0, .7)], *([bola(.24 * e, [x + .96 * e, y, z], "#23282E")] if aberto else [deitado(.29 * e, .08 * e, [x + .97 * e, y, z], "#6E7780")])]
def boia(x, y, z, e=1.0, *ch):
    """o major na água: casaco, colete amarelo e a pasta; sem rosto"""
    o = [deitado(.17 * e, .8 * e, [x, y, z], KAKI), deitado(.185 * e, .34 * e, [x - .18 * e, y + .01, z], "#E8B32E"), bola(.13 * e, [x - .56 * e, y + .02, z], "#4A3A2C"), *[p for d in (-.09, .09) for p in (deitado(.075 * e, .62 * e, [x + .62 * e, y - .03, z + d * e], "#5E5438"), bloco([.1 * e, .2 * e, .12 * e], [x + .96 * e, y + .02, z + d * e], "#2A1E16"))], deitado(.055 * e, .5 * e, [x - .02 * e, y + .08 * e, z - .2 * e], KAKI, rotationY=.35), bloco([.34 * e, .1 * e, .26 * e], [x + .1 * e, y + .06 * e, z + .34 * e], COURO), bloco([.03 * e, .03 * e, .24 * e], [x + .05 * e, y + .1 * e, z + .18 * e], "#C9CCD2")]
    return anda(o, *ch) if ch else o
def balanca_mar(a, b, dy=.05, dx=.0, passo=1.1): return [(a + i * passo, dx * i, dy * (i % 2), 0) for i in range(int((b - a) / passo) + 2)]
def furgao(x, z, e=1.0, *ch):
    o = [bloco([1.5 * e, .9 * e, .7 * e], [x - .25 * e, .7 * e, z], "#2F4A3E"), bloco([.55 * e, .5 * e, .66 * e], [x + .72 * e, .5 * e, z], "#2F4A3E"), bloco([.3 * e, .3 * e, .68 * e], [x + .52 * e, .92 * e, z], "#BFE0EE", glow=.2), bola(.07 * e, [x + 1.0 * e, .5 * e, z + .24 * e], "#FFF0B0", glow=2.6)]
    o += [p for d in (-.62, .62) for p in (disco(.2 * e, .1 * e, [x + d * e, .22 * e, z + .36 * e], PRETO), disco(.1 * e, .11 * e, [x + d * e, .22 * e, z + .37 * e], "#C9CCD2"))]
    return anda(o, *ch) if ch else o
def coracao(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.12 * e, [x - .09 * e, y + .06 * e, z], "#E0435C"), bola(.12 * e, [x + .09 * e, y + .06 * e, z], "#E0435C"), bloco([.2 * e, .2 * e, .16 * e], [x, y - .02 * e, z], "#E0435C", tilt=[dict(atMs=0, value=.785)]))]
def medico(x, z, e=1.55, pele=3, y=.02): return pessoa(x, z, "#F2F4F6", pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C"), bloco([.05 * e, .2 * e, .02 * e], [x, y + .42 * e, z + .12 * e], "#3A4C66")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def carta(x, y, z, w=1.1, h=1.3, n=7, cor="#C9BD9C", **a): return [dict(i, **a) for i in [bloco([w, h, .02], [x, y + h / 2, z], cor)] + [bloco([w * (.78 if j % 3 != 2 else .5), .035, .01], [x - (0 if j % 3 != 2 else w * .14), y + h - .18 - j * h * .11, z + .016], "#5A5044") for j in range(n)]]
def ilha(x, z, w, d, cor="#7E9A5A"): return [cil(w, .16, w * 1.08, [x, .16, z], cor), cil(w * .7, .12, w * .9, [x + .06, .26, z], "#93AE6A")]
def tanque(x, z, e=1.0, *ch, cor="#5A5F56", y=.0):
    o = [bloco([.5 * e, .13 * e, .3 * e], [x, y + .1 * e, z], cor), bloco([.26 * e, .1 * e, .2 * e], [x, y + .21 * e, z], cor), bloco([.32 * e, .03 * e, .03 * e], [x + .24 * e, y + .22 * e, z], "#3A3E38")]
    return anda(o, *ch) if ch else o
def barco(x, z, e=1.0, y=.05, cor="#3F7FA8"): return [bloco([1.2 * e, .26 * e, .5 * e], [x, y + .16 * e, z], cor), bloco([1.3 * e, .05 * e, .54 * e], [x, y + .3 * e, z], "#F2EFE8"), bloco([.26 * e, .24 * e, .4 * e], [x - .64 * e, y + .22 * e, z], cor, tilt=[dict(atMs=0, value=.6)]), bloco([.26 * e, .24 * e, .4 * e], [x + .64 * e, y + .22 * e, z], cor, tilt=[dict(atMs=0, value=-.6)])]
def gotas_(x, y, a, b, n=8): return [dict(bola(.05, [round(x - .8 + i * .23, 2), y, .12], "#7FC4E0", glow=.5), fromMs=k(a + i * .22), moves=[dict(atMs=k(a + i * .22), position=[round(x - .8 + i * .23, 2), y + .1, .12]), dict(atMs=k(a + i * .22 + .7), position=[round(x - .8 + i * .23, 2), .08, .14])]) for i in range(n)]
