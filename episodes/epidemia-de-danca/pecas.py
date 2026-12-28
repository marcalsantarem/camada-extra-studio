"""Peças 3D de epidemia-de-danca. Maquetes simplificadas, fora de escala."""
import random
from kit import *
VM, PRETO, CREME = "#C22A24", "#17181C", "#E9E4D4"
P2 = math.pi / 2
SALA = dict(key="#FFC98A", rim="#8FA6E0", background="#0F0B0A", ambient=.6, angle=.75, beam=.08, focus=[0, .8, 0])
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .7, 0])
F31 = dict(fov=31, blur=1.1)
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def disco(r, esp, pos, cor, **x): return cil(r, esp, r, pos, cor, tilt=[dict(atMs=0, value=P2)], rotationY=P2, **x)
def risco(x, y, z, l=.7, **a): return [bloco([.09, l, .04], [x, y, z], "#FF2216", glow=.8, tilt=[dict(atMs=0, value=v)], **a) for v in (.78, -.78)]
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def civil(x, z, cor, e=1.4, pele=0, y=.02): return pessoa(x, z, cor, pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
LAB = dict(key="#E9F2E4", rim="#7FC8B8", background="#0B1413", ambient=.8, angle=.8, beam=.05, focus=[0, .9, 0])
ALERTA = dict(key="#FF9A7A", rim="#FF4A3A", background="#150808", ambient=.6, angle=.8, beam=.08, focus=[0, .9, 0])
CARTAZ = lambda t, x, y, z, w=1.6, h=.42, px=150, c=VM, **a: placa(t, [x, y, z], w, h, px, c, glow=.6, border=False, **a)
BREU = dict(key="#5E86C8", rim="#3F7FE0", background="#050A16", ambient=.55, angle=.8, beam=.05, focus=[0, .7, 0])
MURO, TERRA = "#B9A48A", "#A5553A"
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))
def cama(x, z, e=1.0, y=.02, cor="#C9D3D8"): return [bloco([1.5 * e, .1 * e, .7 * e], [x, y + .36 * e, z], cor), bloco([1.4 * e, .12 * e, .62 * e], [x, y + .46 * e, z], "#F2F4F6"), bloco([.08 * e, .8 * e, .72 * e], [x - .74 * e, y + .4 * e, z], cor), *[cil(.04 * e, .34 * e, .04 * e, [x + a * e, y + .17 * e, z + b * e], "#8E979F") for a in (-.66, .66) for b in (-.28, .28)], bloco([.34 * e, .1 * e, .5 * e], [x - .5 * e, y + .56 * e, z], "#DCE6EE"), bola(.12 * e, [x - .46 * e, y + .68 * e, z], PELE[1]), bola(.125 * e, [x - .5 * e, y + .69 * e, z], "#2A1C14"), deitado(.17 * e, .9 * e, [x + .16 * e, y + .58 * e, z], "#8FB4D9")]
def parede(cor="#5A5F6E", w=11, h=3.2, z=-1.5): return bloco([w, h, .1], [0, h / 2, z], cor)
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

