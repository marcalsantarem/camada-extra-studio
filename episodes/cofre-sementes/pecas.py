"""Peças 3D de Svalbard e outras. Maquetes simplificadas, fora de escala."""
import random
from kit import *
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
LAB = dict(key="#E9F2E4", rim="#7FC8B8", background="#0B1413", ambient=.8, angle=.8, beam=.05, focus=[0, .9, 0])
ALERTA = dict(key="#FF9A7A", rim="#FF4A3A", background="#150808", ambient=.6, angle=.8, beam=.08, focus=[0, .9, 0])
CARTAZ = lambda t, x, y, z, w=1.6, h=.42, px=150, c=VM, **a: placa(t, [x, y, z], w, h, px, c, glow=.6, border=False, **a)

def civil(x, z, cor, e=1.4, pele=0, y=.02): return pessoa(x, z, cor, pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
FOGO = dict(key="#FFB06A", rim="#FF6A2A", background="#120805", ambient=.55, angle=.8, beam=.08, focus=[0, .9, 0])
def fumaca(x, y, z, a, b, n=10, sem=2):
    r = random.Random(sem); return [bola(round(r.uniform(.12, .26), 2), [x, y, z], "#B9B4AC", fromMs=k(a), untilMs=k(b), moves=[dict(atMs=k(a), position=[x, y, z]), dict(atMs=k(b), position=[round(x + r.uniform(-.9, .9), 2), round(y + r.uniform(.2, 1.4), 2), round(z + r.uniform(-.3, .4), 2)])]) for _ in range(n)]
def parede(cor="#5A5F6E", w=6.8, h=3.0, z=-1.5): return bloco([w, h, .1], [0, h / 2, z], cor)
def navio(x=0, z=0, y=.0, e=1.0, vela=True):
    """cargueiro romano"""
    o = [bloco([2.6 * e, .42 * e, .8 * e], [x, y + .3 * e, z], "#7A4E2E"), bloco([2.9 * e, .12 * e, .86 * e], [x, y + .55 * e, z], "#A8703F"), bloco([.5 * e, .5 * e, .7 * e], [x - 1.35 * e, y + .55 * e, z], "#7A4E2E", tilt=[dict(atMs=0, value=.5)]), bloco([.5 * e, .5 * e, .6 * e], [x + 1.35 * e, y + .55 * e, z], "#7A4E2E", tilt=[dict(atMs=0, value=-.5)]), cil(.05 * e, 2.0 * e, .05 * e, [x, y + 1.5 * e, z], "#5A3A22")]
    return o + ([bloco([1.7 * e, 1.1 * e, .05], [x, y + 1.75 * e, z + .06], "#EFE3C8"), bloco([1.8 * e, .06 * e, .08], [x, y + 2.32 * e, z + .06], "#5A3A22"), *[bloco([1.7 * e, .1 * e, .055], [x, y + q * e, z + .065], "#C9583C") for q in (1.5, 1.95)]] if vela else [])
def mar(cor="#143E5E", z0=0): return [bloco([8, .1, 4.4], [0, .05, z0], cor), *[bloco([r, .03, .05], [x, .11, z0 + d], "#6FB4D4") for r, x, d in ((.9, -2.4, 1.6), (.7, -.4, 1.9), (1.0, 1.7, 1.4), (.6, 2.9, .9), (.8, -3.0, .5), (.7, 2.4, -.6))]]
def anfora(x, z, e=1.0, cor="#A8623C", y=.02, deita=0): t = dict(tilt=[dict(atMs=0, value=deita)]) if deita else {}; return [cil(.13 * e, .38 * e, .05 * e, [x, y + .24 * e, z], cor, **t), cil(.05 * e, .22 * e, .07 * e, [x - math.sin(deita) * .28 * e, y + (.24 + .28 * math.cos(deita)) * e, z], cor, **t)]
def cavalo(x, z, e=1.0, cor="#C9C0AC", y=.02): return [bloco([1.0 * e, .38 * e, .32 * e], [x, y + .5 * e, z], cor), bloco([.26 * e, .62 * e, .24 * e], [x + .5 * e, y + .85 * e, z], cor, tilt=[dict(atMs=0, value=-.45)]), bloco([.42 * e, .2 * e, .2 * e], [x + .76 * e, y + 1.1 * e, z], cor, tilt=[dict(atMs=0, value=-.35)]), *[bloco([.1 * e, .45 * e, .1 * e], [x + d * e, y + .2 * e, z + q * e], cor) for d in (-.38, .36) for q in (-.1, .1)]]
def onda_mar(w=7.4, z0=.2): return [bloco([w, .1, 3.0], [0, .05, z0], "#174F73"), *[bloco([r, .03, .06], [x, .12, z0 + d], "#7FC4E0") for r, x, d in ((.9, -2.4, .9), (.7, -.4, 1.2), (1.0, 1.7, .8), (.6, 2.8, .2), (.8, -2.9, -.3))]]
def templo(x=0, z=-1, e=1.0, cor=MARM, n=6, **a):
    """fachada grega: degraus, colunas e frontão"""
    w = 2.6 * e; o = [bloco([w + .3 * e, .1 * e, 1.5 * e], [x, .07 * e, z], "#BDB29A"), bloco([w + .14 * e, .1 * e, 1.36 * e], [x, .17 * e, z], "#CFC4AB"), bloco([w * .8, 1.15 * e, .7 * e], [x, .8 * e, z - .2 * e], "#B8A98C")]
    o += [cil(.075 * e, 1.15 * e, .09 * e, [x - w / 2 + w / n * (i + .5), .8 * e, z + .52 * e], cor) for i in range(n)]
    o += [bloco([w, .16 * e, 1.24 * e], [x, 1.45 * e, z], cor), *[bloco([w * (1 - i / 5), .085 * e, 1.24 * e], [x, (1.57 + i * .085) * e, z], "#D9CFB8" if i % 2 else cor) for i in range(5)], bloco([.34 * e, .8 * e, .03], [x, .62 * e, z + .16 * e], "#3A2A1C")]
    return [dict(i, **a) for i in o]
def vulcao(x=0, z=-1.8, e=1.0, lava=True):
    q = lambda t: (.32 + 1.3 * (1 - t) ** 1.25) * e
    o = [cil(q((i + 1) / 9), .2 * e, q(i / 9), [x, .02 + (i + .5) * .2 * e, z], ("#4A3B33", "#50403a")[i % 2]) for i in range(9)]
    return o + ([cil(.3 * e, .06, .3 * e, [x, 1.8 * e, z], "#FF5A1F", glow=1.6), lz(0, x, 2.3 * e, z + .6, 8, 5, "#FF7A3A")] if lava else [])
def coluna_cinza(x, z, y0=1.8, a=0, n=26, sem=5, e=1.0):
    r = random.Random(sem); o = []
    for i in range(n):
        h = y0 + i * .085 * e; s = .16 + i * .017
        o.append(bola(round(s * e, 3), [round(x + r.uniform(-.1, .1) * (1 + i * .16), 2), round(h, 2), round(z + r.uniform(-.1, .1), 2)], ("#6B625E", "#7D7470", "#574F4C")[i % 3], fromMs=k(a + i * .05)))
    return o
def nuvem(a, b, x0, y0, x1, y1, z=0, n=26, sem=8):
    """nuvem ardente descendo a encosta"""
    r = random.Random(sem); o = []
    for i in range(n):
        dx, dy, dz, s = r.uniform(-.5, .5), r.uniform(-.15, .35), r.uniform(-.7, .7), r.uniform(.08, .22); o.append(bola(round(s, 2), [x0 + dx * .3, y0 + dy, z + dz * .5], ("#8A6A58", "#A5532E", "#6B5A50", "#C96A35")[i % 4], fromMs=k(a), moves=[dict(atMs=k(a + i * .012), position=[round(x0 + dx * .3, 2), round(y0 + dy, 2), round(z + dz * .5, 2)]), dict(atMs=k(b + i * .012), position=[round(x1 + dx * 2.4, 2), round(y1 + dy, 2), round(z + dz, 2)])]))
    return o
def villa(x=0, z=0, e=1.0, telhado=True):
    o = [bloco([2.6 * e, .1 * e, 1.5 * e], [x, .07, z], "#CFC4AB"), bloco([2.4 * e, .6 * e, .5 * e], [x, .12 + .3 * e, z - .4 * e], "#E2C79A"), *[cil(.05 * e, .56 * e, .055 * e, [x + (-1.1 + i * .314) * e, .12 + .28 * e, z + .3 * e], MARM) for i in range(8)], bloco([2.4 * e, .07 * e, .3 * e], [x, .12 + .59 * e, z + .28 * e], MARM)]
    return o + ([bloco([2.55 * e, .09 * e, .7 * e], [x, .12 + .66 * e, z - .38 * e], "#A5532E"), bloco([1.7 * e, .02, .34 * e], [x, .14, z - .0 * e], "#4FC3FF", glow=.6)] if telhado else [])
def col(x, z, h=2.6, r=.17, cor=MARM): return [cil(r * .86, h, r, [x, .02 + h / 2, z], cor), bloco([r * 2.7, .1, r * 2.7], [x, .07, z], cor), bloco([r * 2.7, .12, r * 2.7], [x, h + .06, z], cor)]

CINZA, CINZA2, TERRA, OCREP, VERMP = "#8C857C", "#6E6860", "#6B4E3A", "#E2A32E", "#A83226"
POMPA = dict(key="#FFDDA6", rim="#8FC4F0", background="#1A1410", ambient=.8, angle=.85, beam=.05, focus=[0, .8, 0])
CEUCINZA = dict(key="#C9B8A8", rim="#8A7466", background="#14100F", ambient=.75, angle=.85, beam=.05, focus=[0, .8, 0])
def bolas_caindo(a, b, n=26, w=6.0, z0=-1.2, z1=1.4, topo=3.4, chao=.1, sem=4, cor=("#CFC8BC", "#A9A297", "#8C857C"), r0=.035, r1=.075):
    """chuva de pedra-pomes: cada pedra cai várias vezes entre a e b (segundos)"""
    r = random.Random(sem); o = []
    for i in range(n):
        x, z, t, ch = round(r.uniform(-w / 2, w / 2), 2), round(r.uniform(z0, z1), 2), a + r.uniform(0, .9), []
        while t < b: ch += [(t, x, topo, z), (t + .62, x, chao, z), (t + .9, x, chao, z), (t + .91, x, topo, z)]; t += 1.0
        if ch: o.append(bola(round(r.uniform(r0, r1), 3), [x, topo, z], cor[i % 3], moves=mv(*ch[:36]), fromMs=k(a)))
    return o
def camadas(niveis, w=5.6, d=3.2, x=0, z=0, cor=(CINZA, "#9A938A", CINZA2)):
    """o chão sobe: [(segundo, altura do topo)]"""
    o = []; h0 = .02
    for i, (a, h) in enumerate(niveis): o.append(bloco([w - i * .02, round(h - h0, 3), d - i * .02], [x, round((h + h0) / 2, 3), z], cor[i % 3], fromMs=k(a))); h0 = h
    return o
def balcao(x=0, z=0, e=1.0, y=.02, bicho=True):
    """balcão da lanchonete: caixa ocre com painéis pintados e potes embutidos"""
    p = lambda a, b, c: [round(x + a * e, 3), round(y + b * e, 3), round(z + c * e, 3)]
    o = [bloco([2.7 * e, .95 * e, .8 * e], p(0, .475, 0), OCREP), bloco([2.8 * e, .09 * e, .9 * e], p(0, .98, 0), "#C9B49A")]
    for i, c in enumerate(("#4A6E78", VERMP, "#4A6E78")): o += [bloco([.8 * e, .7 * e, .02], p(-.88 + i * .88, .48, .405), "#241C1A"), bloco([.72 * e, .62 * e, .025], p(-.88 + i * .88, .48, .41), c)]
    for i in range(4): o += [cil(.2 * e, .05 * e, .2 * e, p(-.96 + i * .64, 1.035, .02), "#A8623C"), cil(.145 * e, .055 * e, .145 * e, p(-.96 + i * .64, 1.04, .02), "#2A1A14")]
    if bicho:
        o += [bola(.13 * e, p(0, .46, .43), "#C9552E"), bola(.07 * e, p(.13, .62, .43), "#C9552E"), cil(.0, .2 * e, .09 * e, p(-.17, .58, .43), "#26332E", tilt=[dict(atMs=0, value=.8)])]
        for d in (-1.0, -.76): o += [bola(.08 * e, p(d, .5, .43), "#8A9AA0"), cil(.02 * e, .2 * e, .03 * e, p(d, .34, .43), "#6E8E7A"), bola(.045 * e, p(d, .22, .43), "#2F6B4A")]
        o += [bloco([.34 * e, .16 * e, .04], p(.86, .46, .43), "#1C1A1B"), bola(.08 * e, p(1.06, .58, .43), "#1C1A1B"), *[bloco([.04 * e, .2 * e, .03], p(.86 + d * .13, .31, .43), "#1C1A1B") for d in (-1, 1)], bloco([.05 * e, .12 * e, .05], p(.99, .52, .44), "#D9A441")]
    return o
def cao(x, z, e=1.0, y=.02, cor="#C9BFA8", *ch):
    o = [bloco([.34 * e, .15 * e, .16 * e], [x, y + .2 * e, z], cor), bola(.09 * e, [x + .22 * e, y + .32 * e, z], cor), bloco([.08 * e, .05 * e, .07 * e], [x + .31 * e, y + .3 * e, z], cor), *[bloco([.04 * e, .14 * e, .04 * e], [x + a * e, y + .07 * e, z + b * e], cor) for a in (-.12, .12) for b in (-.05, .05)], bloco([.14 * e, .03 * e, .03 * e], [x - .22 * e, y + .28 * e, z], cor, tilt=[dict(atMs=0, value=-.7)])]
    return anda(o, *ch) if ch else o
def rua(cores=("#D9A05A", "#B85A3A", "#E2C79A", "#A8623C", "#D9B77A"), z=-1.7, h=(1.5, 1.9, 1.35, 1.75, 1.45), w=1.45, portas=True):
    """fachadas da rua: parede em duas cores, porta escura e telhado de telha"""
    o = []
    for i, c in enumerate(cores):
        x = round((i - 2) * w, 2); o += [bloco([w * .97, h[i], .8], [x, .02 + h[i] / 2, z], c), bloco([w * .98, .42, .82], [x, .23, z], VERMP if i % 2 else "#7A3A2A"), bloco([w * 1.04, .09, 1.0], [x, h[i] + .06, z], "#A5532E")]
        if portas: o += [bloco([.42, .85, .04], [x + (.2 if i % 2 else -.2), .45, z + .42], "#2A1C16")]
    return o
def moinho(x, z, e=1.0, giro_=None):
    """moinho de lava: cone embaixo, ampulheta em cima, braço de madeira que roda"""
    g = dict(moves=[]) if not giro_ else {}
    return [cil(.5 * e, .2 * e, .5 * e, [x, .02 + .1 * e, z], "#8A8478"), cil(.2 * e, .5 * e, .34 * e, [x, .02 + .42 * e, z], "#4A4A50"), cil(.32 * e, .3 * e, .18 * e, [x, .02 + .82 * e, z], "#5A5A62"), cil(.24 * e, .02, .24 * e, [x, .02 + .98 * e, z], "#E9DFC4")]
def roda_andar(o_de, a, b, cx, cz, r, volta=5.0, f0=0, passo=.35):
    """faz um grupo (função x,z → objetos) andar em círculo"""
    pts = []; t = a
    while t <= b: q = f0 + (t - a) / volta * 2 * math.pi; pts.append((t, cx + r * math.cos(q), cz + r * .72 * math.sin(q))); t += passo
    x0, z0 = pts[0][1:]; return anda(o_de(round(x0, 3), round(z0, 3)), *[(t, round(x - x0, 3), 0, round(z - z0, 3)) for t, x, z in pts])
def burro(x, z, e=1.0, venda=True):
    c = "#8A7A6A"; return [bloco([.6 * e, .3 * e, .26 * e], [x, .02 + .5 * e, z], c), bloco([.18 * e, .36 * e, .18 * e], [x + .32 * e, .02 + .72 * e, z], c, tilt=[dict(atMs=0, value=-.5)]), bloco([.3 * e, .17 * e, .17 * e], [x + .48 * e, .02 + .88 * e, z], c), *[bloco([.05 * e, .18 * e, .05 * e], [x + .4 * e, .02 + 1.05 * e, z + d * .06 * e], c) for d in (-1, 1)], *[bloco([.08 * e, .38 * e, .08 * e], [x + a * e, .02 + .19 * e, z + b * e], "#6E6052") for a in (-.22, .22) for b in (-.08, .08)]] + ([bloco([.08 * e, .1 * e, .19 * e], [x + .46 * e, .02 + .92 * e, z], VERMP)] if venda else [])
def cama(x, z, e=1.0, y=.02, cor="#8A5A34", **t): return [bloco([1.5 * e, .1 * e, .7 * e], [x, y + .36 * e, z], cor), bloco([1.4 * e, .12 * e, .62 * e], [x, y + .46 * e, z], "#D9CDB2"), bloco([.08 * e, .8 * e, .72 * e], [x - .74 * e, y + .4 * e, z], cor), *[cil(.04 * e, .34 * e, .04 * e, [x + a * e, y + .17 * e, z + b * e], cor) for a in (-.66, .66) for b in (-.28, .28)]]
def telhas(x, z, n=5, y=.02): return [bloco([.5, .05, .32], [x, y + .03 + i * .06, z], ("#B8623C", "#A5532E")[i % 2]) for i in range(n)]
def monte(x, z, r=.4, cor="#E6E0D2", y=.02): return [cil(.04, r * .8, r, [x, y + r * .4, z], cor)]
def gesso(o): return [dict(i, color="#E9E4DA") if "color" in i else i for i in o]
def pote(x=0, z=0, e=1.0, vapor=None):
    """o pote de barro visto de cima, com o ensopado"""
    o = [cil(.62 * e, .8 * e, .5 * e, [x, .02 + .4 * e, z], "#A8623C"), cil(.68 * e, .1 * e, .68 * e, [x, .02 + .82 * e, z], "#C07A4C"), cil(.55 * e, .03, .55 * e, [x, .02 + .88 * e, z], "#5A3420")]
    return o
def osso(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (cil(.045 * e, .5 * e, .045 * e, [x, y, z], "#F2EBD9", tilt=[dict(atMs=0, value=1.25)]), bola(.08 * e, [x - .24 * e, y - .08 * e + .02, z + .03], "#F2EBD9"), bola(.08 * e, [x - .23 * e, y - .08 * e, z - .05], "#F2EBD9"), bola(.075 * e, [x + .24 * e, y + .08 * e, z + .03], "#F2EBD9"), bola(.075 * e, [x + .24 * e, y + .09 * e, z - .05], "#F2EBD9"))]
def navio2(x, z, e=1.0, *ch): return anda(navio(x, z, .05, e), *ch) if ch else navio(x, z, .05, e)
# ------------------------------------------------ o voo 305
CABINE = dict(key="#FFE3B8", rim="#8FB4E8", background="#0D0F14", ambient=.75, angle=.85, beam=.05, focus=[0, .8, 0])
MADRUGA = dict(NOITE, background="#0A1322", ambient=.9, focus=[0, .9, 0])
AZUL, BANCO = "#22334E", "#B5562E"
def poltrona(x, z, e=1.0, cor=BANCO, rot=0): return [bloco([.52 * e, .14 * e, .5 * e], [x, .02 + .34 * e, z], cor), bloco([.52 * e, .72 * e, .12 * e], [x, .02 + .72 * e, z - .24 * e], cor), bloco([.4 * e, .16 * e, .06 * e], [x, .02 + 1.0 * e, z - .17 * e], "#EFE6D2"), bloco([.06 * e, .06 * e, .46 * e], [x - .29 * e, .02 + .52 * e, z], "#3A3E48"), bloco([.06 * e, .06 * e, .46 * e], [x + .29 * e, .02 + .52 * e, z], "#3A3E48"), bloco([.4 * e, .3 * e, .3 * e], [x, .02 + .14 * e, z], "#2A2D34")]
def janelas(z=-1.42, n=7, dx=.85, y=1.45, cor="#1B2C4A", g=.25): return [bloco([.36, .46, .05], [round((i - (n - 1) / 2) * dx, 2), y, z], "#F4F0E6") for i in range(n)] + [bloco([.26, .36, .06], [round((i - (n - 1) / 2) * dx, 2), y, z + .01], cor, glow=g) for i in range(n)]
def cabine(cor="#E8DFC9", noite=True): return [bloco([7.0, 2.7, .1], [0, 1.35, -1.5], cor), bloco([7.0, .5, .06], [0, .32, -1.44], "#9C4B2C"), bloco([7.0, .16, .5], [0, 2.32, -1.25], "#CFC6B2"), *janelas(cor="#14223C" if noite else "#9CCBEA", g=.2 if noite else .9)]
def gravata(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.11 * e, .09 * e, .06 * e], [x, y, z], "#0E0F13"), bloco([.08 * e, .16 * e, .03 * e], [x, y - .1 * e, z], "#1B1E27"), bloco([.11 * e, .16 * e, .03 * e], [x, y - .24 * e, z], "#1B1E27"), bloco([.14 * e, .16 * e, .03 * e], [x, y - .39 * e, z], "#1B1E27"), bloco([.1 * e, .1 * e, .03 * e], [x, y - .47 * e, z], "#1B1E27", tilt=[dict(atMs=0, value=.785)]), bloco([.2 * e, .025 * e, .03 * e], [x, y - .24 * e, z + .02 * e], OURO, glow=.6), bola(.02 * e, [x, y - .24 * e, z + .045 * e], "#F4F0E6"))]
def cooper(x, z, e=1.6, y=.02, terno="#2B3040", oculos=True):
    """o homem do terno: óculos escuros, gravata fina"""
    o = [cil(.085 * e, .56 * e, .19 * e, [x, y + .28 * e, z], terno), bola(.115 * e, [x, y + .66 * e, z], "#D2A884"), bola(.114 * e, [x, y + .705 * e, z - .035 * e], "#1B1512"), bloco([.08 * e, .17 * e, .02 * e], [x, y + .46 * e, z + .112 * e], "#F2EFE8"), bloco([.03 * e, .17 * e, .02 * e], [x, y + .45 * e, z + .126 * e], "#0B0C10")]
    return o + ([bloco([.062 * e, .042 * e, .025 * e], [x + d * .043 * e, y + .665 * e, z + .105 * e], "#08090C") for d in (-1, 1)] + [bloco([.05 * e, .01 * e, .02 * e], [x, y + .678 * e, z + .112 * e], "#08090C")] if oculos else [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)])
