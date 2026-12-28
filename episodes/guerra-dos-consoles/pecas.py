"""Peças 3D próprias (aparelhos genéricos, sem logotipo) e atalhos de guerra-dos-consoles."""
from kit import *
CLARO = dict(ambient=.5, beam=.12, focus=[0, .5, 0], angle=.66)
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .5, 0])
ROXO = dict(key="#C8B4FF", rim="#5B7BE0", background="#0E0A18", ambient=.7, angle=.72)
AZ, VM, CINZ, PRETO, CREME, OSSO = "#2B4A6B", "#B8322B", "#A9ABB2", "#17181C", "#E9E4D4", "#D8D2C0"
SEGA, NIN, SON = "#2D6BD8", "#D3342B", "#8E96A8"
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
def pista(c, px, py, f, a, leg=None, giro=0, w=270, h=200, **z): return dict(x=px, y=py, giro=giro, emMs=c.r(a), conteudo=imp(c, f, w, h, leg, **z))
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def b3(w, x, cor, **a): return bloco(w, x, cor, **a)
def cart(x, y, z, e=1.0, cor=CINZ, rot="#E2542E", **a): return [dict(i, **a) for i in (bloco([.5 * e, .34 * e, .09 * e], [x, y + .17 * e, z], cor), bloco([.36 * e, .19 * e, .01], [x, y + .18 * e, z + .05 * e], rot))]
def disco(x, y, z, r=.2, **a): return [dict(i, **a) for i in (cil(r, .015, r, [x, y, z], "#C9D6E8"), cil(r * .28, .017, r * .28, [x, y + .002, z], "#5A6478"))]
def proto(x=0, y=.02, z=0, e=1.0, c=True, luzinha=True):
    o = [bloco([1.3 * e, .15 * e, 1.0 * e], [x, y + .08 * e, z], "#D9C67A"), bloco([1.34 * e, .17 * e, 1.03 * e], [x, y + .235 * e, z], CREME), bloco([.95 * e, .06 * e, .02], [x + .08 * e, y + .22 * e, z + .52 * e], "#5D5B52"), bloco([1.0 * e, .05 * e, .26 * e], [x + .05 * e, y + .34 * e, z - .3 * e], "#F2EEE2"), bloco([.3 * e, .012, .12 * e], [x + .35 * e, y + .325 * e, z + .1 * e], "#1C2740")]
    o += [bloco([.28 * e, .012, .03 * e], [x + .35 * e, y + .325 * e, z + (.2 + j * .05) * e], "#CDBE8A") for j in range(3)] + [cil(.09 * e, .03 * e, .09 * e, [x - .42 * e, y + .33 * e, z + .1 * e], OSSO), cil(.06 * e, .03 * e, .06 * e, [x - .18 * e, y + .33 * e, z + .1 * e], OSSO)]
    o += [bloco([.17 * e, .08 * e, .06], [x + d * e, y + .08 * e, z + .52 * e], PRETO) for d in (-.12, .2)]
    if luzinha: o.append(bola(.018 * e, [x - .48 * e, y + .22 * e, z + .53 * e], "#5BE06A", glow=4))
    return o + (cart(x + .05 * e, y + .34 * e, z - .3 * e, e) if c else [])
def psx(x=0, y=.02, z=0, e=1.0, **a):
    o = [bloco([1.3 * e, .2 * e, .95 * e], [x, y + .1 * e, z], CINZ), cil(.4 * e, .035 * e, .42 * e, [x, y + .215 * e, z - .06 * e], "#B6B8BF"), cil(.05 * e, .02 * e, .05 * e, [x, y + .235 * e, z - .06 * e], "#8F929B"), cil(.07 * e, .03 * e, .07 * e, [x - .5 * e, y + .21 * e, z + .32 * e], "#8F929B"), cil(.07 * e, .03 * e, .07 * e, [x + .5 * e, y + .21 * e, z + .32 * e], "#8F929B")] + [bloco([.3 * e, .07 * e, .03], [x + d * e, y + .08 * e, z + .48 * e], "#3A3C43") for d in (-.3, .3)]
    return [dict(i, **a) for i in o]
