"""Peças 3D de cesio-137. Maquetes simplificadas, fora de escala."""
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

def operador(x, z, e=1.6, pele=3, touca=True, cor="#F1F1EA", y=.02, **a):
    """funcionário da usina: jaleco e touca brancos"""
    o = pessoa(x, z, cor, pele, e, y) + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)] + [bloco([.02 * e, .4 * e, .02 * e], [x, y + .3 * e, z + .125 * e], "#B9BEB8")]
    o += [cil(.112 * e, .1 * e, .118 * e, [x, y + .775 * e, z - .01], "#FFFFFF")] if touca else [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")]
    return [dict(i, **a) for i in o]
def civil(x, z, cor, e=1.4, pele=0, y=.02): return pessoa(x, z, cor, pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def soldado(x, z, e=1.4, y=.02, pa=True):
    """liquidador: capa verde, máscara e chapa de chumbo"""
    o = pessoa(x, z, "#5B6B4A", 3, e, y) + [bloco([.22 * e, .26 * e, .05 * e], [x, y + .36 * e, z + .14 * e], "#8A9098"), bola(.122 * e, [x, y + .69 * e, z - .02 * e], "#4C5A3E"), bola(.06 * e, [x, y + .62 * e, z + .1 * e], "#E9E4D4"), *[bola(.022 * e, [x + d * .042 * e, y + .69 * e, z + .1 * e], PRETO) for d in (-1, 1)]]
    return o + ([bloco([.03 * e, .7 * e, .03 * e], [x + .22 * e, y + .4 * e, z + .1 * e], "#7A5236"), bloco([.16 * e, .2 * e, .03 * e], [x + .22 * e, y + .1 * e, z + .1 * e], "#9AA3AD")] if pa else [])
def bombeiro(x, z, e=1.4, y=.02):
    return pessoa(x, z, "#4A4638", 3, e, y) + [bloco([.3 * e, .04 * e, .3 * e], [x, y + .3 * e, z], "#D9C08A"), cil(.1 * e, .1 * e, .125 * e, [x, y + .77 * e, z], "#C9A24B"), cil(.16 * e, .015 * e, .16 * e, [x, y + .74 * e, z], "#C9A24B")]
def parede(n=9, cor="#8FA79A", y0=1.05):
    """parede da sala de controle: mostradores e o mapa redondo do reator"""
    r = random.Random(4); o = [bloco([6.8, 3.0, .1], [0, 1.5, -1.5], cor), bloco([6.8, .12, .14], [0, .95, -1.42], "#5E736A")]
    o += [disco(.62, .05, [0, 1.85, -1.42], "#26332E")] + [bloco([.07, .07, .03], [round(.13 * i, 2), round(1.85 + .13 * j, 2), -1.38], ("#7BE08F", "#FFD27A", "#7BE08F", "#FF6A4A")[r.randrange(4)], glow=1.1) for i in range(-4, 5) for j in range(-4, 5) if i * i + j * j < 18 and (i + j) % 2 == 0]
    for x in (-2.7, -2.1, -1.5, 1.5, 2.1, 2.7):
        o += [bloco([.44, .56, .03], [x, 2.1, -1.43], "#DDE5DC"), bloco([.02, .26, .02], [x, 2.08, -1.41], VM, tilt=[dict(atMs=0, value=round(r.uniform(-.8, .8), 2))]), bloco([.44, .3, .03], [x, 1.45, -1.43], "#3E4F48"), *[bola(.035, [x + d, 1.45, -1.4], ("#7BE08F", "#FFD27A", "#FF6A4A")[r.randrange(3)], glow=1.4) for d in (-.12, 0, .12)]]
    return o
def bancada(z=.35, w=4.6):
    r = random.Random(7); o = [bloco([w, .62, .8], [0, .33, z], "#A9B8AE"), bloco([w + .1, .05, .95], [0, .67, z], "#7E9187")]
    return o + [bloco([.09, .04, .09], [round(-w / 2 + .3 + i * .26, 2), .71, round(z - .25 + j * .22, 2)], ("#E9E4D4", "#FFD27A", "#7BE08F", "#C9CCD2", "#4C8FD6")[r.randrange(5)], **({"glow": .7} if r.random() > .6 else {})) for i in range(int((w - .4) / .26)) for j in range(3)]
def medidor(x=0, y=1.3, z=0, e=1.0, agulha=((0, 0),), maximo="3,6"):
    """mostrador de radiação; agulha de 0 a 1"""
    o = [bloco([2.5 * e, 1.8 * e, .3], [x, y, z - .1], "#5E6B4A"), bloco([2.2 * e, 1.3 * e, .04], [x, y + .12 * e, z + .07], "#F4EFDC")]
    for i in range(11):
        t = math.pi * (1 - i / 10) * .8 + math.pi * .1; o.append(bloco([.03 * e, (.16 if i % 5 else .24) * e, .02], [round(x + .86 * e * math.cos(t), 3), round(y - .36 * e + .86 * e * math.sin(t), 3), z + .1], VM if i > 8 else PRETO, tilt=[dict(atMs=0, value=round(t - P2, 3))]))
    # a agulha gira em volta do pé: dois pontos da haste andam juntos
    for f in [.12 + .07 * q for q in range(12)]:
        o.append(bola(.026 * e, [x, y - .36 * e, z + .13], VM, glow=.6)); o[-1]["moves"] = [dict(atMs=k(a), position=[round(x + .8 * e * f * math.cos(math.pi * (.9 - .8 * v)), 3), round(y - .36 * e + .8 * e * f * math.sin(math.pi * (.9 - .8 * v)), 3), z + .13]) for a, v in agulha]
    return o + [disco(.09 * e, .08, [x, y - .36 * e, z + .12], PRETO), CARTAZ(maximo, x + .82 * e, y - .39 * e, z + .12, .42 * e, .24 * e, 110, VM), bloco([.2 * e, .2 * e, .2], [x - .9 * e, y - .7 * e, z + .06], "#C9A24B"), bola(.07 * e, [x + .9 * e, y - .7 * e, z + .1], "#FF3B30", glow=1.6)]

# ---------------------------------------------------------------- césio
AZ1, AZ2 = "#2F8BFF", "#9FE4FF"
BREU = dict(key="#5E86C8", rim="#3F7FE0", background="#050A16", ambient=.55, angle=.8, beam=.05, focus=[0, .7, 0])
TARDE = dict(key="#FFD9A0", rim="#9FC4F0", background="#7FA9C9", ambient=.95, angle=.85, beam=.03, focus=[0, .7, 0])
MURO, TERRA = "#B9A48A", "#A5553A"
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))
def miolo(x=0, y=0, z=0, e=1.0, brilho=None, luzz=True, **a):
    """o pedaço da máquina, com a cápsula no meio; brilho = segundo em que acende (None = apagado)"""
    o = [cil(.52 * e, .34 * e, .52 * e, [x, y + .17 * e, z], "#8E979F"), cil(.56 * e, .08 * e, .56 * e, [x, y + .05 * e, z], "#6B747C"), cil(.56 * e, .07 * e, .56 * e, [x, y + .33 * e, z], "#AEB7BF"), cil(.24 * e, .06 * e, .24 * e, [x, y + .39 * e, z], "#5A636B"), *[cil(.045 * e, .06 * e, .045 * e, [round(x + .4 * e * math.cos(i * math.tau / 6), 3), y + .38 * e, round(z + .4 * e * math.sin(i * math.tau / 6), 3)], "#5A636B") for i in range(6)]]
    if brilho is None: o.append(cil(.16 * e, .05 * e, .16 * e, [x, y + .42 * e, z], "#2A3036"))
    else:
        t = {"fromMs": k(brilho)} if brilho > 0 else {}
        o += [cil(.17 * e, .05 * e, .17 * e, [x, y + .425 * e, z], AZ2, glow=3.4, **t), bola(.1 * e, [x, y + .46 * e, z], AZ1, glow=3.6, **t)] + ([lz(0, x, y + 1.0 * e, z + .35, 9, 4.5, AZ1, **t)] if luzz else [])
    return [dict(i, **a) for i in o]
