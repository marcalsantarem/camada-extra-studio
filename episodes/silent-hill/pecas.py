"""Peças 3D de silent-hill. Maquetes simplificadas, fora de escala."""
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
def gaveta(abre=None, fecha=None, rotulo="1983", papel="DEFEITO"):
    """arquivo de aço com a gaveta que guarda (ou engaveta) o aviso"""
    m, m2 = "#6B7888", "#8392A3"; o = [bloco([1.9, 2.3, 1.0], [0, 1.17, -.5], m)] + [bloco([1.7, .62, .05], [0, y, .02], m2) for y in (1.9, .45)] + [bloco([.4, .06, .06], [0, y, .08], "#D9DED6") for y in (1.9, .45)]
    g = [bloco([1.7, .62, .05], [0, 1.18, .04], "#9AA9BA"), bloco([.4, .06, .06], [0, 1.02, .1], "#D9DED6"), bloco([1.6, .04, .9], [0, .9, -.42], "#4A5563"), *[bloco([.04, .4, .9], [d * .8, 1.08, -.42], "#4A5563") for d in (-1, 1)], CARTAZ(rotulo, 0, 1.3, .08, .8, .26, 130, "#26332E"), *[bloco([1.4, .5, .03], [0, 1.2, -.7 + i * .16], ("#D9C08A", "#C9A96A")[i % 2]) for i in range(4)], bloco([1.3, .62, .02], [0, 1.36, -.18], "#F6F1E2"), CARTAZ(papel, 0, 1.55, -.155, 1.1, .26, 120, VM)]
    ch = [(abre, 0, 0, 0), (abre + 1.1, 0, 0, .95)] if abre is not None else [(0, 0, 0, .95)]
    if fecha is not None: ch += [(fecha, 0, 0, .95), (fecha + .7, 0, 0, 0)]
    return o + anda(g, *ch)

NEVOA = dict(key="#E9E4F2", rim="#C9C2D8", background="#77717F", ambient=1.15, angle=.9, beam=.02, focus=[0, .9, 0])
BREU = dict(key="#D8E2F4", rim="#5E6E96", background="#07080C", ambient=.5, angle=.6, beam=.12, focus=[0, .8, 0])
RUA = "#6B6870"
def tv(x=0, y=.6, z=0, e=1.0, cor="#7FC8E8", liga=None, **a):
    """televisor de tubo"""
    o = [bloco([1.3 * e, 1.0 * e, .8 * e], [x, y + .5 * e, z], "#3A3230"), bloco([.95 * e, .74 * e, .04], [x - .1 * e, y + .53 * e, z + .41 * e], "#12161C"), *[bola(.045 * e, [x + .52 * e, y + (.7 - i * .16) * e, z + .41 * e], "#C9A24B") for i in range(3)]]
    return o + [bloco([.9 * e, .68 * e, .05], [x - .1 * e, y + .53 * e, z + .42 * e], cor, glow=.9, **({"fromMs": k(liga)} if liga is not None else {}), **a)]
def pc(x, z, y=0, e=1.0, liga=None, cor="#8FE3D0"):
    """mesa com computador de 1998; liga = segundo em que a tela acende"""
    o = [*[dict(p, position=[p["position"][0], p["position"][1] + y, p["position"][2]]) for p in mesa(x, z, 1.0 * e, .6 * e, .5 * e, "#8A7A66")], bloco([.5 * e, .42 * e, .4 * e], [x, y + .76 * e, z - .05], "#CFC8B8"), bloco([.4 * e, .3 * e, .02], [x, y + .78 * e, z + .16 * e], "#1A2024"), bloco([.46 * e, .03, .16 * e], [x, y + .55 * e, z + .22 * e], "#E2DCCB")]
    return o + ([bloco([.37 * e, .27 * e, .03], [x, y + .78 * e, z + .165 * e], cor, glow=1.0, fromMs=k(liga))] if liga is not None else [])
def piramide(x=0, z=0, e=1.0, y=.02, faca=True, **a):
    """o carrasco: avental e capacete em pirâmide"""
    o = [cil(.2 * e, 1.0 * e, .34 * e, [x, y + .5 * e, z], "#B9A78E"), cil(.23 * e, .5 * e, .2 * e, [x, y + 1.2 * e, z], "#A98668"), bloco([.3 * e, .5 * e, .05], [x, y + .4 * e, z + .3 * e], "#7A2A20")]
    o += [cil(.03 * e, .95 * e, .42 * e, [x, y + 1.72 * e, z + .1 * e], "#8E3A24", tilt=[dict(atMs=0, value=.12)]), cil(.43 * e, .1 * e, .4 * e, [x + .06 * e, y + 1.24 * e, z + .1 * e], "#5E2417", tilt=[dict(atMs=0, value=.12)])]
    for d in (-1, 1): o += [cil(.07 * e, .6 * e, .06 * e, [x + d * .32 * e, y + 1.08 * e, z + .05], "#A98668", tilt=[dict(atMs=0, value=d * .3)])]
    if faca: o += [bloco([.24 * e, 1.25 * e, .05], [x + .6 * e, y + .66 * e, z + .2], "#AEB4BA", tilt=[dict(atMs=0, value=.12)]), bloco([.07 * e, .34 * e, .07], [x + .52 * e, y + 1.42 * e, z + .2], "#3A2A1C", tilt=[dict(atMs=0, value=.12)])]
    return [dict(i, **a) for i in o]
