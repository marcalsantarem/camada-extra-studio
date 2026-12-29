"""Peças 3D de muro-de-berlim. Maquetes simplificadas, fora de escala."""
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

# ---------------------------------------------------------------- a taça (recorte de foto real) e a sede da CBF, 1983 (simplificada, fora de escala)
OURO, VIDRO = "#E9B93A", "#BFE3EE"
def taca(c, x, y, z, h=.9, luz=True, **a):
    """a Jules Rimet recortada de foto real de réplica (imagens/taca.jpg é PNG transparente)"""
    return [dict(type="image", image=c.img("taca"), position=[x, y, z], height=h, cutout=True, **a)] + ([dict(type="light", position=[x, y + h * .8, z + .7], color="#FFD98A", intensity=2.2, distance=2.2, **a)] if luz else [])
def anda1(o, a, b, dx=0, dy=0, dz=0): return mov(o, a, b, dx, dy, dz)
def vitr(x=0, z=-1.2, y=.75, w=1.15, h=1.35, tira=None, cor="#7A4E2C"):
    """vitrine de parede: nicho escuro, moldura de madeira, brilho do vidro; tira = segundo em que a moldura e o vidro saem"""
    f = [*moldura(x, y + h / 2, z + .3, w, h, cor=cor, g=.13), *[bloco([.03, h * .5, .012], [x + d, y + h * .55, z + .31], "#FFFFFF", glow=.5, **inc(-.55)) for d in (-.25, -.12)]]
    if tira is not None: f = [dict(i, moves=[dict(atMs=k(tira), position=i["position"]), dict(atMs=k(tira + .9), position=[i["position"][0] + 1.05, i["position"][1] - .5, i["position"][2] + .35])]) for i in f]
    return [bloco([w, h, .04], [x, y + h / 2, z - .12], "#1E1814"), bloco([w, .06, .4], [x, y + .02, z + .05], "#3A2A1E"), *[bloco([.05, h, .4], [x + d * w / 2, y + h / 2, z + .05], "#2A1E16") for d in (-1, 1)], *f]
def cofrea(x=0, z=0, e=1.0):
    """cofre de porta aberta"""
    return [bloco([1.3 * e, 1.5 * e, .06], [x, .77 * e, z - .4 * e], "#2E363E"), *[bloco([.1 * e, 1.5 * e, .85 * e], [x + d * .62 * e, .77 * e, z], "#5A6672") for d in (-1, 1)], *[bloco([1.34 * e, .1 * e, .85 * e], [x, q * e, z], "#5A6672") for q in (.07, 1.5)], bloco([.12 * e, 1.4 * e, 1.0 * e], [x + .74 * e, .77 * e, z + .86 * e], "#6B7885"), disco(.17 * e, .06, [x + .66 * e, .85 * e, z + .9 * e], "#C9CCD2")]
def cofref(x=0, z=0, e=1.0): return [bloco([1.4 * e, 1.6 * e, .9 * e], [x, .82 * e, z], "#5A6672"), bloco([1.16 * e, 1.34 * e, .06], [x, .82 * e, z + .47 * e], "#74818E"), disco(.2 * e, .08, [x - .16 * e, .9 * e, z + .53 * e], "#C9CCD2"), disco(.05 * e, .12, [x - .16 * e, .9 * e, z + .55 * e], "#3A424A"), bloco([.3 * e, .07 * e, .08], [x + .3 * e, .9 * e, z + .53 * e], "#C9CCD2"), *[bloco([.08, .2 * e, .08], [x - .6 * e, q * e, z + .5 * e], "#3A424A") for q in (.42, 1.2)]]
def salac(cor="#6A5A48"): return [*salam(cor), *janela(-2.7, 1.75, -1.42, True, 1.0)]
def sede(abre=None, noite=True):
    """fachada da CBF: prédio alto, porta e letreiro"""
    j = [bloco([.34, .4, .03], [round(-1.5 + i * .6, 2), round(2.75 + n * .62, 2), -1.2], "#FFD27A" if (i * 3 + n * 5) % 7 == 0 and noite else "#26324A", glow=.9 if (i * 3 + n * 5) % 7 == 0 and noite else 0) for i in range(6) for n in range(4)]
    return [bloco([4.4, 6.5, .5], [0, 3.25, -1.5], "#8A7F70"), *j, *portam(0, -1.2, abre, 1.75, 1.15, "#4A3A2E", False), CARTAZ("CBF", 0, 2.18, -1.12, 1.3, .42, 190, "#1E7A4A"), *[bloco([3.0, 5.0 + d, .5], [d * 3.8, 2.6, -1.9], "#5E564C") for d in (-1, 1)], bloco([12, .05, 1.6], [0, .03, 1.5], "#33363C")]
def vigia(x, z, e=1.55, y=.02, fita=None, corda=None, **a):
    """João Batista Maia, vigia: camisa branca e gravata"""
    f = dict(a, **({"fromMs": k(fita)} if fita is not None else {})); g = dict(a, **({"fromMs": k(corda)} if corda is not None else {}))
    o = homem(x, z, "#E9E6DC", e, 0, y, "#17120E", "#22242A", **a)
    if fita is not None: o += [cil(.121 * e, .05 * e, .121 * e, [x, y + .675 * e, z], "#EFEDE6", **f)]
    if corda is not None: o += [cil(.125 * e, .025 * e, .18 * e, [x, y + q * e, z], "#B08A4E", **g) for q in (.24, .31, .38)]
    return o