def po(x, y, z, n=26, raio=.35, sem=3, a=None, passo=.05, cor=AZ1):
    r = random.Random(sem); o = []
    for i in range(n):
        q = r.uniform(0, math.tau); d = raio * r.random() ** .6
        o.append(bola(round(r.uniform(.018, .042), 3), [round(x + d * math.cos(q), 3), y, round(z + d * math.sin(q) * .8, 3)], cor if i % 3 else AZ2, glow=2.6, **({"fromMs": k(a + i * passo)} if a is not None else {})))
    return o
def carrinho(x, z, e=1.0, carga=True, *ch):
    o = [bloco([1.1 * e, .34 * e, .62 * e], [x, .55 * e, z], "#C9553C"), bloco([1.2 * e, .05 * e, .7 * e], [x, .73 * e, z], "#8E3A28"), disco(.24 * e, .1 * e, [x + .55 * e, .26 * e, z], PRETO), disco(.1 * e, .12 * e, [x + .55 * e, .26 * e, z], "#C9CCD2"), *[bloco([.95 * e, .05 * e, .05 * e], [x - .85 * e, .68 * e, z + d * e], "#8A5A34", tilt=[dict(atMs=0, value=-.14)]) for d in (-.24, .24)], *[bloco([.05 * e, .4 * e, .05 * e], [x - .35 * e, .22 * e, z + d * e], "#5A636B") for d in (-.22, .22)]]
    if carga: o += miolo(x + .02 * e, .7 * e, z, .72 * e)
    return anda(o, *ch) if ch else o
