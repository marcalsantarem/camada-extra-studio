"""Peças 3D de guerra-da-lagosta. Maquetes simplificadas, fora de escala."""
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

# ---------------------------------------------------------------- Tetris
FORMAS = dict(I=((-1.5, 0), (-.5, 0), (.5, 0), (1.5, 0)), O=((-.5, 0), (.5, 0), (-.5, 1), (.5, 1)), T=((-1, 0), (0, 0), (1, 0), (0, 1)), S=((-1, 0), (0, 0), (0, 1), (1, 1)), Z=((-1, 1), (0, 1), (0, 0), (1, 0)), L=((-1, 0), (0, 0), (1, 0), (1, 1)), J=((-1, 1), (-1, 0), (0, 0), (1, 0)))
CORP = dict(I="#36C5E8", O="#F2C230", T="#B45BD9", S="#4FBF5B", Z="#E0453A", L="#F0892B", J="#3F6FD9")
def cubo(x, y, z, u, cor, **a): return [dict(i, **a) for i in (bloco([u * .95, u * .95, u * .95], [x, y, z], cor, glow=.25), bloco([u * .6, u * .6, .02], [x, y, z + u * .48], "#FFFFFF" if cor == "#F2C230" else cor, glow=.55))]
def pec(f, x, y, z=0, u=.3, cor=None, **a): return [p for dx, dy in FORMAS[f] for p in cubo(round(x + dx * u, 3), round(y + (dy + .5) * u, 3), z, u, cor or CORP[f], **a)]
def cai(f, x, y, z, u, a, dur=1.0, alto=3.2, cor=None):
    """peça que cai em degraus, como no jogo, e pousa em y"""
    n = 7; o = pec(f, x, y, z, u, cor, fromMs=k(a))
    ch = []
    for i in range(n + 1): t = a + dur * i / n; h = alto * (1 - i / n); ch += [(t, 0, h, 0)] + ([(t + dur / n - .03, 0, h, 0)] if i < n else [])
    return anda(o, *ch)
def poco(x=0, z=0, w=3.0, h=3.0, cor="#33405A"): return [bloco([.1, h, .4], [x - w / 2 - .06, h / 2, z], cor), bloco([.1, h, .4], [x + w / 2 + .06, h / 2, z], cor), bloco([w + .22, .1, .4], [x, .05, z], cor)]
def base_pilha(x=0, z=0, u=.3, cols=10, alturas=(2, 2, 1, 1, 0, 0, 2, 1, 2, 2), y=.1, sem=1):
    r = random.Random(sem); c = list(CORP.values()); return [p for i, h in enumerate(alturas) for j in range(h) for p in cubo(round(x + (i - (cols - 1) / 2) * u, 3), round(y + (j + .5) * u, 3), z, u, c[r.randrange(7)])]
def tecla(t, x, y, z, w=.34, cor="#E9E4D4", px=130, **a): return [dict(i, **a) for i in (bloco([w, .16, .34], [x, y, z], cor), bloco([w * .8, .03, .27], [x, y + .09, z], "#FBF8EE"))] + ([CARTAZ(t, x, y + .02, z + .19, w * .9, .13, px, "#33405A", **a)] if t else [])
def teclado(x=0, y=.1, z=0, e=1.0, cor="#D9D2BE", **a):
    o = [bloco([2.3 * e, .1 * e, .95 * e], [x, y, z], cor)]
    o += [bloco([.16 * e, .08 * e, .16 * e], [round(x + (-1.0 + i * .2) * e + (j % 2) * .04 * e, 3), y + .08 * e, round(z + (-.3 + j * .2) * e, 3)], "#FBF8EE" if (i + j) % 5 else "#8E8C8A") for i in range(11) for j in range(3)] + [bloco([1.1 * e, .08 * e, .16 * e], [x, y + .08 * e, z + .32 * e], "#FBF8EE")]
    return [dict(i, **a) for i in o]
def monitor(x=0, y=.6, z=0, e=1.0, tela="#0D2A18", brilho="#5BE58A", jogo=True, apaga=None, acende=None, **a):
    """terminal de tubo dos anos 1980; os blocos da tela são desenho nosso"""
    t = {**({"untilMs": k(apaga)} if apaga is not None else {}), **({"fromMs": k(acende)} if acende is not None else {})}
    o = [bloco([.95 * e, .78 * e, .62 * e], [x, y + .46 * e, z], "#CFC7B0"), bloco([.5 * e, .1 * e, .45 * e], [x, y + .04 * e, z], "#A89F86"), bloco([.78 * e, .58 * e, .03], [x, y + .49 * e, z + .315 * e], tela)]
    if jogo: o += [bloco([.055 * e, .055 * e, .015], [round(x + (-.2 + i * .08) * e, 3), round(y + (.26 + j * .08) * e, 3), z + .335 * e], brilho, glow=1.6, **t) for i, h in enumerate((2, 1, 2, 0, 1, 3)) for j in range(h)] + [bloco([.055 * e, .055 * e, .015], [round(x + d * e, 3), round(y + b * e, 3), z + .335 * e], brilho, glow=1.6, **t) for d, b in ((0, .66), (.08, .66), (.08, .58), (.16, .58))]
    return [dict(i, **a) for i in o]
def rosto(x, z, e, y): return [bola(.014 * e, [x + d * .042 * e, y + .675 * e, z + .108 * e], PRETO) for d in (-1, 1)]
CAB = "#2E2119"
def homem(x, z, cor="#3A4C66", e=1.6, pele=1, y=.02, cab=CAB, gravata=None, **a):
    o = pessoa(x, z, cor, pele, e, y) + ([bola(.118 * e, [x, y + .69 * e, z - .025 * e], cab)] if cab else []) + rosto(x, z, e, y)
    if gravata: o += [bloco([.12 * e, .2 * e, .03], [x, y + .42 * e, z + .125 * e], "#F2EFE8"), bloco([.04 * e, .2 * e, .03], [x, y + .41 * e, z + .14 * e], gravata)]
    return [dict(i, **a) for i in o]