def masc(x, z, cor="#26282E", e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y, "#17181C") + [cil(.121 * e, .09 * e, .121 * e, [x, y + .625 * e, z], "#17181C")]]
def peralta(x, z, e=1.55, y=.02, **a): return homem(x, z, "#D98A2B", e, 1, y, "#2E2119", **a)
def broa(x, z, e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#5E7A8E", e, 1, y, "#B9B4AC") + [cil(.125 * e, .05 * e, .125 * e, [x, y + .775 * e, z], "#5A4A3A"), bloco([.18 * e, .015 * e, .12 * e], [x, y + .755 * e, z + .12 * e], "#5A4A3A")]]
def barbudo(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#3F5A46", e, 1, y, "#17130F") + [bola(.088 * e, [x, y + .61 * e, z + .05 * e], "#17130F"), bola(.03 * e, [x, y + .632 * e, z + .122 * e], "#C98A6E")]]
def luizb(x, z, e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#A8486E", e, 1, y, "#3A2417") + [bloco([.13 * e, .035 * e, .03 * e], [x, y + .632 * e, z + .118 * e], "#3A2417")]]
def hernan(x, z, e=1.6, y=.02, **a): return homem(x, z, "#6A6F7C", e, 1, y, "#4A4038", "#C9A24B", **a)
def terno(x, z, cor="#26324E", e=1.6, y=.02, cab="#8A8580", **a): return homem(x, z, cor, e, 1, y, cab, "#8E2A32", **a)
def pickles(x, z, e=1.0, y=.02, **a):
    """vira-lata branco e preto, estilizado"""
    b, p = "#F4F1EA", "#1C1A1C"
    return [dict(i, **a) for i in (bloco([.62 * e, .26 * e, .26 * e], [x, y + .4 * e, z], b), bloco([.2 * e, .265 * e, .265 * e], [x - .16 * e, y + .4 * e, z], p), *[bloco([.08 * e, .3 * e, .08 * e], [x + d * .24 * e, y + .15 * e, z + q * .08 * e], b) for d in (-1, 1) for q in (-1, 1)], bola(.17 * e, [x + .42 * e, y + .6 * e, z], b), bola(.1 * e, [x + .4 * e, y + .66 * e, z + .1 * e], p), bloco([.17 * e, .1 * e, .12 * e], [x + .58 * e, y + .55 * e, z], b), bola(.035 * e, [x + .67 * e, y + .59 * e, z], p), *[bloco([.07 * e, .15 * e, .03], [x + .36 * e, y + .72 * e, z + d * .13 * e], p) for d in (-1, 1)], bola(.02 * e, [x + .55 * e, y + .66 * e, z + .1 * e], "#FFFFFF", glow=.5), cil(.1 * e, .04 * e, .1 * e, [x + .33 * e, y + .5 * e, z], "#C22A24"), bloco([.24 * e, .05 * e, .05 * e], [x - .4 * e, y + .54 * e, z], p, tilt=[dict(atMs=0, value=-.8)]))]
def embrulho(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.72 * e, .3 * e, .32 * e], [x, y + .16 * e, z], "#CFC9B8"), *[bloco([.5 * e, .02 * e, .01], [x, y + (.1 + j * .05) * e, z + .165 * e], "#6A6052") for j in range(4)], *[bloco([.03 * e, .32 * e, .34 * e], [x + d * .16 * e, y + .16 * e, z], "#A8804A") for d in (-1, 1)])]
def pecabra(x, y, z, e=1.0, g=.5, **a): return [dict(i, **a) for i in (bloco([1.1 * e, .06 * e, .06 * e], [x, y, z], "#B5302A", **inc(g)),)]
def barra(x, y, z, e=1.0, cor=OURO, **a): return [dict(i, **a) for i in (bloco([.56 * e, .16 * e, .28 * e], [x, y + .08 * e, z], cor, glow=.3), bloco([.46 * e, .02, .2 * e], [x, y + .165 * e, z], "#FFE08A", glow=.4))]
def sapato(x, y, z, e=1.0, tampa=True): return [bloco([.95 * e, .3 * e, .5 * e], [x, y + .15 * e, z], "#B07A46"), *( [bloco([1.0 * e, .08 * e, .55 * e], [x, y + .33 * e, z], "#8E5A34")] if tampa else []), bloco([.4 * e, .14 * e, .01], [x, y + .14 * e, z + .256 * e], "#EFE6D2")]
def chinelo(x, z, e=1.0, cor="#3F6FA8"): return [p for d in (-.11, .11) for p in (bloco([.15 * e, .04, .4 * e], [x + d * e, .05, z], cor), bloco([.16 * e, .07, .14 * e], [x + d * e, .1, z + .06 * e], "#2A4A78"))]
def forno(x=0, z=0, e=1.0): return [cil(.5 * e, .7 * e, .5 * e, [x, .37 * e, z], "#5A4A44"), cil(.36 * e, .03, .36 * e, [x, .73 * e, z], "#FFB02A", glow=2.6), dict(type="light", position=[x, 1.2 * e, z + .3], color="#FF9A2A", intensity=7, distance=3.4)]
def balanca2(x, y, z, e=1.0): return [cil(.03 * e, .7 * e, .05 * e, [x, y + .35 * e, z], "#C9A24B"), bloco([1.1 * e, .035 * e, .04 * e], [x, y + .7 * e, z], "#C9A24B"), *[p for d in (-1, 1) for p in (cil(.2 * e, .03, .16 * e, [x + d * .5 * e, y + .42 * e, z], "#C9A24B"), bloco([.012, .28 * e, .012], [x + d * .5 * e, y + .56 * e, z], "#8E7234"))]]
def bombom(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.22 * e, [x, y + .2 * e, z], OURO, glow=.35), bloco([.26 * e, .1 * e, .03], [x - .3 * e, y + .2 * e, z], OURO, glow=.3), bloco([.26 * e, .1 * e, .03], [x + .3 * e, y + .2 * e, z], OURO, glow=.3))]
def bombomab(x, y, z, e=1.0): return [bola(.2 * e, [x, y + .2 * e, z], "#4A2A1A"), bloco([.5 * e, .015, .4 * e], [x, y + .01, z], OURO, glow=.4)]
def lanche(x, y, z, e=1.0): return [cil(.16 * e, .07 * e, .18 * e, [x, y + .2 * e, z], "#D99A4E"), cil(.2 * e, .05 * e, .2 * e, [x, y + .13 * e, z], "#5A2E1C"), cil(.18 * e, .06 * e, .16 * e, [x, y + .06 * e, z], "#D99A4E")]
def tronco(x, z, e=1.0): return [bloco([1.0 * e, .1 * e, .7 * e], [x, .3 * e, z], "#6B4830"), bloco([1.0 * e, .1 * e, .1 * e], [x, .3 * e, z], "#4F3422")]
def lapide(x, z, t, cor="#8A8F99"): return [bloco([.62, .8, .14], [x, .42, z], cor), cil(.31, .14, .31, [x, .82, z], cor, tilt=[dict(atMs=0, value=0)]), CARTAZ(t, x, .5, z + .08, .54, .2, 110, "#3A3F4C")]
def loja(): return [parede("#8A7A5E"), bloco([3.6, 2.4, .08], [0, 1.25, -1.42], "#4A3A2A"), *[bloco([1.05, 1.2, .04], [d * 1.15, 1.0, -1.36], "#FFD98A", glow=.7) for d in (-1, 1)], bloco([.9, 1.75, .04], [0, .9, -1.36], "#2E2620"), CARTAZ("AURIMET", 0, 2.12, -1.3, 2.6, .48, 190, "#A8842A")]
def reguard(x, y, z, w=.6, h=.24): return [bloco([w, h, .5], [x, y, z], "#5E4632")]
def CARTAZ_(t, x, y, z, w, h, px, cor, a): return [CARTAZ(t, x, y, z, w, h, px, cor, fromMs=k(a))]
def quartoc(): return [bloco([2.6, .14, 1.3], [0, .72, -.1], "#6B4830"), bloco([2.5, .2, 1.24], [0, .88, -.1], "#F2F4F6"), bloco([1.6, .1, 1.3], [.45, 1.0, -.1], "#5E6A8E"), bloco([.6, .14, .8], [-.9, 1.03, -.1], "#FFFFFF"), bloco([.1, 1.5, 1.34], [-1.32, .77, -.1], "#4F3422"), *[bloco([.1, .66, .1], [x, .34, z], "#4F3422") for x in (-1.24, 1.24) for z in (-.65, .48)]]
def deitadoc(): return [bola(.2, [-.88, 1.24, -.1], "#F0C6A6"), bloco([1.6, .22, .6], [.35, 1.12, -.1], "#5E6A8E"), CARTAZ("Z z z", -.4, 1.6, -.2, .6, .24, 120, "#2F5C8E")]
def expo(c): return [*salam("#6E5A4A"), *[p for i, x in enumerate((-2.6, -1.1, 1.1, 2.6)) for p in quadro(c, "penny" if i % 2 else "albumselo", x, 1.75, -1.4, .75, g=.05)]]
def vitri(c, x, z, some=None, aberta=False):
    v = [bloco([.9, .75, .7], [x, .39, z], "#4A2E22"), bloco([.96, .05, .76], [x, .78, z], "#C9A24B"), *[bloco([.03, .95, .03], [x + a * .44, 1.27, z + b * .34], "#C9A24B") for a in (-1, 1) for b in (-1, 1)], bloco([.94, .05, .74], [x, 1.76, z], "#C9A24B")]
    if aberta: v += [bloco([.04, .9, .5], [x + .5, 1.27, z + .6], "#C9A24B")]
    if some is None: v += taca(c, x, .81, z, .85)
    elif some > 0: v += taca(c, x, .81, z, .85, untilMs=k(some))
    return v + [bloco([.012, .5, .012], [x - .3, 1.3, z + .36], "#FFFFFF", glow=.6, **inc(-.5))]
