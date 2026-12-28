"""Peças 3D próprias e atalhos de torre-eiffel-vendida. Torre, caixa mágica, cofre e prisão são maquetes simplificadas."""
import random
from kit import *
VM, PRETO, CREME = "#B8322B", "#17181C", "#E9E4D4"
MARM, FERRO, FERRO2, VERDEN = "#E6E0D2", "#8A6242", "#6E4C33", "#4E9A62"
P2 = math.pi / 2
DIA = dict(key="#FFE2B0", rim="#8FC4F0", background="#13202C", ambient=.85, angle=.85, beam=.05, focus=[0, .9, 0])
SALA = dict(key="#FFC98A", rim="#8FA6E0", background="#0F0B0A", ambient=.6, angle=.75, beam=.08, focus=[0, .8, 0])
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .7, 0])
F31 = dict(fov=31, blur=1.1)
PAR, VIE, NYC, CHI, TEX = [2.35, 48.86], [16.37, 48.21], [-74.0, 40.7], [-87.6, 41.9], [-99.0, 31.4]
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
def deitado(r, l, pos, cor, **x): return cil(r, l, r, pos, cor, tilt=[dict(atMs=0, value=P2)], **x)
def disco(r, esp, pos, cor, **x): return cil(r, esp, r, pos, cor, tilt=[dict(atMs=0, value=P2)], rotationY=P2, **x)
def risco(x, y, z, l=.7, **a): return [bloco([.09, l, .04], [x, y, z], "#FF2216", glow=.8, tilt=[dict(atMs=0, value=v)], **a) for v in (.78, -.78)]

def torre(x=0, z=0, e=1.0, y=.02, **a):
    """torre de ferro: quatro pés, três andares e a agulha (altura ~3,1 x e)"""
    o = []
    def w(t): return (.62 * (1 - t) ** 2.1 + .035) * e
    n = 9
    for i in range(n):  # pés separados até o 2º andar
        t = i / 24; h = 3.0 * e / 24; L = w(t)
        for dx in (-1, 1):
            for dz in (-1, 1): o.append(bloco([.2 * e * (1 - t), h * 1.08, .2 * e * (1 - t)], [round(x + dx * L, 3), round(y + h * (i + .5), 3), round(z + dz * L, 3)], (FERRO, FERRO2)[i % 2]))
    for i in range(n, 24):
        t = i / 24; h = 3.0 * e / 24; L = w(t) * 2 + .05 * e
        o.append(bloco([round(L, 3), h * .55, round(L, 3)], [x, round(y + h * (i + .5), 3), z], (FERRO, FERRO2)[i % 2])); o.append(bloco([round(L * .72, 3), h * 1.02, round(L * .72, 3)], [x, round(y + h * (i + .5), 3), z], FERRO2))
    for yy, L in ((.62, .98), (1.14, .6), (2.6, .2)): o.append(bloco([L * e, .07 * e, L * e], [x, y + yy * e, z], "#B98A5E"))
    for s in (-1, 1): o += [bloco([.5 * e, .035 * e, .03 * e], [x, y + .5 * e, z + s * .47 * e], FERRO), bloco([.3 * e, .035 * e, .03 * e], [x, y + .45 * e, z + s * .5 * e], FERRO)]
    o += [cil(.008 * e, .34 * e, .02 * e, [x, y + 3.16 * e, z], "#B98A5E")]
    return [dict(i, **a) for i in o]
