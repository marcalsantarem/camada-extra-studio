"""Peças 3D próprias de chernobyl. Reator, painel e medidor são maquetes simplificadas, fora de escala."""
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
def botao(x=0, y=.6, z=0, e=1.0, aperta=None, rotulo="AZ-5", cor="#FF2A1E"):
    """o botão de emergência, numa caixa de metal"""
    cabeca = [cil(.34 * e, .22 * e, .36 * e, [x, y + .3 * e, z], cor, glow=.45), cil(.3 * e, .03, .34 * e, [x, y + .42 * e, z], cor, glow=.8)]
    o = [bloco([1.6 * e, .62, 1.2 * e], [x, y - .31, z], "#5E736A"), bloco([1.7 * e, .2 * e, 1.3 * e], [x, y + .08 * e, z], "#8E9A94"), bloco([1.5 * e, .03 * e, 1.1 * e], [x, y + .19 * e, z], "#D9DED6"), cil(.44 * e, .06 * e, .46 * e, [x, y + .21 * e, z], "#E9B949")]
    if rotulo: o.append(CARTAZ(rotulo, x, y + .08 * e, z + .67 * e, .9 * e, .19 * e, 90, "#26332E"))
    return o + (anda(cabeca, (aperta, 0, 0, 0), (aperta + .18, 0, -.15 * e, 0)) if aperta is not None else cabeca)
def mao(x, y, z, a, b, cor="#F1F1EA", e=1.0):
    """braço de jaleco que desce de a até b (segundos) e encosta em y"""
    g = [bola(.12 * e, [x, y + .1 * e, z], PELE[3]), cil(.045 * e, .16 * e, .04 * e, [x, y + .02 * e, z + .02], PELE[3]), cil(.12 * e, .9 * e, .14 * e, [x, y + .62 * e, z - .02], cor)]
    return anda(g, (a, .1, .9, 0), (b, 0, 0, 0), (b + .6, 0, 0, 0), (b + 1.2, .1, .6, 0))
NIV = [("#5A3424", {}), ("#C4531E", dict(glow=.55)), ("#FF8A2A", dict(glow=1.5)), ("#FFF1C4", dict(glow=3.2))]
def reator(x=0, z=0, e=1.0, pot=((0, 1),), barras=((0, 0),), agua=True, ponta=True, tampa=True, n=6, cor="#A7ADB0"):
    """corte do reator: blocos de grafite, combustível que acende (0 a 3) e barras de controle que descem (0 = fora, 1 = dentro)"""
    o = [bloco([2.7 * e, .16 * e, 1.3 * e], [x, .02 + .08 * e, z], cor), *[bloco([.2 * e, 2.0 * e, 1.3 * e], [x + d * 1.25 * e, 1.15 * e, z], cor) for d in (-1, 1)], bloco([2.7 * e, 2.0 * e, .12 * e], [x, 1.15 * e, z - .62 * e], "#6E767B")]
    if agua: o.append(bloco([2.28 * e, 1.7 * e, .05], [x, 1.05 * e, z - .5 * e], "#2B78B4", glow=.35))
    dx = 2.1 / n
    for i in range(n):
        px = round(x + (-1.05 + dx * (i + .5)) * e, 3)
        o.append(bloco([.2 * e, 1.55 * e, .3 * e], [px, 1.0 * e, z - .22 * e], "#3A3F45"))
        for j, (t, v) in enumerate(pot):
            c0, g = NIV[v]; fim = pot[j + 1][0] if j + 1 < len(pot) else None
            o.append(cil(.05 * e, 1.5 * e, .05 * e, [px, 1.0 * e, z - .03 * e], c0, **g, **({"fromMs": k(t)} if j else {}), **({"untilMs": k(fim)} if fim is not None else {})))
    for i in range(n - 1):
        px = round(x + (-1.05 + dx * (i + 1)) * e, 3); at = barras[i] if isinstance(barras[0][0], (tuple, list)) else barras
        p = [cil(.045 * e, 1.3 * e, .045 * e, [px, 2.45 * e, z + .12 * e], "#7FC8E8", glow=.25)] + ([cil(.05 * e, .34 * e, .05 * e, [px, 1.64 * e, z + .12 * e], "#101215")] if ponta else [])
        o += anda(p, *[(t, 0, round(-1.35 * v * e, 3), 0) for t, v in at])
    if tampa: o.append(bloco([2.5 * e, .14 * e, .5 * e], [x, 1.98 * e, z - .36 * e], "#8A9196"))
    return o