def guarda(x, z, e=1.55, **a): return [dict(i, **a) for i in homem(x, z, "#1E2A46", e, 1, .02, "#5A3A24") + [cil(.1 * e, .13 * e, .125 * e, [x, .02 + .8 * e, z], "#17181C"), bola(.1 * e, [x, .02 + .86 * e, z], "#17181C"), bola(.022 * e, [x, .02 + .82 * e, z + .12 * e], "#D9D9D9", glow=.6)]]
def malad(x, y, z): return [bloco([1.2, .14, .7], [x, y + .08, z], "#3A2A1E"), bloco([1.1, .02, .6], [x, y + .16, z], "#F1EBD8"), *[p for i in range(3) for j in range(2) for p in nota(x - .35 + i * .35, y + .2, z - .14 + j * .28, .62, untilMs=k(31.3))], *[bloco([.3, .03, .2], [x - .35 + i * .35, y + .19, z - .14 + j * .28], "#FFFFFF", fromMs=k(31.3)) for i in range(3) for j in range(2)], bloco([1.2, .75, .06], [x, y + .5, z - .42], "#3A2A1E")]
def casapap(): return [bloco([2.6, 2.0, .9], [0, 1.02, -.6], "#B98A58"), *[bloco([1.7, .08, 1.0], [d * .68, 2.36, -.6], "#A0744A", **inc(d * -.5)) for d in (-1, 1)], bloco([.14, 1.9, .02], [-1.1, 1.0, -.14], "#D9B88A"), bloco([.14, 1.9, .02], [1.1, 1.0, -.14], "#D9B88A"), bloco([1.3, 1.6, .12], [0, .84, -.12], "#5A6672"), bloco([1.1, 1.4, .06], [0, .84, -.04], "#74818E"), disco(.2, .08, [-.1, .9, .03], "#C9CCD2"), *[bloco([.1, .18, .1], [-.62, q, 0], "#3A424A") for q in (.4, 1.3)]]
def barv(): return [*salam("#5A3A2E"), bloco([3.4, .06, .3], [0, 1.9, -1.3], "#6B4830"), *[p for i in range(9) for p in garrafa(-1.5 + i * .37, 1.93, -1.3, .55)], CARTAZ("BAR", 2.6, 2.1, -1.38, .9, .4, 170, "#8E2A2A")]
def cartas(): return [bloco([.16, .012, .22], [x, .635, z], "#FBF8EE", rotationY=r) for x, z, r in ((-.2, .45, .3), (0, .3, -.2), (.18, .5, .5), (.05, .55, .1))] + [bloco([.05, .014, .05], [x, .637, z], q) for x, z, q in ((-.2, .45, "#D3342B"), (0, .3, "#17181C"), (.18, .5, "#D3342B"))]
def tvv(c, x, z, f="t_ergue"): return [bloco([1.3, .5, .6], [x, .27, z], "#5B3B26"), bloco([1.35, .95, .5], [x, 1.0, z], "#3A2A1E"), *[dict(type="image", image=c.img(f), position=[x, .6, z + .28], height=.62)], *[bloco([.02, .5, .02], [x + d * .12, 1.7, z], "#C9CCD2", **inc(-d * .5)) for d in (-1, 1)], dict(type="light", position=[x, 1.1, z + 1.0], color="#8FB0FF", intensity=1.6, distance=2.4)]
def bolaf(x, y, z, r=.16): return [bola(r, [x, y, z], "#F4F1EA"), *[bola(r * .3, [x + a * r * .8, y + b * r * .8, z + .55 * r], "#17181C") for a, b in ((0, 0.05), (.8, .5), (-.8, .5), (.5, -.85), (-.5, -.85))]]
def mapap(): return [bloco([1.5, .02, .9], [0, .64, .1], "#E9E2CC"), *[bloco([a, .015, b], [x, .655, z], "#2F5C8E") for a, b, x, z in ((1.2, .03, 0, -.2), (1.2, .03, 0, .42), (.03, .62, -.6, .11), (.03, .62, .6, .11), (.03, .36, -.1, -.02), (.5, .03, .35, .12))], bola(.05, [.4, .68, -.05], "#D3342B", glow=.8, fromMs=k(44.6)), *[bloco([.1, .014, .03], [-.45 + i * .16, .657, .28], "#D3342B", fromMs=k(43.9 + i * .15)) for i in range(5)]]
def elevador(): return [parede("#4A4F5A", 11, 3.4), bloco([1.9, 2.3, .1], [0, 1.17, -1.4], "#8A8F99"), bloco([1.6, 2.1, .06], [0, 1.07, -1.33], "#C9B98A", glow=.25), *[bloco([.1, 2.2, .14], [d * .88, 1.1, -1.26], "#5A6672") for d in (-1, 1)], dict(type="light", position=[0, 2.0, -.6], color="#FFE0A0", intensity=3, distance=3)]
def grade(): return [parede("#3A3E46"), *[cil(.03, 2.5, .03, [-2.7 + i * .45, 1.27, .55], "#8A8F99") for i in range(13)], bloco([5.6, .08, .08], [0, 2.5, .55], "#8A8F99"), bloco([5.6, .08, .08], [0, .1, .55], "#8A8F99")]
def jornalv(x, y, z): return [bloco([.75, .5, .03], [x, y + .15, z + .05], "#EDE8DA"), *[bloco([.6, .02, .01], [x, y + .3 - i * .08, z + .07], "#6A6052") for i in range(5)]]
def tribunal(): return [bloco([2.6, 1.3, .6], [0, .67, -1.0], "#5B3B26"), bloco([2.7, .08, .7], [0, 1.35, -1.0], "#8E6440"), *homem(0, -1.25, "#17181C", 1.5, 1, .72, "#B9B4AC"), bloco([1.2, .75, .1], [0, .4, .8], "#6B4830")]
def taca_deitada(c): return [bloco([1.05, .2, .5], [.1, .13, .35], "#8E6B48"), *taca(c, .1, .2, .35, .46)]
def basea(x, y, z, e=1.0, nomes=False):
    """a primeira base, de pedra azul (lápis-lazúli), octogonal no original; aqui simplificada"""
    return [cil(.3 * e, .36 * e, .3 * e, [x, y + .19 * e, z], "#2A4FA8"), cil(.32 * e, .04 * e, .32 * e, [x, y + .02 * e, z], "#1E3A80"), cil(.31 * e, .03 * e, .31 * e, [x, y + .37 * e, z], "#4A72C8"), *([CARTAZ("URUGUAY 1930", x, y + .2 * e, z + .33 * e, .42 * e, .11 * e, 60, "#6E5212")] if nomes else [bloco([.3 * e, .08 * e, .02], [x, y + .2 * e, z + .3 * e], "#C9A24B", glow=.3)])]
