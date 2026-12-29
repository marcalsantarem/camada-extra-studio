"""Peças 3D de pokemon-escondido. Maquetes simplificadas, fora de escala."""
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

# ---------------------------------------------------------------- Atari, 1982–2014 (aparelho e cartuchos genéricos, sem marca)
AREIA, AREIA2, BARR = "#C9A06A", "#A97B48", "#8E5A34"
SOL = dict(key="#FFE0A8", rim="#A9C8E8", background="#1C1712", ambient=.85, angle=.85, beam=.04, focus=[0, .8, 0])
OCASO = dict(key="#FF9A4A", rim="#6F86D0", background="#120A08", ambient=.6, angle=.85, beam=.06, focus=[0, .8, 0])
CEUD, CEUO, CEUN = [bloco([50, 30, .1], [0, 3.5, -3.7], c) for c in ("#7FB2D6", "#D08A4E", "#141C34")]; CEUJ = bloco([50, 30, .1], [0, 3.5, -9], "#7FB2D6")
ROT = ["#D8433A", "#E9A23B", "#3F8FC9", "#57A773", "#8E5AC0", "#E06A9A"]
def cart(x, y, z, e=1.0, rot="#D8433A", cor="#1E1D20", **a): return [dict(i, **a) for i in (bloco([.4 * e, .48 * e, .1 * e], [x, y + .24 * e, z], cor), bloco([.3 * e, .3 * e, .012], [x, y + .26 * e, z + .052 * e], "#C9CCD2"), bloco([.3 * e, .07 * e, .014], [x, y + .33 * e, z + .053 * e], rot))]
def cartd(x, y, z, e=1.0, rot="#D8433A", g=0.0, **a): return [dict(i, **a) for i in (bloco([.4 * e, .1 * e, .48 * e], [x, y + .05 * e, z], "#26252A", rotationY=g), bloco([.3 * e, .012, .3 * e], [x, y + .105 * e, z], rot, rotationY=g))]
def monte(x, z, n=60, r=1.2, h=.9, e=.5, sem=3, a=None, dur=2.0, y=.02):
    """montanha de cartuchos; com a, eles caem do alto a partir do segundo a"""
    q = random.Random(sem); o = []; n = int(n * 1.7)
    for i in range(n):
        t = 1 - math.sqrt(1 - (i + .5) / n) if a is None else (i + .5) / n; an = i * 2.39996; rr = (r * (1 - t) + .04) * q.uniform(.86, 1.04)
        px, pz, py = round(x + rr * math.cos(an), 3), round(z + rr * math.sin(an), 3), round(y + h * t * .96, 3)
        c = cartd(px, py, pz, e, q.choice(ROT), q.uniform(0, 3))
        if a is not None:
            s = a + t * dur; c = [dict(p, fromMs=k(s), moves=[dict(atMs=k(s), position=[p["position"][0], p["position"][1] + 2.6, p["position"][2]]), dict(atMs=k(s + .35), position=p["position"])]) for p in c]
        o += c
    return o + [cil(r * .08, h * .95, r * .94, [x, y + h * .475, z], "#232228", **({} if a is None else dict(fromMs=k(a + dur * .55))))]