# ---------------------------------------------------------------- peças de cena
CAB = "#17130F"; BARRO, BARRO2 = "#A98C6C", "#8E7356"; HG = "#C9D6E2"; OUROS = "#E9B949"
def rosto(x, z, e, y): return [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def homem(x, z, cor="#3A4C66", e=1.6, pele=1, y=.02, cab=CAB, **a):
    return [dict(i, **a) for i in pessoa(x, z, cor, pele, e, y) + ([bola(.118 * e, [x, y + .69 * e, z - .025 * e], cab)] if cab else []) + rosto(x, z, e, y)]
def cavalo(x, z, e=1.0, cor="#6B4A34", y=.02): return [bloco([1.0 * e, .38 * e, .32 * e], [x, y + .5 * e, z], cor), bloco([.26 * e, .62 * e, .24 * e], [x + .5 * e, y + .85 * e, z], cor, tilt=[dict(atMs=0, value=-.45)]), bloco([.42 * e, .2 * e, .2 * e], [x + .76 * e, y + 1.1 * e, z], cor, tilt=[dict(atMs=0, value=-.35)]), *[bloco([.1 * e, .45 * e, .1 * e], [x + d * e, y + .2 * e, z + q * e], cor) for d in (-.38, .36) for q in (-.1, .1)]]
def carroca(x, z, e=1.0, y=.02, coberta=True, carga=None):
    o = [bloco([1.2 * e, .08 * e, .7 * e], [x, y + .42 * e, z], "#5A3E2A"), bloco([.9 * e, .05 * e, .06 * e], [x + 1.0 * e, y + .42 * e, z], "#5A3E2A"), *[p for q in (-.38, .38) for p in (disco(.32 * e, .06 * e, [x, y + .32 * e, z + q * e], "#3E2A1C"), disco(.2 * e, .07 * e, [x, y + .32 * e, z + q * e], "#A97B45"), disco(.05 * e, .09 * e, [x, y + .32 * e, z + q * e], "#3E2A1C"))]]
    if coberta: o += [bloco([1.05 * e, .56 * e, .6 * e], [x, y + .74 * e, z], "#7A2E26"), bloco([.3 * e, .3 * e, .02], [x + .1 * e, y + .78 * e, z + .31 * e], "#1C1210"), bloco([1.35 * e, .08 * e, .85 * e], [x, y + 1.06 * e, z], "#2A2A34"), bloco([.8 * e, .1 * e, .5 * e], [x, y + 1.14 * e, z], "#2A2A34"), bola(.05 * e, [x, y + 1.24 * e, z], OUROS)]
    return o
def mar(cor="#143E5E", z0=0): return [bloco([11, .1, 4.4], [0, .05, z0], cor), *[bloco([r, .03, .05], [x, .11, z0 + d], "#6FB4D4") for r, x, d in ((.9, -2.4, 1.6), (.7, -.4, 1.9), (1.0, 1.7, 1.4), (.6, 2.9, .9), (.8, -3.0, .5), (.7, 2.4, -.6))]]
def estrelas(sem=1, n=60, z=(-1.44, -1.42), y=(1.2, 3.0), w=4.6): r = random.Random(sem); return [bola(r.choice((.012, .017, .024)), [round(r.uniform(-w, w), 2), round(r.uniform(*y), 2), round(r.uniform(*z), 2)], r.choice(("#FFFFFF", "#CFE0FF", "#FFE9C4")), glow=3) for _ in range(n)]
def bau(x, z, e=1.0, y=.02, cor="#B02A24"): return [bloco([1.5 * e, .62 * e, .7 * e], [x, y + .31 * e, z], cor), bloco([1.6 * e, .08 * e, .78 * e], [x, y + .66 * e, z], "#C9342B"), bloco([.14 * e, .18 * e, .03], [x, y + .52 * e, z + .36 * e], OUROS)]
def gota(x, y0, y1, a, z=0, r=.03): return bloco([r, r * 6, r], [x, y0, z], "#8FC8F0", glow=1.4, fromMs=k(a), untilMs=k(a + .6), moves=[dict(atMs=k(a), position=[x, y0, z]), dict(atMs=k(a + .5), position=[x, y1, z])])
def pa(x, y, z, e=1.0, g=.4): return [cil(.02 * e, 1.0 * e, .02 * e, [x, y + .55 * e, z], "#8A5A34", tilt=[dict(atMs=0, value=g)]), bloco([.2 * e, .26 * e, .03], [x + .24 * e * g / .4, y + .04 * e, z], "#9FA6AE", tilt=[dict(atMs=0, value=g)])]
def livros(x, y, z, n=4, e=1.0): return [bloco([.55 * e, .09 * e, .4 * e], [x + (i % 2) * .03, y + .05 * e + i * .095 * e, z], ("#8E2A32", "#3F6E8E", "#C98A1E", "#3F7A4C")[i % 4]) for i in range(n)]
def janela2(x=1.9, y=1.75, z=-1.42): return [bloco([1.1, 1.0, .04], [x, y, z], "#5A3E2A"), bloco([.96, .86, .04], [x, y, z + .02], "#F2D9A0", glow=.5), *[bloco([.05, .9, .04], [x + d, y, z + .04], "#5A3E2A") for d in (-.24, 0, .24)]]

# ---------------------------------------------------------------- Estrasburgo, 1518
VERM2, MADEIRA, MAD2 = "#D8241E", "#7A5230", "#4F3422"
ROUPAS = ["#8C3B2E", "#3F5E7A", "#6E7A3A", "#8A6A3E", "#5E4470", "#A9762E", "#3E6E62"]
def pernas(x, z, e, y=.02, cor="#D9C7A8", sap="#4A3222"): return [p for d in (-1, 1) for p in (cil(.034 * e, .2 * e, .034 * e, [x + d * .075 * e, y + .1 * e, z], cor), bloco([.075 * e, .05 * e, .15 * e], [x + d * .075 * e, y + .025 * e, z + .03 * e], sap))]
def bracos(x, z, e, y, cor, alto=True): return [cil(.032 * e, .34 * e, .04 * e, [x + d * (.2 if alto else .16) * e, y + (.6 if alto else .38) * e, z + .02], cor, tilt=[dict(atMs=0, value=-d * .85 if alto else d * .28)]) for d in (-1, 1)]
def gente(x, z, tipo="m", cor="#8C3B2E", e=1.5, pele=1, y=.02, sap="#4A3222", alto=False, **a):
    """gente de 1518: m mulher de touca, h homem de gorro, med medico, pad padre, fre freira, men mendigo, car carregador, con conselheiro"""
    cor = dict(med="#1E1A22", pad="#5A4632", fre="#22202A", men="#6E6252", con="#5E1F2A").get(tipo, cor); yy = y + .16 * e
    o = pernas(x, z, e, y, sap=sap) + pessoa(x, z, cor, pele, e, yy) + rosto(x, z, e, yy) + bracos(x, z, e, yy, cor, alto)
    cab = bola(.118 * e, [x, yy + .69 * e, z - .03 * e], "#5A3A24")
    if tipo == "m": o += [bola(.128 * e, [x, yy + .7 * e, z - .035 * e], "#F2EDE0"), bloco([.17 * e, .34 * e, .03], [x, yy + .22 * e, z + .165 * e], "#EFE6D2", tilt=[dict(atMs=0, value=0)])]
    elif tipo == "fre": o += [bola(.135 * e, [x, yy + .7 * e, z - .04 * e], "#22202A"), bloco([.2 * e, .1 * e, .04], [x, yy + .52 * e, z + .08 * e], "#F2EDE0")]
    elif tipo == "pad": o += [bola(.118 * e, [x, yy + .67 * e, z - .035 * e], "#6B4A30"), bola(.06 * e, [x, yy + .775 * e, z - .02], PELE[1]), cil(.012 * e, .5 * e, .012 * e, [x + .02 * e, yy + .3 * e, z + .17 * e], "#E9DDBB")]
    elif tipo == "med": o += [cab, cil(.13 * e, .08 * e, .15 * e, [x, yy + .79 * e, z - .02], "#7A1E28"), bloco([.1 * e, .14 * e, .05 * e], [x, yy + .57 * e, z + .09 * e], "#B9B2A6"), bloco([.34 * e, .06 * e, .26 * e], [x, yy + .5 * e, z], "#7A5A3A")]
    elif tipo == "con": o += [cab, cil(.17 * e, .06 * e, .17 * e, [x, yy + .79 * e, z - .02], "#17131A"), bloco([.36 * e, .07 * e, .28 * e], [x, yy + .5 * e, z], "#C9A24B")]
    elif tipo == "men": o += [cab, cil(.0, .16 * e, .14 * e, [x, yy + .84 * e, z - .03], "#5A4E40")]
    else: o += [cab, cil(.1 * e, .07 * e, .135 * e, [x, yy + .8 * e, z - .02], "#3E4A3A")]
    if tipo == "car": o += [bloco([.34 * e, .26 * e, .26 * e], [x, yy + .98 * e, z], "#A98553")]
    return [dict(i, **a) for i in o]
def danca(o, a, b, f=0, am=.13, p=.34):
    """pulos em zigue-zague, sem parar, do segundo a ao b"""
    n = max(2, min(30, int((b - a) / p) + 1)); return anda(o, *[(a + j * p, am if (j + f) % 2 else -am, .11 if (j + f) % 2 else 0, .06 if (j + f) % 4 < 2 else -.06) for j in range(n)])
def dg(x, z, a, b, i=0, e=1.5, am=.12, sap="#4A3222", tipo=None, **q): return danca(gente(x, z, tipo or ("m", "h")[i % 2], ROUPAS[i % 7], e, (1, 3, 1, 1)[i % 4], sap=sap, alto=True, **q), a, b, i, am, (.34, .37, .31)[i % 3])
def caida(x, z, e=1.5, cor="#8C3B2E", y=.02): return [deitado(.15 * e, .6 * e, [x, y + .16 * e, z], cor), bola(.115 * e, [x - .42 * e, y + .14 * e, z], PELE[1]), bola(.128 * e, [x - .46 * e, y + .15 * e, z - .02], "#F2EDE0"), *[deitado(.035 * e, .24 * e, [x + .42 * e, y + .06 * e, z + d * .07 * e], "#D9C7A8") for d in (-1, 1)], *[bloco([.06 * e, .13 * e, .08 * e], [x + .55 * e, y + .07 * e, z + d * .07 * e], "#C8493A") for d in (-1, 1)], deitado(.03 * e, .34 * e, [x - .1 * e, y + .05 * e, z + .24 * e], cor)]
def enx(x, z=-1.45, w=1.5, h=1.7, cor="#EBDDBE", tel="#8E4430", porta=True, acesa=False, y=.02):
    """casa de enxaimel com telhado inclinado"""
    f = z + .46; v = "#FFC765" if acesa else "#5E7486"; g = dict(glow=.8) if acesa else {}; l = w * .66
    o = [bloco([w, h, .9], [x, y + h / 2, z], cor), *[bloco([.07, h, .05], [x + d * (w / 2 - .035), y + h / 2, f], MAD2) for d in (-1, 0, 1)], *[bloco([w, .07, .05], [x, y + q * h, f], MAD2) for q in (.04, .52, .97)]]
    o += [bloco([.055, h * .52, .045], [x + d * w * .25, y + h * .75, f], MAD2, tilt=[dict(atMs=0, value=d * .62)]) for d in (-1, 1)]
    o += [bloco([l, .09, 1.05], [x + d * w * .27, y + h + w * .27, z], tel, tilt=[dict(atMs=0, value=-d * .78)]) for d in (-1, 1)] + [cil(0, w * .5, w * .48, [x, y + h + w * .25, z + .0], cor)]
    o += [bloco([.3, .34, .05], [x + d * w * .25, y + h * .3, f + .01], v, **g) for d in ((1,) if porta else (-1, 1))] + ([bloco([.36, .62, .05], [x - w * .25, y + .31, f + .01], "#3E2A1C")] if porta else [])
    return o
def rua(z=-1.55, acesa=False, n=5): return [p for i in range(n) for p in enx(round((i - (n - 1) / 2) * 1.68, 2), z, 1.56, (1.55, 1.85, 1.65, 1.95, 1.6)[i % 5], ("#EBDDBE", "#D9B98A", "#E9D9C4", "#CFA98E", "#E6D3A8")[i % 5], ("#8E4430", "#7A3A2C", "#9A5038")[i % 3], i % 2 == 0, acesa)]
def catedral(x, z=-2.4, e=1.0): return [bloco([.9 * e, 1.7 * e, .6 * e], [x, .85 * e, z], "#A8705A"), bloco([.36 * e, 1.1 * e, .36 * e], [x - .25 * e, 2.2 * e, z], "#B27A62"), cil(0, 1.1 * e, .2 * e, [x - .25 * e, 3.3 * e, z], "#9A6450"), disco(.2 * e, .04, [x, 1.2 * e, z + .31 * e], "#5E7FA8", glow=.4)]
def palco(x=0, z=-.35, w=3.0, d=1.3, h=.42, **a): return [dict(i, **a) for i in [bloco([w, .08, d], [x, h, z], "#A9773F"), *[bloco([w, .02, .02], [x, h + .045, z - d / 2 + q * d / 5], "#7A5230") for q in range(1, 5)], *[bloco([.09, h, .09], [x + s * (w / 2 - .1), h / 2, z + q * (d / 2 - .1)], MADEIRA) for s in (-1, 0, 1) for q in (-1, 1)], bloco([w, .09, .05], [x, h * .5, z + d / 2 - .03], MADEIRA)]]
def tambor(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (cil(.16 * e, .22 * e, .16 * e, [x, y, z], "#B0392B"), cil(.165 * e, .025 * e, .165 * e, [x, y + .11 * e, z], "#F2E9D2"), cil(.165 * e, .025 * e, .165 * e, [x, y - .11 * e, z], "#E9C46A"))]
def rabeca(x, y, z, e=1.0): return [bola(.09 * e, [x, y, z], "#9A5226"), bola(.075 * e, [x + .1 * e, y + .06 * e, z], "#9A5226"), bloco([.26 * e, .03 * e, .03 * e], [x + .24 * e, y + .14 * e, z], MAD2, tilt=[dict(atMs=0, value=.5)]), bloco([.02, .4 * e, .02], [x + .05 * e, y + .08 * e, z + .1 * e], "#EFE2C4", tilt=[dict(atMs=0, value=.5)])]
def gaitaf(x, y, z, e=1.0): return [bola(.13 * e, [x, y, z], "#7A5A3E"), *[cil(.018 * e, .5 * e, .025 * e, [x + d * e, y + .28 * e, z], "#3E2A1C", tilt=[dict(atMs=0, value=-d * 2)]) for d in (.08, .18)], cil(.02 * e, .28 * e, .02 * e, [x - .06 * e, y - .18 * e, z + .06], "#3E2A1C")]
def trompa(x, y, z, e=1.0): return [cil(.025 * e, .5 * e, .1 * e, [x, y, z], OUROS, glow=.2, tilt=[dict(atMs=0, value=2.0)])]
def musico(x, z, q, e=1.5, y=.02, **a):
    o = gente(x, z, "h", ("#B0392B", "#2F6E8E", "#4E7A3A", "#C98A1E")[q], e, 1, y); f = (tambor, rabeca, gaitaf, trompa)[q]
    return [dict(i, **a) for i in o + f(x + (.02, -.06, .02, .14)[q] * e, y + (.5, .62, .56, .72)[q] * e, z + .28 * e, e * .95)]
def arv(x, z, e=1.0): return [cil(.07 * e, .6 * e, .09 * e, [x, .3 * e, z], "#5A3E2A"), bola(.42 * e, [x, .95 * e, z], "#4C7A3A"), bola(.3 * e, [x + .26 * e, .8 * e, z + .05], "#5A8A44"), bola(.28 * e, [x - .25 * e, .82 * e, z], "#446E36")]
def morro(x=0, z=-1.0, e=1.0):
    """morro de pedra com a capela no alto"""
    o = [cil((1.9 - i * .42) * e, .34 * e, (2.3 - i * .42) * e, [x, (.17 + i * .33) * e, z], ("#5E7E44", "#6B8A4C", "#8E7260", "#9E7E6A")[i]) for i in range(4)]
    return o + capela3(x, z, e * .72, 1.33 * e) + [p for dx, dz in ((-1.7, .8), (1.75, .7), (-1.1, 1.35)) for p in arv(x + dx * e, z + dz * e, .55 * e)]
def capela3(x, z, e=1.0, y=.02): return [bloco([1.3 * e, .8 * e, .8 * e], [x, y + .4 * e, z], "#E4D6BC"), *[bloco([.62 * e, .07 * e, 1.7 * e], [x, y + (.98) * e, z + d * .0], "#8E4430", rotationY=P2, tilt=[dict(atMs=0, value=0)]) for d in (1,)], bloco([1.45 * e, .22 * e, .55 * e], [x, y + .9 * e, z], "#8E4430"), bloco([1.4 * e, .16 * e, .26 * e], [x, y + 1.06 * e, z], "#9A5038"), bloco([.34 * e, 1.3 * e, .34 * e], [x - .62 * e, y + .65 * e, z + .1], "#D9C8AA"), cil(0, .6 * e, .28 * e, [x - .62 * e, y + 1.6 * e, z + .1], "#7A3A2C"), bloco([.03, .26 * e, .03], [x - .62 * e, y + 2.0 * e, z + .1], OUROS), bloco([.14 * e, .03, .03], [x - .62 * e, y + 2.03 * e, z + .1], OUROS), bloco([.24 * e, .46 * e, .04], [x + .1 * e, y + .23 * e, z + .41 * e], "#3E2A1C"), bloco([.14 * e, .3 * e, .04], [x + .42 * e, y + .45 * e, z + .41 * e], "#FFC765", glow=.8)]
def santo(x, z, e=1.5, y=.02, cor="#8A5A34", c2="#A9713F"):
    """imagem de madeira de Sao Vito no caldeirao (como a escultura de Saverne)"""
    return [cil(.26 * e, .3 * e, .2 * e, [x, y + .15 * e, z], "#2A2622"), cil(.28 * e, .05 * e, .28 * e, [x, y + .31 * e, z], "#3A342E"), cil(.12 * e, .34 * e, .14 * e, [x, y + .46 * e, z], c2), bola(.11 * e, [x, y + .74 * e, z], c2), bola(.12 * e, [x, y + .77 * e, z - .035 * e], cor), *[cil(.03 * e, .26 * e, .035 * e, [x + d * .075 * e, y + .52 * e, z + .11 * e], cor, tilt=[dict(atMs=0, value=d * .5)]) for d in (-1, 1)], disco(.2 * e, .02, [x, y + .78 * e, z - .1 * e], OUROS, glow=.7)] + rosto(x, z, e, y + .07 * e)
def altar(x, z, e=1.0, st=True): return [bloco([1.5 * e, .7 * e, .6 * e], [x, .02 + .35 * e, z], "#8E8478"), bloco([1.6 * e, .06 * e, .7 * e], [x, .02 + .72 * e, z], "#F2EDE0"), *[p for d in (-.62, .62) for p in vela(x + d * e, z + .1, .26 * e, .02 + .75 * e)]] + (santo(x, z, 1.05 * e, .02 + .75 * e) if st else [])
def sapato(x, y, z, e=1.0, cor=VERM2, bico=None, g=0.0, cruz=False, **a):
    """sapato de couro visto de lado; bico: None redondo, 'fino', 'quadrado'"""
    o = [bloco([.62 * e, .05 * e, .24 * e], [x, y + .025 * e, z], "#3E2418"), bloco([.5 * e, .13 * e, .22 * e], [x + .02 * e, y + .11 * e, z], cor), cil(.11 * e, .2 * e, .13 * e, [x - .19 * e, y + .23 * e, z], cor), cil(.118 * e, .04 * e, .118 * e, [x - .19 * e, y + .335 * e, z], "#F2D9C4"), bloco([.05 * e, .02 * e, .25 * e], [x + .02 * e, y + .18 * e, z], OUROS)]
    if bico == "fino": o += [cil(0, .62 * e, .11 * e, [x + .55 * e, y + .13 * e, z], cor, tilt=[dict(atMs=0, value=-1.4)])]
    elif bico == "quadrado": o += [bloco([.16 * e, .13 * e, .3 * e], [x + .33 * e, y + .1 * e, z], cor)]
    else: o += [bola(.115 * e, [x + .27 * e, y + .095 * e, z], cor)]
    if cruz: o += [bloco([.16 * e, .012, .04 * e], [x + .1 * e, y + .182 * e, z], "#FFE9A8", glow=1.2, **(cruz if isinstance(cruz, dict) else {})), bloco([.04 * e, .013, .14 * e], [x + .1 * e, y + .183 * e, z], "#FFE9A8", glow=1.2, **(cruz if isinstance(cruz, dict) else {}))]
    return [dict(i, **a) for i in o]
def cruzp(x, y, z, e=1.0, cor="#E9C46A", **a): return [dict(i, **a) for i in (bloco([.06 * e, .42 * e, .05 * e], [x, y, z], cor, glow=.4), bloco([.26 * e, .06 * e, .05 * e], [x, y + .07 * e, z], cor, glow=.4))]
def pedestal(x, z, w=.8, h=.7, cor="#4A4038"): return [bloco([w, h, w * .8], [x, h / 2, z], cor), bloco([w * 1.12, .06, w * .92], [x, h, z], "#6E6054")]
def pao(x, y, z, e=1.0, cor="#8A5528"): return [deitado(.2 * e, .5 * e, [x, y + .18 * e, z], cor), *[bola(.2 * e, [x + d * .25 * e, y + .18 * e, z], cor) for d in (-1, 1)], *[bloco([.03 * e, .02 * e, .22 * e], [x + q * .14 * e, y + .375 * e, z], "#D9A866", rotationY=.4) for q in (-1, 0, 1)]]
def espiga(x, y, z, e=1.0, fungo=True):
    o = [cil(.012 * e, .8 * e, .015 * e, [x, y + .4 * e, z], "#C9A24B")] + [bola(.045 * e, [x + d * .045 * e, y + (.8 + j * .07) * e, z], "#E0B85A") for j in range(9) for d in (-1, 1)] + [cil(.003, .3 * e, .006, [x + d * .12 * e, y + (1.1 + j * .1) * e, z], "#E9CF86", tilt=[dict(atMs=0, value=-d * .35)]) for j in range(4) for d in (-1, 1)]
    return o + ([cil(.018 * e, .3 * e, .035 * e, [x + .13 * e, y + 1.05 * e, z + .03], "#1A1218", tilt=[dict(atMs=0, value=-.6)]), cil(.016 * e, .24 * e, .03 * e, [x - .12 * e, y + 1.25 * e, z + .03], "#1A1218", tilt=[dict(atMs=0, value=.6)])] if fungo else [])
def pandeiro(x, y, z, e=1.0): return [disco(.34 * e, .1 * e, [x, y, z], "#9A5226"), disco(.31 * e, .11 * e, [x, y, z], "#F2E6C8"), *[bola(.045 * e, [x + .34 * e * math.cos(q), y + .34 * e * math.sin(q), z + .03], OUROS, glow=.4) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]]
def vigia(x, z, e=1.5): return gente(x, z, "h", "#3E4C5E", e) + [bola(.13 * e, [x, .02 + .87 * e, z - .02], "#9FA6AE"), cil(.016 * e, 1.5 * e, .016 * e, [x + .24 * e, .02 + .75 * e, z + .08], MADEIRA), cil(0, .2 * e, .05 * e, [x + .24 * e, .02 + 1.58 * e, z + .08], "#C9CCD2")]
def papel(x, y, z, w=.5, h=.66, **a): return [dict(i, **a) for i in [bloco([w, h, .015], [x, y, z], "#EADBB4")] + [bloco([w * (.7 if j % 3 else .5), .018, .02], [x - (0 if j % 3 else w * .1), y + h * .34 - j * h * .1, z + .005], "#5A4632") for j in range(7)]]
def ponte(q=None):
    """ponte de madeira; q = segundo em que cai"""
    o = []
    for i in range(7):
        x = round((i - 3) * .62, 2); t = [bloco([.62, .12, 1.0], [x, 1.02, 0], "#8E6238"), *[bloco([.06, .3, .05], [x, 1.22, d * .47], MADEIRA) for d in (-1, 1)], *[bloco([.62, .05, .05], [x, 1.36, d * .47], MADEIRA) for d in (-1, 1)]]
        o += anda(t, (q + abs(i - 3) * .09, 0, 0, 0), (q + .7 + abs(i - 3) * .09, .05 * (i - 3), -1.05, .1)) if q and 0 < i < 6 else t
    for x in (-1.25, 0, 1.25):
        t = [cil(.09, 1.0, .11, [x, .5, d], MAD2) for d in (-.4, .4)]; o += anda(t, (q, 0, 0, 0), (q + .8, .2, -1.1, 0)) if q else t
    return o + [bloco([1.4, 1.05, 2.2], [d * 2.75, .52, 0], "#6B7A44") for d in (-1, 1)] + [bloco([11, .06, 6], [0, .06, 0], "#2F6480"), *[bloco([.6, .03, .05], [round(-2 + i * .8, 2), .1, round(.9 + (i % 3) * .4, 2)], "#8FC0D8", glow=.3) for i in range(6)]]