def estante(x, z): return [bloco([2.2, .06, .4], [x, .96, z], "#6B4830"), bloco([2.2, .06, .4], [x, 2.15, z], "#6B4830"), *[bloco([.06, 2.2, .4], [x + d * 1.08, 1.1, z], "#5B3B26") for d in (-1, 1)], *[bloco([.1, .3 + (i % 3) * .06, .24], [x + .5 + i * .11, 1.16 + (i % 3) * .03, z], ("#8E2A32", "#2F5C8E", "#3E5A4C", "#C9A24B")[i % 4]) for i in range(5)], bloco([2.1, .8, .38], [x, .45, z], "#5B3B26")]
def trofeus(x, y, z): return [p for i, (d, h) in enumerate(((-.18, .5), (.2, .62))) for p in (cil(.06, .05, .13, [x + d, y + .03, z], "#4A2E1E"), cil(.03, h * .5, .04, [x + d, y + .05 + h * .25, z], "#D9D4C6"), cil(.15, h * .45, .05, [x + d, y + .05 + h * .7, z], "#D9D4C6" if i else OURO))]

# ---------------------------------------------------------------- Muro de Berlim
CONC, FARDA, LARANJA = "#B4B0A6", "#5C6654", "#A8642E"
NOVEMB = dict(NOITE, background="#0B1220", ambient=1.05, focus=[0, .9, 0])
CINZAS = ("#7E8288", "#8E8A80", "#6E7278")
def murob(z=-1.0, n=8, w=1.2, h=1.9, x0=None, cor=CONC, grafite=False, e=1.0, y=0):
    """trecho do Muro: placas de concreto com o tubo redondo em cima"""
    x0 = -(n - 1) * w / 2 if x0 is None else x0; o = []
    for i in range(n):
        x = x0 + i * w; o += [bloco([w * .97, h, .14], [x, y + h / 2, z], cor), deitado(.13, w * .99, [x, y + h + .05, z], "#C6C2B8")]
        if grafite: o += [bloco([w * (.3 + .12 * (i % 3)), .26 + .1 * (i % 2), .02], [x - .15 + .1 * (i % 4), y + .55 + .33 * (i % 3), z + .08], ("#D3342B", "#2F6FB8", "#F2C230", "#3FA35B", "#E07AA8")[i % 5]), bola(.13, [x + .3, y + .5 + .25 * (i % 2), z + .05], ("#F2C230", "#D3342B", "#4C8FD6")[i % 3])]
    return o