def maquina(x=0, z=0, e=1.0, brilho=True):
    """aparelho de radioterapia: coluna, braço e cabeça de chumbo"""
    o = [bloco([.7 * e, .1 * e, .8 * e], [x - .9 * e, .07, z], "#8E9A94"), bloco([.42 * e, 2.1 * e, .42 * e], [x - .9 * e, 1.1 * e, z], "#D9DED6"), bloco([1.1 * e, .26 * e, .3 * e], [x - .4 * e, 2.0 * e, z], "#C3CBC4"), cil(.36 * e, .62 * e, .36 * e, [x + .2 * e, 1.82 * e, z], "#E6EBE4"), cil(.22 * e, .16 * e, .3 * e, [x + .2 * e, 1.44 * e, z], "#5E6B73"), bloco([.3 * e, .12 * e, .04], [x + .2 * e, 1.9 * e, z + .36 * e], "#E9B949", glow=.4)]
    o += [bloco([1.8 * e, .09 * e, .66 * e], [x + .3 * e, .66 * e, z], "#E9E4D4"), bloco([.3 * e, .6 * e, .4 * e], [x + .3 * e, .34 * e, z], "#8E9A94")]
    return o + ([bola(.09 * e, [x + .2 * e, 1.36 * e, z + .02], AZ1, glow=2.6)] if brilho else [])
def corte(x=0, y=.02, z=0, e=1.0):
    """a cápsula em corte: chumbo, aço e, no meio, o césio"""
    return [cil(1.0 * e, .5 * e, 1.0 * e, [x, y + .25 * e, z], "#59616A"), cil(.62 * e, .52 * e, .62 * e, [x, y + .27 * e, z], "#AEB7BF"), cil(.4 * e, .54 * e, .4 * e, [x, y + .29 * e, z], "#7A838B"), cil(.28 * e, .56 * e, .28 * e, [x, y + .31 * e, z], AZ2, glow=2.8), lz(0, x, y + 1.4 * e, z + .4, 7, 4, AZ1)]
def sucata(z=-1.2, sem=5, n=26, w=6.2):
    r = random.Random(sem); o = []
    for i in range(n):
        x = round(r.uniform(-w / 2, w / 2), 2); h = round(r.uniform(0, .9) * (1 - abs(x) / w), 2); c = ("#7A4A34", "#8E979F", "#5A636B", "#A8653E", "#4C6A7A", "#C9553C")[r.randrange(6)]; zz = round(z + r.uniform(-.4, .35), 2); t = [dict(atMs=0, value=round(r.uniform(-.8, .8), 2))]; k1 = r.randrange(4)
        o.append(bloco([round(r.uniform(.3, .8), 2), round(r.uniform(.08, .4), 2), .3], [x, .18 + h, zz], c, tilt=t) if k1 < 2 else cil(.17, .5, .17, [x, .22 + h, zz], c, tilt=t) if k1 == 2 else disco(.24, .12, [x, .26 + h, zz + .1], PRETO))
    return o