def saturno(x=0, y=.02, z=0, e=1.0, **a):
    o = [bloco([1.25 * e, .18 * e, 1.05 * e], [x, y + .09 * e, z], "#26272C"), cil(.42 * e, .05 * e, .46 * e, [x, y + .2 * e, z - .12 * e], "#33353B"), bloco([1.1 * e, .02, .03], [x, y + .185 * e, z + .4 * e], "#5B7BE0"), *[cil(.05 * e, .03 * e, .05 * e, [x + d * e, y + .2 * e, z + .38 * e], "#4A4D55") for d in (-.45, .45)]] + [bloco([.24 * e, .06 * e, .03], [x + d * e, y + .07 * e, z + .53 * e], "#0D0E11") for d in (-.25, .25)]
    return [dict(i, **a) for i in o]
def megad(x=0, y=.02, z=0, e=1.0, **a):
    o = [bloco([1.2 * e, .16 * e, .8 * e], [x, y + .08 * e, z], PRETO), cil(.36 * e, .04, .38 * e, [x, y + .18 * e, z - .05 * e], "#2A2C33"), bloco([.5 * e, .03, .06 * e], [x, y + .21 * e, z - .05 * e], "#0A0A0C"), bola(.02 * e, [x - .45 * e, y + .17 * e, z + .3 * e], "#FF4A3C", glow=4)] + cart(x, y + .2 * e, z - .05 * e, .75 * e, "#101114", "#3B7BE0")
    return [dict(i, **a) for i in o]
def snes(x=0, y=.02, z=0, e=1.0, c=True, **a):
    o = [bloco([1.05 * e, .22 * e, .95 * e], [x, y + .11 * e, z], "#C9C8CF"), bloco([.5 * e, .06 * e, .5 * e], [x, y + .24 * e, z - .1 * e], "#B4B2BE"), *[bloco([.1 * e, .05 * e, .22 * e], [x + d * e, y + .24 * e, z + .28 * e], "#7566B0") for d in (-.14, .14)]] + [bloco([.2 * e, .07 * e, .03], [x + d * e, y + .08 * e, z + .48 * e], "#55545E") for d in (-.22, .22)]
    return [dict(i, **a) for i in o + (cart(x, y + .26 * e, z - .1 * e, .85 * e, "#A7A6AE", "#C8402F") if c else [])]
def master(x=0, y=.02, z=0, e=1.0, **a):
    o = [bloco([1.2 * e, .16 * e, .62 * e], [x, y + .08 * e, z], PRETO), bloco([1.21 * e, .035 * e, .63 * e], [x, y + .09 * e, z], "#C8322B"), bloco([.46 * e, .05 * e, .22 * e], [x + .2 * e, y + .18 * e, z - .1 * e], "#26272C")] + cart(x + .2 * e, y + .2 * e, z - .1 * e, .7 * e, PRETO, "#F2F0E8")
    return [dict(i, **a) for i in o]
def nes(x=0, y=.02, z=0, e=1.0): return [bloco([1.0 * e, .16 * e, .8 * e], [x, y + .08 * e, z], "#8E8C8A"), bloco([1.0 * e, .16 * e, .8 * e], [x, y + .24 * e, z], "#D9D6D0"), bloco([.62 * e, .12 * e, .02], [x - .14 * e, y + .24 * e, z + .405 * e], "#3A3836"), bola(.018 * e, [x - .4 * e, y + .1 * e, z + .41 * e], "#FF4A3C", glow=4)]
def robo(x=0, y=.02, z=0, e=1.0):
    return [cil(.3 * e, .1 * e, .34 * e, [x, y + .05 * e, z], "#B8B4AC"), cil(.07 * e, .6 * e, .07 * e, [x, y + .4 * e, z], "#77736C"), bloco([.62 * e, .12 * e, .22 * e], [x, y + .5 * e, z], "#CFCBC2"), *[bloco([.08 * e, .1 * e, .36 * e], [x + d * e, y + .5 * e, z + .2 * e], "#77736C") for d in (-.27, .27)], bloco([.46 * e, .2 * e, .24 * e], [x, y + .82 * e, z], "#CFCBC2"), *[cil(.075 * e, .05, .075 * e, [x + d * e, y + .95 * e, z + .06 * e], "#26282E") for d in (-.12, .12)], *[bola(.05 * e, [x + d * e, y + .82 * e, z + .13 * e], "#FF6A4A", glow=2.2) for d in (-.12, .12)]]