def torreb(x, z, e=1.0, luz_=True): return [cil(.2 * e, 1.8 * e, .24 * e, [x, .9 * e, z], CONC), bloco([.9 * e, .5 * e, .9 * e], [x, 2.05 * e, z], "#D0CCC0"), bloco([.92 * e, .2 * e, .92 * e], [x, 2.1 * e, z], "#22303E", **({"glow": .3} if luz_ else {})), bloco([1.0 * e, .06 * e, 1.0 * e], [x, 2.33 * e, z], "#8A8F99"), bola(.09 * e, [x + .3 * e, 2.45 * e, z + .3 * e], "#FFE9A8", glow=2.4)]
def aramef(z=0, x0=-3.4, x1=3.4, h=1.1, y=.02):
    n = 7; p = (x1 - x0) / (n - 1)
    return [cil(.035, h, .035, [x0 + i * p, y + h / 2, z], "#5B4636") for i in range(n)] + [bloco([x1 - x0, .018, .018], [(x0 + x1) / 2, y + h * q, z], "#C9CCD2") for q in (.3, .55, .8, .98)] + [bloco([.018, .1, .018], [x0 + (i + .5) * (x1 - x0) / 26, y + h * (.3 if i % 2 else .8), z], "#C9CCD2") for i in range(26)]