def telhado(z=-1.9, cor="#7A5A48", w=7.2): return [bloco([w, 2.3, .1], [0, 1.15, z], cor)] + [bloco([.05, 2.3, .06], [round(-w / 2 + .2 + i * .4, 2), 1.15, z + .06], "#5E4436") for i in range(int(w / .4))]
def tijolo(z=-1.6, w=6.6, h=2.2, cor="#C9BEA8", porta=0.0):
    """parede em ruína, com o vão da porta"""
    o = [bloco([w / 2 - .5, h, .16], [-(w / 4 + .25) + porta, h / 2, z], cor), bloco([w / 2 - .5, h * .8, .16], [(w / 4 + .25) + porta, h * .4, z], cor), bloco([1.0, .3, .16], [porta, h - .15, z], cor)]
    return o + [bloco([.5, .3, .18], [round(-w / 2 + .5 + i * .95, 2), h + .05 - .18 * (i % 3), z], "#A5553A" if i % 2 else cor) for i in range(6)] + [bloco([.4, .22, .3], [round(-2.6 + i * .8, 2), .12, z + .5 + .2 * (i % 2)], "#A5553A", rotationY=i * .7) for i in range(7)]
def mato(z=.9, n=22, sem=2, w=6.0): 
    r = random.Random(sem); return [cil(.0, round(r.uniform(.2, .55), 2), .05, [round(r.uniform(-w / 2, w / 2), 2), .18, round(z + r.uniform(-.3, .5), 2)], ("#5E8E45", "#7AA04C", "#A89A4A")[i % 3], tilt=[dict(atMs=0, value=round(r.uniform(-.3, .3), 2))]) for i in range(n)]
def rapaz(x, z, cor, e=1.55, pele=0, y=.02): return civil(x, z, cor, e, pele, y)
def mulher(x, z, cor="#D3506A", e=1.5, pele=3, y=.02):
    return pessoa(x, z, cor, pele, e, y) + [cil(.09 * e, .3 * e, .24 * e, [x, y + .17 * e, z], cor), bola(.125 * e, [x, y + .69 * e, z - .035 * e], "#2A1C14"), *[cil(.04 * e, .26 * e, .05 * e, [x + d * .1 * e, y + .56 * e, z - .04 * e], "#2A1C14") for d in (-1, 1)], *[bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]]
def tecnico(x, z, e=1.5, y=.02, cor="#F2C230"):
    """macacão amarelo, capuz e máscara"""
    return pessoa(x, z, cor, 3, e, y) + [bola(.128 * e, [x, y + .69 * e, z - .025 * e], cor), bola(.055 * e, [x, y + .62 * e, z + .1 * e], "#2A2D36"), bloco([.17 * e, .07 * e, .05 * e], [x, y + .7 * e, z + .1 * e], "#2A2D36"), *[cil(.06 * e, .1 * e, .07 * e, [x + d * .1 * e, y + .05 * e, z + .02], "#3E6A3A") for d in (-1, 1)]]
def saco(x, y, z, e=1.0, brilha=True):
    o = [cil(.3 * e, .5 * e, .42 * e, [x, y + .25 * e, z], "#E4DEC8"), bola(.32 * e, [x, y + .46 * e, z], "#E4DEC8"), cil(.12 * e, .16 * e, .06 * e, [x, y + .8 * e, z], "#CFC7AC"), bloco([.2 * e, .05 * e, .2 * e], [x, y + .74 * e, z], "#8A5A34")]
    return o + ([bola(.2 * e, [x + .02, y + .3 * e, z + .29 * e], "#8FD0FF", glow=.9), lz(0, x, y + .5 * e, z + .9 * e, 3, 2.4, AZ1)] if brilha else [])
