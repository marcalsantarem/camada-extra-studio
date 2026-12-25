"""Peças 3D próprias e atalhos de misterios-do-egito. Pirâmide, robô e tumba são maquetes simplificadas."""
import random
from kit import *
AZ, VM, PRETO, CREME, NIGHT = "#2B4A6B", "#B8322B", "#17181C", "#E9E4D4", "#04060C"
AREIA, PED, PED2, COBRE = "#C9A368", "#D2A868", "#B98D50", "#C97B45"
FRIO = dict(NOITE, background="#0C1420", ambient=.95, focus=[0, .5, 0])
ESP = dict(key="#DCE6FF", rim="#7E9BE0", background=NIGHT, ambient=.6, angle=.85, beam=.03, focus=[0, .8, 0])
SOL = dict(key="#FFE2B0", rim="#FFB35C", background="#1B1410", ambient=.75, angle=.8, beam=.06, focus=[0, .8, 0])
DENTRO = dict(key="#FFC98A", rim="#8FA6E0", background="#0C0A0A", ambient=.4, angle=.75, beam=.08, focus=[0, .8, 0])
F31 = dict(fov=31, blur=1.1)
def tem(k, alt): return k if k in CRED else alt
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def estrelas(sem=1, n=70, z=(-5.5, -2.6), y=(-.2, 4.2)):
    r = random.Random(sem); return [bola(r.choice((.012, .016, .024)), [round(r.uniform(-6, 6), 2), round(r.uniform(*y), 2), round(r.uniform(*z), 2)], r.choice(("#FFFFFF", "#CFE0FF", "#FFE9C4")), glow=3) for _ in range(n)]

# pirâmide em corte: 1 m = ESC; frente aberta em z=Z0; o norte fica à direita
ESC, Z0 = 2.5 / 146.6, .0
def pm(x, y): return x * ESC, .05 + y * ESC
def piramide(n=22, corte=True, e=1.0, x=0, z=0, cor=PED, cor2=PED2):
    h, b = 2.5 * e, 230 * ESC * e; o = []
    for i in range(n):
        w = b * (1 - (i + .15) / n); d = w / 2 if corte else w
        o.append(bloco([w, h / n * .985, d], [x, .03 + h / n * (i + .5), z - (d / 2 if corte else 0)], cor if i % 2 else cor2))
    return o
def vao(xm, ym, wm, hm, cor="#1A120C", p=.03, **a):
    x, y = pm(xm, ym); return bloco([wm * ESC, hm * ESC, p], [x, y, Z0 + .012], cor, **a)
def rampa(x1, y1, x2, y2, hm, cor="#1A120C", n=14, p=.03, **a):
    return [vao(x1 + (x2 - x1) * (i + .5) / n, y1 + (y2 - y1) * (i + .5) / n, abs(x2 - x1) / n * 1.12, hm, cor, p, **a) for i in range(n)]
def camaras(acesa=None, cor="#FFB35C", desde=None):
    """as três câmaras conhecidas e os corredores (escuros); `acesa` = rei | rainha"""
    q = {"fromMs": k(desde)} if desde is not None else {}
    o = [*rampa(107, 17, 8, -4, 3.4, n=20), *rampa(66, 5, 30, 21, 3.4, n=10), vao(15, 21.5, 34, 2.6), vao(-2, 23.5, 8, 7), *rampa(30, 24, -10, 45, 9, n=16), vao(-16, 45.5, 11, 7)]
    if acesa == "rei": o.append(vao(-16, 45.5, 11, 7, cor, .05, glow=1.6, **q))
    if acesa == "rainha": o.append(vao(-2, 23.5, 8, 7, cor, .05, glow=1.6, **q))
    return o
def vazio(cor="#FF2216", glow=.9, **a): return rampa(27.5, 51.3, -1.5, 65.7, 13, "#1A0806", 11, .035, **a) + rampa(26, 52, 0, 65, 9.5, cor, 11, .06, glow=glow, **a)
def alivio(cor="#1A120C", **a): return [vao(-16, 52 + i * 4.2, 10, 2, cor, .035, **a) for i in range(5)]
def corredor(cor="#5BE0C0", **a): return [vao(94, 21.5, 9, 2.6, cor, .05, glow=1.8, **a)]
def duna(w=6.4, d=3.4): return dict(shape="box", size=[w, d], color="#8E6F45")