def fardado(x, z, e=1.55, y=.02, cor=FARDA, chefe=False, **a):
    """guarda da fronteira, simplificado"""
    return [dict(i, **a) for i in homem(x, z, cor, e, 1, y, "#4A3626") + [cil(.13 * e, .06 * e, .115 * e, [x, y + .79 * e, z], cor), cil(.12 * e, .02, .12 * e, [x, y + .755 * e, z], "#2F6B3A"), bloco([.16 * e, .015, .08 * e], [x, y + .75 * e, z + .1 * e], PRETO), bloco([.3 * e, .03 * e, .02], [x, y + .3 * e, z + .165 * e], "#3A2A1E"), *([bola(.02 * e, [x + d * .1 * e, y + .52 * e, z + .1 * e], OURO, glow=.6) for d in (-1, 1)] if chefe else [])]]
def jagerb(x, z, e=1.62, nome=None, **a): return fardado(x, z, e, chefe=True, cor="#66705C", **a) + (CARTAZ_N("JÄGER", x, .7, z + .42, nome) if nome is not None else [])
def schabb(x, z, e=1.6, y=.02, nome=None, **a): return homem(x, z, "#6E6A72", e, 1, y, "#6E5236", "#3A3E5E", **a) + (CARTAZ_N("SCHABOWSKI", x, .7, z + .5, nome, 1.15) if nome is not None else [])
def krenzb(x, z, e=1.62, nome=None, **a): return homem(x, z, "#3E3A56", e, 1, .02, "#5A4632", "#8E2A32", **a) + (CARTAZ_N("KRENZ", x, .7, z + .42, nome) if nome is not None else [])
def CARTAZ_N(t, x, y, z, a, w=.8): return [CARTAZ(t, x, y, z, w, .24, 120, "#22335C", **({"fromMs": k(a)} if a else {}))]
def micro(x, y, z, e=1.0): return [cil(.012 * e, .26 * e, .012 * e, [x, y + .13 * e, z], "#2A2E36"), bola(.04 * e, [x, y + .29 * e, z], "#17181C"), cil(.06 * e, .02, .07 * e, [x, y + .01, z], "#2A2E36")]
def salap(cor="#8E5A3A"): return [parede(cor), *[bloco([.05, 3.2, .06], [-4.8 + i * .6, 1.6, -1.44], "#7A4A2E") for i in range(17)]]
def coletivab(c, nome=None, vazio=False, papel=False):
    """a mesa da entrevista coletiva"""
    o = [*salap(), bloco([5.2, .8, .7], [0, .42, .1], "#7A4A2A"), bloco([5.4, .06, .85], [0, .84, .1], "#A8703E")]
    for x in (-1.7, 1.7): o += homem(x, -.55, "#3A4250" if x < 0 else "#4E4A44", 1.5, 1, .1, "#8A8580", "#26324E")
    o += [] if vazio else homem(0, -.55, "#6E6A72", 1.6, 1, .1, "#6E5236", "#3A3E5E")
    o += [p for x in (-1.9, -.45, .45, 1.5) for p in micro(x, .87, .25)] + [p for x in (-1.2, 1.1) for p in copo(x, .87, .2, .8)]
    if nome is not None: o += [CARTAZ("SCHABOWSKI", 0, .56, .58, 1.3, .28, 120, "#22335C", **({"fromMs": k(nome)} if nome else {}))]
    return o + (folha(.32, 1.12, .12, .3, .4, 4) if papel else [])
def plateia(z=1.2, n=7, dorme=False):
    r = []
    for i in range(n):
        x = (i - (n - 1) / 2) * .72; r += [bloco([.5, .7, .1], [x, .4, z + .22], "#9E2A2A"), *civil(x, z, ("#3E4A5E", "#6A4A3A", "#4A5A4A", "#5A4A5E")[i % 4], 1.25)]
    return r