CLARO = 1
def pajit(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#3F6FA8", e, CLARO, y) + [bola(.085 * e, [x, y + .61 * e, z + .055 * e], CAB), bola(.03 * e, [x, y + .632 * e, z + .125 * e], "#C98A6A")]]
def rog(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#E9E4D4", e, CLARO, y, "#17130F", "#26324E") + [bloco([.09 * e, .022 * e, .03 * e], [x, y + .636 * e, z + .11 * e], "#17130F")]]
def stei(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#5A5F6E", e, CLARO, y, "#B9B4AC", "#8E2A32") + [bloco([.07 * e, .045 * e, .02], [x + d * .045 * e, y + .675 * e, z + .118 * e], "#22252B") for d in (-1, 1)]]
def kev(x, z, e=1.6, y=.02, **a): return homem(x, z, "#22283A", e, CLARO, y, "#17130F", "#C9A24B", **a)
def beli(x, z, e=1.6, y=.02, **a): return homem(x, z, "#3A3F4C", e, CLARO, y, None, "#A83A32", **a)
def folha(x, y, z, w=.6, h=.8, linhas=5, titulo=None, cor="#F1EBD8", px=90, **a):
    """papel em pé"""
    o = [bloco([w, h, .03], [x, y, z], cor, **a)] + [bloco([w * .72, .025, .01], [x, round(y + h * .16 - i * h * .13, 3), z + .02], "#6A6052", **a) for i in range(linhas)]
    return o + ([CARTAZ(titulo, x, y + h * .34, z + .03, w * .86, h * .19, px, AZUL, **a)] if titulo else [])
def deitada(x, y, z, w=.55, d=.4, **a): return [dict(i, **a) for i in [bloco([w, .02, d], [x, y, z], "#F1EBD8"), *[bloco([w * .7, .01, .02], [x, y + .015, z - d * .3 + i * d * .18], "#6A6052") for i in range(4)]]]
def caixav(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.72 * e, .46 * e, .2 * e], [x, y + .23 * e, z], "#D3342B"), bloco([.5 * e, .1 * e, .02], [x, y + .3 * e, z + .105 * e], "#F6E9D8"), *[bloco([.07 * e, .07 * e, .02], [x + (-.12 + i * .08) * e, y + .13 * e, z + .105 * e], "#F2C230") for i in range(4)])]
def gameboy(x, y, z, e=1.0, **a):
    o = [bloco([.72 * e, 1.18 * e, .2 * e], [x, y + .59 * e, z], "#CFCDC4"), bloco([.58 * e, .5 * e, .03], [x, y + .86 * e, z + .1 * e], "#5A5F6E"), bloco([.38 * e, .36 * e, .03], [x, y + .86 * e, z + .12 * e], "#9BBF3A", glow=.7), bloco([.2 * e, .06 * e, .04], [x - .18 * e, y + .4 * e, z + .11 * e], PRETO), bloco([.06 * e, .2 * e, .04], [x - .18 * e, y + .4 * e, z + .11 * e], PRETO)]
    return [dict(i, **a) for i in o + [bola(.06 * e, [x + d * e, y + b * e, z + .1 * e], "#A8325E") for d, b in ((.12, .37), (.26, .43))] + [bloco([.07 * e, .07 * e, .01], [x + d * e, y + b * e, z + .14 * e], "#33501A") for d, b in ((-.1, .72), (-.03, .72), (.04, .72), (-.03, .79), (.04, .96), (.11, .96))]]
def famicom(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([1.0 * e, .24 * e, .8 * e], [x, y + .12 * e, z], "#EDE6D6"), bloco([.6 * e, .1 * e, .7 * e], [x, y + .27 * e, z], "#A3262B"), bloco([.46 * e, .3 * e, .12 * e], [x, y + .42 * e, z - .12 * e], "#D3342B"), *[bloco([.3 * e, .06 * e, .16 * e], [x + d * e, y + .28 * e, z + .1 * e], "#C9A24B") for d in (-.42, .42)])]
def copo(x, y, z, e=1.0): return [cil(.06 * e, .16 * e, .05 * e, [x, y + .08 * e, z], "#DDEBF2", glow=.35)]
def garrafa(x, y, z, e=1.0): return [cil(.1 * e, .5 * e, .1 * e, [x, y + .25 * e, z], "#CFE4EA", glow=.25), cil(.035 * e, .2 * e, .05 * e, [x, y + .6 * e, z], "#CFE4EA"), cil(.045 * e, .06 * e, .045 * e, [x, y + .72 * e, z], "#C9261E"), bloco([.16 * e, .18 * e, .02], [x, y + .27 * e, z + .1 * e], "#F2EFE8")]
def cad(x, z, cor="#6B4830", e=1.0): return [bloco([.5 * e, .06 * e, .46 * e], [x, .46 * e, z], cor), bloco([.5 * e, .62 * e, .06 * e], [x, .8 * e, z - .22 * e], cor), *[bloco([.05 * e, .44 * e, .05 * e], [x + a * e, .23 * e, z + b * e], cor) for a in (-.2, .2) for b in (-.18, .18)]]
def porta(x=0, z=-1.4, aberta=False, letreiro="ELORG", cor="#4A5B6E"):
    o = [bloco([1.7, 2.3, .08], [x, 1.15, z + .06], "#22303E"), *[bloco([.72, 2.2, .08], [x + d, 1.1, z + .12], cor) for d in (-.38, .38)], *[bloco([.5, .7, .04], [x + d, yy, z + .17], "#5E7186") for d in (-.38, .38) for yy in (.6, 1.6)], bola(.05, [x + .08, 1.1, z + .2], "#C9A24B")]
    return o + ([CARTAZ(letreiro, x, 2.42, z + .14, 1.7, .36, 150, "#2F4C6E")] if letreiro else [])