def cadeira(x=0, z=0, e=1.0, cor="#F2F0E8", y=.02):
    return [bloco([.9 * e, .07 * e, .8 * e], [x, y + .7 * e, z], cor), *[bloco([.1 * e, .95 * e, .06 * e], [x + d * e, y + 1.18 * e, z - .38 * e], cor) for d in (-.36, -.12, .12, .36)], bloco([.92 * e, .12 * e, .07 * e], [x, y + 1.66 * e, z - .39 * e], cor), *[bloco([.08 * e, .7 * e, .08 * e], [x + a * e, y + .35 * e, z + b * e], cor) for a in (-.38, .38) for b in (-.33, .33)], *[bloco([.08 * e, .06 * e, .8 * e], [x + d * e, y + 1.0 * e, z], cor) for d in (-.45, .45)], *[bloco([.07 * e, .3 * e, .07 * e], [x + d * e, y + .86 * e, z + .33 * e], cor) for d in (-.45, .45)]]
def bus(x, z, e=1.0, *ch, cor="#D3502F"):
    """ônibus urbano dos anos 1980"""
    o = [bloco([3.2 * e, 1.0 * e, .9 * e], [x, .82 * e, z], "#F2EFE8"), bloco([3.22 * e, .3 * e, .92 * e], [x, .55 * e, z], cor), bloco([3.1 * e, .08 * e, .86 * e], [x, 1.36 * e, z], "#D9D2C2"), *[bloco([.42 * e, .4 * e, .03], [x + (-1.28 + i * .5) * e, 1.03 * e, z + .46 * e], "#BFE0EE", glow=.3) for i in range(5)], bloco([.34 * e, .78 * e, .03], [x + 1.3 * e, .78 * e, z + .465 * e], "#8FB4C8"), bola(.07 * e, [x + 1.6 * e, .5 * e, z + .3 * e], "#FFF0B0", glow=2)]
    o += [p for d in (-.95, .85) for p in (disco(.24 * e, .1 * e, [x + d * e, .25 * e, z + .44 * e], PRETO), disco(.11 * e, .12 * e, [x + d * e, .25 * e, z + .45 * e], "#C9CCD2"))]
    return anda(o, *ch) if ch else o
def rio(z=.6, w=8): return [bloco([w, .06, 1.7], [0, .05, z], "#2F7FA0"), *[bloco([l, .02, .05], [x, .1, z + d], "#9FD8EC", glow=.2) for l, x, d in ((.9, -2.4, -.3), (.8, -.6, .4), (1.0, 1.4, -.1), (.7, 2.9, .45))]]
def muro(z=-.9, w=6.6, h=1.7, cor="#D9CBB2"): return [bloco([w, h, .16], [0, h / 2, z], cor), bloco([w + .1, .1, .24], [0, h + .04, z], "#A5553A")]
def tenda(x, z, e=1.0): return [cil(.0, .8 * e, .95 * e, [x, 1.0 * e, z], "#E9E4D4"), cil(.88 * e, .62 * e, .9 * e, [x, .33 * e, z], "#F4F0E4"), bloco([.36 * e, .54 * e, .06], [x, .29 * e, z + .9 * e], "#3A2C22")]
def estadio(): return [bloco([7.2, .05, 3.4], [0, .04, .3], "#4E8E45"), *[bloco([7.2, .28, .5], [0, .16 + i * .28, -1.6 - i * .4], ("#C9CCD2", "#B4B9BE")[i % 2]) for i in range(4)], *[bloco([.06, .02, 3.2], [x, .075, .3], "#DDE8D6") for x in (-2.4, 0, 2.4)]]
def tamb(x, z, y=.02, cor="#E9B21E"): return [cil(.21, .6, .21, [x, y + .3, z], cor), *[cil(.222, .035, .222, [x, y + h, z], "#C48E10") for h in (.12, .3, .48)]]
def caixa(x, z, y=.02, e=1.0): return [bloco([1.0 * e, .8 * e, .8 * e], [x, y + .4 * e, z], "#E08A1E"), *[bloco([1.02 * e, .06 * e, .03], [x, y + .4 * e, z + .41 * e], "#A8620E", tilt=[dict(atMs=0, value=v)]) for v in (.66, -.66)]]
def colher(x=0, y=.5, z=0, e=1.0): return [cil(.46 * e, .1 * e, .3 * e, [x - .7 * e, y, z], "#D3D9DF"), bloco([1.7 * e, .06 * e, .13 * e], [x + .45 * e, y + .06 * e, z], "#C3CBD2"), *po(x - .7 * e, y + .1 * e, z, 46, .34 * e, 6), *po(x - .7 * e, y + .16 * e, z, 24, .2 * e, 9), lz(0, x - .7 * e, y + 1.0, z + .5, 7, 3.4, AZ1)]
def morro_corte(x=0, z=0):
    """o depósito em corte: grama, concreto e as caixas por baixo"""
    o = [bloco([6.2, .9, 1.6], [0, .45, z - .1], "#8E5A3A"), bloco([4.6, .7, .1], [0, .5, z + .72], "#B4B9BE"), *[bloco([.5, .26, .12], [round(-1.86 + i * .62, 2), .3 + j * .32, z + .8], ("#E08A1E", "#E9B21E")[(i + j) % 2]) for i in range(7) for j in range(2)]]
    return o + [bloco([w, .1, 1.7], [0, .92 + i * .1, z - .1], ("#6E9E4A", "#7FB054")[i % 2]) for i, w in enumerate((5.6, 5.0, 4.3, 3.4, 2.3))] + [modelo("lp.tree_oak", [2.0, 1.1, z - .4], 1.0), modelo("lp.tree_fat", [-2.3, 1.0, z - .5], .8)]
