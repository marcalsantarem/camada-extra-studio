"""Peças 3D de tumba-qin. Maquetes simplificadas, fora de escala."""
import random
from kit import *
VM, PRETO, CREME = "#C22A24", "#17181C", "#E9E4D4"
P2 = math.pi / 2
SALA = dict(key="#FFC98A", rim="#8FA6E0", background="#0F0B0A", ambient=.6, angle=.75, beam=.08, focus=[0, .8, 0])
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .7, 0])
F31 = dict(fov=31, blur=1.1)
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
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
def civil(x, z, cor, e=1.4, pele=0, y=.02): return pessoa(x, z, cor, pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
LAB = dict(key="#E9F2E4", rim="#7FC8B8", background="#0B1413", ambient=.8, angle=.8, beam=.05, focus=[0, .9, 0])
ALERTA = dict(key="#FF9A7A", rim="#FF4A3A", background="#150808", ambient=.6, angle=.8, beam=.08, focus=[0, .9, 0])
CARTAZ = lambda t, x, y, z, w=1.6, h=.42, px=150, c=VM, **a: placa(t, [x, y, z], w, h, px, c, glow=.6, border=False, **a)
BREU = dict(key="#5E86C8", rim="#3F7FE0", background="#050A16", ambient=.55, angle=.8, beam=.05, focus=[0, .7, 0])
MURO, TERRA = "#B9A48A", "#A5553A"
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))
def cama(x, z, e=1.0, y=.02, cor="#C9D3D8"): return [bloco([1.5 * e, .1 * e, .7 * e], [x, y + .36 * e, z], cor), bloco([1.4 * e, .12 * e, .62 * e], [x, y + .46 * e, z], "#F2F4F6"), bloco([.08 * e, .8 * e, .72 * e], [x - .74 * e, y + .4 * e, z], cor), *[cil(.04 * e, .34 * e, .04 * e, [x + a * e, y + .17 * e, z + b * e], "#8E979F") for a in (-.66, .66) for b in (-.28, .28)], bloco([.34 * e, .1 * e, .5 * e], [x - .5 * e, y + .56 * e, z], "#DCE6EE"), bola(.12 * e, [x - .46 * e, y + .68 * e, z], PELE[1]), bola(.125 * e, [x - .5 * e, y + .69 * e, z], "#2A1C14"), deitado(.17 * e, .9 * e, [x + .16 * e, y + .58 * e, z], "#8FB4D9")]
def parede(cor="#5A5F6E", w=11, h=3.2, z=-1.5): return bloco([w, h, .1], [0, h / 2, z], cor)
def telefone(x, y, z, e=1.0): return [cil(.13 * e, .06 * e, .16 * e, [x, y + .03 * e, z], PRETO), cil(.025 * e, .5 * e, .03 * e, [x, y + .3 * e, z], PRETO), cil(.11 * e, .12 * e, .04 * e, [x, y + .62 * e, z + .03], "#C9A24B"), cil(.05 * e, .22 * e, .035 * e, [x + .16 * e, y + .38 * e, z], "#26282E"), bloco([.14 * e, .02 * e, .02 * e], [x + .08 * e, y + .46 * e, z], "#C9A24B")]
def deitado(r, l, pos, cor, **x): return cil(r, l, r, pos, cor, tilt=[dict(atMs=0, value=P2)], **x)
AZUL = "#2E6E8E"
BREU = dict(BREU, key="#8FA9E0", ambient=.7)