def robo(x, y, z, e=1.0, **a):
    o = [bloco([.9 * e, .2 * e, .42 * e], [x, y + .2 * e, z], "#D9DCE2"), bloco([.96 * e, .1 * e, .12 * e], [x, y + .07 * e, z + .2 * e], PRETO), bloco([.96 * e, .1 * e, .12 * e], [x, y + .07 * e, z - .2 * e], PRETO), cil(.1 * e, .16 * e, .1 * e, [x + .3 * e, y + .36 * e, z], "#2A2E38"), bola(.075 * e, [x + .38 * e, y + .38 * e, z + .03], "#8FE3FF", glow=2.5), bola(.035 * e, [x - .32 * e, y + .33 * e, z + .1 * e], "#5BE06A", glow=4)]
    return [dict(i, **a) for i in o]
def duto(l=5.4, alt=1.25):
    """túnel de pedra visto de lado, sem a parede da frente"""
    return [bloco([l, .16, 1.3], [0, .08, 0], "#B08A58"), bloco([l, .16, 1.3], [0, alt + .2, 0], "#A07A4A"), bloco([l, alt, .12], [0, alt / 2 + .14, -.62], "#C49B63"), *[bloco([.015, alt, .02], [-2.4 + i * .8, alt / 2 + .14, -.55], "#7E5E38") for i in range(7)]]
def portinha(x, alt=1.05, cor="#E2C48F", furo=None, **a):
    o = [bloco([.14, alt, 1.1], [x, alt / 2 + .16, 0], cor), *[bloco([.05, .26, .07], [x - .09, .76, d], COBRE, glow=.35) for d in (.12, .4)]]
    if furo is not None: o.append(bola(.06, [x - .06, .45, .26], "#0A0806", fromMs=k(furo)))
    return [dict(i, **a) for i in o]
def gota(x, y0, y1, a, z=0, r=.035, cor="#4FC3FF"): return bloco([r, r * 7, r], [x, y0, z], cor, glow=2.4, fromMs=k(a), untilMs=k(a + .55), moves=[dict(atMs=k(a), position=[x, y0, z]), dict(atMs=k(a + .5), position=[x, y1, z])])
def chuva(a, b, xs, y0, y1, passo=.11, sem=3, z=0, **x):
    r = random.Random(sem); t = a; o = []
    while t < b - .5: o.append(gota(round(r.choice(xs) + r.uniform(-.06, .06), 2), y0, y1, round(t, 2), z + round(r.uniform(-.2, .2), 2), **x)); t += passo * .6
    return o
def mesa(x, z, w=1.2, d=.7, h=.56, cor="#6B4830"): return [bloco([w, .05, d], [x, h, z], cor)] + [cil(.03, h - .02, .03, [x + a, h / 2, z + b], "#4F3422") for a in (-w / 2 + .08, w / 2 - .08) for b in (-d / 2 + .08, d / 2 - .08)]
def tora(x, y, z, r=.6, h=.5):
    aneis = ["#8A5A30", "#E0B077", "#B77E48", "#E0B077", "#B77E48", "#E9BF88", "#C98F55"]
    return [cil(r, h, r, [x, y + h / 2, z], "#6A4322")] + [cil(r * (1 - .14 * i) * .96, .006 + .004 * i, r * (1 - .14 * i) * .96, [x, y + h + .004 * (i + 1), z], c) for i, c in enumerate(aneis)]
def lata(x, y, z, e=1.0, abre=None):
    """lata de charutos com a antiga bandeira do Egito (vermelho com lua crescente e estrelas)"""
    corpo = [bloco([1.7 * e, .34 * e, 1.05 * e], [x, y + .17 * e, z], "#B79B5C"), bloco([1.58 * e, .02, .94 * e], [x, y + .345 * e, z], "#2A2018")]
    t = [bloco([1.74 * e, .07 * e, 1.09 * e], [x, y + .39 * e, z], "#C5A968"), bloco([1.5 * e, .012, .86 * e], [x, y + .43 * e, z], "#B3202A"), cil(.27 * e, .012, .27 * e, [x - .22 * e, y + .437 * e, z], "#F6F1E4"), cil(.225 * e, .014, .225 * e, [x - .13 * e, y + .439 * e, z], "#B3202A"), *[cil(.045 * e, .012, .045 * e, [x + dx * e, y + .438 * e, z + dz * e], "#F6F1E4") for dx, dz in ((.12, 0), (.24, -.12), (.24, .12))]]
    if abre is not None: t = anda(t, (abre, 0, 0, 0), (abre + 1.0, 1.55 * e, .12 * e, -.55 * e))
    return corpo + t
