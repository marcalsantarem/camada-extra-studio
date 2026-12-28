"""Peças 3D próprias e atalhos de biblioteca-alexandria. Biblioteca, navios, vulcão e máquinas são maquetes simplificadas."""
import random
from kit import *
VM, PRETO, CREME, NIGHT = "#B8322B", "#17181C", "#E9E4D4", "#04060C"
PAP, PAP2, PEDR, MARM, CARV, OCRE2 = "#E2CB94", "#CDB074", "#CDBE9E", "#E6E0D2", "#1C1A1B", "#C9A368"
P2 = math.pi / 2
SOL = dict(key="#FFE2B0", rim="#FFB35C", background="#1B1410", ambient=.75, angle=.8, beam=.06, focus=[0, .8, 0])
DENTRO = dict(key="#FFC98A", rim="#8FA6E0", background="#0F0B0A", ambient=.55, angle=.75, beam=.08, focus=[0, .8, 0])
FOGO = dict(key="#FF9A4A", rim="#5C78B8", background="#0C0806", ambient=.5, angle=.8, beam=.05, focus=[0, .7, 0])
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .6, 0])
MARE = dict(key="#FFE2B0", rim="#4FA7E8", background="#0B1826", ambient=.85, angle=.85, beam=.05, focus=[0, .6, 0])
F31 = dict(fov=31, blur=1.1)
ALE, SIENA, ATE, ROM, HER = [29.92, 31.2], [32.9, 24.09], [23.73, 37.97], [12.5, 41.9], [14.35, 40.81]
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def mais(o, dx=0, dy=0, dz=0, **a): return [dict(i, position=[round(i["position"][0] + dx, 3), round(i["position"][1] + dy, 3), round(i["position"][2] + dz, 3)], **a) for i in o]
def deitado(r, l, pos, cor, **x): return cil(r, l, r, pos, cor, tilt=[dict(atMs=0, value=P2)], **x)
def disco(r, esp, pos, cor, **x): return cil(r, esp, r, pos, cor, tilt=[dict(atMs=0, value=P2)], rotationY=P2, **x)
def imp(c, f, w, h, leg=None, presa="nada", **z): return grupo(P("FotoImpressa", 0, 0, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})))
def pista(c, px, py, f, a, leg=None, giro=0, w=350, h=250, **z): return dict(x=px, y=py, giro=giro, emMs=c.r(a), conteudo=imp(c, f, w, h, leg, **z))
def camada(t, c=34): return txt(t, c)

def rolo(x, y, z, l=.7, r=.09, cor=PAP, pau="#6B4326", **a):
    """rolo de papiro deitado, com o bastão aparecendo nas pontas e a fita vermelha"""
    return [dict(i, **a) for i in (deitado(r, l, [x, y, z], cor), deitado(r * .28, l * 1.22, [x, y, z], pau), deitado(r * 1.04, l * .06, [x, y, z], VM), *[deitado(r * .72, .012, [x + d * (l / 2 + .003), y, z], PAP2) for d in (-1, 1)])]
def aberto(x, y, z, w=1.5, h=.8, linhas=7, cor=PAP, **a):
    """rolo aberto em pé, de frente, com colunas de texto"""
    o = [bloco([w, h, .02], [x, y, z], cor), *[cil(.06, h * 1.1, .06, [x + d * w / 2, y, z], PAP2) for d in (-1, 1)]]
    cols = 3
    o += [bloco([w / cols * .72 * (.75 if j == linhas - 1 else 1), .02, .006], [x - w / 2 + w / cols * (c + .5), y + h * .38 - j * h * .76 / max(1, linhas - 1), z + .014], "#4A3522") for c in range(cols) for j in range(linhas)]
    return [dict(i, **a) for i in o]
