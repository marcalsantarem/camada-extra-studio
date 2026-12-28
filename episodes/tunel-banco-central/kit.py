#!/usr/bin/env python3
"""Montagem de tunel-banco-central-c01..c10 (usado por build_storyboards.py). Estilo documental + biblioteca de motion graphics.
Tempos em SEGUNDOS da narração (captions.json); o atraso da cartela entra sozinho. Dentro das peças P(...), ms contados da entrada: use c.r(segundo)."""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from doc_kit import P, boneco, txt, fundo, grupo, caminho, valor, bloco, cil, bola, modelo, luz, placa, AMB, VERM, VERDE, OCRE, OURO, MAD, PEDRA, CHAO
SLUG = "tunel-banco-central"
IMG = ROOT / f"episodes/{SLUG}/imagens"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
LONGO = json.loads((ROOT / f"episodes/{SLUG}/longo.json").read_text())
RED, CY = "#FF5A50", "#7FE3F2"
BR = "#F2EFE8"
PELE = ["#5A3A28", "#8A5A3C", "#3E281C", "#B9835C"]
FORT = [-38.523, -3.727]
CORES = dict(amarelo="#F2C230", vermelho="#D3342B", rosa="#F08DB0", verde="#3FA35B", azul="#4C8FD6")
D = 0


def k(s): return max(0, int(round(s * 1000)) + D)
def lv(*p): return [dict(atMs=k(a), value=v) for a, v in p]
def T(a, b, t, **x): return dict(startMs=k(a), endMs=k(b), text=t, **x)
def S(i, a, **x): return dict(id=i, atMs=k(a), **x)
def gc(*p): return [dict(atMs=k(a), lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in p]
def pin(at, t, a, **x): return dict(at=at, text=t, atMs=k(a), **{"size": 21, **x})
def rota(a, b, *p, cor=AMB): return dict(points=[list(x) for x in p], startMs=k(a), endMs=k(b), color=cor)
def ate(o, a=None, b=None):
    x = {**({"fromMs": k(a)} if a is not None else {}), **({"untilMs": k(b)} if b is not None else {})}
    return [dict(i, **x) for i in o]
def host(v, pos, *poses, **x): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=k(a), pose=p) for a, p in poses], **x)
def mv(*p): return [dict(atMs=k(a), position=list(q)) for a, *q in p]
def coluna(x, z, h=2.3): return modelo("lp.column", [x, .02, z], h)
def bx(w, d, c=CHAO): return dict(shape="box", size=[w, d], color=c)
def rd(r, c=CHAO): return dict(radius=r, color=c)