def usina(x=0, z=-.6, e=1.0, aberta=False, luzes=True):
    """prédio do reator 4, com a chaminé listrada; aberta = depois da explosão"""
    b, b2 = "#C9CEC6", "#9FA8A2"
    o = [bloco([3.2 * e, .8 * e, 1.0 * e], [x - 1.2 * e, .02 + .4 * e, z], b), bloco([.9 * e, 1.35 * e, 1.0 * e], [x - .1 * e, .02 + .68 * e, z], b2)]
    if not aberta: o += [bloco([1.2 * e, 1.75 * e, 1.05 * e], [x + .95 * e, .02 + .88 * e, z], b)]
    else:
        o += [bloco([1.2 * e, .8 * e, 1.05 * e], [x + .95 * e, .02 + .4 * e, z], b), *[bloco([w * e, h * e, d * e], [x + a * e, (.02 + .8 + h / 2) * e, z + q * e], c, tilt=[dict(atMs=0, value=t)]) for a, w, h, d, q, c, t in ((.42, .16, .7, .9, 0, b2, .06), (1.48, .16, .42, .9, 0, b2, -.1), (.95, 1.0, .5, .1, -.45, b2, .04), (.7, .3, .16, .3, .3, "#4A5056", .5), (1.2, .34, .14, .3, .35, "#4A5056", -.4))]]
        o += [cil(.4 * e, .1 * e, .4 * e, [x + .95 * e, .86 * e, z], "#FF7A22", glow=3), bola(.16 * e, [x + .95 * e, .98 * e, z], "#FFE2A8", glow=3.4), lz(0, x + .95 * e, 1.7 * e, z + .5, 10, 4, "#FF6A2A")]
    o += [cil(.09 * e, 1.7 * e, .11 * e, [x + .3 * e, 2.1 * e, z - .2], ("#D9DED6")), *[cil(.1 * e, .2 * e, .11 * e, [x + .3 * e, (1.6 + i * .42) * e, z - .2], VM) for i in range(4)]]
    if luzes: o += [bloco([.16 * e, .1 * e, .02], [x + (-2.6 + i * .36) * e, .5 * e, z + .51 * e], "#FFD27A", glow=1.2) for i in range(8)]
    return o
def cacos(x, y, z, a, n=14, sem=5, forca=1.0):
    r = random.Random(sem); o = []
    for i in range(n):
        an = r.uniform(.25, math.pi - .25); d = r.uniform(.8, 2.0) * forca; s = r.uniform(.07, .16)
        o += [dict(q, fromMs=k(a)) for q in anda([bloco([s, s, s], [x, y, z], ("#2B2F33", "#4A5056", "#FF8A2A")[i % 3], **({"glow": 1.6} if i % 3 == 2 else {}))], (a, 0, 0, 0), (a + .55, round(d * math.cos(an), 2), round(d * math.sin(an) * 1.1, 2), round(r.uniform(0, .9), 2)), (a + 1.6, round(d * 1.7 * math.cos(an), 2), round(-y + .1, 2), round(r.uniform(.3, 1.4), 2)))]
    return o