def papelada(quem, a, x): return [bloco([.9, 1.15, .03], [x, 1.35, .45], "#F1EBD8", fromMs=k(a)), CARTAZ(quem, x, 1.72, .48, .78, .24, 90, AZUL, fromMs=k(a)), *[bloco([.62, .03, .01], [x, 1.45 - i * .13, .47], "#6A6052", fromMs=k(a)) for i in range(5)]]
AZUL = "#2E6E8E"
def medico(x, z, e=1.55, pele=3, y=.02): return pessoa(x, z, "#F2F4F6", pele, e, y) + [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C"), bloco([.05 * e, .2 * e, .02 * e], [x, y + .42 * e, z + .12 * e], "#3A4C66")] + [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
def cama(x, z, e=1.0, y=.02, cor="#C9D3D8"): return [bloco([1.5 * e, .1 * e, .7 * e], [x, y + .36 * e, z], cor), bloco([1.4 * e, .12 * e, .62 * e], [x, y + .46 * e, z], "#F2F4F6"), bloco([.08 * e, .8 * e, .72 * e], [x - .74 * e, y + .4 * e, z], cor), *[cil(.04 * e, .34 * e, .04 * e, [x + a * e, y + .17 * e, z + b * e], "#8E979F") for a in (-.66, .66) for b in (-.28, .28)], bloco([.34 * e, .1 * e, .5 * e], [x - .5 * e, y + .56 * e, z], "#DCE6EE"), bola(.12 * e, [x - .46 * e, y + .68 * e, z], PELE[1]), bola(.125 * e, [x - .5 * e, y + .69 * e, z], "#2A1C14"), deitado(.17 * e, .9 * e, [x + .16 * e, y + .58 * e, z], "#8FB4D9")]
def bombeiros(x, z, e=1.0, *ch):
    o = [bloco([2.2 * e, .7 * e, .8 * e], [x - .3 * e, .7 * e, z], "#C9261E"), bloco([.75 * e, .95 * e, .8 * e], [x + 1.2 * e, .82 * e, z], "#D3342B"), bloco([.5 * e, .34 * e, .82 * e], [x + 1.25 * e, 1.05 * e, z], "#BFE0EE", glow=.2), bloco([2.2 * e, .07 * e, .82 * e], [x - .3 * e, .62 * e, z], "#F2EFE8"), bloco([2.1 * e, .06 * e, .1 * e], [x - .3 * e, 1.14 * e, z + .2 * e], "#D9DED6"), bola(.1 * e, [x + 1.2 * e, 1.38 * e, z], "#FF3B30", glow=2.6)]
    o += [p for d in (-1.0, .1, 1.2) for p in (disco(.24 * e, .1 * e, [x + d * e, .26 * e, z + .4 * e], PRETO), disco(.1 * e, .12 * e, [x + d * e, .26 * e, z + .41 * e], "#C9CCD2"))]
    return anda(o, *ch) if ch else o
def parede(cor="#5A5F6E", w=11, h=3.0, z=-1.5): return bloco([w, h, .1], [0, h / 2, z], cor)