class Cap:
    def __init__(s, n, fim, layers, delay=1.9):
        global D
        s.n, s.d = n, int(delay * 1000) if n > 1 else 0; D = s.d
        s.layers, s.fim = layers, k(fim); s.sc, s.tx, s.so, s.ov, s.fx, s.usadas = [], [], [], [], [], {}
        s.p, s.tit = f"episodes/{SLUG}-c{n:02d}/", LONGO["capitulos"][n - 1]["titulo"]
        if n > 1: s.add("cartela", .2, "title_card", layer=4 if n >= 9 else (n - 2) % 3 + 1, title=s.tit); s.so += [dict(id="toque", atMs=250), dict(id="passagem", atMs=1800)]
    def ini(s): return s.sc[-1]["endMs"] if s.sc else 0
    def r(s, seg): return max(0, k(seg) - s.ini())
    def add(s, i, b, tipo, entra=None, **x):
        if entra: x["enter"] = dict(type=entra) if isinstance(entra, str) else entra
        s.sc.append(dict(id=i, sceneType=tipo, startMs=s.ini(), endMs=k(b), **x))
    def img(s, f): s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def fig(s, f, x=.5, y=.5, zoom=1): return {"$": "foto", "src": s.img(f), "credit": CRED[f], "x": x, "y": y, "zoom": zoom}
    def foto(s, i, b, f, de=(.5, .5, 1.05), ate=(.5, .5, 1.18), **x):
        s.add(i, b, "photo", image=s.img(f), credit=CRED[f], **{"from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])}, **x)
    def cam(s, b, p, q, t, u=None): return [dict(atMs=max(0, s.ini() - 300), position=p, target=t), dict(atMs=k(b) + 300, position=q, target=u or t)]
    def pag(s, i, b, f, p, q, t, u=None, **x): s.add(i, b, "page", image=s.img(f), credit=CRED[f], camera=s.cam(b, p, q, t, u), **x)
    def globo(s, i, b, camera, sol, **x): s.add(i, b, "globe", camera=camera, sun=[dict(atMs=k(v[2]) if len(v) > 2 else 0, lon=v[0], lat=v[1]) for v in (sol if isinstance(sol, list) else [sol])], **x)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **x): s.add(i, b, "maquette", camera=s.cam(b, p, q, t, u), objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **x)
    def ficha(s, i, b, cab, rot, letras, fundo=None, **x): s.add(i, b, "sheet", header=cab, label=rot, characters=[dict(text=t, atMs=k(a)) for t, a in letras], **({"background": s.img(fundo)} if fundo else {}), **x)
    def motion(s, i, b, *camadas, fundo="escuro", **x): s.add(i, b, "motion", background=fundo, layers=list(camadas), **x)
    def sobre(s, a, b, peca): s.ov.append(dict({q: v for q, v in peca.items() if q not in ("fromMs", "untilMs")}, startMs=k(a), endMs=k(b)))
    def efeito(s, arq, a, volume=.22): s.fx.append(dict(file=arq, atMs=k(a), volume=volume))
    def salva(s):
        out = ROOT / s.p; (out / "broll").mkdir(parents=True, exist_ok=True); s.sc[-1]["endMs"] = s.fim
        for x in s.sc:
            if x.get("enter"): s.so.append(dict(id="passagem", atMs=max(0, x["startMs"] - 250), volume=.8))
        sb = dict(slug=f"{SLUG}-c{s.n:02d}", title=s.tit, formato="documental", badge="HISTORIA", arco="investigacao", durationMs=s.fim,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=s.layers, scenes=s.sc, texts=s.tx, sounds=s.so, overlays=s.ov, sfx=s.fx)
        novo, arq = json.dumps(sb, ensure_ascii=False, indent=1) + "\n", out / "storyboard.json"
        if not arq.exists() or arq.read_text() != novo: arq.write_text(novo)
        (out / "broll/manifest.json").write_text(json.dumps({f + ".jpg": dict(c, file=f"{s.p}broll/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for f in s.usadas: (out / "broll" / f"{f}.jpg").write_bytes((IMG / f"{f}.jpg").read_bytes())


# ---------------------------------------------------------------- peças da maquete (vieram da 1ª versão)
import math
def anda(o, *ch):
    """desloca um grupo: ch = (segundo, dx, dy, dz)"""
    return [dict(i, moves=[dict(atMs=k(a), position=[i["position"][0] + x, i["position"][1] + y, i["position"][2] + z]) for a, x, y, z in ch]) for i in o]
def bloco(size, pos, cor, **x): return dict(type="block", size=size, position=pos, color=cor, **x)
def cil(rt, h, rb, pos, cor, **x): return bloco([rt, h, rb], pos, cor, shape="cylinder", **x)
def bola(r, pos, cor, **x): return bloco([r, 0, 0], pos, cor, shape="sphere", **x)
def modelo(m, pos, h, r=0, **x): return dict(type="model", model=m, position=pos, height=h, rotationY=r, **x)
def placa(t, pos, w=1.4, h=.42, px=54, bg="#0D1117", cor="#F4EFE6", **x):
    b = x.setdefault("border", h >= .34)  # placa pequena fica sem moldura: a moldura (18 px) comeria o texto
    px = int(min(px, (w * 256 - (52 if b else 16)) / (.66 * len(t)), (h * 256 - (44 if b else 6)) / .85))
    return dict(type="panel", text=t, position=pos, width=w, height=h, px=px, background=bg, color=cor, **{"glow": .35, **x})
def pessoa(x, z, cor=BR, pele=0, e=1.0, y=.02, turb=False):
    o = [cil(.075 * e, .56 * e, .19 * e, [x, y + .28 * e, z], cor), bola(.115 * e, [x, y + .66 * e, z], PELE[pele % 4])]
    return o + ([bola(.108 * e, [x, y + .715 * e, z - .02], cor)] if turb else [])
def fila(x0, z, n, dx, cor=BR, pele=0, e=1.0, y=.02):
    r = dict(repeat=dict(count=n, step=[dx, 0, 0]))
    return [cil(.075 * e, .56 * e, .19 * e, [x0, y + .28 * e, z], cor, **r), bola(.115 * e, [x0, y + .66 * e, z], PELE[pele % 4], **r)]
def povo(linhas, n, dx, z0, dz, cores=(BR,), x0=None, e=1.0):
    """multidão: cada linha intercala cores de roupa e tons de pele"""
    o = []; x0 = -(n - 1) * dx / 2 if x0 is None else x0
    for l in range(linhas):
        for c in range(min(4, n)):
            q = len(range(c, n, 4))
            o += fila(x0 + c * dx + (.5 * dx if l % 2 else 0), z0 + l * dz, q, 4 * dx, cores[(c + l) % len(cores)], c + l, e)
    return o
def casa(x, z, e=1.0, cor="#E9E2D3", luz=True):
    o = [bloco([1.2 * e, .8 * e, .9 * e], [x, .02 + .4 * e, z], cor), cil(.02, .5 * e, .95 * e, [x, .02 + 1.05 * e, z], "#A34A32"), bloco([.28 * e, .5 * e, .04], [x, .02 + .25 * e, z + .46 * e], "#FFB765" if luz else "#3A2C22", **({"glow": 1.2} if luz else {}))]
    return o
NOITE = dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", ambient=1.3, angle=.75)
QUENTE = dict(key="#FFD9A8", rim="#9FB4F0", background="#120F14", ambient=.55, angle=.7)
PB = dict(shape="box", size=[7.6, 4.8], color="#3A3427")
def bx(w, d, c="#2A313B"): return dict(shape="box", size=[w, d], color=c)
def lz(v, x, y, z, i=4, d=4, c="#FFB35C", **a): return dict(type="light", position=[x, y, z], color=c, intensity=i, distance=d, **a)
def giro(a, b, x=2.05, y=1.2, z=.4):  # giroflex: vermelho e azul alternando
    o = []; t = a; j = 0
    while t < b: o.append(lz(0, x, y, z, 9, 5, "#FF3B30" if j % 2 else "#3B7BFF", fromMs=k(t), untilMs=k(min(b, t + .45)))); t += .45; j += 1
    return o


def sobe(o, dy): return [dict(i, position=[i["position"][0], i["position"][1] + dy, i["position"][2]]) for i in o]
P2 = round(math.pi / 2, 4)
def deitado(r, l, pos, cor, r2=None, **x): return cil(r, l, r2 or r, pos, cor, tilt=[dict(atMs=0, value=P2)], **x)  # cilindro deitado no eixo x
def disco(r, esp, pos, cor, **x): return cil(r, esp, r, pos, cor, tilt=[dict(atMs=0, value=P2)], rotationY=P2, **x)  # disco de frente para a câmera
def vai(m, h, r, *ch, **x): return modelo("lp.blocky_" + ELENCO[m[3:]] if m[3:] in ELENCO else m, [ch[0][1], ch[0][2], ch[0][3]], h, r, moves=[dict(atMs=k(a), position=[px, py, pz]) for a, px, py, pz in ch], **x)
NOTA, NOVA = "#C9743A", "#5FB3A1"
def pilha(x, z, nx=3, ny=3, nz=1, y=.02, cor=NOTA, e=1.0, **a):
    """maços de notas: cada camada é uma fileira repetida, com a cinta clara"""
    o = []
    for j in range(ny):
        for i in range(nz):
            p = [x - (nx - 1) * .2 * e, y + (.055 + j * .115) * e, z - i * .25 * e]; r = dict(repeat=dict(count=nx, step=[.4 * e, 0, 0]))
            o += [bloco([.36 * e, .1 * e, .21 * e], p, cor, **r, **a), bloco([.07 * e, .106 * e, .216 * e], p, "#EADFC8", **r, **a)]
    return o
def rolo(x, z, y=.02): return [deitado(.16, .75, [x, y + .16, z], "#4FA94E"), deitado(.05, .78, [x, y + .16, z], "#D9CFB8")]
def loja(x=0, z=0, t="PS GRAMA SINTÉTICA", luz=0, quando=None):
    pl = [placa(t, [x, 1.92, z + .74], 2.35, .42, 46, "#2E7D3A", "#FFFFFF", glow=.55, **({"fromMs": k(quando)} if quando is not None else {}))] if t else []
    j = "#FFD58A" if luz else "#2C4E63"
    return [bloco([2.7, 1.62, 1.4], [x, .83, z], "#E3CC95"), bloco([2.86, .14, 1.56], [x, 1.68, z], "#A9512F"), bloco([.56, 1.05, .05], [x, .55, z + .71], "#5A3A22"),
            *[bloco([.56, .6, .05], [x + d, .85, z + .71], j, **({"glow": luz} if luz else {})) for d in (-.86, .86)], *[bloco([.68, .07, .09], [x + d, .52, z + .73], "#A9512F") for d in (-.86, .86)], *pl]
def predio(x, z, t="BANCO CENTRAL", e=1.0, y=.02):
    return [bloco([1.7 * e, 2.3 * e, 1.1 * e], [x, y + 1.15 * e, z], "#39424E"), *[bloco([.17 * e, 2.45 * e, 1.2 * e], [x + d * e, y + 1.22 * e, z], "#B9A98A") for d in (-.5, .5)],
            *[bloco([1.72 * e, .03 * e, 1.12 * e], [x, y + (.4 + i * .38) * e, z], "#65717F") for i in range(5)], placa(t, [x, y + 2.68 * e, z + .3 * e], 1.9 * e, .34 * e, 50, "#0D1117", "#F4EFE6", glow=.6)]
def empilhadeira(x, z, e=1.0):
    A, Pn = "#E3A21A", "#1A1D21"
    o = [bloco([.62, .42, .95], [0, .42, 0], A), bloco([.6, .1, .3], [0, .68, -.3], Pn), *[bloco([.05, .75, .05], [d, .95, q], Pn) for d in (-.27, .27) for q in (-.4, .3)], bloco([.66, .05, .85], [0, 1.34, -.05], A),
         *[bloco([.06, 1.5, .06], [d, .8, .55], "#4A515A") for d in (-.18, .18)], bloco([.5, .06, .06], [0, .32, .6], "#4A515A"), *[bloco([.1, .04, .6], [d, .2, .9], "#8B939C") for d in (-.17, .17)], *[deitado(.17, .12, [d, .19, q], Pn) for d in (-.33, .33) for q in (-.33, .33)]]
    return [dict(i, size=[v * e for v in i["size"]], position=[x + i["position"][0] * e, .02 + i["position"][1] * e, z + i["position"][2] * e]) for i in o]
def sala(cor="#59626D", porta=True):
    """caixa-forte: piso de concreto, paredes, porta redonda"""
    o = [bloco([7.2, .12, 3.8], [0, .06, .1], "#7C8288"), bloco([7.2, 2.7, .16], [0, 1.45, -1.75], cor), bloco([.16, 2.7, 3.4], [-3.55, 1.45, -.1], cor)]
    if porta: o += [disco(.98, .16, [2.35, 1.3, -1.6], "#8C97A3"), disco(.8, .22, [2.35, 1.3, -1.6], "#A9B4BF"), disco(.2, .34, [2.35, 1.3, -1.6], "#39424E"), *[bloco([1.1, .07, .07], [2.35, 1.3, -1.4], "#D7DDE3", tilt=[dict(atMs=0, value=v)]) for v in (.5, 1.55, 2.6)]]
    return o
def buraco(x=0, z=.7, r=.5, y=.12, luz=1.5):
    o = [cil(r, .03, r, [x, y + .005, z], "#0A0807"), cil(r * .8, .035, r * .8, [x, y + .006, z], "#000000")]
    for i in range(11):
        a = i * 2 * math.pi / 11; q = .1 + .06 * (i % 3); o.append(bloco([q * 1.5, q, q * 1.2], [x + math.cos(a) * (r + .08), y + q / 2, z + math.sin(a) * (r + .08)], ["#8F959B", "#767C82", "#A3A9AE"][i % 3], rotationY=round(a * 1.7, 2)))
    return o + ([lz(0, x, y + .35, z, luz, 1.6, "#FFB35C")] if luz else [])
def corte(prog=None, carros=(), agua=True, cofre=True, casa_t="GRAMA", fim_t=2.25, extra=()):
    """a cidade em corte: avenida em cima, canos, túnel, água embaixo. prog=(a,b): o túnel cresce entre esses segundos"""
    o = [bloco([7.3, 1.75, .5], [0, 1.18, -.55], "#A8763F"), bloco([7.3, .16, 1.5], [0, 2.12, -.05], "#30353C"), *[bloco([.34, .012, .05], [-3.3, 2.206, .1], "#E7DFC6", repeat=dict(count=12, step=[.6, 0, 0]))],
         *[bola(.05 + .02 * (i % 3), [-3.4 + i * .53, .75 + (i * 7 % 5) * .24, -.29], "#6E4A26") for i in range(14)]]
    o += [deitado(.085, 7.3, [0, 1.83, -.1], "#58A9DB"), *[deitado(.115, .12, [x, 1.83, -.1], "#3B7FA8") for x in (-2.6, -.9, .8, 2.5)]]
    if agua: o += [bloco([7.3, .36, 1.4], [0, .2, -.05], "#1F6A9C", glow=.22), bloco([7.3, .03, 1.42], [0, .395, -.05], "#7CC4EA", glow=.3)]
    n = 11; x0 = -2.75; dx = (fim_t - x0) / n
    for i in range(n):
        q = {} if prog is None else dict(fromMs=k(prog[0] + (prog[1] - prog[0]) * i / n)); x = x0 + dx * (i + .5)
        o += [bloco([dx + .01, .46, .42], [x, 1.18, -.22], "#160E08", **q), bloco([.05, .52, .46], [x - dx / 2, 1.18, -.2], "#C99557", **q), bloco([dx, .045, .46], [x, 1.42, -.2], "#C99557", **q), bola(.035, [x, 1.33, .02], "#FFD58A", glow=3, **q)]
    o += [bloco([.34, .95, .36], [-2.95, 1.62, -.2], "#160E08")]
    o += [bloco([1.15, .72, .9], [-2.85, 2.56, -.15], "#E3CC95"), bloco([1.25, .08, 1.0], [-2.85, 2.95, -.15], "#A9512F"), bloco([.24, .44, .04], [-2.85, 2.42, .31], "#5A3A22"), placa(casa_t, [-2.85, 3.18, .2], 1.2, .28, 46, "#2E7D3A", "#FFFFFF", glow=.5)]
    if cofre: o += [bloco([1.55, .72, .7], [2.45, 1.86, .02], "#8C949C"), bloco([1.3, .5, .1], [2.45, 1.86, .36], "#FFE2A8", glow=.9), *pilha(2.45, .5, 3, 2, 1, 1.62, e=.75), *predio(2.45, -.2, "BANCO", .62, 2.2)]
    o += [lz(0, x, 1.15, 1.35, 3.4, 3.2, "#FFE0B0") for x in (-2.4, 0, 2.4)]
    for a, b, x1, x2, m, z in carros: o.append(vai(m, .3, P2 if x2 > x1 else -P2, (a, x1, 2.2, z), (b, x2, 2.2, z)))
    return o + list(extra)
def tunel(luz=True, larg=1.25, alt=1.05):
    """corredor visto por dentro, ao longo do eixo z (de +7 a -7)"""
    M, T0 = "#B98448", "#6A4826"
    o = [bloco([larg + .5, .06, 14.4], [0, .05, 0], T0), bloco([.2, alt, 14.4], [-larg / 2 - .1, alt / 2 + .05, 0], "#7A5530"), bloco([.2, alt, 14.4], [larg / 2 + .1, alt / 2 + .05, 0], "#7A5530"), bloco([larg + .5, .12, 14.4], [0, alt + .1, 0], "#5B3C1F")]
    r = dict(repeat=dict(count=20, step=[0, 0, -.72]))
    o += [bloco([.09, alt, .1], [d * (larg / 2 - .03), alt / 2 + .06, 6.9], M, **r) for d in (-1, 1)] + [bloco([larg, .09, .1], [0, alt - .01, 6.9], M, **r)]
    if luz: o += [bola(.035, [.2, alt - .13, 6.5], "#FFD58A", glow=4, repeat=dict(count=10, step=[0, 0, -1.44]))] + [lz(0, .2, alt - .25, z, 1.6, 2.6, "#FFC07A") for z in (5.0, 2.1, -.8, -3.7)]
    return o
def saco(x, z, y=.02, e=1.0): return [cil(.17 * e, .3 * e, .22 * e, [x, y + .15 * e, z], "#BFA473"), bola(.12 * e, [x, y + .32 * e, z], "#AD9262")]
def sacos(x0, z, n, dx=.42, y=.02, e=1.0):
    r = dict(repeat=dict(count=n, step=[dx, 0, 0])); return [cil(.17 * e, .3 * e, .22 * e, [x0, y + .15 * e, z], "#BFA473", **r), bola(.12 * e, [x0, y + .32 * e, z], "#AD9262", **r)]
def nota(x, z, r=0, y=.03): return bloco([.3, .012, .15], [x, y, z], NOTA, rotationY=r)
def mala(x, y, z, e=1.0, cor="#7A4A28"): return [bloco([.95 * e, .62 * e, .3 * e], [x, y + .31 * e, z], cor), *[bloco([.06 * e, .64 * e, .32 * e], [x + d * e, y + .31 * e, z], "#3E2412") for d in (-.28, .28)], bloco([.26 * e, .05 * e, .06 * e], [x, y + .68 * e, z], "#3E2412"), *[bloco([.04 * e, .08 * e, .06 * e], [x + d * e, y + .64 * e, z], "#3E2412") for d in (-.12, .12)]]
def bone(x, y, z, e=1.0, cor="#2E7D3A", **a): return [dict(i, **a) for i in (cil(.1 * e, .13 * e, .185 * e, [x, y + .02 * e, z], cor), cil(.02 * e, .03 * e, .03 * e, [x, y + .1 * e, z], cor), bloco([.27 * e, .025 * e, .24 * e], [x, y - .035 * e, z + .22 * e], cor), bloco([.12 * e, .07 * e, .02], [x, y + .02 * e, z + .16 * e], "#F2EFE8"))]
# só a família "blocky" assenta no chão e aparece no tamanho certo (worker/soldier somem; mini_* flutuam)
ELENCO = dict(worker="b", soldier="j", mini_male_a="f", mini_male_b="m", mini_male_c="k", mini_male_d="c", mini_male_e="c", mini_male_f="m", mini_female_a="e", mini_female_b="e", mini_female_c="e", mini_female_d="e", mini_female_e="i")
def gente(m, x, z, h=1.0, r=0, y=.02, **a): return modelo("lp.blocky_" + ELENCO[m[3:]], [x, y, z], h, r, **a)
def cartao(x, y, z, e=1.0):
    return [bloco([1.6 * e, 1.0 * e, .05], [x, y, z], "#2C7FB8"), bloco([1.6 * e, .26 * e, .055], [x, y + .3 * e, z], "#F2C230"), bloco([.95 * e, .2 * e, .06], [x - .15 * e, y - .16 * e, z], "#C9CDD2"), *[bloco([.03 * e, .3 * e, .065], [x + (-.52 + i * .13) * e, y - .16 * e, z], "#8E949B", tilt=[dict(atMs=0, value=.5 if i % 2 else -.3)]) for i in range(7)], disco(.09 * e, .07, [x + .58 * e, y - .3 * e, z], "#F2EFE8")]
ESC = dict(key="#FFE2B8", rim="#5F78A8", background="#07090D", ambient=.16)
DIA = dict(key="#FFE9C8", rim="#A9BEDC", background="#161B22", ambient=.6, angle=.75)