def roda_gigante(x=0, z=0, e=1.0, gira=None):
    """a roda amarela de Pripyat"""
    A = "#F2B818"; cy = 1.75 * e; o = [bloco([.09 * e, 2.0 * e, .09 * e], [x + d * .55 * e, .95 * e, z - .12], "#8A9196", tilt=[dict(atMs=0, value=d * .3)]) for d in (-1, 1)] + [disco(.14 * e, .2 * e, [x, cy, z], VM)]
    for i in range(12):
        t = i * math.tau / 12; cx, sy = 1.35 * e * math.cos(t), 1.35 * e * math.sin(t); L = 2 * 1.35 * e * math.sin(math.pi / 12)
        m = t + math.pi / 12
        o.append(bloco([.05 * e, L * 1.03, .05 * e], [round(x + 1.3 * e * math.cos(m), 3), round(cy + 1.3 * e * math.sin(m), 3), z], "#C9CCD2", tilt=[dict(atMs=0, value=round(m, 3))]))
        if i < 6: o.append(bloco([.03 * e, 2.7 * e, .03 * e], [x, cy, z], "#B4B9BE", tilt=[dict(atMs=0, value=round(t, 3))]))
        o += [cil(.13 * e, .16 * e, .1 * e, [round(x + cx, 3), round(cy + sy - .06 * e, 3), z + .06], A), cil(.03 * e, .07 * e, .17 * e, [round(x + cx, 3), round(cy + sy + .12 * e, 3), z + .06], A)]
    return o
def onibus(x, z, e=1.0, cor="#D9A441", *ch):
    o = [bloco([1.5 * e, .5 * e, .5 * e], [x, .42 * e, z], cor), bloco([1.5 * e, .07 * e, .52 * e], [x, .7 * e, z], CREME), bloco([1.52 * e, .07 * e, .515 * e], [x, .3 * e, z], VM), *[bloco([.22 * e, .2 * e, .02], [x + (-.56 + i * .28) * e, .52 * e, z + .255 * e], "#BFE0EE", glow=.4) for i in range(5)]]
    o += [disco(.13 * e, .06, [x + d * e, .15 * e, z + .25 * e], PRETO) for d in (-.45, .45)]
    return anda(o, *ch) if ch else o
def medidor(x=0, y=1.3, z=0, e=1.0, agulha=((0, 0),), maximo="3,6"):
    """mostrador de radiação; agulha de 0 a 1"""
    o = [bloco([2.5 * e, 1.8 * e, .3], [x, y, z - .1], "#5E6B4A"), bloco([2.2 * e, 1.3 * e, .04], [x, y + .12 * e, z + .07], "#F4EFDC")]
    for i in range(11):
        t = math.pi * (1 - i / 10) * .8 + math.pi * .1; o.append(bloco([.03 * e, (.16 if i % 5 else .24) * e, .02], [round(x + .86 * e * math.cos(t), 3), round(y - .36 * e + .86 * e * math.sin(t), 3), z + .1], VM if i > 8 else PRETO, tilt=[dict(atMs=0, value=round(t - P2, 3))]))
    # a agulha gira em volta do pé: dois pontos da haste andam juntos
    for f in [.12 + .07 * q for q in range(12)]:
        o.append(bola(.026 * e, [x, y - .36 * e, z + .13], VM, glow=.6)); o[-1]["moves"] = [dict(atMs=k(a), position=[round(x + .8 * e * f * math.cos(math.pi * (.9 - .8 * v)), 3), round(y - .36 * e + .8 * e * f * math.sin(math.pi * (.9 - .8 * v)), 3), z + .13]) for a, v in agulha]
    return o + [disco(.09 * e, .08, [x, y - .36 * e, z + .12], PRETO), CARTAZ(maximo, x + .82 * e, y - .39 * e, z + .12, .42 * e, .24 * e, 110, VM), bloco([.2 * e, .2 * e, .2], [x - .9 * e, y - .7 * e, z + .06], "#C9A24B"), bola(.07 * e, [x + .9 * e, y - .7 * e, z + .1], "#FF3B30", glow=1.6)]