def chamas(x, y, z, e=1.0, n=7, w=1.0, a=0, b=None, sem=1):
    """labaredas que balançam: cones com luz própria"""
    r = random.Random(sem); o = []
    for i in range(n):
        px, pz, h = x + (i / max(1, n - 1) - .5) * w + r.uniform(-.06, .06), z + r.uniform(-.14, .14), e * r.uniform(.45, .95)
        for c, f, g in (("#E8330A", 1, .55), ("#FF7A12", .74, .8), ("#FFC02E", .46, 1.1)):
            m = [dict(atMs=k(a + j * .28), position=[round(px + r.uniform(-.05, .05) * e, 3), round(y + h * f / 2 + r.uniform(-.05, .09) * e, 3), round(pz + (1 - f) * .2 * e, 3)]) for j in range(12 if b is None else max(2, min(24, int((b - a) / .28) + 1)))]
            o.append(cil(0, h * f, .13 * e * (f * .8 + .2), m[0]["position"], c, glow=g, moves=m, **({"fromMs": k(a)} if a else {}), **({"untilMs": k(b)} if b else {})))
    return o + [lz(0, x, y + .5 * e, z + .5, 3.2 * e, 3.5, "#FF8A3A", **({"fromMs": k(a)} if a else {}))]

# ---------------------------------------------------------------- tumba do primeiro imperador
CAB = "#17130F"; BARRO, BARRO2 = "#A98C6C", "#8E7356"; HG = "#C9D6E2"; OUROS = "#E9B949"
def rosto(x, z, e, y): return [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def homem(x, z, cor="#3A4C66", e=1.6, pele=1, y=.02, cab=CAB, **a):
    return [dict(i, **a) for i in pessoa(x, z, cor, pele, e, y) + ([bola(.118 * e, [x, y + .69 * e, z - .025 * e], cab)] if cab else []) + rosto(x, z, e, y)]
def coque(x, z, e, y, cor=CAB): return [bola(.05 * e, [x + .02 * e, y + .82 * e, z - .02 * e], cor)]
def imp1(x, z, e=1.7, y=.02, barba=True, **a):
    """o primeiro imperador: manto preto e vermelho, coroa de prancha com franjas"""
    o = homem(x, z, "#1E1A22", e, 1, y) + [bloco([.1 * e, .5 * e, .03], [x, y + .3 * e, z + .15 * e], VM), bloco([.3 * e, .05 * e, .24 * e], [x, y + .5 * e, z], OUROS)]
    o += [bloco([.2 * e, .1 * e, .2 * e], [x, y + .79 * e, z], "#26222C"), bloco([.24 * e, .025 * e, .42 * e], [x, y + .86 * e, z], "#121014"), *[bloco([.012 * e, .09 * e, .012 * e], [x + d * .045 * e, y + .8 * e, z + .2 * e], OUROS) for d in (-2, -1, 0, 1, 2)]]
    return [dict(i, **a) for i in o + ([bloco([.09 * e, .13 * e, .04 * e], [x, y + .57 * e, z + .1 * e], CAB)] if barba else [])]
def menino(x, z, e=1.1, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#8E2A32", e, 1, y) + coque(x, z, e, y) + [cil(.1 * e, .05 * e, .1 * e, [x, y + .8 * e, z], OUROS, glow=.4)]]
def mago(x, z, e=1.7, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#E9E4D4", e, 1, y, "#D9D6CE") + [bloco([.1 * e, .3 * e, .04 * e], [x, y + .5 * e, z + .12 * e], "#F2F0EA"), cil(.06 * e, .16 * e, .13 * e, [x, y + .84 * e, z], "#5A6E9E"), cil(.018 * e, 1.0 * e, .018 * e, [x + .26 * e, y + .5 * e, z + .06], "#6B4830")]]
def lavra(x, z, e=1.6, cor="#4C6E9E", y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y) + [cil(.0, .12 * e, .24 * e, [x, y + .8 * e, z], "#D9B87A")]]
def corte_(x, z, e=1.5, cor="#3F5A4C", y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y) + [bloco([.17 * e, .08 * e, .15 * e], [x, y + .81 * e, z], "#17130F"), bloco([.44 * e, .02 * e, .04 * e], [x, y + .82 * e, z - .04 * e], "#17130F")]]
def sold(x, z, e=1.5, y=.02, cor=None, lanca=False, cabeca=True, **a):
    """soldado de terracota; cor=True mostra a pintura original"""
    pele, saia, arm, calca = ("#F0B8A0", "#C9342B", "#4A2F3E", "#3F9A5C") if cor else (BARRO, BARRO2, BARRO2, BARRO)
    o = [bloco([.36 * e, .04 * e, .3 * e], [x, y + .02 * e, z], BARRO2), *[cil(.055 * e, .22 * e, .06 * e, [x + d * .075 * e, y + .14 * e, z], calca) for d in (-1, 1)], cil(.12 * e, .2 * e, .17 * e, [x, y + .32 * e, z], saia), cil(.12 * e, .26 * e, .14 * e, [x, y + .52 * e, z], arm),
         *[bloco([.045 * e, .03 * e, .02], [x + i * .06 * e, y + (.44 + j * .06) * e, z + .135 * e], "#E9E0CC" if cor else "#C9AE8C") for i in (-1, 0, 1) for j in range(4)], *[cil(.04 * e, .3 * e, .045 * e, [x + d * .165 * e, y + .5 * e, z + .02], saia) for d in (-1, 1)]]
    if cabeca: o += [cil(.05 * e, .06 * e, .06 * e, [x, y + .67 * e, z], pele), bola(.1 * e, [x, y + .77 * e, z], pele), bola(.103 * e, [x, y + .8 * e, z - .025 * e], CAB if cor else BARRO2), bola(.045 * e, [x + .035 * e, y + .9 * e, z - .02 * e], CAB if cor else BARRO2), bloco([.07 * e, .015 * e, .02], [x, y + .74 * e, z + .095 * e], CAB if cor else BARRO2), *[bola(.012 * e, [x + d * .037 * e, y + .785 * e, z + .092 * e], PRETO) for d in (-1, 1)]]
    if lanca: o += [cil(.014 * e, 1.25 * e, .014 * e, [x + .22 * e, y + .62 * e, z + .06], "#6B4830"), cil(0, .14 * e, .035 * e, [x + .22 * e, y + 1.3 * e, z + .06], "#B8C0C8")]
    return [dict(i, **a) for i in o]
def tropa(linhas, n, dx, z0, dz, e=1.0, cores=((BARRO, BARRO2),), y=.02, x0=None, **a):
    """fileiras simples repetidas (poucas peças, muita gente): cores = (cabeça, corpo) ou (cabeça, corpo, perna)"""
    o = []; x0 = -(n - 1) * dx / 2 if x0 is None else x0
    for l in range(linhas):
        for c in range(min(len(cores), n)):
            q = len(range(c, n, len(cores))); r = dict(repeat=dict(count=q, step=[round(dx * len(cores), 3), 0, 0])) if q > 1 else {}
            h = cores[(c + l) % len(cores)]; x, z = round(x0 + c * dx, 3), round(z0 + l * dz, 3)
            o += [cil(.09 * e, .3 * e, .14 * e, [x, y + .45 * e, z], h[1], **r), cil(.1 * e, .3 * e, .09 * e, [x, y + .15 * e, z], h[2] if len(h) > 2 else h[1], **r), bola(.1 * e, [x, y + .7 * e, z], h[0], **r), bola(.05 * e, [x + .02 * e, y + .82 * e, z], CAB if len(h) > 2 else h[1], **r)]
    return [dict(i, **a) for i in o]
PINT = (("#F0B8A0", "#C9342B", "#3F9A5C"), ("#EFC0A8", "#3F6FB8", "#8E3A9E"), ("#F0B8A0", "#8E3AB0", "#3F9A5C"), ("#EFC0A8", "#3F9A5C", "#C9342B"))
def monte(x=0, z=0, e=1.0, y=.02, n=7, corte=False, w=5.0, h=2.0, cor=("#4C7A3A", "#5A8A44", "#446E36"), **a):
    """o morro em degraus; com corte=True a metade da frente sai e aparece a câmara"""
    o = []; r = random.Random(5)
    for i in range(n):
        f = 1 - i / (n + 1.2); hh = h * e / n; d = w * .72 * e * f; zz = z - d * .25 if corte else z
        o.append(bloco([w * e * f, hh * 1.02, d * (.5 if corte else 1)], [x, round(y + hh * (i + .5), 3), round(zz, 3)], cor[i % 3]))
        for _ in range(3 if corte else 5): o.append(cil(0, .2 * e, .08 * e, [round(x + r.uniform(-.46, .46) * w * e * f, 3), round(y + hh * (i + 1) + .09 * e, 3), round(zz + (r.uniform(-.2, .24) if corte else .5 * f - .05) * d, 3)], "#2F5A2C"))
    return [dict(i, **a) for i in o]
def camara(x=0, y=.3, z=.35, w=2.4, h=.9, rios=True, teto=True, caixao=True, **a):
    """câmara funerária em corte: caixão, rios prateados e teto de estrelas"""
    o = [bloco([w, h, .06], [x, y + h / 2, z - .3], "#2A1D16"), bloco([w, .05, .62], [x, y, z], "#5A4030"), bloco([w + .1, .07, .66], [x, y + h, z], "#6B4A34"), *[bloco([.07, h, .62], [x + d * w / 2, y + h / 2, z], "#6B4A34") for d in (-1, 1)]]
    if rios: o += [bloco([l, .03, .07], [x + dx, y + .04, z + dz], HG, glow=.9, rotationY=g) for l, dx, dz, g in ((w * .42, -w * .26, .2, .1), (w * .4, w * .26, .16, -.12), (w * .3, -w * .3, -.12, -.3), (w * .3, w * .3, -.14, .35), (.3, 0, .24, 0))]
    if teto: r = random.Random(3); o += [bola(.017, [round(x + r.uniform(-.46, .46) * w, 3), round(y + h - .07 - r.uniform(0, .16), 3), round(z - .24 + r.uniform(0, .1), 3)], "#FFF2C0", glow=3) for _ in range(16)]
    if caixao: o += [bloco([.62, .22, .3], [x, y + .15, z], "#B0702E"), bloco([.68, .05, .34], [x, y + .28, z], "#D9983C")]
    return [dict(i, **a) for i in o]
def rio3(xs, y=.06, cor=HG, larg=.16, **a):
    """rio de mercúrio: pontos (x, z) ligados por blocos brilhantes"""
    o = []
    for (x1, z1), (x2, z2) in zip(xs, xs[1:]):
        l = math.hypot(x2 - x1, z2 - z1); o.append(bloco([round(l + larg * .8, 3), .03, larg], [round((x1 + x2) / 2, 3), y, round((z1 + z2) / 2, 3)], cor, glow=.8, rotationY=round(-math.atan2(z2 - z1, x2 - x1), 3), **a))
    return o
def telhado(x, y, z, w, d, cor="#4A5562"): return [bloco([w, .1, d], [x, y, z], "#7A2E26"), bloco([w * 1.12, .08, d * 1.15], [x, y + .08, z], cor), bloco([w * .84, .14, d * .7], [x, y + .19, z], cor), bloco([w * .6, .08, d * .3], [x, y + .3, z], "#5E6B78")] + [cil(0, .2, .06, [x + s * w * .55, y + .19, z], cor) for s in (-1, 1)]
def palacio(x=0, z=-.9, e=1.0, y=.02, **a):
    w = 3.4 * e; o = [bloco([w * 1.15, .2 * e, 1.2 * e], [x, y + .1 * e, z], "#CFC6B4"), bloco([w * .95, 1.0 * e, .8 * e], [x, y + .7 * e, z - .1], "#A33A2A"), *[cil(.06 * e, 1.0 * e, .06 * e, [x + (i - 2.5) * w * .18, y + .7 * e, z + .38 * e], "#C9452E") for i in range(6)], *telhado(x, y + 1.24 * e, z, w * 1.08, 1.1 * e), bloco([w * .5, .34 * e, .5 * e], [x, y + 1.72 * e, z], "#A33A2A"), *telhado(x, y + 1.92 * e, z, w * .62, .7 * e), bloco([.5 * e, .7 * e, .04], [x, y + .55 * e, z + .32 * e], "#2A1512")]
    return [dict(i, **a) for i in o]
def barraca(x, z, e=1.0): return [cil(.02 * e, .5 * e, .7 * e, [x, .27 * e, z], "#D9CDB2")]
def cavalo(x, z, e=1.0, cor="#6B4A34", y=.02): return [bloco([1.0 * e, .38 * e, .32 * e], [x, y + .5 * e, z], cor), bloco([.26 * e, .62 * e, .24 * e], [x + .5 * e, y + .85 * e, z], cor, tilt=[dict(atMs=0, value=-.45)]), bloco([.42 * e, .2 * e, .2 * e], [x + .76 * e, y + 1.1 * e, z], cor, tilt=[dict(atMs=0, value=-.35)]), *[bloco([.1 * e, .45 * e, .1 * e], [x + d * e, y + .2 * e, z + q * e], cor) for d in (-.38, .36) for q in (-.1, .1)]]
def carroca(x, z, e=1.0, y=.02, coberta=True, carga=None):
    o = [bloco([1.2 * e, .08 * e, .7 * e], [x, y + .42 * e, z], "#5A3E2A"), bloco([.9 * e, .05 * e, .06 * e], [x + 1.0 * e, y + .42 * e, z], "#5A3E2A"), *[p for q in (-.38, .38) for p in (disco(.32 * e, .06 * e, [x, y + .32 * e, z + q * e], "#3E2A1C"), disco(.2 * e, .07 * e, [x, y + .32 * e, z + q * e], "#A97B45"), disco(.05 * e, .09 * e, [x, y + .32 * e, z + q * e], "#3E2A1C"))]]
    if coberta: o += [bloco([1.05 * e, .56 * e, .6 * e], [x, y + .74 * e, z], "#7A2E26"), bloco([.3 * e, .3 * e, .02], [x + .1 * e, y + .78 * e, z + .31 * e], "#1C1210"), bloco([1.35 * e, .08 * e, .85 * e], [x, y + 1.06 * e, z], "#2A2A34"), bloco([.8 * e, .1 * e, .5 * e], [x, y + 1.14 * e, z], "#2A2A34"), bola(.05 * e, [x, y + 1.24 * e, z], OUROS)]
    return o
def peixe(x, y, z, e=1.0, g=0): return [bloco([.34 * e, .12 * e, .08 * e], [x, y, z], "#9FB0B8", rotationY=g), cil(0, .14 * e, .08 * e, [x - .2 * e * math.cos(g), y, z + .2 * e * math.sin(g)], "#7E9098", tilt=[dict(atMs=0, value=-1.57)]), bola(.018 * e, [x + .12 * e * math.cos(g), y + .03 * e, z - .12 * e * math.sin(g) + .045 * e], PRETO)]
def junco(x, z, e=1.0, y=.08, cor="#7A4F30"):
    o = [bloco([1.5 * e, .24 * e, .5 * e], [x, y + .14 * e, z], cor), bloco([.4 * e, .34 * e, .52 * e], [x - .78 * e, y + .28 * e, z], "#8F6343"), bloco([.36 * e, .3 * e, .46 * e], [x + .82 * e, y + .28 * e, z], "#8F6343"), bloco([.5 * e, .28 * e, .4 * e], [x - .4 * e, y + .4 * e, z], "#A9764A")]
    for dx, h in ((-.05, 1.25), (.55, .95)): o += [cil(.025 * e, h * e, .035 * e, [x + dx * e, y + (.25 + h / 2) * e, z], "#5A3B28"), bloco([.5 * e, h * .7 * e, .04], [x + dx * e, y + (.35 + h * .52) * e, z + .05], "#C9522E"), *[bloco([.54 * e, .025 * e, .05], [x + dx * e, y + (.35 + h * (.24 + i * .19)) * e, z + .055], "#5A2A1C") for i in range(4)]]
    return o
def mar(cor="#143E5E", z0=0): return [bloco([11, .1, 4.4], [0, .05, z0], cor), *[bloco([r, .03, .05], [x, .11, z0 + d], "#6FB4D4") for r, x, d in ((.9, -2.4, 1.6), (.7, -.4, 1.9), (1.0, 1.7, 1.4), (.6, 2.9, .9), (.8, -3.0, .5), (.7, 2.4, -.6))]]
def ilha(x, z, e=1.0): return [cil(.5 * e, .3 * e, .9 * e, [x, .2 * e, z], "#5A8A44"), cil(.0, 1.3 * e, .5 * e, [x - .1 * e, .95 * e, z], "#6E8E9E"), cil(.0, .9 * e, .36 * e, [x + .4 * e, .7 * e, z], "#7E9EAC"), bloco([.3 * e, .16 * e, .2 * e], [x + .05 * e, .45 * e, z + .5 * e], "#C9452E"), bloco([.42 * e, .06 * e, .3 * e], [x + .05 * e, .56 * e, z + .5 * e], "#2A3A44"), *[bola(.16 * e, [x + d * e, .75 * e + .1 * abs(d), z + .35 * e], "#F2F4F6", glow=.4) for d in (-.7, -.52, .62, .8)]]
def estrelas(sem=1, n=60, z=(-1.44, -1.42), y=(1.2, 3.0), w=4.6): r = random.Random(sem); return [bola(r.choice((.012, .017, .024)), [round(r.uniform(-w, w), 2), round(r.uniform(*y), 2), round(r.uniform(*z), 2)], r.choice(("#FFFFFF", "#CFE0FF", "#FFE9C4")), glow=3) for _ in range(n)]
def robo(x, y, z, e=1.0, **a):
    o = [bloco([.9 * e, .2 * e, .42 * e], [x, y + .2 * e, z], "#D9DCE2"), bloco([.96 * e, .1 * e, .12 * e], [x, y + .07 * e, z + .2 * e], PRETO), bloco([.96 * e, .1 * e, .12 * e], [x, y + .07 * e, z - .2 * e], PRETO), cil(.1 * e, .16 * e, .1 * e, [x + .3 * e, y + .36 * e, z], "#2A2E38"), bola(.075 * e, [x + .38 * e, y + .38 * e, z + .03], "#8FE3FF", glow=2.5), bola(.035 * e, [x - .32 * e, y + .33 * e, z + .1 * e], "#5BE06A", glow=4)]
    return [dict(i, **a) for i in o]
def besta(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.9 * e, .09 * e, .1 * e], [x, y, z], "#6B4830"), bloco([.08 * e, .1 * e, 1.0 * e], [x + .4 * e, y + .06 * e, z], "#8E5A34"), bloco([.8 * e, .02, .02], [x + .08 * e, y + .08 * e, z], "#C9CCD2"), cil(0, .14 * e, .04 * e, [x + .54 * e, y + .08 * e, z], "#4C9A7A", tilt=[dict(atMs=0, value=-1.57)]), bloco([.12 * e, .16 * e, .08 * e], [x - .2 * e, y - .08 * e, z], "#4C9A7A"))]
def portao(x=0, z=-.6, e=1.0, y=.02, fecha=None, cor="#8E8A80", dur=1.2):
    """portas de pedra que fecham deslizando"""
    o = [bloco([.4 * e, 2.2 * e, .5 * e], [x + d * 1.35 * e, y + 1.1 * e, z], "#6E6A62") for d in (-1, 1)] + [bloco([3.3 * e, .4 * e, .55 * e], [x, y + 2.35 * e, z], "#7E7A70"), bloco([2.4 * e, 2.1 * e, .04], [x, y + 1.05 * e, z - .24], "#0A0808")]
    for d in (-1, 1):
        f = [bloco([1.12 * e, 2.1 * e, .16], [x + d * .57 * e, y + 1.05 * e, z + .05], cor), *[bola(.05 * e, [x + d * (.3 + i * .27) * e, y + (.55 + j * .5) * e, z + .15], "#B8B2A4") for i in range(3) for j in range(3)], bola(.09 * e, [x + d * .14 * e, y + 1.05 * e, z + .16], OUROS)]
        o += anda(f, (fecha, d * 1.05 * e, 0, -.02), (fecha + dur, 0, 0, 0)) if fecha is not None else f
    return o