def sala(cor="#5A5148", quadro=True): return [parede(cor), bloco([11, .1, .12], [0, .5, -1.43], "#6B4830")] + ([bloco([.9, 1.1, .04], [-2.3, 1.95, -1.42], "#C9A24B"), bloco([.78, .98, .04], [-2.3, 1.95, -1.4], "#8E2A32"), bola(.16, [-2.3, 2.05, -1.38], "#D9B48A")] if quadro else [])
def janela(x=1.9, y=1.7, z=-1.42, noite=True, e=1.0): return [bloco([1.1 * e, 1.2 * e, .04], [x, y, z], "#E9E4D4"), bloco([.98 * e, 1.08 * e, .04], [x, y, z + .02], "#141E3C" if noite else "#A9D0E8", glow=.3), bloco([.05, 1.1 * e, .04], [x, y, z + .04], "#E9E4D4"), bloco([1.0 * e, .05, .04], [x, y, z + .04], "#E9E4D4")] + ([bola(.1, [x + .25, y + .25, z + .05], "#F4F0D8", glow=1.5)] if noite else [])
def moeda(x, y, z, n=1, r=.17): return [cil(r, .045, r, [x, y + i * .055, z], "#F2C230", glow=.35) for i in range(n)]
def elo(t, x, y, a=None, cor=AZUL, z=0, w=1.35, risca=None, px=110, **kw):
    """placa pendurada por um fio"""
    t0 = {"fromMs": k(a)} if a is not None else {}
    return [bloco([w, .5, .1], [x, y, z], cor, **t0), CARTAZ(t, x, y, z + .07, w * .94, .36, px, cor, **t0)] + (risco(x, y, z + .16, .8, fromMs=k(risca)) if risca is not None else [])
def cofre(x=0, z=0, e=1.0): return [bloco([1.3 * e, 1.3 * e, .9 * e], [x, .67 * e, z], "#4E5A66"), bloco([1.1 * e, 1.1 * e, .06], [x, .67 * e, z + .47 * e], "#6B7885"), disco(.2 * e, .08, [x - .2 * e, .67 * e, z + .52 * e], "#C9CCD2"), bloco([.08 * e, .4 * e, .08], [x + .3 * e, .67 * e, z + .53 * e], "#C9A24B")]
def geladeira(x, z, e=1.0): return [bloco([.7 * e, 1.5 * e, .06], [x, .77 * e, z - .3 * e], "#D9DED6"), *[bloco([.05 * e, 1.5 * e, .6 * e], [x + d * e, .77 * e, z], "#F2F4F6") for d in (-.34, .34)], *[bloco([.68 * e, .04 * e, .56 * e], [x, yy * e, z], "#F2F4F6") for yy in (.05, .5, .95, 1.5)], bloco([.6 * e, 1.3 * e, .02], [x, .77 * e, z - .26 * e], "#BFE0EE", glow=.5), cil(.07 * e, .26 * e, .07 * e, [x - .14 * e, .65 * e, z + .1 * e], "#4C8A45"), bloco([.2 * e, .14 * e, .18 * e], [x + .12 * e, 1.05 * e, z + .08 * e], "#E0A24A")]
def sushi(x, y, z): return [bloco([.2, .07, .12], [x, y + .035, z], "#FBF8EE"), bloco([.22, .04, .11], [x, y + .09, z], "#F0793B")]
def camav(x, z, e=1.0, y=.02): return [bloco([1.6 * e, .12 * e, .8 * e], [x, y + .3 * e, z], "#6B4830"), bloco([1.5 * e, .16 * e, .74 * e], [x, y + .44 * e, z], "#F2F4F6"), bloco([.95 * e, .06 * e, .76 * e], [x + .27 * e, y + .55 * e, z], "#5E7FA8"), bloco([.1 * e, .85 * e, .82 * e], [x - .8 * e, y + .42 * e, z], "#5A3A24"), bloco([.34 * e, .12 * e, .5 * e], [x - .52 * e, y + .57 * e, z], "#FFFFFF")]
def fone(x, y, z, e=1.0, cor="#A83A32"): return [bloco([.52 * e, .14 * e, .4 * e], [x, y + .07 * e, z], cor), bloco([.3 * e, .1 * e, .2 * e], [x, y + .18 * e, z - .04 * e], cor), disco(.1 * e, .02, [x, y + .1 * e, z + .21 * e], "#F2EFE8"), bloco([.6 * e, .07 * e, .1 * e], [x, y + .28 * e, z - .04 * e], cor), *[bola(.075 * e, [x + d * e, y + .26 * e, z - .04 * e], cor) for d in (-.27, .27)]]

AREIA, AREIA2, BARR = "#C9A06A", "#A97B48", "#8E5A34"
SOL = dict(key="#FFE0A8", rim="#A9C8E8", background="#1C1712", ambient=.85, angle=.85, beam=.04, focus=[0, .8, 0])
OCASO = dict(key="#FF9A4A", rim="#6F86D0", background="#120A08", ambient=.6, angle=.85, beam=.06, focus=[0, .8, 0])
def rodas(xs, z, r=.2, y=.02): return [p for x in xs for p in (disco(r, .1, [x, y + r, z], PRETO), disco(r * .5, .11, [x, y + r, z], "#C9CCD2"))]
def deserto(cor=AREIA): return [bola(1.5, [-3.4, -.75, -2.6], AREIA2), bola(1.9, [3.6, -1.0, -2.8], AREIA2), bola(1.2, [.6, -.62, -3.0], cor), *[p for x, z, h in ((-2.6, -1.2, .9), (2.9, -1.0, .7)) for p in cacto(x, z, h)]]
def cacto(x, z, h=.8): return [cil(.09, h, .1, [x, .02 + h / 2, z], "#4E7A42"), bola(.09, [x, .02 + h, z], "#4E7A42"), *[p for d, q in ((-1, .5), (1, .62)) for p in (deitado(.055, .24, [x + d * .16, h * q, z], "#4E7A42"), cil(.055, .28, .055, [x + d * .27, h * q + .13, z], "#4E7A42"), bola(.055, [x + d * .27, h * q + .27, z], "#4E7A42"))]]
def crianca(x, z, cor="#D8433A", e=1.05, pele=1, cab="#5A3A24", y=.02, **a): return homem(x, z, cor, e, pele, y, cab, **a)
def capac(x, z, cor="#E07A1E", e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y) + [cil(.09 * e, .09 * e, .135 * e, [x, y + .78 * e, z - .02], "#F2C230"), cil(.16 * e, .02 * e, .16 * e, [x, y + .74 * e, z], "#F2C230"), bloco([.3 * e, .035 * e, .02], [x, y + .34 * e, z + .15 * e], "#F2F06A", glow=.6)]]
def estrelas_(sem=1, n=50): r = random.Random(sem); return [bola(r.choice((.015, .02, .03)), [round(r.uniform(-6, 6), 2), round(r.uniform(1.6, 5), 2), -3.6], "#FFFFFF", glow=3) for _ in range(n)]

