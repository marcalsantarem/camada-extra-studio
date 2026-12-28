"""Peças 3D de tetris-uniao-sovietica. Maquetes simplificadas, fora de escala."""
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