def estante(x=0, z=-1.1, w=5.0, linhas=3, alt=2.7, cheia=1.0, sem=1, mad="#6A4A30", cor=(PAP, PAP2, "#D8BE86"), a=None):
    """estante de rolos: só as pontas aparecem, em três alturas por prateleira"""
    r = random.Random(sem); p = alt / linhas; o = [bloco([w + .12, alt + .1, .08], [x, alt / 2 + .05, z - .28], "#2A1F18")]
    o += [bloco([w + .1, .05, .56], [x, .05 + i * p, z], mad) for i in range(linhas + 1)]
    div = max(2, round(w / 1.25)); o += [bloco([.05, alt, .56], [x - w / 2 + w * i / div, alt / 2 + .05, z], mad) for i in range(div + 1)]
    cw = w / div; ra = .078; n = int((cw - .12) / (2 * ra))
    for l in range(linhas):
        for d in range(div):
            if r.random() > cheia: continue
            x0 = x - w / 2 + cw * d + (cw - (n - 1) * 2 * ra) / 2; q = r.choice((2, 3, 3)) if cheia > .5 else r.choice((1, 1, 2))
            for f in range(min(q, int((p - .12) / (2 * ra * .87)))):
                m = n - f % 2; y = .05 + l * p + .04 + ra + f * 2 * ra * .87
                o.append(disco(ra * .96, .5, [x0 + (ra if f % 2 else 0), y, z + .02], cor[(l + d + f) % len(cor)], repeat=dict(count=m, step=[0, 0, 2 * ra])))
                o.append(disco(ra * .26, .52, [x0 + (ra if f % 2 else 0), y, z + .025], "#5A3B24", repeat=dict(count=m, step=[0, 0, 2 * ra])))
    return o
def col(x, z, h=2.6, r=.17, cor=MARM): return [cil(r * .86, h, r, [x, .02 + h / 2, z], cor), bloco([r * 2.7, .1, r * 2.7], [x, .07, z], cor), bloco([r * 2.7, .12, r * 2.7], [x, h + .06, z], cor)]
def salao(cheia=1.0, sem=1): return [*estante(0, -1.25, 5.2, 3, 2.6, cheia, sem), *col(-2.75, -.4), *col(2.75, -.4)]
def templo(x=0, z=-1, e=1.0, cor=MARM, n=6, **a):
    """fachada grega: degraus, colunas e frontão"""
    w = 2.6 * e; o = [bloco([w + .3 * e, .1 * e, 1.5 * e], [x, .07 * e, z], "#BDB29A"), bloco([w + .14 * e, .1 * e, 1.36 * e], [x, .17 * e, z], "#CFC4AB"), bloco([w * .8, 1.15 * e, .7 * e], [x, .8 * e, z - .2 * e], "#B8A98C")]
    o += [cil(.075 * e, 1.15 * e, .09 * e, [x - w / 2 + w / n * (i + .5), .8 * e, z + .52 * e], cor) for i in range(n)]
    o += [bloco([w, .16 * e, 1.24 * e], [x, 1.45 * e, z], cor), *[bloco([w * (1 - i / 5), .085 * e, 1.24 * e], [x, (1.57 + i * .085) * e, z], "#D9CFB8" if i % 2 else cor) for i in range(5)], bloco([.34 * e, .8 * e, .03], [x, .62 * e, z + .16 * e], "#3A2A1C")]
    return [dict(i, **a) for i in o]