def corpo(x, z, cor="#2A2D36", pele=3, e=1.5, y=.02, chapeu="cartola", gravata=VM, bigode=False, **a):
    """pessoa dos anos 1920: terno, camisa, gravata e chapéu"""
    o = pessoa(x, z, cor, pele, e, y) + [bloco([.09 * e, .2 * e, .04 * e], [x, y + .45 * e, z + .1 * e], "#F2EFE8"), bloco([.03 * e, .17 * e, .045 * e], [x, y + .44 * e, z + .105 * e], gravata)]
    o += [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
    if bigode: o.append(bloco([.09 * e, .018 * e, .03 * e], [x, y + .625 * e, z + .105 * e], "#3A2A1C"))
    if chapeu == "cartola": o += [cil(.09 * e, .17 * e, .085 * e, [x, y + .84 * e, z], PRETO), cil(.15 * e, .015 * e, .15 * e, [x, y + .755 * e, z], PRETO), cil(.092 * e, .03 * e, .092 * e, [x, y + .775 * e, z], gravata)]
    elif chapeu == "feltro": o += [cil(.07 * e, .1 * e, .095 * e, [x, y + .8 * e, z], cor), cil(.16 * e, .015 * e, .16 * e, [x, y + .755 * e, z], cor), cil(.097 * e, .025 * e, .098 * e, [x, y + .775 * e, z], CREME)]
    elif chapeu == "texas": o += [cil(.075 * e, .13 * e, .1 * e, [x, y + .82 * e, z], "#C9A368"), cil(.21 * e, .018 * e, .21 * e, [x, y + .755 * e, z], "#C9A368")]
    elif chapeu == "coco": o += [bola(.1 * e, [x, y + .77 * e, z], cor), cil(.14 * e, .015 * e, .14 * e, [x, y + .755 * e, z], cor)]
    elif chapeu == "policia": o += [cil(.12 * e, .07 * e, .1 * e, [x, y + .79 * e, z], "#22345C"), bloco([.14 * e, .012 * e, .08 * e], [x, y + .76 * e, z + .1 * e], PRETO), bola(.02 * e, [x, y + .8 * e, z + .11 * e], OURO, glow=.6)]
    elif chapeu == "cabelo": o += [bola(.118 * e, [x, y + .69 * e, z - .025 * e], "#3A2A1C")]
    return [dict(i, **a) for i in o]
def conde(x, z, e=1.5, **a): return corpo(x, z, "#23262F", 3, e, chapeu="cartola", gravata=VM, **a)
def peixe_homem(x, z, e=1.6, a=None):
    """André Poisson com cabeça de peixe (poisson = peixe)"""
    return [bloco([.09 * e, .2 * e, .04 * e], [x, .02 + .45 * e, z + .1 * e], "#F2EFE8"), bloco([.03 * e, .17 * e, .045 * e], [x, .02 + .44 * e, z + .105 * e], "#2F6FA8"), cil(.075 * e, .56 * e, .19 * e, [x, .02 + .28 * e, z], "#6B5A3E"),
            modelo("lp.fish", [x, .02 + .56 * e, z], .42 * e, P2)]
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def salao(papel="#6E2F2B", cortina="#8E3A32"):
    """salão de hotel de luxo: parede, molduras, cortinas e lustre"""
    o = [bloco([6.6, 3.0, .1], [0, 1.5, -1.5], papel), bloco([6.6, .16, .16], [0, .1, -1.42], "#D9BE84"), bloco([6.6, .1, .16], [0, 2.86, -1.42], "#D9BE84")]
    o += [bloco([1.0, 1.9, .04], [x, 1.45, -1.43], "#2B4A6B", glow=.25) for x in (-1.75, 1.75)] + [bloco([.3, 2.15, .12], [x, 1.5, -1.38], cortina) for x in (-2.35, -1.15, 1.15, 2.35)] + [bloco([.7, .95, .05], [0, 1.75, -1.42], OURO), bloco([.58, .82, .06], [0, 1.75, -1.41], "#3A4A3A")]
    o += [cil(.015, .5, .015, [0, 2.75, -.3], OURO), cil(.34, .05, .24, [0, 2.5, -.3], OURO)] + [bola(.05, [round(.32 * math.cos(i * math.tau / 8), 2), 2.58, round(-.3 + .32 * math.sin(i * math.tau / 8), 2)], "#FFE2A8", glow=3) for i in range(8)]
    return o + [lz(0, 0, 2.3, .2, 5, 5, "#FFD9A0")]
def nota(x, y, z, cor=VERDEN, e=1.0, **a): return [dict(i, **a) for i in (bloco([.52 * e, .012, .24 * e], [x, y, z], cor), bloco([.44 * e, .013, .17 * e], [x, y + .002, z], "#8CC79A"), cil(.055 * e, .014, .055 * e, [x, y + .004, z], "#2F6B44"))]
def nota_pe(x, y, z, e=1.0, cor=VERDEN, **a): return [dict(i, **a) for i in (bloco([.52 * e, .24 * e, .014], [x, y, z], cor), bloco([.44 * e, .17 * e, .016], [x, y, z], "#8CC79A"), disco(.055 * e, .018, [x, y, z], "#2F6B44"))]
def maco(x, y, z, n=4, e=1.0): return [p for i in range(n) for p in (bloco([.5 * e, .07 * e, .24 * e], [x, y + i * .075 * e, z], (VERDEN, "#5DAA72")[i % 2]), bloco([.1 * e, .072 * e, .245 * e], [x, y + i * .075 * e, z], CREME))]
def caixa(x=0, y=.6, z=0, e=1.0, entra=None, sai=None, aberta=False):
    """a caixa mágica: madeira, rolos e mostradores de latão; entra = segundo em que a nota entra; sai = em que saem duas"""
    m = "#7A4526"; LAT = "#D9AE4E"
    o = [bloco([1.5 * e, .8 * e, .85 * e], [x, y + .4 * e, z], m), bloco([1.6 * e, .07 * e, .95 * e], [x, y + .04 * e, z], "#5A3018")]
    if not aberta: o.append(bloco([1.6 * e, .07 * e, .95 * e], [x, y + .82 * e, z], "#93562F"))
    o += [disco(.13 * e, .04, [x + d * e, y + .55 * e, z + .44 * e], LAT) for d in (-.45, 0, .45)] + [disco(.1 * e, .05, [x + d * e, y + .55 * e, z + .445 * e], "#F4EFE6") for d in (-.45, 0, .45)] + [bloco([.015 * e, .09 * e, .01], [x + d * e, y + .57 * e, z + .475 * e], PRETO) for d in (-.45, 0, .45)]
    o += [deitado(.055 * e, 1.2 * e, [x, y + .24 * e, z + .47 * e], LAT), deitado(.055 * e, 1.2 * e, [x, y + .12 * e, z + .47 * e], LAT), cil(.02 * e, .3 * e, .02 * e, [x + .86 * e, y + .5 * e, z], LAT), bola(.05 * e, [x + .86 * e, y + .67 * e, z], VM), bloco([.16 * e, .04, .04], [x + .8 * e, y + .36 * e, z], LAT)]
    if entra is not None: o += [dict(i, untilMs=k(entra + 1.6)) for i in anda(nota(x, y + .18 * e, z + .5 * e, e=e), (entra, 0, .0, .95 * e), (entra + 1.5, 0, 0, -.1))]
    if sai is not None:
        for j, d in enumerate((-.32, .32)): o += [dict(i, fromMs=k(sai + j * .35)) for i in anda(nota(x + d * e, y + .06, z + .4 * e, e=e), (sai + j * .35, 0, .1, 0), (sai + .9 + j * .35, d * .5, .0, .62 * e))]
    return o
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
def jornal(x, y, z, e=1.0, foto=True, **a):
    o = [bloco([.62 * e, .8 * e, .02], [x, y, z], "#EFE8D6"), bloco([.52 * e, .08 * e, .01], [x, y + .3 * e, z + .014], PRETO), bloco([.52 * e, .012 * e, .01], [x, y + .23 * e, z + .014], PRETO)]
    if foto: o.append(bloco([.3 * e, .24 * e, .01], [x - .11 * e, y + .06 * e, z + .014], "#8A8478"))
    o += [bloco([.17 * e, .014 * e, .01], [x + .17 * e, y + (.16 - i * .045) * e, z + .014], "#6A655A") for i in range(5)] + [bloco([.23 * e, .014 * e, .01], [x + d * e, y + (-.12 - i * .045) * e, z + .014], "#6A655A") for i in range(6) for d in (-.13, .13)]
    return [dict(i, **a) for i in o]
def telefone(x, y, z, e=1.0): return [cil(.13 * e, .06 * e, .16 * e, [x, y + .03 * e, z], PRETO), cil(.025 * e, .5 * e, .03 * e, [x, y + .3 * e, z], PRETO), cil(.11 * e, .12 * e, .04 * e, [x, y + .62 * e, z + .03], "#C9A24B"), cil(.05 * e, .22 * e, .035 * e, [x + .16 * e, y + .38 * e, z], "#26282E"), bloco([.14 * e, .02 * e, .02 * e], [x + .08 * e, y + .46 * e, z], "#C9A24B")]
def cofre(x, z, e=1.0, abre=None):
    o = [bloco([1.3 * e, 1.4 * e, .9 * e], [x, .02 + .7 * e, z], "#4A5563"), bloco([1.1 * e, 1.2 * e, .02], [x, .02 + .7 * e, z + .455 * e], "#20262E")]
    porta = [bloco([1.12 * e, 1.22 * e, .1 * e], [x, .02 + .7 * e, z + .5 * e], "#6B7888"), disco(.22 * e, .06, [x + .1 * e, .02 + .75 * e, z + .57 * e], "#D9AE4E"), disco(.15 * e, .08, [x + .1 * e, .02 + .75 * e, z + .57 * e], "#2B323C"), *[bloco([.42 * e, .035 * e, .03], [x + .1 * e, .02 + .75 * e, z + .62 * e], "#E2C27A", tilt=[dict(atMs=0, value=v)]) for v in (0, P2)], bloco([.05 * e, .3 * e, .06], [x - .4 * e, .02 + .7 * e, z + .57 * e], "#D9AE4E")]
    return o + (anda(porta, (abre, 0, 0, 0), (abre + 1.4, 1.15 * e, 0, .1)) if abre is not None else porta)
def prisao(x=0, z=-.9, andares=5, cols=5, e=1.0, vazia=(4, 2)):
    """fachada da prisão, com janelas e grades; vazia = janela por onde ele sai"""
    H = .62; W = .82; o = [bloco([cols * W + .4, andares * H + .5, .7], [x, .02 + (andares * H + .5) / 2, z], "#9A8F82"), bloco([cols * W + .6, .14, .8], [x, andares * H + .55, z], "#C9BBA0")]
    for l in range(andares):
        o.append(bloco([cols * W + .42, .04, .72], [x, .3 + l * H - .06, z], "#B8AC98"))
        for c in range(cols):
            px, py = round(x + (c - (cols - 1) / 2) * W, 2), round(.3 + l * H + .25, 2); esc = (l, c) == vazia
            o += [bloco([.42, .42, .03], [px, py, z + .355], "#0E1218" if esc else "#5E7E9E", **({} if esc else {"glow": .35}))]
            if not esc: o += [bloco([.02, .42, .02], [px + d, py, z + .38], "#2B323C") for d in (-.1, 0, .1)]
    return o
def bonecos_rua(z=1.6, n=9, y=.02, e=.8):
    cs = ("#D3342B", "#4C8FD6", "#F3EEE2", "#3FA35B", "#F2C230", "#8E6F45"); return [p for i in range(n) for p in corpo(round(-2.6 + i * 5.2 / (n - 1), 2), z + (.18 if i % 2 else 0), cs[i % 6], i, e, y, ("coco", "feltro", "cabelo")[i % 3])]
def armarios(x=0, z=-.6, cols=6, lin=3, aberto=(1, 3)):
    o = [bloco([cols * .72 + .1, lin * .78 + .1, .5], [x, .02 + lin * .39 + .05, z - .02], "#26323E")]
    for l in range(lin):
        for c in range(cols):
            px, py = round(x + (c - (cols - 1) / 2) * .72, 2), round(.1 + l * .78 + .37, 2); a = (l, c) == aberto
            if a: o += [bloco([.62, .68, .02], [px, py, z + .24], "#0D1117"), bloco([.04, .68, .5], [px - .33, py, z + .48], "#4E8AA0")]
            else: o += [bloco([.66, .72, .04], [px, py, z + .25], ("#3F7085", "#4E8AA0")[(l + c) % 2]), disco(.035, .04, [px + .2, py, z + .28], "#D9AE4E"), *[bloco([.3, .02, .02], [px, py + .2 + i * .06, z + .275], "#26323E") for i in range(2)]]
    return o
def chave(x, y, z, e=1.0, **a): return [dict(i, **a) for i in [bloco([.5 * e, .05 * e, .03], [x, y, z], OURO, glow=.7), bloco([.05 * e, .14 * e, .03], [x + .22 * e, y - .07 * e, z], OURO, glow=.7), bloco([.05 * e, .1 * e, .03], [x + .12 * e, y - .05 * e, z], OURO, glow=.7), disco(.13 * e, .035, [x - .3 * e, y, z], OURO, glow=.7), disco(.06 * e, .05, [x - .3 * e, y, z], PRETO)]]
def mala(x, y, z, e=1.0, dentro="roupa"):
    o = [bloco([1.3 * e, .3 * e, .85 * e], [x, y + .15 * e, z], "#7A4526"), bloco([1.2 * e, .02, .75 * e], [x, y + .305 * e, z], "#E0CFA8"), bloco([1.3 * e, .85 * e, .08 * e], [x, y + .72 * e, z - .43 * e], "#7A4526"), bloco([1.18 * e, .73 * e, .02], [x, y + .72 * e, z - .38 * e], "#E0CFA8"), *[bloco([.08 * e, .32 * e, .02], [x + d * e, y + .15 * e, z + .43 * e], OURO) for d in (-.4, .4)]]
    if dentro == "roupa": o += [bloco([.36 * e, .1 * e, .3 * e], [x + (-.4 + i % 3 * .4) * e, y + (.36 + (i // 3) * .1) * e, z + (-.16 + (i // 3) * .3) * e], c) for i, c in enumerate((BR, "#4C8FD6", "#D3342B", "#6B5A3E", BR, "#3FA35B"))]
    if dentro == "notas": o += [p for i in range(3) for j in range(2) for p in maco(x + (-.4 + i * .4) * e, y + .34 * e, z + (-.18 + j * .32) * e, 2, .68 * e)]
    return o
def fumaca(x, y, z, a, b, n=10, sem=2):
    r = random.Random(sem); return [bola(round(r.uniform(.12, .26), 2), [x, y, z], "#B9B4AC", fromMs=k(a), untilMs=k(b), moves=[dict(atMs=k(a), position=[x, y, z]), dict(atMs=k(b), position=[round(x + r.uniform(-.9, .9), 2), round(y + r.uniform(.2, 1.4), 2), round(z + r.uniform(-.3, .4), 2)])]) for _ in range(n)]
def lata(x, z, cor=FERRO, e=1.0): return [cil(.17 * e, .34 * e, .17 * e, [x, .02 + .17 * e, z], "#C9CCD2"), cil(.15 * e, .02, .15 * e, [x, .03 + .34 * e, z], cor), cil(.174 * e, .16 * e, .174 * e, [x, .02 + .16 * e, z], cor)]