def comissaria(x, z, e=1.55, cab="#E3C27A", y=.02): return pessoa(x, z, "#B03A2E", 3, e, y) + [bola(.12 * e, [x, y + .69 * e, z - .03 * e], cab), bloco([.16 * e, .06 * e, .14 * e], [x, y + .8 * e, z], "#B03A2E")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def maco(x, y, z, e=1.0, podre=False): return [bloco([.52 * e, .1 * e, .24 * e], [x, y, z], "#6E7A58" if podre else "#A9C79A"), bloco([.07 * e, .105 * e, .25 * e], [x - .1 * e, y, z], "#C98A4A" if podre else "#F2EFE8"), bloco([.07 * e, .105 * e, .25 * e], [x + .1 * e, y, z], "#C98A4A" if podre else "#F2EFE8")]
def pilha(x, z, nx, nz, ny, e=.8, y=.07): return [p for i in range(nx) for j in range(nz) for h in range(ny) for p in maco(x + (i - (nx - 1) / 2) * .56 * e, y + h * .11 * e, z + (j - (nz - 1) / 2) * .28 * e, e)]
def saco(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.2 * e, [x, y, z], "#D9CDB0"), cil(.05 * e, .14 * e, .1 * e, [x, y + .2 * e, z], "#D9CDB0"), bloco([.14 * e, .12 * e, .02 * e], [x, y, z + .19 * e], "#4E8A52"))]
def maleta(x, y, z, e=1.0): return [bloco([1.1 * e, .16 * e, .72 * e], [x, y, z], "#1A1B20"), bloco([1.0 * e, .04 * e, .62 * e], [x, y + .08 * e, z], "#6E2A24"), bloco([1.1 * e, .72 * e, .1 * e], [x, y + .4 * e, z - .4 * e], "#1A1B20"), *[deitado(.045 * e, .4 * e, [x - .3 * e + (i % 4) * .11 * e, y + .13 * e + (i // 4) * .09 * e, z + .02], "#D3342B", rotationY=P2) for i in range(8)], cil(.09 * e, .26 * e, .09 * e, [x + .3 * e, y + .22 * e, z], "#C9A24B"), *[bloco([.3 * e, .015, .015], [x + .12 * e, y + .26 * e, z + d], c) for d, c in ((-.06, "#F2C230"), (.06, "#4C8FD6"))]]
def mochila(x, y, z, e=1.0, cor="#6E7A4A"): return [bloco([.5 * e, .62 * e, .22 * e], [x, y + .31 * e, z], cor), bloco([.07 * e, .66 * e, .25 * e], [x - .14 * e, y + .32 * e, z], "#3C4428"), bloco([.07 * e, .66 * e, .25 * e], [x + .14 * e, y + .32 * e, z], "#3C4428"), bloco([.12 * e, .08 * e, .27 * e], [x, y + .4 * e, z], "#C9CCD2")]
def paraquedas(x, y, z, e=1.0, cor=("#E9E4D4", "#D3342B")):
    """boneco pendurado no paraquedas"""
    o = [cil(.06 * e, .13 * e, .34 * e, [x, y + 1.66 * e, z], cor[0]), cil(.34 * e, .2 * e, .62 * e, [x, y + 1.5 * e, z], cor[1]), cil(.62 * e, .06 * e, .64 * e, [x, y + 1.37 * e, z], cor[0])]
    o += [cil(.008, 1.1 * e, .008, [x + d * .28 * e, y + .9 * e, z], "#C9CCD2", tilt=[dict(atMs=0, value=-d * .5)]) for d in (-1, 1)]
    return o + cooper(x, z, .75 * e, y)
def jato(x=0, y=1.2, z=0, e=1.0, escada=True, cor="#E6E9EE", faixa="#C22A24"):
    """727 de lado, nariz para a direita: três motores na cauda e a escada embaixo"""
    o = [deitado(.3 * e, 3.4 * e, [x, y, z], cor), bola(.3 * e, [x + 1.7 * e, y, z], cor), deitado(.3 * e, .1 * e, [x - 1.72 * e, y, z], cor), bloco([.9 * e, .24 * e, .24 * e], [x - 2.0 * e, y + .08 * e, z], cor), bloco([3.2 * e, .07 * e, .61 * e], [x, y + .06 * e, z], faixa), bloco([.62 * e, 1.05 * e, .08 * e], [x - 1.95 * e, y + .7 * e, z], faixa), bloco([.6 * e, .06 * e, 1.5 * e], [x - 2.15 * e, y + 1.2 * e, z], cor), bloco([.9 * e, .05 * e, 3.0 * e], [x - .1 * e, y - .16 * e, z], "#C9CED6"), deitado(.15 * e, .8 * e, [x - 1.35 * e, y + .14 * e, z + .42 * e], "#AEB6C2"), deitado(.13 * e, .82 * e, [x - 1.35 * e, y + .14 * e, z + .42 * e], "#3A3E48")]
    o += [bloco([.08 * e, .09 * e, .62 * e], [x - 1.0 * e + i * .22 * e, y + .13 * e, z], "#FFE3A0", glow=1.2) for i in range(12)]
    return o + ([bloco([.9 * e, .05 * e, .28 * e], [x - 1.75 * e, y - .5 * e, z], "#8A939C", tilt=[dict(atMs=0, value=.62)])] if escada else [])
def pinhal(z=-1.5, n=9, w=7.0, h=1.7, sem=3):
    r = random.Random(sem); return [modelo("lp.tree_pine_tall" if i % 2 else "lp.tree_pine", [round(-w / 2 + i * w / (n - 1), 2), .02, round(z + r.uniform(-.35, .35), 2)], round(h * r.uniform(.8, 1.2), 2)) for i in range(n)]
def nuvens(n=9, y0=.3, y1=2.2, w=7.5, z=-1.4, sem=5, cor="#2C3A56"):
    r = random.Random(sem); o = []
    for i in range(n):
        x, y = r.uniform(-w / 2, w / 2), r.uniform(y0, y1); o += [bola(round(r.uniform(.22, .42), 2), [round(x + j * .32, 2), round(y + r.uniform(-.06, .06), 2), z + r.uniform(-.3, .1)], cor) for j in range(3)]
    return o
def helico(x, y, z, e=1.0, *ch):
    o = [bola(.3 * e, [x, y, z], "#4C5A3A"), bloco([.9 * e, .12 * e, .12 * e], [x - .65 * e, y + .06 * e, z], "#4C5A3A"), bloco([.08 * e, .3 * e, .05 * e], [x - 1.08 * e, y + .16 * e, z], "#4C5A3A"), bloco([2.0 * e, .03 * e, .1 * e], [x, y + .38 * e, z], "#26282E"), cil(.03 * e, .14 * e, .03 * e, [x, y + .32 * e, z], "#26282E"), bola(.2 * e, [x + .16 * e, y + .02 * e, z + .06 * e], "#9CCBEA"), bloco([.8 * e, .03 * e, .03 * e], [x, y - .34 * e, z + .16 * e], "#26282E")]
    return anda(o, *ch) if ch else o
CEU2 = dict(DIA, background="#5E8CB0", ambient=1.0)
def carro(x, z, e=1.0, cor="#1E2A44", *ch):
    """sedã dos anos 1970, de lado"""
    return [bloco([1.5 * e, .24 * e, .56 * e], [x, .3 * e, z], cor), bloco([.8 * e, .24 * e, .5 * e], [x - .05 * e, .52 * e, z], "#F2EFE8"), bloco([.7 * e, .16 * e, .52 * e], [x - .05 * e, .54 * e, z], "#22303E"), bloco([.3 * e, .08 * e, .16 * e], [x - .05 * e, .68 * e, z], "#FF3B30", glow=1.6), bola(.06 * e, [x + .75 * e, .32 * e, z + .17 * e], "#FFF0B0", glow=2.4)] + [p for d in (-.46, .46) for p in (disco(.15 * e, .08 * e, [x + d * e, .16 * e, z + .28 * e], PRETO),)]

# ---------------------------------------------------------------- cofre de sementes
NEVE, GELO, CONC, PRATA = "#8FA6BE", "#BFD6EA", "#9DA3AB", "#C9D0D8"
POLAR = dict(key="#CFE2FF", rim="#5FA8D8", background="#16294A", ambient=.8, angle=.85, beam=.04, focus=[0, .9, 0])
CLARO = dict(DIA, background="#5B8FBC", ambient=.75)
CAMARA = dict(key="#E4F0FF", rim="#6FB4E8", background="#0E1620", ambient=.85, angle=.85, beam=.05, focus=[0, .9, 0])
def neve(n=9, sem=2, z=-1.2):
    r = random.Random(sem); return [dict(bola(round(r.uniform(.5, .95), 2), [round(-3.6 + i * 7.2 / (n - 1), 2), -.25, round(z + r.uniform(-.4, .2), 2)], NEVE)) for i in range(n)]
def montanha(z=-1.9, cor="#6F88A4"): return [cil(.05, 2.6, 2.0, [1.9, 1.3, z], cor), cil(.05, 1.9, 1.6, [-1.6, .95, z - .1], "#5E7690"), cil(.05, 1.3, 1.2, [3.4, .65, z + .2], "#7E96B0")]
def cofre(x=0, z=0, e=1.0, luz=True):
    """a entrada do cofre: lâmina de concreto que entra na encosta"""
    o = [bloco([.071 * e, round(2.2 - i * .062, 3) * e, .72 * e], [x - .11 * e + i * .07 * e, (1.1 - i * .031) * e, z], "#7E858E") for i in range(33)]
    o += [bloco([.04, .62 * e, .6 * e], [x - .16 * e, 1.8 * e, z], "#5FF0E0", glow=1.5 if luz else 0), bloco([.04, .8 * e, .42 * e], [x - .16 * e, .44 * e, z], "#4A5058"), bloco([.2 * e, .3 * e, .03], [x + .02 * e, 1.75 * e, z + .37 * e], "#5FF0E0", glow=1.2 if luz else 0)]
    return o + ([lz(0, x - .8 * e, 1.7 * e, z + .5, 5, 3.4, "#5FF0E0")] if luz else [])
def caixa(x, y, z, e=1.0, cor="#2E3540", et="#F2EFE8"): return [bloco([.5 * e, .3 * e, .5 * e], [x, y + .15 * e, z], cor), bloco([.54 * e, .05 * e, .54 * e], [x, y + .31 * e, z], "#434C5A"), bloco([.24 * e, .12 * e, .02], [x, y + .15 * e, z + .26 * e], et)]
def estante(z=-1.0, cols=5, niveis=3, x0=-2.4, dx=1.2, cores=("#2E3540", "#3A4C66", "#4A4038"), cheio=True):
    o = [bloco([.07, 2.3, .6], [x0 - dx / 2 + i * dx, 1.15, z], "#2F62B8") for i in range(cols + 1)] + [bloco([cols * dx, .06, .62], [x0 + (cols - 1) * dx / 2, .12 + j * .72, z], "#E8842A") for j in range(niveis)]
    return o + ([p for i in range(cols) for j in range(niveis) for d in (-.27, .27) for p in caixa(x0 + i * dx + d, .15 + j * .72, z, .95, cores[(i + j) % 3], ("#F2EFE8", "#F2C230", "#7FE3F2", "#8FD08A")[(i * 2 + j + (d > 0)) % 4])] if cheio else [])
def pacote(x, y, z, e=1.0, **a): return [bloco([.42 * e, .56 * e, .05 * e], [x, y + .28 * e, z], PRATA, **a), bloco([.44 * e, .04 * e, .06 * e], [x, y + .52 * e, z], "#8E98A4", **a), bloco([.26 * e, .16 * e, .06 * e], [x, y + .24 * e, z + .004], "#F2EFE8", **a)]
def urso(x, z, e=1.0, y=.02, *ch):
    o = [bola(.34 * e, [x, y + .5 * e, z], "#F6F3EA"), bola(.32 * e, [x + .32 * e, y + .5 * e, z], "#F6F3EA"), bola(.19 * e, [x - .4 * e, y + .66 * e, z + .02], "#F6F3EA"), bola(.09 * e, [x - .57 * e, y + .62 * e, z + .03], "#EDE8DA"), bola(.035 * e, [x - .65 * e, y + .64 * e, z + .04], PRETO)]
    o += [bola(.02 * e, [x - .5 * e, y + .72 * e, z + .15 * e], PRETO), *[bola(.05 * e, [x - .36 * e, y + .84 * e, z + d * e], "#F6F3EA") for d in (-.1, .12)], *[cil(.08 * e, .36 * e, .09 * e, [x + a * e, y + .18 * e, z + b * e], "#EDE8DA") for a in (-.18, .46) for b in (-.14, .16)]]
    return anda(o, *ch) if ch else o
def planta(x, z, a=None, e=1.0, cor="#4E9A62", grao=None, y=.02):
    o = [cil(.018 * e, .6 * e, .022 * e, [x, y + .3 * e, z], cor), bloco([.26 * e, .03 * e, .07 * e], [x + .1 * e, y + .28 * e, z], cor, tilt=[dict(atMs=0, value=.6)]), bloco([.26 * e, .03 * e, .07 * e], [x - .1 * e, y + .38 * e, z], cor, tilt=[dict(atMs=0, value=-.6)])] + ([cil(.03 * e, .24 * e, .045 * e, [x, y + .68 * e, z], grao)] if grao else [])
    return ate(o, a) if a is not None else o
def horta(linhas=3, n=7, a=None, passo=.12, **x): return [p for j in range(linhas) for i in range(n) for p in planta(-2.1 + i * .7, -.7 + j * .6, None if a is None else a + (i + j) * passo, **x)]
def cientista(x, z, e=1.5, pele=3, y=.02): return pessoa(x, z, "#F2F4F6", pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#4A3A2C"), bloco([.05 * e, .2 * e, .02 * e], [x, y + .42 * e, z + .12 * e], "#3A4C66")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def meteoro(a, b, x0=2.1, y0=2.7, x1=.5, y1=1.5, z=.5): return anda([bola(.42, [x0, y0, z + .1], "#7A5A4A"), bola(.52, [x0 + .1, y0 + .08, z - .08], "#FF7A2A", glow=1.4), bola(.26, [x0 + .4, y0 + .34, z - .1], "#FFB03A", glow=1.2), bola(.16, [x0 + .68, y0 + .58, z - .1], "#FFD27A", glow=1)], (a, 0, 0, 0), (b, x1 - x0, y1 - y0, 0))