def chamas(x, y, z, e=1.0, n=7, w=1.0, a=0, b=None, sem=1):
    """labaredas que balançam: cones com luz própria"""
    r = random.Random(sem); o = []
    for i in range(n):
        px, pz, h = x + (i / max(1, n - 1) - .5) * w + r.uniform(-.06, .06), z + r.uniform(-.14, .14), e * r.uniform(.45, .95)
        for c, f, g in (("#E8330A", 1, .55), ("#FF7A12", .74, .8), ("#FFC02E", .46, 1.1)):
            m = [dict(atMs=k(a + j * .28), position=[round(px + r.uniform(-.05, .05) * e, 3), round(y + h * f / 2 + r.uniform(-.05, .09) * e, 3), round(pz + (1 - f) * .2 * e, 3)]) for j in range(12 if b is None else max(2, min(24, int((b - a) / .28) + 1)))]
            o.append(cil(0, h * f, .13 * e * (f * .8 + .2), m[0]["position"], c, glow=g, moves=m, **({"fromMs": k(a)} if a else {}), **({"untilMs": k(b)} if b else {})))
    return o + [lz(0, x, y + .5 * e, z + .5, 3.2 * e, 3.5, "#FF8A3A", **({"fromMs": k(a)} if a else {}))]
def navio(x, z, e=1.0, vela=True, cor="#7A4F30", pano="#EFE4C8", y=.1, livro=False):
    """galera antiga vista de lado"""
    o = [bloco([1.5 * e, .2 * e, .42 * e], [x, y + .14 * e, z], cor), bloco([1.75 * e, .09 * e, .46 * e], [x, y + .28 * e, z], "#8F6343"), bloco([.14 * e, .42 * e, .14 * e], [x + .86 * e, y + .42 * e, z], "#8F6343"), bloco([.12 * e, .34 * e, .2 * e], [x - .86 * e, y + .38 * e, z], "#8F6343"), bola(.05 * e, [x + .72 * e, y + .27 * e, z + .22 * e], CREME)]
    if vela: o += [cil(.025 * e, 1.25 * e, .035 * e, [x, y + .9 * e, z], "#5A3B28"), bloco([.95 * e, .62 * e, .04], [x, y + 1.08 * e, z + .05], pano), bloco([1.05 * e, .04 * e, .05], [x, y + 1.41 * e, z + .05], "#5A3B28"), *[bloco([.95 * e, .06 * e, .05], [x, y + (.95 + i * .24) * e, z + .052], VM) for i in range(2)]]
    o += [bloco([.03 * e, .03 * e, .5 * e], [x - .5 * e + i * .2 * e, y + .13 * e, z + .36 * e], "#5A3B28") for i in range(6)]
    return o
def agua(w=7.4, d=2.2, z=1.2, cor="#1A5A80"): return [bloco([w, .08, d], [0, .05, z], cor), *[bloco([r, .02, .04], [x, .1, z + dz], "#7FC4E0") for r, x, dz in ((.7, -2.3, .3), (.5, -.6, .8), (.8, 1.4, .5), (.6, 2.6, -.2), (.5, .4, .1), (.6, -1.6, -.5))]]
def cidade(z=-1.7, sem=3, n=11, cores=("#D9C8A4", "#C9B48A", "#E2D5B8")):
    r = random.Random(sem); return [bloco([.55, h, .6], [round(-3 + i * .6, 2), .02 + h / 2, z + r.uniform(-.2, .2)], cores[i % 3]) for i in range(n) for h in [round(r.uniform(.4, .95), 2)]]