# ---------------------------------------------------------------- o museu, 1990 (ambientes simplificados, fora de escala)
from PIL import Image as _I
VERD, OUROM, MARM, NAVY = "#3E5A4C", "#B98A34", "#8E8A82", "#22335C"
MUSEU = dict(key="#FFDDA8", rim="#8FA6E0", background="#0C0F0E", ambient=.7, angle=.8, beam=.05, focus=[0, .9, 0])
NOTURNO = dict(key="#B9CCF4", rim="#6E8AC4", background="#080C16", ambient=1.0, angle=.8, beam=.05, focus=[0, .9, 0])
def inc(v): return dict(tilt=[dict(atMs=0, value=v)])
def aspecto(f):
    p = IMG / f"{f}.jpg"
    if not p.exists(): return 1.3
    m = _I.open(p); return m.width / m.height
def moldura(x, y, z, w, h, cor=OUROM, g=.1, **a):
    """moldura; (x, y) = centro"""
    return [dict(i, **a) for i in (bloco([w + 2 * g, g, .09], [x, y + h / 2 + g / 2, z], cor), bloco([w + 2 * g, g, .09], [x, y - h / 2 - g / 2, z], cor), bloco([g, h, .09], [x - w / 2 - g / 2, y, z], cor), bloco([g, h, .09], [x + w / 2 + g / 2, y, z], cor))]
def tela(c, f, x, y, z, h, **a): return [dict(type="image", image=c.img(f), position=[x, round(y - h / 2 - .06, 3), z + .03], height=h, **a)]
def quadro(c, f, x, y, z, h, g=.1, some=None, **a):
    """quadro na moldura; some = segundo em que a pintura sai e fica o vazio"""
    w = round(h * aspecto(f), 3); t = dict(a, **({"untilMs": k(some)} if some is not None else {}))
    return [bloco([w + .02, h + .02, .02], [x, y, z - .035], "#2A3B32"), *moldura(x, y, z + .02, w, h, g=g, **a), *tela(c, f, x, y, z, h, **t)]
def vazio(x, y, z, w, h, g=.1, **a): return [bloco([w, h, .02], [x, y, z - .03], "#54745F", **a), *moldura(x, y, z, w, h, g=g, **a)]
def salam(cor=VERD, w=11): return [bloco([w, 3.4, .1], [0, 1.7, -1.5], cor), bloco([w, .8, .06], [0, .4, -1.43], "#4A3324"), bloco([w, .06, .1], [0, .82, -1.41], "#6B4A32")]
def bigode(x, y, z, e=1.0, **a): return [bloco([.075 * e, .03 * e, .02], [x + d * .035 * e, y, z], "#17120E", tilt=[dict(atMs=0, value=-d * .25)], **a) for d in (-1, 1)]
def pol(x, z, e=1.6, big=True, y=.02, pele=1, **a):
    """falso policial: farda azul-marinho, quepe, insígnia"""
    o = homem(x, z, NAVY, e, pele, y, "#22160F") + [cil(.125 * e, .07 * e, .115 * e, [x, y + .79 * e, z], "#16213E"), cil(.14 * e, .012, .14 * e, [x, y + .752 * e, z + .03 * e], "#0D1428"), bola(.018 * e, [x, y + .79 * e, z + .118 * e], "#E2B84A", glow=.6), bola(.022 * e, [x - .06 * e, y + .44 * e, z + .125 * e], "#E2B84A", glow=.6), bloco([.3 * e, .035 * e, .3 * e], [x, y + .24 * e, z], "#0D1428")]
    return [dict(i, **a) for i in o + (bigode(x, y + .625 * e, z + .125 * e, e) if big else [])]
def vig(x, z, e=1.6, y=.02, cor="#5E6A78", cab="#6A4526", **a): return homem(x, z, cor, e, 1, y, cab, **a)
def dama(x, z, e=1.55, y=.02, cor="#17171B", cab="#7A4A2A", **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y, cab) + [bola(.07 * e, [x, y + .8 * e, z - .06 * e], cab), cil(.12 * e, .3 * e, .3 * e, [x, y + .16 * e, z], cor), *[bola(.012 * e, [x + d * .025 * e, y + .53 * e, z + .1 * e], "#F4EEDD", glow=.5) for d in (-2, -1, 0, 1, 2)]]]
def botao(x, y, z, e=1.0, **a): return [bloco([.26 * e, .06 * e, .26 * e], [x, y + .03 * e, z], "#D9D4C6", **a), cil(.08 * e, .07 * e, .09 * e, [x, y + .09 * e, z], "#FF2A1E", glow=1.3, **a)]
def balcaov(x=0, z=.2, w=2.4, bot=.8): return [bloco([w, .72, .6], [x, .38, z], "#5B3B26"), bloco([w + .1, .06, .72], [x, .77, z], "#8E6440"), *botao(x + bot, .8, z + .05)]
def portam(x=0, z=-1.3, abre=None, h=2.3, w=1.3, cor="#5A3826", luz_=True):
    """porta lateral de madeira num muro de tijolo; abre = segundo em que a folha some para dentro"""
    folha = [bloco([w, h, .08], [x, h / 2, z + .05], cor), *[bloco([w * .36, h * .34, .03], [x + d * w * .22, h * q, z + .1], "#734A32") for d in (-1, 1) for q in (.27, .7)], bola(.05, [x + w * .38, h * .48, z + .14], "#E2B84A")]
    if abre is not None: folha = [dict(i, untilMs=k(abre)) for i in folha] + [bloco([.08, h, w * .8], [x - w / 2, h / 2, z - .3], cor, fromMs=k(abre))]
    return [bloco([w, h, .02], [x, h / 2, z - .06], "#FFCE86", glow=1.0), bloco([w + .3, .16, .2], [x, h + .08, z + .06], "#CFC7B4"), *[bloco([.15, h, .2], [x + d * (w / 2 + .07), h / 2, z + .06], "#CFC7B4") for d in (-1, 1)], *folha] + ([bola(.07, [x, h + .34, z + .22], "#FFD27A", glow=2.5)] if luz_ else [])