def elefante(x=0, y=.3, z=0, e=1.0):
    c, c2 = "#8E959E", "#7A818A"; o = [bola(.5 * e, [x, y + .8 * e, z], c), bola(.42 * e, [x - .3 * e, y + .78 * e, z], c), bola(.32 * e, [x + .55 * e, y + 1.05 * e, z], c)]
    o += [cil(.12 * e, .5 * e, .13 * e, [x + a * e, y + .25 * e, z + b * e], c2) for a in (-.42, .28) for b in (-.22, .22)] + [cil(.24 * e, .05 * e, .24 * e, [x + .42 * e, y + 1.08 * e, z + b * e], "#A7ADB6", tilt=[dict(atMs=0, value=P2)], rotationY=s * .6 + P2) for b, s in ((.3, 1), (-.3, -1))]
    o += [bola((.13 - i * .012) * e, [x + (.8 + .05 * math.sin(i)) * e, y + (.98 - i * .13) * e, z], c) for i in range(6)] + [bola(.035 * e, [x + .72 * e, y + 1.14 * e, z + .2 * e], PRETO), cil(.02 * e, .24 * e, .04 * e, [x + .84 * e, y + .72 * e, z + .16 * e], "#F4EFDC", tilt=[dict(atMs=0, value=.9)])]
    return o
def sapato(x=0, y=.1, z=0, e=1.0, brilha=None):
    c, sola = "#7A4528", "#20140C"; w = .2 * e
    o = [bloco([.8 * e, .08 * e, .4 * e], [x, y + .04 * e, z], sola), *[cil(w, .08 * e, w, [x + d * .4 * e, y + .04 * e, z], sola) for d in (-1, 1)]]
    o += [cil(.17 * e, .17 * e, .19 * e, [x + .4 * e, y + .165 * e, z], c), bloco([.42 * e, .2 * e, .36 * e], [x + .19 * e, y + .18 * e, z], c), bloco([.3 * e, .16 * e, .34 * e], [x + .06 * e, y + .3 * e, z], c, tilt=[dict(atMs=0, value=-.45)]), bloco([.4 * e, .42 * e, .36 * e], [x - .2 * e, y + .29 * e, z], c), cil(.17 * e, .42 * e, .19 * e, [x - .4 * e, y + .29 * e, z], c)]
    o += [bloco([.38 * e, .05 * e, .37 * e], [x - .2 * e, y + .51 * e, z], "#4A2814"), cil(.18 * e, .05 * e, .18 * e, [x - .4 * e, y + .51 * e, z], "#4A2814"), bloco([.34 * e, .02 * e, .22 * e], [x - .24 * e, y + .54 * e, z], "#120B07")] + [bloco([.035 * e, .03 * e, .3 * e], [x + (.02 + i * .08) * e, y + (.42 - i * .05) * e, z], CREME, tilt=[dict(atMs=0, value=-.45)]) for i in range(4)]
    if brilha is not None:
        r = random.Random(3); o += [bola(.028 * e, [round(x + r.uniform(-.5, .5) * e, 3), round(y + r.uniform(0, .09) * e, 3), z + .22 * e], "#B8FF5A", glow=3.2, fromMs=k(brilha + i * .08)) for i in range(16)]
    return o
def portal(x=0, z=0, e=1.0, alarme=None):
    """detector de radiação na porta da usina"""
    o = [bloco([.22 * e, 2.1 * e, .5 * e], [x + d * .7 * e, 1.07 * e, z], "#D9DED6") for d in (-1, 1)] + [bloco([1.65 * e, .28 * e, .5 * e], [x, 2.22 * e, z], "#B9C3BC")] + [bola(.05 * e, [x + d * .7 * e, (.5 + i * .4) * e, z + .27 * e], "#7BE08F", glow=1.6, **({"untilMs": k(alarme)} if alarme is not None else {})) for d in (-1, 1) for i in range(4)]
    if alarme is not None: o += [bola(.06 * e, [x + d * .7 * e, (.5 + i * .4) * e, z + .28 * e], "#FF2A1E", glow=3.2, fromMs=k(alarme)) for d in (-1, 1) for i in range(4)] + [bola(.13 * e, [x, 2.45 * e, z], "#FF2A1E", glow=3.4, fromMs=k(alarme)), lz(0, x, 2.0, z + 1.2, 9, 4.5, "#FF3B30", fromMs=k(alarme))]
    return o