def telef(x, y, z, e=1.0, cor="#C9BFA4"): return [bloco([.4 * e, .14 * e, .36 * e], [x, y + .07 * e, z], cor), disco(.1 * e, .03, [x, y + .15 * e, z + .1 * e], "#F1EBD8"), bloco([.5 * e, .07 * e, .1 * e], [x, y + .23 * e, z - .06 * e], cor), *[bola(.07 * e, [x + d * .22 * e, y + .2 * e, z - .06 * e], cor) for d in (-1, 1)]]
def mao_fone(x, z, e=1.6, y=.02, cor="#26282E"): return [bloco([.045 * e, .2 * e, .06 * e], [x + .125 * e, y + .66 * e, z + .03 * e], cor), bola(.035 * e, [x + .125 * e, y + .76 * e, z + .04 * e], cor), bola(.035 * e, [x + .12 * e, y + .57 * e, z + .06 * e], cor), bola(.05 * e, [x + .16 * e, y + .64 * e, z + .03 * e], "#F0C6A6"), bloco([.012, .45, .012], [x + .13 * e, y + .38 * e, z + .1 * e], cor)]
def cancela(x=0, z=.2, w=3.6, sobe=None, y=.95):
    """a cancela listrada; sobe=(início, fim) em segundos"""
    x0 = x - w / 2; o = [bloco([.24, 1.05, .24], [x0, .53, z], "#E9E4D4"), bloco([.18, .95, .18], [x + w / 2, .48, z], "#8A8F99")]
    n = 9
    for i in range(n):
        d = (i + .5) * w / n; b = bloco([w / n * .99, .13, .1], [round(x0 + d, 3), y, z + .16], "#D3342B" if i % 2 == 0 else "#F4F1EA")
        if sobe:
            a, f = sobe; q = [1.32 * j / 6 for j in range(7)]; t = [a + (f - a) * j / 6 for j in range(7)]
            b = dict(b, tilt=[dict(atMs=k(tt), value=v) for tt, v in zip(t, q)], moves=[dict(atMs=k(tt), position=[round(x0 + d * math.cos(v), 3), round(y + d * math.sin(v), 3), z + .16]) for tt, v in zip(t, q)])
        o.append(b)
    return o
def guarita(x, z, e=1.0): return [bloco([1.1 * e, 1.7 * e, .9 * e], [x, .86 * e, z], "#C9C2AE"), bloco([.7 * e, .6 * e, .02], [x, 1.1 * e, z + .46 * e], "#FFD98A", glow=1.4), bloco([1.3 * e, .1 * e, 1.1 * e], [x, 1.75 * e, z], "#5A5F6E")]
def ponte(z=-1.9): 
    """os arcos de aço da ponte da rua Bornholmer"""
    o = [bloco([10, .12, .3], [0, .1, z], "#4A505A")]; n = 16
    for i in range(n):
        a, b = [(-4.6 + 9.2 * j / n, 2.7 * math.sin(math.pi * j / n) + .15) for j in (i, i + 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]); o.append(bloco([L * 1.06, .16, .16], [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z], "#5E6672", **inc(math.atan2(b[1] - a[1], b[0] - a[0]))))
        if i: o.append(bloco([.06, a[1], .06], [a[0], a[1] / 2, z], "#5E6672"))
    return o
ROUPAS = ("#3E4A5E", "#7A3A34", "#4A6A4E", "#C9A24B", "#5A4A6E", "#8E8A80", "#2F5C8E")
def multi(linhas=4, n=11, z0=-1.3, dz=.42, dx=.46, e=1.35): return povo(linhas, n, dx, z0, dz, ROUPAS, None, e)
def passagem(sobe=None, gente=True, w=3.6, g=True):
    """a passagem da rua Bornholmer: ponte, guarita, cancela, multidão atrás"""
    return [*ponte(-2.6), *(multi(4, 9, -1.75, .4, .46) if gente else []), *guarita(-2.75, -.2), *guarita(2.75, -.2), *cancela(0, .15, w, sobe), dict(type="light", position=[-2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6), dict(type="light", position=[2.2, 2.4, 1.2], color="#FFD98A", intensity=7, distance=6)]
def papelg(a=None, b=None, dx=.95): return [dict(i, position=[i["position"][0] + dx, *i["position"][1:]]) for i in papelg_(a, b)]
def papelg_(a=None, b=None):
    """o papel do porta-voz, grande e simplificado (a palavra de cima e a data de baixo)"""
    return [bloco([2.3, 2.9, .05], [0, 1.55, -.3], "#F1EBD8"), *[bloco([1.7 - .3 * (i % 3 == 2), .05, .02], [-.05 - .1 * (i % 3 == 2), 2.02 - i * .16, -.26], "#8A8270") for i in range(7)], *([CARTAZ("IMEDIATAMENTE", 0, 2.55, -.24, 1.9, .36, 130, VM, fromMs=k(a))] if a is not None else [bloco([1.5, .07, .02], [0, 2.55, -.26], "#5A5344")]), *([CARTAZ("SÓ EM 10 DE NOVEMBRO", 0, .52, -.24, 1.95, .34, 105, "#22335C", fromMs=k(b))] if b is not None else [bloco([1.2, .06, .02], [0, .55, -.26], "#5A5344")])]
def carimb(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.13 * e, [x, y + .52 * e, z], "#6B3A22"), cil(.05 * e, .3 * e, .07 * e, [x, y + .32 * e, z], "#6B3A22"), bloco([.4 * e, .12 * e, .3 * e], [x, y + .12 * e, z], "#3A2A1E"), bloco([.36 * e, .04 * e, .26 * e], [x, y + .03 * e, z], "#8E2A5E"))]
def passap(x, y, z, e=1.0, marca=None): return [bloco([1.1 * e, .05, .8 * e], [x, y, z], "#2A4A78"), bloco([1.02 * e, .02, .72 * e], [x, y + .035, z], "#E6EFE2"), bloco([.3 * e, .015, .36 * e], [x - .3 * e, y + .05, z], "#B9B4AC"), *[bloco([.4 * e, .015, .03], [x + .2 * e, y + .05, z - .22 * e + i * .1 * e], "#6A6052") for i in range(3)], *([bloco([.34 * e, .02, .2 * e], [x + .22 * e, y + .055, z + .2 * e], "#C0308A", glow=.6, fromMs=k(marca))] if marca is not None else [])]
def cachorro(x, z, e=1.0): return [dict(i, color={"#F4F1EA": "#8A5E36", "#1C1A1C": "#2A2320"}.get(i.get("color"), i.get("color"))) for i in pickles(x, z, e)]
def antena(x, y, z, e=1.0): return [cil(.015, .5 * e, .015, [x, y + .25 * e, z], "#C9CCD2"), *[bloco([(.42 - .08 * i) * e, .02, .02], [x, y + (.28 + .09 * i) * e, z], "#C9CCD2") for i in range(3)]]
def maestro(x, z, e=1.6): return homem(x, z, "#17171B", e, 1, .12, "#D9D4CC", "#17171B") + [bloco([1.0, .12, .8], [x, .07, z], "#6B4830"), bloco([.02, .42, .02], [x + .36, 1.25, z + .2], "#F4F1EA", glow=.4, **inc(-.7)), bola(.06, [x + .24, 1.1, z + .18], "#F0C6A6"), bola(.06, [x - .34, 1.05, z + .18], "#F0C6A6")]
def coro(z=-1.0): return [p for l in range(3) for i in range(9) for p in ([bloco([4.8, .22 * (l + 1), .4], [0, .11 * (l + 1), z - l * .4], "#4F3422")] if i == 0 else []) + pessoa((i - 4) * .52, z - l * .4, "#F2EFE8" if i % 2 else "#26282E", i % 4, 1.2, .22 * (l + 1))]
def tunelb():
    """corte do chão: o Muro em cima, o túnel embaixo"""
    t = "#6A4C34"
    return [bloco([8, .5, 1.2], [0, .25, -.6], t), bloco([8, .55, .3], [0, .75, -1.05], "#2A1C14"), bloco([8, .5, 1.2], [0, 1.25, -.6], t), bloco([8, .06, 1.2], [0, 1.53, -.6], "#6E7A58"), *murob(-.6, 3, .9, 1.0, y=1.55), *[cil(.035, .5, .035, [x, .75, -.1], "#A9834E") for x in (-3, -2, -1, 0, 1, 2, 3)], *[bola(.05, [x, .95, -.3], "#FFD27A", glow=2.4) for x in (-2.5, -.5, 1.5)]]