def armazem(x, z, e=1.0): return [bloco([1.1 * e, .62 * e, .8 * e], [x, .06 + .31 * e, z], "#B08A58"), bloco([1.2 * e, .08 * e, .9 * e], [x, .06 + .66 * e, z], "#8A5B34"), bloco([.34 * e, .42 * e, .03], [x, .06 + .21 * e, z + .41 * e], "#3A2A1C")]
def caixote(x, y, z, e=1.0, cor="#A97B45"): return [bloco([.5 * e, .4 * e, .4 * e], [x, y + .2 * e, z], cor), *[bloco([.52 * e, .04 * e, .42 * e], [x, y + d * e, z], "#7A5230") for d in (.05, .35)]]
def cesto(x, z, y=.06, e=1.0, n=5):
    r = random.Random(n); return [cil(.24 * e, .34 * e, .19 * e, [x, y + .17 * e, z], "#A97B45")] + [cil(.045 * e, .5 * e, .045 * e, [x + .11 * e * math.cos(i * 1.4), y + .42 * e + r.uniform(0, .06), z + .11 * e * math.sin(i * 1.4)], (PAP, PAP2)[i % 2]) for i in range(n)]
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def copista(x, z, cor=BR, pele=0, e=1.0): return [*mesa(x, z + .36 * e, .8 * e, .42 * e, .42 * e), bloco([.5 * e, .015, .3 * e], [x, .455 * e, z + .36 * e], PAP), *[bloco([.36 * e, .006, .018 * e], [x, .466 * e, z + (.27 + j * .055) * e], "#4A3522") for j in range(4)], *pessoa(x, z, cor, pele, e), cil(.008, .2 * e, .008, [x + .15 * e, .56 * e, z + .34 * e], "#3A2A1C")]
def guarda(x, z, e=1.0, y=.02, lanca=True):
    o = pessoa(x, z, VM, 1, e, y) + [cil(.03 * e, .15 * e, .13 * e, [x, y + .77 * e, z], "#C9A24B"), bloco([.03 * e, .1 * e, .2 * e], [x, y + .88 * e, z], VM), cil(.17 * e, .03 * e, .17 * e, [x - .22 * e, y + .34 * e, z + .1 * e], "#C9A24B", tilt=[dict(atMs=0, value=P2)], rotationY=P2)]
    return o + ([cil(.014 * e, 1.15 * e, .014 * e, [x + .24 * e, y + .58 * e, z + .06], "#5A3B28"), cil(0, .16 * e, .045 * e, [x + .24 * e, y + 1.22 * e, z + .06], "#E8ECF2")] if lanca else [])
def coroa(x, y, z, e=1.0): return [cil(.13 * e, .09 * e, .115 * e, [x, y, z], OURO, glow=.4), *[bola(.028 * e, [x + .12 * e * math.cos(i * 1.256), y + .07 * e, z + .12 * e * math.sin(i * 1.256)], OURO, glow=.6) for i in range(5)]]
def suspeito(x, z, t, tipo, e=1.5, y=.02, **a):
    """César (vermelho e louro), bispo (mitra) e general (turbante); a placa fica embaixo"""
    if tipo == "cesar": o = pessoa(x, z, VM, 3, e, y) + [bloco([.3 * e, .4 * e, .05 * e], [x, y + .34 * e, z - .17 * e], "#8E1F1A"), cil(.122 * e, .03 * e, .122 * e, [x, y + .7 * e, z], "#5C9A4A")]
    elif tipo == "bispo": o = pessoa(x, z, "#5A3E8A", 0, e, y) + [cil(.02 * e, .24 * e, .11 * e, [x, y + .83 * e, z], "#F3E6C8"), bloco([.03 * e, .1 * e, .02], [x, y + .4 * e, z + .19 * e], OURO, glow=.5), bloco([.08 * e, .03 * e, .02], [x, y + .42 * e, z + .19 * e], OURO, glow=.5)]
    elif tipo == "general": o = pessoa(x, z, "#2F6B4A", 1, e, y) + [bola(.12 * e, [x, y + .73 * e, z - .02], "#F3EEE2"), cil(.13 * e, .05 * e, .13 * e, [x, y + .7 * e, z], "#E2D5B8")]
    else: o = pessoa(x, z, "#26282E", 2, e, y) + [bola(.119 * e, [x, y + .66 * e, z], "#101114")]
    if t: o.append(placa(t, [x, .2, z + .55], .95, .3, 110, "#0D1117", glow=.55, border=False))
    return [dict(i, **a) for i in o]