def madeira(x, y, z, e=1.0): return [bloco([1.1 * e, .1 * e, .2 * e], [x, y, z], "#8A5B34"), bloco([.5 * e, .012, .2 * e], [x - .2 * e, y + .055 * e, z], "#A9764A"), bloco([.02, .105 * e, .21 * e], [x + .24 * e, y, z], "#3E2817")]
def prateleira(z=-1.1, linhas=3, cores=("#8E7A58", "#5E6B78", "#7A5236", "#6B7A5A", "#94654A")):
    o = [bloco([5.2, 2.7, .08], [0, 1.36, z - .3], "#2B2A33")]
    for l in range(linhas):
        o.append(bloco([5.0, .06, .6], [0, .5 + l * .8, z], "#6A5138"))
        o += [bloco([.5, .3 + .1 * ((i + l) % 3), .42], [-2.1 + i * .7, .53 + l * .8 + (.3 + .1 * ((i + l) % 3)) / 2, z], cores[(i * 2 + l) % 5]) for i in range(7)]
    return o
BASE = duna()
def predio(x, y, z, e=1.0, deitado=False, **a):
    l, h = .55 * e, 1.7 * e; o = []
    if deitado: o = [bloco([h, l, l], [x, y, z], "#C9CCD2")] + [bloco([.07 * e, .09 * e, .02], [x - h / 2 + (i + .5) * h / 10, y - .16 * e + j * .16 * e, z + l / 2 + .01], "#FFC56B", glow=1.4) for i in range(10) for j in range(3)]
    else: o = [bloco([l, h, l], [x, y + h / 2, z], "#C9CCD2")] + [bloco([.09 * e, .07 * e, .02], [x - .16 * e + j * .16 * e, y + (i + .5) * h / 10, z + l / 2 + .01], "#FFC56B", glow=1.4) for i in range(10) for j in range(3)]
    return [dict(i, **a) for i in o]
def gato(x, y, z, e=1.0, cor="#2B2A30"):
    return [bloco([.5 * e, .26 * e, .24 * e], [x, y + .28 * e, z], cor), *[bloco([.06 * e, .18 * e, .06 * e], [x + a * e, y + .09 * e, z + b * e], cor) for a in (-.19, .19) for b in (-.07, .07)], bola(.16 * e, [x + .32 * e, y + .5 * e, z], cor), *[cil(.0, .13 * e, .055 * e, [x + .32 * e + d * e, y + .67 * e, z], cor) for d in (-.085, .085)], *[bola(.032 * e, [x + .32 * e + d * e, y + .52 * e, z + .14 * e], "#F2D230", glow=2) for d in (-.06, .06)], cil(.03 * e, .4 * e, .03 * e, [x - .27 * e, y + .55 * e, z], cor)]
def mar(sem=4):
    """fundo do mar: areia, colunas caídas, âncora de pedra e bolhas"""
    r = random.Random(sem); col = lambda x, z, h: [cil(.15, h, .17, [x, .08 + h / 2, z], "#8FA79A"), bloco([.42, .08, .42], [x, .08, z], "#7E958A")]
    o = [bloco([7.4, .1, 4.4], [0, .02, -.3], "#4E6B62"), *col(-1.7, -.6, 1.25), *col(-.9, -1.0, .7), *col(1.5, -.9, 1.0), *[bloco([1.5, .28, .28], [.3, .2, .1], "#86A095", rotationY=.35)], *[bloco([.5, .3, .42], [-2.4 + i * .55, .2, -1.6], "#6F887D") for i in range(9)], cil(.3, .1, .3, [1.4, .13, .5], "#A9B3A2"), cil(.08, .12, .08, [1.4, .135, .5], "#26332F")]
    return o + [bola(r.choice((.02, .03, .04)), [round(r.uniform(-2.6, 2.6), 2), round(r.uniform(.5, 2.6), 2), round(r.uniform(-1.4, .8), 2)], "#BFEFFF", glow=1.2) for _ in range(26)]