def consoleat(x, y, z, e=1.0, c=True): return [bloco([1.2 * e, .2 * e, .8 * e], [x, y + .1 * e, z], "#1E1D20"), bloco([1.22 * e, .17 * e, .05 * e], [x, y + .1 * e, z + .4 * e], "#8A5226"), bloco([1.1 * e, .12 * e, .34 * e], [x, y + .25 * e, z - .2 * e], "#2A292E"), *[bloco([.035 * e, .09 * e, .035 * e], [x + d * e, y + .33 * e, z - .2 * e], "#C9CCD2") for d in (-.42, -.3, .3, .42)]] + (cart(x, y + .22 * e, z - .2 * e, .62 * e) if c else [])
def manche(x, y, z, e=1.0): return [bloco([.36 * e, .14 * e, .36 * e], [x, y + .07 * e, z], "#1E1D20"), cil(.035 * e, .32 * e, .045 * e, [x, y + .28 * e, z], "#0E0E10"), cil(.05 * e, .03 * e, .05 * e, [x - .12 * e, y + .15 * e, z + .12 * e], "#D8302A")]
def tvm(x, y, z, e=1.0, tela="#2E7FD0", **a): return [bloco([1.3 * e, 1.0 * e, .8 * e], [x, y + .5 * e, z], "#6B4226"), bloco([1.0 * e, .78 * e, .03], [x - .08 * e, y + .52 * e, z + .405 * e], tela, glow=1.2, **a), *[cil(.04 * e, .04, .04 * e, [x + .53 * e, y + (.7 - i * .16) * e, z + .41 * e], "#C9B27A") for i in range(2)], cil(.012, .6 * e, .012, [x - .15 * e, y + 1.25 * e, z], "#C9CCD2", tilt=[dict(atMs=0, value=.5)]), cil(.012, .6 * e, .012, [x + .15 * e, y + 1.25 * e, z], "#C9CCD2", tilt=[dict(atMs=0, value=-.5)])]
def rodas(xs, z, r=.2, y=.02): return [p for x in xs for p in (disco(r, .1, [x, y + r, z], PRETO), disco(r * .5, .11, [x, y + r, z], "#C9CCD2"))]
def carreta(x, z, e=1.0, cor="#C8452E", carga="#E4E0D4"):
    """carreta de lado, andando para a direita"""
    return [bloco([2.3 * e, 1.0 * e, .8 * e], [x - .75 * e, .9 * e, z], carga), bloco([2.32 * e, .1 * e, .82 * e], [x - .75 * e, .38 * e, z], "#3A3A40"), bloco([2.32 * e, .09 * e, .82 * e], [x - .75 * e, 1.0 * e, z], cor), bloco([.62 * e, .95 * e, .74 * e], [x + .82 * e, .78 * e, z], cor), bloco([.3 * e, .36 * e, .76 * e], [x + .98 * e, 1.0 * e, z], "#BFE0EE", glow=.2), bloco([.5 * e, .5 * e, .7 * e], [x + 1.32 * e, .52 * e, z], cor), cil(.03 * e, 1.1 * e, .03 * e, [x + .48 * e, 1.1 * e, z + .3 * e], "#C9CCD2"), *rodas([x - 1.6 * e, x - 1.15 * e, x + .4 * e, x + 1.3 * e], z + .4 * e, .2 * e)]
def trator(x, z, e=1.0, cor="#E0A81E"): return [bloco([1.2 * e, .5 * e, .7 * e], [x, .55 * e, z], cor), bloco([.55 * e, .6 * e, .62 * e], [x - .2 * e, 1.08 * e, z], cor), bloco([.4 * e, .34 * e, .64 * e], [x - .2 * e, 1.12 * e, z], "#2A3540"), bloco([.62 * e, .06 * e, .7 * e], [x - .2 * e, 1.41 * e, z], cor), *[p for d in (-.36, .36) for p in (bloco([1.3 * e, .34 * e, .2 * e], [x, .2 * e, z + d * e], "#26262A"), *[disco(.13 * e, .22 * e, [x + q * e, .2 * e, z + d * e], "#5A5A62") for q in (-.48, 0, .48)])], bloco([.1 * e, .75 * e, 1.1 * e], [x + .95 * e, .42 * e, z], "#9A9CA4"), bloco([.5 * e, .08 * e, .08 * e], [x + .72 * e, .4 * e, z + .3 * e], "#7A7C84"), cil(.04 * e, .4 * e, .04 * e, [x + .35 * e, .98 * e, z], "#3A3A40")]
def escavad(x, z, e=1.0, a=None, cor="#E0A81E"):
    o = [bloco([.9 * e, .5 * e, .7 * e], [x, .72 * e, z], cor), bloco([.4 * e, .55 * e, .3 * e], [x + .2 * e, 1.15 * e, z + .2 * e], "#2A3540"), *[bloco([1.2 * e, .32 * e, .2 * e], [x, .2 * e, z + d * e], "#26262A") for d in (-.34, .34)]]
    b = [bloco([1.3 * e, .16 * e, .16 * e], [x + .95 * e, 1.5 * e, z], cor, tilt=[dict(atMs=0, value=.75)]), bloco([1.1 * e, .13 * e, .13 * e], [x + 1.75 * e, 1.45 * e, z], cor, tilt=[dict(atMs=0, value=-1.05)]), bloco([.42 * e, .36 * e, .42 * e], [x + 2.0 * e, .85 * e, z], "#4A4A52")]
    return o + (anda(b, (a, 0, 0, 0), (a + .9, 0, -.45, 0), (a + 1.8, 0, .1, 0), (a + 2.7, 0, -.45, 0), (a + 3.6, 0, .1, 0)) if a is not None else b)