def fila3(riscos=(), quarto=None):
    """os três suspeitos lado a lado, contra a parede da delegacia; riscos = segundos em que cada um é riscado"""
    o = [bloco([6.4, 2.9, .1], [0, 1.45, -.75], "#39424F"), *[bloco([6.4, .02, .02], [0, .5 + i * .42, -.69], "#5B6675") for i in range(6)]]
    xs = (-1.45, 0, 1.45) if quarto is None else (-1.95, -.65, .65)
    for x, t, q in zip(xs, ("CÉSAR", "BISPO", "GENERAL"), ("cesar", "bispo", "general")): o += suspeito(x, -.1, t, q, 1.75)
    if quarto is not None: o += suspeito(1.95, -.1, "???", "x", 1.75, fromMs=k(quarto))
    for x, a in zip(xs, riscos): o += [bloco([.08, 1.5, .03], [x, .85, .32], "#FF2216", glow=.8, fromMs=k(a), tilt=[dict(atMs=0, value=.65)])]
    return o
def sol(x, y, z, r=.3, **a): return [dict(i, **a) for i in (bola(r, [x, y, z], "#FFD34F", glow=2.2), lz(0, x * .6, y, z + 1, 6, 7, "#FFE2A0"))]
def poco():
    """corte: à esquerda o poço de Siena com o sol a pino; à direita a coluna de Alexandria com sombra"""
    o = [bloco([2.2, 1.0, 1.3], [-2.05, .5, 0], "#B98D50"), bloco([2.9, 1.0, 1.3], [1.25, .5, 0], "#B98D50"), bloco([.75, .16, 1.3], [-.58, .08, 0], "#8E6F45"), bloco([.75, 1.0, .1], [-.58, .5, -.6], "#7A5A34"), bloco([.75, .05, 1.1], [-.58, .19, 0], "#4FC3FF", glow=1.2)]
    o += [bloco([.12, .16, 1.3], [-1.0, 1.08, 0], "#D9C8A4"), bloco([.12, .16, 1.3], [-.16, 1.08, 0], "#D9C8A4"), bloco([.2, 2.5, .03], [-.58, 1.45, .1], "#FFF0B0", glow=1.3)]
    return o + [cil(.1, 1.1, .13, [1.5, 1.55, .1], MARM), bloco([.34, .07, .34], [1.5, 1.03, .1], "#CFC4AB"), bloco([.55, .015, .16], [1.9, 1.01, .1], "#3E2E18")]
def globo3(x=0, y=1.25, z=0, r=1.05): return [bola(r, [x, y, z], "#2F6FA8"), *[bola(r * q, [x + r * a, y + r * b, z + r * c], "#5C9A4A") for q, a, b, c in ((.42, .1, .28, .66), (.36, .18, -.18, .7), (.3, -.45, .5, .5), (.26, .55, .45, .5), (.2, -.62, -.1, .6))]]
def sala2(x, z, w=1.9, d=1.5, sem=1, t=None):
    """cômodo aberto em cima, com as estantes em volta"""
    r = random.Random(sem); o = [bloco([w, .06, d], [x, .05, z], "#8E6F45"), bloco([w, 1.0, .07], [x, .55, z - d / 2], "#CDBE9E"), bloco([.07, 1.0, d], [x - w / 2, .55, z], "#BDAE8E"), bloco([.07, 1.0, d], [x + w / 2, .55, z], "#BDAE8E")]
    for l in range(3): o += [bloco([w - .2, .03, .26], [x, .16 + l * .28, z - d / 2 + .18], "#6A4A30"), disco(.05, .22, [x - w / 2 + .2, .23 + l * .28, z - d / 2 + .19], PAP, repeat=dict(count=int((w - .36) / .1), step=[0, 0, .1])), disco(.05, .22, [x - w / 2 + .25, .315 + l * .28, z - d / 2 + .19], PAP2, repeat=dict(count=int((w - .46) / .1), step=[0, 0, .1]))]
    return o