def muro(cor="#7A4636", w=11, h=4.2, z=-1.45, vao=1.3, x=0): return [bloco([(w - vao) / 2, h, .16], [x + d * (vao / 2 + (w - vao) / 4), h / 2, z], cor) for d in (-1, 1)] + [bloco([vao, h - 2.3, .16], [x, 2.3 + (h - 2.3) / 2, z], cor)] + [bloco([w, .015, .17], [x, .3 + i * .42, z + .003], "#5E3326") for i in range(0)]
def carroh(x, z, e=1.0, cor="#8E2A2A", farol=True):
    """carro de lado (genérico)"""
    return [bloco([2.0 * e, .36 * e, .85 * e], [x, .42 * e, z], cor), bloco([1.15 * e, .34 * e, .78 * e], [x - .2 * e, .76 * e, z], cor), bloco([1.0 * e, .24 * e, .8 * e], [x - .2 * e, .77 * e, z], "#1C2632"), *rodas((x - .62 * e, x + .62 * e), z + .4 * e, .19 * e)] + ([bola(.06 * e, [x + 1.0 * e, .46 * e, z + .28 * e], "#FFF0C0", glow=2.2)] if farol else [])
def esporte(x, z, e=1.0, cor="#D8231C"): return [bloco([2.3 * e, .24 * e, .95 * e], [x, .3 * e, z], cor), bloco([1.9 * e, .12 * e, .9 * e], [x - .1 * e, .46 * e, z], cor), bloco([.8 * e, .2 * e, .74 * e], [x - .15 * e, .6 * e, z], "#141A22"), bloco([.62 * e, .05 * e, .7 * e], [x - .15 * e, .71 * e, z], cor), bloco([.12 * e, .05 * e, .95 * e], [x - 1.1 * e, .66 * e, z], cor), bola(.05 * e, [x + 1.12 * e, .36 * e, z + .3 * e], "#FFF0C0", glow=2), *rodas((x - .72 * e, x + .74 * e), z + .44 * e, .2 * e)]
def chaveo(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (disco(.12 * e, .03, [x, y, z], "#F2C230", glow=.8), bloco([.34 * e, .05 * e, .03], [x + .26 * e, y, z], "#F2C230", glow=.8), *[bloco([.04 * e, .08 * e, .03], [x + q * e, y - .05 * e, z], "#F2C230", glow=.8) for q in (.32, .4)])]
def sensor(x, y, z, e=1.0, liga=None): return [bloco([.22 * e, .3 * e, .12 * e], [x, y, z], "#E9E4D4"), bola(.05 * e, [x, y - .04 * e, z + .07 * e], "#3A0F0C"), bola(.055 * e, [x, y - .04 * e, z + .075 * e], "#FF3A2A", glow=2.4, **({"fromMs": k(liga)} if liga is not None else {}))]
def camerav(x, y, z, e=1.0, d=1): return [bloco([.1 * e, .1 * e, .3 * e], [x, y, z - .12 * e], "#8A8F99"), bloco([.5 * e, .24 * e, .24 * e], [x + d * .1 * e, y + .08 * e, z + .1 * e], "#C9CCD2", **inc(-d * .3)), disco(.08 * e, .05, [x + d * .1 * e, y + .06 * e, z + .24 * e], "#101216"), bola(.025 * e, [x + d * .24 * e, y + .1 * e, z + .24 * e], "#FF3A2A", glow=2)]
def preso(x, z, e=1.5, cor="#5E6A78", cab="#6A4526", y=.02, fita=None, **a):
    """vigia amarrado no cano, com fita na cabeça"""
    f = dict(a, **({"fromMs": k(fita)} if fita is not None else {}))
    return vig(x, z, e, y, cor, cab, **a) + [dict(i, **f) for i in (cil(.121 * e, .05 * e, .121 * e, [x, y + .68 * e, z], "#B9BEC6"), cil(.118 * e, .035 * e, .118 * e, [x, y + .615 * e, z], "#B9BEC6"), cil(.17 * e, .04 * e, .175 * e, [x, y + .3 * e, z], "#B9BEC6"))]
def porao(): return [parede("#3A3634"), *[deitado(.07, 9, [0, y, -1.25], c) for y, c in ((2.35, "#6A5A4A"), (2.1, "#7A4A36"))], *[cil(.08, 2.6, .08, [x, 1.3, -1.1], "#5E5A54") for x in (-1.6, 1.6)], bola(.07, [0, 2.5, -.6], "#FFD27A", glow=2.5)]
def vaso(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (cil(.13 * e, .07 * e, .15 * e, [x, y + .035 * e, z], "#5E8A6E"), cil(.07 * e, .16 * e, .13 * e, [x, y + .15 * e, z], "#4E7A60"), cil(.085 * e, .13 * e, .085 * e, [x, y + .29 * e, z], "#6E9A7A"), cil(.2 * e, .3 * e, .07 * e, [x, y + .5 * e, z], "#5E8A6E"))]
def aguia(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.3 * e, .1 * e, .16 * e], [x, y + .05 * e, z], "#C9962E"), bola(.12 * e, [x, y + .24 * e, z], "#D9A63A"), bola(.07 * e, [x + .02 * e, y + .42 * e, z], "#D9A63A"), bloco([.09 * e, .035 * e, .04 * e], [x + .1 * e, y + .42 * e, z], "#E9BE5A"), *[bloco([.32 * e, .14 * e, .04 * e], [x + d * .2 * e, y + .32 * e, z - .02], "#C9962E", tilt=[dict(atMs=0, value=d * .7)]) for d in (-1, 1)])]
def bandeira(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (*[bloco([.4 * e, 1.0 * e, .03], [x + (j - 1) * .4 * e, y, z], c) for j, c in enumerate(("#2A4A8E", "#EFE9DA", "#B5302A"))], cil(.03 * e, 1.9 * e, .03 * e, [x - .64 * e, y + .1 * e, z], "#7A5A3E"))]
def ladrilhos(w=7, d=3.6, y=.03): return [bloco([.62, .012, .62], [round(-w / 2 + .35 + i * .7, 2), y, round(-d / 2 + .35 + j * .7, 2)], "#C9C4B8" if (i + j) % 2 else "#5A5650") for i in range(int(w / .7)) for j in range(int(d / .7))]
def planta():
    """planta do museu vista de cima (esquemática): sala holandesa, corredor, sala azul; devolve paredes e os centros"""
    o = [bloco([5.6, .04, 3.4], [0, .03, 0], "#26323E")]
    for x, z, w, d, c in ((-1.75, -.75, 1.9, 1.6, "#33505A"), (.4, -.75, 2.1, 1.6, "#33505A"), (2.05, .1, 1.0, 3.2, "#33505A"), (-1.75, 1.0, 1.9, 1.3, "#2F4A8E"), (.4, 1.0, 2.1, 1.3, "#33505A")):
        o += [bloco([w - .1, .05, d - .1], [x, .06, z], c), *[bloco([w, .34, .05], [x, .2, z + s * d / 2], "#AEB8C2") for s in (-1, 1)], *[bloco([.05, .34, d], [x + s * w / 2, .2, z], "#AEB8C2") for s in (-1, 1)]]
    return o