def deserto(cor=AREIA): return [bola(1.5, [-3.4, -.75, -2.6], AREIA2), bola(1.9, [3.6, -1.0, -2.8], AREIA2), bola(1.2, [.6, -.62, -3.0], cor), *[p for x, z, h in ((-2.6, -1.2, .9), (2.9, -1.0, .7)) for p in cacto(x, z, h)]]
def cacto(x, z, h=.8): return [cil(.09, h, .1, [x, .02 + h / 2, z], "#4E7A42"), bola(.09, [x, .02 + h, z], "#4E7A42"), *[p for d, q in ((-1, .5), (1, .62)) for p in (deitado(.055, .24, [x + d * .16, h * q, z], "#4E7A42"), cil(.055, .28, .055, [x + d * .27, h * q + .13, z], "#4E7A42"), bola(.055, [x + d * .27, h * q + .27, z], "#4E7A42"))]]
def crianca(x, z, cor="#D8433A", e=1.05, pele=1, cab="#5A3A24", y=.02, **a): return homem(x, z, cor, e, pele, y, cab, **a)
def avo(x, z, cor="#8E6AA8", e=1.45, y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y, "#E4E2DE") + [bola(.06 * e, [x, y + .82 * e, z - .05 * e], "#E4E2DE"), *[cil(.03 * e, .012, .03 * e, [x + d * .042 * e, y + .675 * e, z + .115 * e], "#C9A24B", tilt=[dict(atMs=0, value=0)]) for d in ()], bloco([.24 * e, .2 * e, .1 * e], [x + .22 * e, y + .3 * e, z + .1 * e], "#C98A1E")]]
def capac(x, z, cor="#E07A1E", e=1.5, y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y) + [cil(.09 * e, .09 * e, .135 * e, [x, y + .78 * e, z - .02], "#F2C230"), cil(.16 * e, .02 * e, .16 * e, [x, y + .74 * e, z], "#F2C230"), bloco([.3 * e, .035 * e, .02], [x, y + .34 * e, z + .15 * e], "#F2F06A", glow=.6)]]
def prat(x, z, w=2.2, n=3, cols=6, cheia=1.0, sem=1):
    r = random.Random(sem); o = [bloco([.06, 2.0, .4], [x + d * w / 2, 1.0, z], "#7A5A3E") for d in (-1, 1)]
    for i in range(n):
        y = .25 + i * .62; o += [bloco([w, .05, .42], [x, y, z], "#8E6B48")]
        for c in range(cols):
            if r.random() <= cheia: o += cart(round(x + (c - (cols - 1) / 2) * w / cols, 3), y + .02, z + .05, .78, r.choice(ROT))
    return o
def balcao(x=0, z=.2, w=2.6): return [bloco([w, .7, .6], [x, .37, z], "#5E4632"), bloco([w + .1, .06, .7], [x, .74, z], "#A9834E")]
def cesto(x, z, e=1.0): return [bloco([1.2 * e, .06 * e, .8 * e], [x, .1 * e, z], "#4A6A8A"), *[bloco([1.2 * e, .55 * e, .04], [x, .36 * e, z + d * .4 * e], "#5E86AE") for d in (-1, 1)], *[bloco([.04, .55 * e, .8 * e], [x + d * .6 * e, .36 * e, z], "#5E86AE") for d in (-1, 1)]]
def envelope(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bloco([.5 * e, .34 * e, .02], [x, y, z], "#F6EEDC"), bloco([.3 * e, .02, .022], [x - .1 * e, y + .06 * e, z], "#C9A86A", tilt=[dict(atMs=0, value=-.55)]), bloco([.3 * e, .02, .022], [x + .1 * e, y + .06 * e, z], "#C9A86A", tilt=[dict(atMs=0, value=.55)]))]
def jato(x, y, z, e=1.0): return [deitado(.2 * e, 1.7 * e, [x, y, z], "#F2F4F6"), bola(.2 * e, [x + .85 * e, y, z], "#F2F4F6"), bloco([.5 * e, .04 * e, 1.9 * e], [x - .05 * e, y - .06 * e, z], "#C9D2DC"), bloco([.34 * e, .5 * e, .05 * e], [x - .8 * e, y + .32 * e, z], "#C8452E", tilt=[dict(atMs=0, value=.35)]), bloco([1.5 * e, .04 * e, .01], [x, y - .02 * e, z + .2 * e], "#C8452E"), *[bola(.04 * e, [x + q * e, y + .06 * e, z + .185 * e], "#2A3540") for q in (-.4, -.2, 0, .2, .4)], deitado(.09 * e, .4 * e, [x - .5 * e, y + .16 * e, z + .22 * e], "#9AA4AE")]
def nuvem(x, y, z, e=1.0): return [bola(r * e, [x + d * e, y + q * e, z], "#F6F8FA") for r, d, q in ((.3, 0, 0), (.22, .32, -.04), (.2, -.3, -.05), (.18, .1, .14))]
def corte(h=2.6):
    """corte do lixão: terra, concreto, cartuchos"""
    return [bloco([6.4, .5, .9], [0, 2.35, -.2], AREIA2), bloco([6.4, .26, .92], [0, 1.97, -.2], "#A7A9A6"), bloco([6.4, .34, .9], [0, 1.67, -.2], BARR), bloco([6.4, 1.5, .8], [0, .75, -.2], "#9A6A44")]