def veste(x, y, z, e=1.0, cor=OUROS, det="#C9342B", **a): return [dict(i, **a) for i in (bloco([1.3 * e, .05 * e, .05 * e], [x, y + .62 * e, z], "#5A3E2A"), bloco([.72 * e, 1.1 * e, .06], [x, y, z], cor), *[bloco([.46 * e, .34 * e, .06], [x + d * .52 * e, y + .4 * e, z], cor) for d in (-1, 1)], bloco([.08 * e, 1.1 * e, .02], [x, y, z + .04], det), *[bola(.1 * e, [x + d * .2 * e, y + q * e, z + .03], det) for d in (-1, 1) for q in (.2, -.25)])]
def jarro(x, y, z, e=1.0, cor="#3F6FB8"): return [cil(.1 * e, .4 * e, .17 * e, [x, y + .2 * e, z], "#E9EEF2"), cil(.06 * e, .12 * e, .1 * e, [x, y + .45 * e, z], "#E9EEF2"), cil(.165 * e, .08 * e, .17 * e, [x, y + .2 * e, z], cor)]
def coroa(x, y, z, e=1.0): return [cil(.22 * e, .34 * e, .26 * e, [x, y + .17 * e, z], OUROS, glow=.4), bola(.22 * e, [x, y + .36 * e, z - .03], OUROS, glow=.4), *[cil(.02 * e, .3 * e, .07 * e, [x + d * .1 * e, y + .62 * e, z - .06], OUROS, glow=.5) for d in (-1, 1)], bola(.05 * e, [x, y + .44 * e, z + .2 * e], VM, glow=.6)]
def bau(x, z, e=1.0, y=.02, cor="#B02A24"): return [bloco([1.5 * e, .62 * e, .7 * e], [x, y + .31 * e, z], cor), bloco([1.6 * e, .08 * e, .78 * e], [x, y + .66 * e, z], "#C9342B"), bloco([.14 * e, .18 * e, .03], [x, y + .52 * e, z + .36 * e], OUROS)]
def gota(x, y0, y1, a, z=0, r=.03): return bloco([r, r * 6, r], [x, y0, z], "#8FC8F0", glow=1.4, fromMs=k(a), untilMs=k(a + .6), moves=[dict(atMs=k(a), position=[x, y0, z]), dict(atMs=k(a + .5), position=[x, y1, z])])
def guarda(x, z, e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#4E5E3E", e, 1, y) + [bola(.12 * e, [x, y + .71 * e, z - .02 * e], "#4E5E3E"), bloco([.18 * e, .02 * e, .1 * e], [x, y + .72 * e, z + .1 * e], "#3E4C32"), bloco([.06 * e, .1 * e, .13 * e], [x + .15 * e, y + .42 * e, z], "#E0261C")]]
def pa(x, y, z, e=1.0, g=.4): return [cil(.02 * e, 1.0 * e, .02 * e, [x, y + .55 * e, z], "#8A5A34", tilt=[dict(atMs=0, value=g)]), bloco([.2 * e, .26 * e, .03], [x + .24 * e * g / .4, y + .04 * e, z], "#9FA6AE", tilt=[dict(atMs=0, value=g)])]
def livros(x, y, z, n=4, e=1.0): return [bloco([.55 * e, .09 * e, .4 * e], [x + (i % 2) * .03, y + .05 * e + i * .095 * e, z], ("#8E2A32", "#3F6E8E", "#C98A1E", "#3F7A4C")[i % 4]) for i in range(n)]
def bambu(x, y, z, e=1.0, **a): return [dict(i, **a) for i in [bloco([.075 * e, .8 * e, .03], [x + (j - 3.5) * .09 * e, y, z], "#D9BE86" if j % 2 else "#CDAF74") for j in range(8)] + [bloco([.74 * e, .02, .04], [x, y + q * e, z], "#7A4F30") for q in (.25, -.25)]]
def janela2(x=1.9, y=1.75, z=-1.42): return [bloco([1.1, 1.0, .04], [x, y, z], "#5A3E2A"), bloco([.96, .86, .04], [x, y, z + .02], "#F2D9A0", glow=.5), *[bloco([.05, .9, .04], [x + d, y, z + .04], "#5A3E2A") for d in (-.24, 0, .24)]]
