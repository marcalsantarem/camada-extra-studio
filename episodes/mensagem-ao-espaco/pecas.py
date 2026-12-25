"""Peças 3D próprias e atalhos de mensagem-ao-espaco. Nave, disco e antena são maquetes simplificadas, sem escala."""
import random
from kit import *
AZ, VM, PRETO, CREME, OSSO, NIGHT = "#2B4A6B", "#B8322B", "#17181C", "#E9E4D4", "#D8D2C0", "#04060C"
CLARO = dict(ambient=.5, beam=.12, focus=[0, .5, 0], angle=.66)
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .5, 0])
ESP = dict(key="#DCE6FF", rim="#7E9BE0", background=NIGHT, ambient=.6, angle=.85, beam=.03, focus=[0, .8, 0])
def tem(k, alt): return k if k in CRED else alt
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def estrelas(sem=1, n=80, z=(-5.5, -2.6)):
    r = random.Random(sem); return [bola(r.choice((.012, .016, .024)), [round(r.uniform(-6, 6), 2), round(r.uniform(-2.8, 4.2), 2), round(r.uniform(*z), 2)], r.choice(("#FFFFFF", "#CFE0FF", "#FFE9C4")), glow=3) for _ in range(n)]
def terra(x, y, z, r=.6, **a):
    o = [bola(r, [x, y, z], "#2F74C0", glow=.25)] + [bola(r * q, [x + r * u, y + r * v, z + r * w], "#4E9A57") for u, v, w, q in ((.3, .35, .62, .34), (.42, -.05, .72, .24), (-.42, .3, .6, .3), (-.3, -.4, .6, .26), (.1, -.62, .5, .24))]
    return [dict(i, **a) for i in o]
def vinil(x, y, z, r=.4, **a):
    o = [cil(r, .03, r, [x, y, z], "#D9A62E", glow=.25), cil(r * .82, .032, r * .82, [x, y + .001, z], "#C08C22"), cil(r * .62, .034, r * .62, [x, y + .002, z], "#E3B443"), cil(r * .34, .038, r * .34, [x, y + .003, z], "#F3DE9A"), cil(r * .04, .044, r * .04, [x, y + .004, z], PRETO)]
    return [dict(i, **a) for i in o]
def nave(x=0, y=1.0, z=0, e=1.0, disco=True, luzinha=True, **a):
    o = [cil(.72 * e, .2 * e, .22 * e, [x, y + .36 * e, z], "#ECE9E0"), cil(.66 * e, .02, .66 * e, [x, y + .465 * e, z], "#C9C6BC"), cil(.03 * e, .34 * e, .03 * e, [x, y + .6 * e, z], "#8A8F99"), cil(.12 * e, .06 * e, .09 * e, [x, y + .78 * e, z], "#ECE9E0"),
         cil(.34 * e, .26 * e, .34 * e, [x, y + .12 * e, z], "#22252D"), cil(.35 * e, .04 * e, .35 * e, [x, y + .12 * e, z], "#B08A3C"),
         bloco([1.9 * e, .035 * e, .035 * e], [x - 1.2 * e, y + .1 * e, z], "#A9ABB2"), bloco([.9 * e, .06 * e, .06 * e], [x + .75 * e, y + .1 * e, z], "#8A8F99"), bloco([.26 * e, .22 * e, .24 * e], [x + 1.2 * e, y + .14 * e, z], "#3A3F4C"), cil(.06 * e, .1 * e, .06 * e, [x + 1.2 * e, y + .3 * e, z], "#17181C"),
         *[cil(.09 * e, .2 * e, .09 * e, [x - (.6 + i * .24) * e, y - .06 * e, z], "#4A4D55") for i in range(3)], *[bloco([.03 * e, .46 * e, .03 * e], [x + d * e, y - .2 * e, z], "#8A8F99") for d in (-.2, .2)]]
    if disco: o += [bloco([.25 * e, .22 * e, .03 * e], [x, y + .12 * e, z + .35 * e], "#E9B949", glow=1.1), bola(.045 * e, [x, y + .12 * e, z + .37 * e], "#FFF1BE", glow=1.2)]
    if luzinha: o.append(bola(.026 * e, [x + .3 * e, y + .22 * e, z + .22 * e], "#5BE06A", glow=4))
    return [dict(i, **a) for i in o]
def carta(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.56 * e, .36 * e, .03], [x, y, z], "#F6F0DF", glow=.35), bloco([.5 * e, .02 * e, .012], [x, y + .06 * e, z + .02], "#CFC5A8"), bola(.05 * e, [x, y - .01, z + .025], "#D3342B", glow=.6))]
def mic(x, z, h=1.0, y=.02): return [cil(.025, h, .025, [x, y + h / 2, z], "#8A8F99"), cil(.18, .03, .2, [x, y + .015, z], "#3B3F48"), bola(.085, [x, y + h + .07, z], "#22252B"), cil(.088, .02, .088, [x, y + h + .04, z], "#C9CDD6")]
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def tv(x=0, y=.02, z=0, e=1.0, tela="#4FA7E8", **a): return [dict(i, **a) for i in (bloco([1.0 * e, .82 * e, .7 * e], [x, y + .41 * e, z], "#3A3230"), bloco([.8 * e, .6 * e, .02], [x - .04 * e, y + .43 * e, z + .355 * e], tela, glow=1.2), cil(.03 * e, .03, .03 * e, [x + .43 * e, y + .3 * e, z + .36 * e], "#C9B27A"))]
def alien(x, z, e=1.0, y=.02, cor="#7FC46B"):
    return [cil(.06 * e, .5 * e, .16 * e, [x, y + .25 * e, z], cor), bola(.19 * e, [x, y + .68 * e, z], cor), *[bola(.055 * e, [x + d * e, y + .7 * e, z + .155 * e], "#0D0F14") for d in (-.075, .075)], *[cil(.01 * e, .2 * e, .01 * e, [x + d * e, y + .93 * e, z], cor) for d in (-.08, .08)], *[bola(.035 * e, [x + d * e, y + 1.05 * e, z], "#F2C230", glow=2) for d in (-.08, .08)]]
def fone(x, y, z, cor=VM, fora=None):
    f = {"untilMs": k(fora)} if fora is not None else {}
    return [bloco([.36, .1, .26], [x, y + .05, z], cor), cil(.08, .02, .08, [x, y + .11, z + .02], CREME), bloco([.44, .07, .1], [x, y + .16, z - .05], cor, **f)]
def antena_vale(cai=None):
    """a antena de Arecibo em miniatura: a tigela no vale, três torres e a plataforma suspensa"""
    o = [cil(2.3, .3, 1.5, [0, .16, 0], "#3F5E3E"), cil(1.75, .24, .7, [0, .3, 0], "#C9CCD2"), cil(1.5, .03, 1.5, [0, .425, 0], "#A9AEB8")]
    o += [bloco([.12, 1.5, .12], [x, .95, z], "#D8D2C0") for x, z in ((-1.85, .5), (1.85, .5), (0, -1.75))]
    p = [cil(.3, .08, .3, [0, 1.45, 0], "#5B6472"), bola(.17, [0, 1.3, 0], "#E9E4D4"), bloco([1.0, .04, .06], [0, 1.52, 0], "#8A8F99")]
    cabos = [bloco([1.5, .015, .015], [s * .95, 1.55, .22], "#8A8F99", **({"untilMs": k(cai)} if cai else {})) for s in (-1, 1)]
    return o + cabos + (anda(p, (cai, 0, 0, 0), (cai + .7, .15, -.92, .1)) if cai else p)
def pay4(c, a): pay(c, (4, a))