def kart(x=0, z=0, e=1.0, *ch):
    o = [bloco([1.7 * e, .16 * e, .8 * e], [x, .26 * e, z], "#D3342B"), bloco([.5 * e, .22 * e, .7 * e], [x + .7 * e, .34 * e, z], "#F2C230"), bloco([.12 * e, .5 * e, .6 * e], [x - .55 * e, .55 * e, z], PRETO), cil(.02, .4 * e, .02, [x + .35 * e, .55 * e, z], "#C9CCD2", tilt=[dict(atMs=0, value=.5)])]
    o += [p for dx in (-.55, .6) for dz in (-.42, .42) for p in (disco(.2 * e, .16 * e, [x + dx * e, .2 * e, z + dz * e], PRETO), disco(.09 * e, .17 * e, [x + dx * e, .2 * e, z + dz * e], "#F4F0E4"))]
    o += piramide(x - .15 * e, z, .72 * e, .3 * e, faca=False)
    return anda(o, *ch) if ch else o
def fachada(x, z, w, h, cor, porta=True):
    """cenário de estúdio: só a frente, com escora de madeira atrás"""
    o = [bloco([w, h, .06], [x, .02 + h / 2, z], cor), bloco([w * 1.04, .1, .1], [x, .02 + h, z], "#E9E2D3")]
    o += [bloco([w * .2, h * .2, .03], [round(x + q * w, 2), .02 + h * f, z + .04], "#2B3240") for q in (-.28, .28) for f in (.42, .74)]
    if porta: o += [bloco([w * .2, h * .3, .03], [x, .02 + h * .15, z + .04], "#4A2E20")]
    return o + [bloco([.07, h * 1.05, .07], [x + d * w * .32, .02 + h * .48, z - .32], "#C79A5E", tilt=[dict(atMs=0, value=0)]) for d in (-1, 1)] + [bloco([w * .7, .07, .07], [x, .02 + h * .5, z - .32], "#C79A5E"), bloco([w * .7, .07, .07], [x, .02 + h * .85, z - .32], "#C79A5E")]
def sala_aula(criancas=True):
    v = criancas; o = [bloco([6.8, 3.0, .1], [0, 1.5, -1.5], "#F2D58A" if v else "#4A3428"), bloco([2.6, 1.2, .06], [0, 1.75, -1.42], "#2F5E48" if v else "#17201C")]
    for i, x in enumerate((-2.6, -1.9, 1.9, 2.6)): o += [bloco([.5, .62, .03], [x, 1.9, -1.42], ("#F08DB0", "#7FC8E8", "#A9D86E", "#FFB765")[i] if v else ("#5E3A34", "#3E4448", "#4A4A34", "#5A4430")[i])]
    for i, x in enumerate((-1.8, -.6, .6, 1.8)): o += mesa(x, .75, .8, .45, .36, "#E2A45E" if v else "#5A4232")
    if v:
        for i, x in enumerate((-2.1, -1.4, -.75, .8, 1.5, 2.15)): o += civil(x, 1.35 + .15 * (i % 2), ("#D3342B", "#4C8FD6", "#F2C230", "#3FA35B", "#F08DB0", "#8E5CFF")[i], .85, i)
    return o
def radio(x=0, y=.0, z=0, e=1.0, chia=None):
    o = [bloco([1.1 * e, 1.7 * e, .4 * e], [x, y + .85 * e, z], "#B0443A"), bloco([.9 * e, .3 * e, .04], [x, y + 1.4 * e, z + .21 * e], "#F4EFDC"), *[bloco([.86 * e, .035 * e, .03], [x, y + (.25 + i * .1) * e, z + .21 * e], "#2B1A18") for i in range(8)], bola(.11 * e, [x + .36 * e, y + 1.12 * e, z + .22 * e], OURO), cil(.02 * e, 1.1 * e, .02 * e, [x - .42 * e, y + 2.2 * e, z], "#D9DED6"), bloco([.03 * e, .26 * e, .03], [x + .1 * e, y + 1.4 * e, z + .24 * e], VM)]
    if chia is not None:
        a, b = chia; t, ch = a, [(a - .01, 0, 0, 0)]; j = 0
        while t < b: ch.append((t, (.05 if j % 2 else -.05), 0, 0)); t += .09; j += 1
        o = anda(o, *ch, (b, 0, 0, 0))
    return o

LOJA = dict(key="#FFE9C8", rim="#8FC4F0", background="#101820", ambient=.9, angle=.85, beam=.04, focus=[0, 1.1, 0])
def cacos_(x, y, z, a, n=12):
    r = random.Random(9); o = []
    for i in range(n):
        an = r.uniform(.2, 2.6); d = r.uniform(.5, 1.3); s_ = r.uniform(.05, .1)
        o += [dict(q, fromMs=k(a)) for q in anda([bloco([s_, s_, s_], [x, y, z], ("#C9CCD2", "#BFE0EE", "#FFD27A")[i % 3])], (a, 0, 0, 0), (a + .5, round(d * math.cos(an), 2), round(d * math.sin(an), 2), round(r.uniform(-.3, .5), 2)), (a + 1.2, round(1.3 * d * math.cos(an), 2), -y + .06, .3))]
    return o
def dict_y(o, h): return [dict(i, position=[i["position"][0], i["position"][1] + h, i["position"][2]]) for i in o]
giro_ = giro