def passos_(pts, a, dt=.35, cor="#FF8A3A"): return [cil(.075, .05, .075, [x, .12, z], cor, glow=1.9, fromMs=k(a + i * dt)) for i, (x, z) in enumerate(pts)]
def saco(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.3 * e, [x, y + .26 * e, z], "#C9A86A"), cil(.06 * e, .16 * e, .12 * e, [x, y + .58 * e, z], "#B08E52"), CARTAZ("US$", x, y + .28 * e, z + .31 * e, .34 * e, .2 * e, 110, "#3F7A4A"))]
def nota(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.5 * e, .06 * e, .24 * e], [x, y, z], "#5E9A66"), bloco([.12 * e, .065 * e, .245 * e], [x, y, z], "#E9E4D4"))]
def pilhan(x, z, n=5, e=1.0, y=.02, a=None): return [p for i in range(n) for p in nota(x, round(y + .04 * e + i * .066 * e, 3), z, e, **({"fromMs": k(a + i * .12)} if a is not None else {}))]
def vitrine(x, z, e=1.0): return [bloco([1.0 * e, .7 * e, .6 * e], [x, .36 * e, z], "#4A2E3A"), bloco([1.02 * e, .04, .62 * e], [x, .72 * e, z], "#C9A24B"), *[p for j, c in enumerate(("#9FE3FF", "#FF7A9A", "#B8FFB0")) for p in (bola(.07 * e, [x + (j - 1) * .3 * e, .84 * e, z], c, glow=1.3), cil(.06 * e, .06, .08 * e, [x + (j - 1) * .3 * e, .77 * e, z], "#F4EEDD"))]]
def escada(x=0, z=-.6, n=7, w=2.0): return [bloco([w, .2 * (i + 1), .3], [x, .1 * (i + 1), z - i * .3], "#A8A294" if i % 2 else "#BDB7A8") for i in range(n)]
def galpao(): return [parede("#5E4A36"), *[bloco([.04, 3.0, .03], [-4 + i * .5, 1.5, -1.43], "#4A3826") for i in range(17)], bloco([1.2, .06, .4], [-2.3, 1.5, -1.2], "#7A5A3E"), *[cil(.1, .26, .1, [-2.7 + i * .35, 1.66, -1.2], c) for i, c in enumerate(("#B5302A", "#3F6FA8", "#D9A63A"))]]
def envelope_(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.7 * e, .46 * e, .03], [x, y, z], "#F6EEDC"), bloco([.42 * e, .02, .035], [x - .16 * e, y + .1 * e, z], "#C9A86A", tilt=[dict(atMs=0, value=-.55)]), bloco([.42 * e, .02, .035], [x + .16 * e, y + .1 * e, z], "#C9A86A", tilt=[dict(atMs=0, value=.55)]))]
def jornalm(x, y, z, e=1.0, acha=None):
    """jornal dobrado sobre a mesa; acha = segundo em que uma linha fica marcada"""
    o = [bloco([1.2 * e, .05, .8 * e], [x, y + .02, z], "#E4DECB"), bloco([1.0 * e, .01, .1 * e], [x, y + .05, z - .28 * e], "#2A2A2E"), bloco([.46 * e, .01, .3 * e], [x - .27 * e, y + .05, z + .02 * e], "#8A8F99"), *[bloco([.42 * e, .01, .02], [x + .27 * e, y + .05, z + (-.12 + i * .07) * e], "#6A6052") for i in range(7)]]
    return o + ([bloco([.46 * e, .012, .05], [x + .27 * e, y + .052, z + .09 * e], "#F2C230", glow=1.0, fromMs=k(acha))] if acha is not None else [])