def palacio(x=0, z=-1.4, e=1.0): return [*templo(x, z, 1.25 * e, n=8), *[p for s in (-1, 1) for p in (bloco([1.5 * e, 1.3 * e, 1.2 * e], [x + s * 2.45 * e, .67 * e, z - .1], "#CDBE9E"), bloco([1.6 * e, .12 * e, 1.3 * e], [x + s * 2.45 * e, 1.36 * e, z - .1], MARM), cil(0, .6 * e, .55 * e, [x + s * 2.45 * e, 1.7 * e, z - .1], OURO))]]
def traca(x, y, z, e=1.0, *ch):
    """traça-dos-livros: corpo prateado que afina, antenas e cerdas"""
    o = [bola(r * e, [x + d * e, y + r * .55 * e, z], c) for d, r, c in ((.34, .13, "#B9BEC8"), (.17, .16, "#A6ACB8"), (0, .15, "#B9BEC8"), (-.16, .13, "#A6ACB8"), (-.3, .1, "#B9BEC8"), (-.42, .07, "#A6ACB8"))]
    o += [bola(.024 * e, [x + .44 * e, y + .12 * e, z + d * e], PRETO) for d in (-.06, .06)] + [bloco([.34 * e, .012, .012], [x + .6 * e, y + .1 * e, z + d * e], "#8A8F99", rotationY=-g) for d, g in ((-.1, -.4), (.1, .4))] + [bloco([.3 * e, .012, .012], [x - .6 * e, y + .06 * e, z + d * e], "#8A8F99", rotationY=g) for d, g in ((-.08, -.35), (0, 0), (.08, .35))]
    return anda(o, *ch) if ch else o
def folha(w=3.0, d=1.9, y=.1, linhas=8, cor=PAP, tinta="#4A3522", x=0, z=0): return [bloco([w, .05, d], [x, y, z], cor)] + [bloco([w * .82 * (.6 if j == linhas - 1 else 1), .008, .035], [x, y + .03, z - d * .38 + j * d * .76 / (linhas - 1)], tinta) for j in range(linhas)]
def vulcao(x=0, z=-1.8, e=1.0, lava=True):
    q = lambda t: (.32 + 1.3 * (1 - t) ** 1.25) * e
    o = [cil(q((i + 1) / 9), .2 * e, q(i / 9), [x, .02 + (i + .5) * .2 * e, z], ("#4A3B33", "#50403a")[i % 2]) for i in range(9)]
    return o + ([cil(.3 * e, .06, .3 * e, [x, 1.8 * e, z], "#FF5A1F", glow=1.6), lz(0, x, 2.3 * e, z + .6, 8, 5, "#FF7A3A")] if lava else [])
def coluna_cinza(x, z, y0=1.8, a=0, n=26, sem=5, e=1.0):
    r = random.Random(sem); o = []
    for i in range(n):
        h = y0 + i * .085 * e; s = .16 + i * .017
        o.append(bola(round(s * e, 3), [round(x + r.uniform(-.1, .1) * (1 + i * .16), 2), round(h, 2), round(z + r.uniform(-.1, .1), 2)], ("#6B625E", "#7D7470", "#574F4C")[i % 3], fromMs=k(a + i * .05)))
    return o
def nuvem(a, b, x0, y0, x1, y1, z=0, n=26, sem=8):
    """nuvem ardente descendo a encosta"""
    r = random.Random(sem); o = []
    for i in range(n):
        dx, dy, dz, s = r.uniform(-.5, .5), r.uniform(-.15, .35), r.uniform(-.7, .7), r.uniform(.08, .22); o.append(bola(round(s, 2), [x0 + dx * .3, y0 + dy, z + dz * .5], ("#8A6A58", "#A5532E", "#6B5A50", "#C96A35")[i % 4], glow=(0, .25, 0, .35)[i % 4], fromMs=k(a), moves=[dict(atMs=k(a + i * .012), position=[round(x0 + dx * .3, 2), round(y0 + dy, 2), round(z + dz * .5, 2)]), dict(atMs=k(b + i * .012), position=[round(x1 + dx * 2.4, 2), round(y1 + dy, 2), round(z + dz, 2)])]))
    return o