def estrelas_(sem=1, n=50): r = random.Random(sem); return [bola(r.choice((.015, .02, .03)), [round(r.uniform(-6, 6), 2), round(r.uniform(1.6, 5), 2), -3.6], "#FFFFFF", glow=3) for _ in range(n)]
def placaq(x, y, z, e, i): return [bloco([e, e * .8, .03], [x, y + e * .4, z], "#F2EFE8"), *cart(x, y + e * .08, z + .05, e * 1.15, "#D8433A")]
def codigo(x, y, z, e=1.0): return monitor(x, y, z, e, jogo=False) + [bloco([w * e, .03 * e, .015], [round(x + (-.32 + d + w / 2) * e, 3), round(y + (.7 - i * .07) * e, 3), z + .335 * e], "#5BE58A", glow=1.6) for i, (d, w) in enumerate(((0, .3), (.06, .42), (.06, .25), (.12, .36), (.12, .2), (0, .16), (0, .4)))]
ROSA = "#F08DB0"
def salam(cor="#5A4A3A"): return [parede(cor), bloco([11, .9, .06], [0, .47, -1.42], "#4A3428"), bloco([11, .05, .1], [0, .93, -1.4], "#7A5A3E")]
def mar(cor="#143E5E", z0=0): return [bloco([12, .1, 5], [0, .03, z0], cor), *[bloco([r, .03, .05], [x, .09, z0 + d], "#6FB4D4") for r, x, d in ((.9, -2.4, 1.6), (.7, -.4, 1.9), (.8, 1.8, 1.5), (.6, 2.9, .9), (.7, -3.2, .8))]]
def navio(x, z, e=1.0, y=.05): return [bloco([3.0 * e, .5 * e, .8 * e], [x, y + .3 * e, z], "#22304A"), bloco([.5 * e, .36 * e, .7 * e], [x + 1.65 * e, y + .4 * e, z], "#22304A"), bloco([2.5 * e, .3 * e, .66 * e], [x - .1 * e, y + .7 * e, z], "#F2EFE8"), bloco([1.7 * e, .26 * e, .54 * e], [x - .1 * e, y + .98 * e, z], "#F2EFE8"), *[bola(.05 * e, [x + d * e, y + .7 * e, z + .33 * e], "#FFD27A", glow=1.5) for d in (-1.1, -.7, -.3, .1, .5, .9)], *[cil(.12 * e, .5 * e, .12 * e, [x + d * e, y + 1.32 * e, z], "#C8452E") for d in (-.6, -.1, .4)]]
def bes(x, y, z, e=1.0, cor="#4A2618", **a): return [dict(i, **a) for i in (bola(.16 * e, [x, y + .1 * e, z], cor), bola(.13 * e, [x + .1 * e, y + .1 * e, z], cor), bola(.09 * e, [x + .24 * e, y + .1 * e, z], "#2A1510"), bloco([.2 * e, .03 * e, .03 * e], [x + .4 * e, y + .18 * e, z], "#2A1510", tilt=[dict(atMs=0, value=.5)]), *[bloco([.02 * e, .1 * e, .02 * e], [x + d * e, y + .03 * e, z + q * e], "#2A1510") for d in (-.1, .04, .18) for q in (-.13, .13)])]
def luzinha(x, y, z, r=.16, **a): return [bola(r, [x, y, z], ROSA, glow=1.6, **a), dict(type="light", position=[x, y, z + .3], color=ROSA, intensity=5, distance=2.4, **a)]
def ped(x=0, z=0, w=1.0, h=.5): return [bloco([w, h, w * .8], [x, h / 2, z], "#4A4038"), bloco([w * 1.12, .06, w * .92], [x, h, z], "#6E6054")]
def taj(x, z, e=1.6, y=.02, **a): return homem(x, z, "#5E86AE", e, 1, y, "#17130F", **a)
def mori(x, z, e=1.6, y=.02, **a): return [dict(i, **a) for i in homem(x, z, "#3FA35B", e, 1, y, "#17130F") + [bloco([.07 * e, .045 * e, .02], [x + d * .045 * e, y + .675 * e, z + .118 * e], "#22252B") for d in (-1, 1)]]
def menina(x, z, cor="#A8325E", e=1.2, y=.02, **a): return [dict(i, **a) for i in homem(x, z, cor, e, 1, y, "#5A3A24") + [bola(.06 * e, [x + d * .13 * e, y + .72 * e, z - .02], "#5A3A24") for d in (-1, 1)]]