# ---------------------------------------------------------------- guerra da lagosta (peças genéricas, fora de escala)
CINZA, CINZA2, LAR, AGUA = "#8E979F", "#6C757E", "#E2622E", "#1F5A78"
DIA = dict(key="#FFE9C4", rim="#8FC0E0", background="#0B1A26", ambient=.95, angle=.85, beam=.03, focus=[0, .7, 0])
NEVOA = dict(key="#DCE6EA", rim="#A9BCC8", background="#2A353C", ambient=1.0, angle=.9, beam=.12, focus=[0, .7, 0])
FUNDO_MAR = dict(key="#8FE0F0", rim="#4FA0C8", background="#04202E", ambient=.8, angle=.8, beam=.1, focus=[0, .6, 0])
MAR = bx(9.0, 5.2, AGUA)
def ondas(z0=-2.0, n=7, w=8.6): return [bloco([.7, .015, .05], [round(-w / 2 + .5 + ((i * 1.37 + j * 2.1) % (w - 1)), 2), .035, round(z0 + j * .62, 2)], "#6FB0CC") for j in range(n) for i in range(4)]
def navio(x, z, e=1.0, num="D636", d=1, cor=CINZA, y=0, canhoes=True, apaga=False):
    """navio de guerra de perfil (genérico); d = lado da proa"""
    B = lambda s, px, py, c, pz=0, **a: bloco([s[0] * e, s[1] * e, s[2] * e], [round(x + d * px * e, 3), round(y + py * e, 3), round(z + pz * e, 3)], c, **a)
    o = [B((3.4, .34, .56), -.1, .2, cor), B((.7, .26, .4), 1.85, .28, cor, tilt=[dict(atMs=0, value=d * .16)]), B((3.5, .05, .58), -.1, .03, "#5A2A26"), B((1.5, .22, .44), 0, .48, CINZA2), B((.62, .34, .4), .45, .72, cor), B((.46, .12, .42), .47, .95, CINZA2), B((.5, .05, .43), .47, .8, "#1C2632")]
    o += [cil(.09 * e, .4 * e, .12 * e, [x + d * px * e, y + .78 * e, z], CINZA2) for px in (-.12, -.55)] + [cil(.02 * e, .9 * e, .03 * e, [x + d * .3 * e, y + 1.4 * e, z], cor), B((.34, .04, .06), .3, 1.55, cor), B((.2, .14, .04), .3, 1.75, CINZA2)]
    if canhoes: o += [p for px, py, s in ((1.15, .46, 1), (-1.05, .46, -1), (-1.5, .44, -1)) for p in (B((.3, .18, .32), px, py, cor), *[B((.46, .035, .035), px + s * .34, py + .03, "#4A5158", q) for q in (-.07, .07)])]
    if num: o += [CARTAZ(num, x + d * 1.25 * e, y + .24 * e, z + .29 * e, .62 * e, .2 * e, 110, cor)]
    return o
def pesq(x, z, e=1.0, cor="#2F6FA8", d=1, y=0):
    """lagosteiro (genérico)"""
    B = lambda s, px, py, c, pz=0, **a: bloco([s[0] * e, s[1] * e, s[2] * e], [round(x + d * px * e, 3), round(y + py * e, 3), round(z + pz * e, 3)], c, **a)
    return [B((1.5, .3, .5), 0, .18, cor), B((.42, .22, .36), .85, .28, cor, tilt=[dict(atMs=0, value=d * .3)]), B((1.55, .05, .53), 0, .34, "#F2EFE8"), B((.46, .36, .36), -.4, .54, "#F2EFE8"), B((.36, .12, .37), -.38, .6, "#1C2632"), cil(.02 * e, .95 * e, .03 * e, [x + d * .2 * e, y + .8 * e, z], "#7A5A3E"), B((.75, .03, .03), .5, .95, "#7A5A3E", tilt=[dict(atMs=0, value=d * .55)]), B((.24, .15, .02), .2, 1.2, "#2A4A8E")]
def jang(x, z, e=1.0, y=0, gente=1):
    """jangada: troncos, vela triangular em degraus e jangadeiro"""
    o = [deitado(.055 * e, 1.5 * e, [x, y + .08 * e, round(z + (i - 1.5) * .11 * e, 3)], "#8E6440") for i in range(4)] + [cil(.02 * e, 1.5 * e, .025 * e, [x + .2 * e, y + .85 * e, z], "#6B4830")]
    o += [bloco([round((.95 - i * .115) * e, 3), .15 * e, .02], [round(x + (.2 - (.95 - i * .115) / 2) * e, 3), round(y + (.38 + i * .15) * e, 3), z], "#F4EEDD") for i in range(8)]
    return o + (homem(x + .5 * e, z + .02, "#C9A24B", .8 * e, 0, y + .12 * e) if gente else [])
def lag(x, y, z, e=1.0, d=1, cor=LAR, **a):
    """lagosta espinhosa (sem garras); d = para onde olha"""
    q = lambda px, py: [round(x + d * px * e, 3), round(y + py * e, 3), z]
    c2 = "#B8431C"
    o = [deitado(.17 * e, .5 * e, q(.12, .3), cor), bola(.17 * e, q(.38, .31), cor), *[deitado((.155 - i * .014) * e, .1 * e, q(-.18 - i * .115, .28 - i * .012), cor if i % 2 else c2) for i in range(5)], *[bloco([.26 * e, .03 * e, .12 * e], [q(-.82, .22)[0], q(0, .22)[1], round(z + w * .1 * e, 3)], c2) for w in (-1, 0, 1)]]
    o += [bola(.032 * e, [q(.48, .4)[0], q(0, .4)[1], round(z + w * .08 * e, 3)], PRETO) for w in (-1, 1)]
    o += [bloco([1.15 * e, .025 * e, .025 * e], [q(.95, .62)[0], q(0, .62)[1], round(z + w * .09 * e, 3)], c2, tilt=[dict(atMs=0, value=d * v)]) for w, v in ((1, .5), (-1, .72))]
    o += [bloco([.03 * e, .3 * e, .03 * e], [q(-.02 + i * .11, .13)[0], q(0, .13)[1], round(z + w * .19 * e, 3)], c2, tilt=[dict(atMs=0, value=(i - 1.5) * .22)]) for i in range(4) for w in (-1, 1)]
    return [dict(i, **a) for i in o]
def cang(x, z, e=1.0, y=.02, ave=None, **a):
    """canguru; ave = segundo em que ganha bico e asas (a piada)"""
    c, c2 = "#B5763E", "#E0B98A"
    o = [bola(.34 * e, [x, y + .55 * e, z], c), bola(.24 * e, [x + .05 * e, y + .9 * e, z], c), bola(.2 * e, [x + .1 * e, y + .58 * e, z + .19 * e], c2), cil(.09 * e, .3 * e, .13 * e, [x + .1 * e, y + 1.16 * e, z], c), bola(.15 * e, [x + .16 * e, y + 1.38 * e, z], c), bloco([.2 * e, .11 * e, .13 * e], [x + .3 * e, y + 1.34 * e, z], c2)]
    o += [bloco([.06 * e, .3 * e, .05 * e], [x + .1 * e, y + 1.62 * e, round(z + w * .08 * e, 3)], c) for w in (-1, 1)] + [bola(.022 * e, [x + .26 * e, y + 1.43 * e, z + .1 * e], PRETO)]
    o += [p for w in (-1, 1) for p in (bloco([.5 * e, .1 * e, .13 * e], [x + .14 * e, y + .06 * e, round(z + w * .2 * e, 3)], c), bloco([.13 * e, .4 * e, .13 * e], [x - .06 * e, y + .25 * e, round(z + w * .22 * e, 3)], c), bloco([.26 * e, .07 * e, .07 * e], [x + .3 * e, y + .88 * e, round(z + w * .16 * e, 3)], c, tilt=[dict(atMs=0, value=-.5)]))]
    o += [bloco([.85 * e, .12 * e, .12 * e], [x - .55 * e, y + .28 * e, z], c, tilt=[dict(atMs=0, value=.42)])]
    if ave is not None:
        t = dict(fromMs=k(ave)); o += [cil(0, .24 * e, .08 * e, [x + .48 * e, y + 1.36 * e, z], "#F2B32A", tilt=[dict(atMs=0, value=-P2)], **t)] + [bloco([.62 * e, .05 * e, .3 * e], [x - (.42 + i * .1) * e, y + (1.02 + i * .13) * e, z - .05 * e], "#F4EEDD", tilt=[dict(atMs=0, value=-.5 + i * .12)], **t) for i in range(4)]
    return [dict(i, **a) for i in o]