def sub(x, y, z, e=1.0, **a): return [dict(i, **a) for i in (bola(.26 * e, [x, y, z], "#F2C230"), bloco([.7 * e, .2 * e, .34 * e], [x - .3 * e, y - .02, z], "#F2C230"), bola(.13 * e, [x + .18 * e, y + .03, z + .14 * e], "#BDF1FF", glow=1.6), bloco([.06 * e, .3 * e, .3 * e], [x - .68 * e, y, z], "#8A8F99"))]
MAR = dict(key="#9FE3F2", rim="#3FA9C9", background="#041E2A", ambient=.75, angle=.85, beam=.1, focus=[0, .7, 0])
def tumba(extra=False, tesouro=True, cor="#C9A368", destino=None):
    """planta da tumba vista de cima, sem teto: corredor, antessala, anexo, câmara, tesouro"""
    o = []
    def sala(x, z, w, d, c="#8E6F45", **a):
        o.append(bloco([w, .05, d], [x, .05, z], c, **a)); o.extend(bloco(s, p, cor, **a) for s, p in (([w, .42, .06], [x, .24, z - d / 2]), ([.06, .42, d], [x - w / 2, .24, z]), ([.06, .42, d], [x + w / 2, .24, z])))
    sala(-.2, .5, 1.8, .85); sala(-1.75, .55, 1.05, .65); sala(.0, -.55, 1.3, .95, "#A8803F"); sala(1.15, -.55, .85, .8)
    o.append(bloco([1.7, .05, .34], [1.6, .05, .75], "#7B5F3A"))
    if tesouro:
        r = random.Random(2); o += [bloco([round(r.uniform(.1, .24), 2), round(r.uniform(.1, .3), 2), .14], [round(cx + r.uniform(-w, w), 2), .18, round(cz + r.uniform(-.22, .22), 2)], r.choice(("#E9B949", "#D9A62E", "#4C8FD6", "#F3DE9A", "#B8322B")), glow=.25) for cx, cz, w, n in ((-.2, .5, .7, 12), (-1.75, .55, .35, 7), (1.15, -.55, .28, 6)) for _ in range(n)]
    o += [bloco([.62, .26, .34], [0, .2, -.55], "#E9B949", glow=.5)]
    return o
def oculta(a, x=0, z=-1.65):
    """sala imaginada atrás da parede norte (só contorno aceso)"""
    q = dict(fromMs=k(a), glow=1.8); c = "#FF4A3D"
    return [bloco([1.5, .03, .03], [x, .46, z - .5], c, **q), bloco([1.5, .03, .03], [x, .46, z + .5], c, **q), *[bloco([.03, .03, 1.0], [x + d, .46, z], c, **q) for d in (-.75, .75)], *[bloco([.03, .42, .03], [x + d, .25, z + e], c, **q) for d in (-.75, .75) for e in (-.5, .5)], bloco([1.4, .02, .9], [x, .04, z], "#5A1A16", fromMs=k(a))]
def parede(furo=True):
    return [bloco([1.3, .62, .3], [-2.0 + (i % 4) * 1.32 + (.3 if (i // 4) % 2 else 0), .36 + (i // 4) * .64, -.3], ("#C49B63", "#B98D50", "#D2A868")[(i * 2 + i // 4) % 3]) for i in range(12)] + ([bloco([.42, .42, .04], [.1, .95, -.13], "#0A0806")] if furo else [])
def tresraios(a, cor=("#7FE3F2", "#F2C230", "#5BE06A")):
    """três detectores em volta da pirâmide apontando para o mesmo vazio"""
    alvo = pm(13, 58); o = []
    for i, (dx, dy) in enumerate(((-2.5, .22), (2.6, .22), pm(-2, 22))):
        q = dict(fromMs=k(a + i * .55)); o.append(bloco([.34, .24, .26], [dx, dy, .3], cor[i], glow=.8, **q))
        o += [bola(.024, [round(dx + (alvo[0] - dx) * t / 16, 3), round(dy + .1 + (alvo[1] - dy - .1) * t / 16, 3), .22], cor[i], glow=3, fromMs=k(a + i * .55 + t * .04)) for t in range(1, 16)]
    return o
