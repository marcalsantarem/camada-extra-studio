"""Peças 3D de Pompeia. Maquetes simplificadas, fora de escala."""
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