def aviao(x, y, z, e=1.0, d=1, cor="#9AA3AB", luz_=None):
    B = lambda s, px, py, c, pz=0, **a: bloco([s[0] * e, s[1] * e, s[2] * e], [round(x + d * px * e, 3), round(y + py * e, 3), round(z + pz * e, 3)], c, **a)
    o = [deitado(.15 * e, 1.5 * e, [x, y, z], cor), bola(.15 * e, [x + d * .75 * e, y, z], cor), B((.36, .05, 2.6), .2, .12, cor), B((.24, .04, .9), -.68, .08, cor), B((.26, .4, .04), -.7, .28, "#3F6A4A"), B((.22, .09, .2), .5, .13, "#1C2632")]
    o += [p for w in (-.6, .6) for p in (deitado(.09 * e, .4 * e, [round(x + d * .36 * e, 3), y + .1 * e, round(z + w * e, 3)], CINZA2), B((.02, .5, .05), .58, .1, "#2A2A2E", w))]
    return o + ([bola(.09 * e, [x + d * .86 * e, y - .05 * e, z], "#FFFBE8", glow=4, fromMs=k(luz_)), bola(.07 * e, [x + d * .3 * e, y, z + 1.2 * e], "#FFFBE8", glow=4, fromMs=k(luz_)), lz(0, x + d * .9 * e, y - .5, z + .4, 14, 6, "#FFF3CE", fromMs=k(luz_))] if luz_ is not None else [])
def torp(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (deitado(.14 * e, 1.5 * e, [x, y, z], "#9AA3AB"), bola(.14 * e, [x + .75 * e, y, z], "#C22A24"), bloco([.12 * e, .5 * e, .04], [x - .7 * e, y, z], CINZA2), bloco([.12 * e, .04, .5 * e], [x - .7 * e, y, z], CINZA2))]
def almir(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#F2F1EC", e, 1, y, "#4A4038") + [cil(.13 * e, .05 * e, .115 * e, [x, y + .8 * e, z], "#F2F1EC"), cil(.14 * e, .012, .14 * e, [x, y + .765 * e, z + .03 * e], PRETO), bola(.016 * e, [x, y + .79 * e, z + .12 * e], "#E2B84A", glow=.6), *[bloco([.06 * e, .02 * e, .1 * e], [x + d * .15 * e, y + .53 * e, z], "#E2B84A") for d in (-1, 1)]]]
def marujo(x, z, e=1.5, y=.02, pele=0, **a): return [dict(i, **a) for i in homem(x, z, "#E9ECEF", e, pele, y, None) + [cil(.12 * e, .05 * e, .1 * e, [x, y + .78 * e, z], "#FFFFFF"), bloco([.16 * e, .04 * e, .03], [x, y + .5 * e, z + .1 * e], "#22335C")]]
def pescf(x, z, e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#2F4A6E", e, 1, y, "#4A3424") + [cil(.11 * e, .04 * e, .125 * e, [x, y + .77 * e, z], "#22335C"), *[bloco([.03 * e, .022 * e, .02], [x + d * .03 * e, y + .625 * e, z + .125 * e], "#3A2A1C") for d in (-1, 1)]]]
def nuvem(x, y, z, e=1.0, cor="#B8C4CA"): return [bola(.5 * e, [x, y, z], cor), bola(.38 * e, [x + .5 * e, y - .06, z], cor), bola(.4 * e, [x - .5 * e, y - .08, z], cor)]
def alga(x, z, h=1.0): return [cil(.02, h, .05, [x, h / 2, z], "#2E7A52", tilt=[dict(atMs=0, value=.12)]), cil(.02, h * .7, .05, [x + .12, h * .35, z + .05], "#3E9A62", tilt=[dict(atMs=0, value=-.2)])]
def fundom(): return [bloco([12, 5, .1], [0, 2.3, -2.4], "#0B4256"), *[p for x, z, h in ((-3.2, -1.4, 1.5), (-2.4, -1.8, 1.1), (2.9, -1.5, 1.6), (3.6, -1.0, 1.0)) for p in alga(x, z, h)], *[bola(.35, [x, .1, z], "#6E6A5E") for x, z in ((-3.0, -1.0), (2.4, -1.4), (3.3, -.6))]]
def bande(x, y, z, pais, e=1.0):
    """bandeirinha: br (losango simplificado) ou fr"""
    m = [cil(.02 * e, 1.1 * e, .02 * e, [x - .4 * e, y - .1 * e, z], "#C9CCD2")]
    if pais == "fr": return m + [bloco([.25 * e, .5 * e, .03], [x + (i - 1) * .25 * e, y + .15 * e, z], c) for i, c in enumerate(("#2A4A8E", "#F2EFE8", "#C22A24"))]
    return m + [bloco([.75 * e, .5 * e, .03], [x, y + .15 * e, z], "#1F8A4A"), bloco([.3 * e, .3 * e, .035], [x, y + .15 * e, z], "#F2C230", tilt=[dict(atMs=0, value=math.pi / 4)]), disco(.1 * e, .05, [x, y + .15 * e, z], "#22408E")]