def villa(x=0, z=0, e=1.0, telhado=True):
    o = [bloco([2.6 * e, .1 * e, 1.5 * e], [x, .07, z], "#CFC4AB"), bloco([2.4 * e, .6 * e, .5 * e], [x, .12 + .3 * e, z - .4 * e], "#E2C79A"), *[cil(.05 * e, .56 * e, .055 * e, [x + (-1.1 + i * .314) * e, .12 + .28 * e, z + .3 * e], MARM) for i in range(8)], bloco([2.4 * e, .07 * e, .3 * e], [x, .12 + .59 * e, z + .28 * e], MARM)]
    return o + ([bloco([2.55 * e, .09 * e, .7 * e], [x, .12 + .66 * e, z - .38 * e], "#A5532E"), bloco([1.7 * e, .02, .34 * e], [x, .14, z - .0 * e], "#4FC3FF", glow=.6)] if telhado else [])
def carvao(x, y, z, l=1.3, r=.26, e=1.0, sem=2, **a):
    """rolo carbonizado: cilindro preto amassado, com as voltas aparecendo na ponta"""
    q = random.Random(sem); o = [dict(deitado(r * e, l * e, [x, y, z], "#24211F")), *[deitado(r * e * q.uniform(.96, 1.07), l * e * .1, [x + (-.42 + i * .14) * l * e, y + q.uniform(-.012, .012), z], ("#2E2A27", "#1C1A1B")[i % 2]) for i in range(7)]]
    o += [deitado(r * e * f, .014 + .004 * j, [x + l * e / 2 + .004, y, z], c) for j, (f, c) in enumerate(((.92, "#4A423B"), (.78, "#1C1A1B"), (.62, "#4A423B"), (.46, "#1C1A1B"), (.3, "#4A423B"), (.15, "#1C1A1B")))]
    return [dict(i, **a) for i in o]
def cacos(x, y, z, n=26, sem=4, **a):
    r = random.Random(sem); return [bloco([r.uniform(.05, .2), .03, r.uniform(.05, .14)], [round(x + r.uniform(-.8, .8), 2), y, round(z + r.uniform(-.4, .4), 2)], ("#24211F", "#38322D", "#1C1A1B")[i % 3], rotationY=round(r.uniform(0, 3), 2), **a) for i in range(n)]
def cortes(d, x=0, z=0): return [bloco([5.4, .3, 2.4], [x, .15 + i * .34, z - .1], c) for i, c in enumerate(d)]
def cadeado(x, y, z, e=1.0): return [bloco([.4 * e, .32 * e, .14 * e], [x, y, z], OURO, glow=.3), *[bloco([.05 * e, .24 * e, .06 * e], [x + d * e, y + .26 * e, z], "#C9CCD2") for d in (-.12, .12)], bloco([.29 * e, .05 * e, .06 * e], [x, y + .38 * e, z], "#C9CCD2"), bola(.045 * e, [x, y, z + .08 * e], PRETO)]
def anel(x, y, z, r=.62, n=22, cor="#C9CCD2", luzes="#7FE3F2"):
    """portal do tomógrafo, de frente"""
    return [bloco([.2, .2, .4], [x + r * math.cos(math.tau * i / n), y + r * math.sin(math.tau * i / n), z], cor) for i in range(n)] + [bola(.03, [x + r * math.cos(math.tau * i / n), y + r * math.sin(math.tau * i / n), z + .22], luzes, glow=2.6) for i in range(0, n, 2)]
def moderna(x=0, z=0, e=1.0):
    """a Bibliotheca Alexandrina: disco inclinado de vidro, muro de granito e espelho d'água"""
    o = [cil(2.0 * e, .05, 2.0 * e, [x, .05, z + .1], "#3E93C4", glow=.3), cil(1.45 * e, .9 * e, 1.5 * e, [x, .45 * e, z - .2], "#A9A399")]
    for i in range(9): o.append(bloco([2.5 * e * math.sqrt(max(.08, 1 - ((i - 4) / 4.6) ** 2)), .07 * e, .28 * e], [x, (.72 + (8 - i) * .085) * e, z + (-1.2 + i * .28) * e], ("#D9E6EE", "#B9CBD6")[i % 2], glow=.18))
    return o