def tv(x=0, y=.02, z=0, e=1.0, tela="#4FA7E8", **a): return [dict(i, **a) for i in (bloco([1.0 * e, .82 * e, .7 * e], [x, y + .41 * e, z], "#3A3230"), bloco([.8 * e, .6 * e, .02], [x - .04 * e, y + .43 * e, z + .355 * e], tela, glow=1.4), cil(.03 * e, .03, .03 * e, [x + .43 * e, y + .3 * e, z + .36 * e], "#C9B27A"))]
def mic(x, z, h=.95): return [cil(.02, h, .02, [x, .02 + h / 2, z], "#8A8F99"), cil(.16, .03, .18, [x, .035, z], "#3B3F48"), bola(.06, [x, h + .06, z + .02], "#22252B")]
def palco(w=5.6, d=2.0, z=-.4, cor="#1B2333"): return [bloco([w, .16, d], [0, .1, z], cor), bloco([w, .02, .05], [0, .19, z + d / 2], "#7FA6FF", glow=1.4)]
def telao(t, cor, y=1.55, z=-1.35, w=3.0, h=1.15, corpo=110, **a): return [bloco([w + .14, h + .14, .06], [0, y, z - .05], "#2A3040"), placa(t, [0, y, z], w, h, corpo, cor, glow=.8, **a)]
def plateia(n=9, linhas=2, z0=1.2, cores=("#3E4A63", "#5B4A6B", "#4A5B52", "#6B5A4A")): return povo(linhas, n, .52, z0, .42, cores, e=.8)
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def ex(pos, *poses, e=.85, **a): return host("explorador", pos, *poses, scale=e, lit=.15, **a)
def pd(pos, *poses, e=.85, **a): return host("padrao", pos, *poses, scale=e, lit=.15, **a)
def sala(): return [bloco([5.4, 2.6, .1], [0, 1.3, -1.4], "#33405A"), bloco([5.4, .12, .12], [0, .08, -1.33], "#22293A"), bloco([3.0, .02, 1.5], [0, .03, .5], "#7A3F3A")]
def papelao(x, y, z, e=1.0, aberta=False): return [bloco([.8 * e, .55 * e, .65 * e], [x, y + .275 * e, z], "#A97F4E"), bloco([.1 * e, .56 * e, .655 * e], [x, y + .278 * e, z], "#C9A877")] + ([bloco([.8 * e, .02, .2 * e], [x, y + .56 * e, z + .42 * e], "#B98F5C"), bloco([.8 * e, .02, .2 * e], [x, y + .56 * e, z - .42 * e], "#B98F5C")] if aberta else [])

def brinquedo(x, y, z, i=0):
    a, b = (("#E4572E", "#F2C230"), ("#4C8FD6", "#F3EEE2"), ("#57A773", "#E4572E"), ("#F2C230", "#4C8FD6"), ("#C06CB4", "#F3EEE2"))[i % 5]
    if i % 2: return [bloco([.4, .14, .2], [x, y + .12, z], a), bloco([.18, .12, .18], [x + .02, y + .25, z], b), bloco([.09, .1, .24], [x - .13, y + .05, z], "#20242E"), bloco([.09, .1, .24], [x + .13, y + .05, z], "#20242E")]
    return [bloco([.2, .2, .2], [x - .12, y + .1, z], a), bloco([.2, .2, .2], [x + .1, y + .1, z], b), bloco([.2, .2, .2], [x, y + .3, z], a if i % 4 else "#4C8FD6")]