def rastej(x, e=.9, cor="#5A6A7E"): return [deitado(.1 * e, .55 * e, [x, .64, -.35], cor), bola(.12 * e, [x + .4 * e, .7, -.35], "#F0C6A6"), bola(.12 * e, [x + .385 * e, .74, -.37], "#3A2A1C")]
def casax():
    """a analogia: porta da frente trancada, parede dos fundos arrancada"""
    return [bloco([.14, 2.0, 1.8], [1.3, 1.0, -.4], "#C98A5E"), bloco([.06, 1.4, .8], [1.4, .72, -.3], "#5A3826"), bloco([3.2, .1, 1.9], [-.2, 2.05, -.4], "#8E4A34"), bloco([2.8, 2.0, .1], [-.1, 1.0, -1.25], "#D9B88A"), cil(.09, .2, .09, [1.5, .75, .02], OURO), bloco([.3, .26, .16], [1.52, .62, .06], OURO, glow=.4), *[bloco([.22, .16, .3], [-1.9 - .25 * (i % 4), .1 + .14 * (i // 4), -.6 + .3 * (i % 3)], "#B07A56") for i in range(8)], *mesa(.1, -.5, .8, .5, .5)]
def antenado(): return [*predios(-1.4, 5, 9, .85, (1.0, 1.9), CINZAS), *[p for i in range(9) for p in antena((i - 4) * .85, 1.75 + .1 * (i % 3), -1.3, 1.0)]]
def jantar(c, cai=None): return [*mesa(.1, .55, 1.7, .7, .56, "#7A7468"), *(lanche(-.25, .6, .6, .9) if cai is None else [dict(i, moves=[dict(atMs=k(cai), position=i["position"]), dict(atMs=k(cai) + 350, position=[i["position"][0] - .1, i["position"][1] + .35, i["position"][2]]), dict(atMs=k(cai) + 800, position=[i["position"][0] - .25, i["position"][1], i["position"][2] + .1])]) for i in lanche(-.25, .6, .6, .9)]), *telef(.65, .59, .55, .8)]
def criancas(): return [bloco([2.6, .3, 1.3], [0, .3, -.1], "#6B4830"), bloco([2.5, .2, 1.24], [0, .52, -.1], "#F2F4F6"), bloco([2.5, .16, .8], [0, .68, .15], "#7A8EB8"), *[p for x, q in ((-.55, "#5A3A24"), (.55, "#C9A24B")) for p in (bloco([.7, .14, .4], [x, .68, -.5], "#FFFFFF"), bola(.17, [x, .84, -.42], "#F0C6A6"), bola(.17, [x, .88, -.47], q))], CARTAZ("Z z z", 0, 1.5, -.6, .7, .26, 130, "#2F5C8E")]