def roda(n=26, rx=2.35, rz=1.25, z=.35, e=.95, a=None, x=0):
    """gente de mãos dadas em volta"""
    o = []; cs = ("#D3342B", "#F2C230", "#3FA35B", "#4C8FD6", "#F3EEE2", "#F08DB0")
    for i in range(n):
        t = math.tau * i / n; q = pessoa(round(x + rx * math.cos(t), 2), round(z + rz * math.sin(t), 2), cs[i % 6], i, e)
        o += q if a is None else ate(q, a + i * .06)
    return o
def cano(a, passo=.55, n=18):
    """prédio em corte: três apartamentos e o cano podre pingando no meio"""
    o = [bloco([4.4, .08, 1.3], [0, .06 + i * .95, -.2], "#8A8F99") for i in range(4)] + [bloco([4.4, 2.9, .08], [0, 1.5, -.85], "#C9BBA0")] + [bloco([.08, 2.9, 1.3], [d, 1.5, -.2], "#8A8F99") for d in (-2.2, 2.2)]
    o += [cil(.09, 2.85, .09, [1.55, 1.5, -.3], "#7A8B6A"), *[cil(.13, .12, .13, [1.55, .5 + i * .95, -.3], "#A5532E") for i in range(3)]]
    for i, (c, pe) in enumerate((("#D3342B", 0), ("#5A3E8A", 1), ("#2F6B4A", 3))): o += pessoa(-.9 + i * .5, .1, c, pe, .95, .1 + i * .95) + [bloco([.34, .05, .05], [-.62 + i * .5, .52 + i * .95, .18], PELE[pe])]
    for j in range(n):
        t = a + j * passo / 1.6; i = j % 3; y = 1.35 + i * .95 - .55
        o.append(bloco([.04, .13, .04], [1.4, y, 0], "#4FC3FF", glow=2, fromMs=k(t), untilMs=k(t + .5), moves=[dict(atMs=k(t), position=[1.4, y, 0]), dict(atMs=k(t + .45), position=[1.4, .16 + i * .95, 0])]))
    return o
def maquina(x=0, a=0, b=6):
    """máquina de Piaggio: o rolo pendurado por fios, descendo devagar"""
    o = [bloco([.09, 2.3, .09], [x + d, 1.17, z], "#6A4A30") for d in (-.9, .9) for z in (-.35, .35)] + [bloco([1.95, .1, .85], [x, 2.34, 0], "#7A5638"), bloco([1.95, .1, .85], [x, .55, 0], "#7A5638")]
    o += [cil(.007, .85, .007, [x - .55 + i * .22, 1.88, .05], "#E9E4D4") for i in range(6)] + [bloco([1.2, .5, .02], [x, 1.25, .05], "#3A332D")] + [bloco([1.0, .014, .01], [x, 1.1 + i * .07, .066], "#8E7A58") for i in range(6)]
    return o + anda(carvao(x, 1.0, .05, 1.25, .17), (a, 0, 0, 0), (b, 0, -.18, 0))
def rack(x, z, h=1.9, sem=1):
    r = random.Random(sem); return [bloco([.8, h, .7], [x, .02 + h / 2, z], "#1B2029"), *[bloco([.68, .1, .02], [x, .2 + i * .19, z + .36], "#2E3644") for i in range(int(h / .2))], *[bola(.022, [x - .26 + j * .12, .2 + i * .19, z + .38], r.choice(("#5BE06A", "#7FE3F2", "#5BE06A", "#F2C230")), glow=2.6) for i in range(int(h / .2)) for j in range(3)]]