def gaveta(abre=None, fecha=None, rotulo="1983", papel="DEFEITO"):
    """arquivo de aço com a gaveta que guarda (ou engaveta) o aviso"""
    m, m2 = "#6B7888", "#8392A3"; o = [bloco([1.9, 2.3, 1.0], [0, 1.17, -.5], m)] + [bloco([1.7, .62, .05], [0, y, .02], m2) for y in (1.9, .45)] + [bloco([.4, .06, .06], [0, y, .08], "#D9DED6") for y in (1.9, .45)]
    g = [bloco([1.7, .62, .05], [0, 1.18, .04], "#9AA9BA"), bloco([.4, .06, .06], [0, 1.02, .1], "#D9DED6"), bloco([1.6, .04, .9], [0, .9, -.42], "#4A5563"), *[bloco([.04, .4, .9], [d * .8, 1.08, -.42], "#4A5563") for d in (-1, 1)], CARTAZ(rotulo, 0, 1.3, .08, .8, .26, 130, "#26332E"), *[bloco([1.4, .5, .03], [0, 1.2, -.7 + i * .16], ("#D9C08A", "#C9A96A")[i % 2]) for i in range(4)], bloco([1.3, .62, .02], [0, 1.36, -.18], "#F6F1E2"), CARTAZ(papel, 0, 1.55, -.155, 1.1, .26, 120, VM)]
    ch = [(abre, 0, 0, 0), (abre + 1.1, 0, 0, .95)] if abre is not None else [(0, 0, 0, .95)]
    if fecha is not None: ch += [(fecha, 0, 0, .95), (fecha + .7, 0, 0, 0)]
    return o + anda(g, *ch)
def turbina(x=0, z=0, e=1.0, voltas=((0, 0),)):
    """rotor da turbina visto de frente; voltas = (segundo, radianos)"""
    o = [disco(1.05 * e, .3 * e, [x, 1.25 * e, z - .3], "#5E6B73"), disco(.95 * e, .32 * e, [x, 1.25 * e, z - .29], "#1E252B"), bloco([2.3 * e, .3 * e, .8 * e], [x, .17 * e, z - .3], "#8E9A94")]
    for i in range(6): o.append(bloco([.13 * e, 1.75 * e, .05], [x, 1.25 * e, z - .08], "#C9D3D8", tilt=[dict(atMs=k(a), value=round(v + i * math.pi / 6, 3)) for a, v in voltas]))
    return o + [disco(.2 * e, .16, [x, 1.25 * e, z - .02], "#E9B949")]
def bomba(x, z, e=1.0, on=True): return [cil(.24 * e, .7 * e, .28 * e, [x, .37 * e, z], "#3F7FA8"), cil(.16 * e, .3 * e, .18 * e, [x, .87 * e, z], "#E9B949"), deitado(.09 * e, .7 * e, [x + .4 * e, .28 * e, z], "#6E767B"), bola(.05 * e, [x, .5 * e, z + .28 * e], "#7BE08F" if on else "#FF6A4A", glow=2)]
def gotas(p, a, b, n=7, passo=.5, cor="#5EC4FF", r=.055):
    """gotas correndo por um caminho de pontos entre os segundos a e b"""
    o = []; L = [math.dist(p[i], p[i + 1]) for i in range(len(p) - 1)]; tot = sum(L)
    for j in range(n):
        t0 = a + j * passo
        if t0 >= b: break
        mvs = [(t0, p[0])]; ac = 0
        for i, l in enumerate(L): ac += l; mvs.append((t0 + ac / tot * 2.4, p[i + 1]))
        o.append(bola(r, list(p[0]), cor, glow=1.2, moves=[dict(atMs=k(t), position=list(q)) for t, q in mvs], fromMs=k(t0), untilMs=k(min(b, t0 + 2.4))))
    return o
