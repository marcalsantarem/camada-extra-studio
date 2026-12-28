#!/usr/bin/env python3
"""Montagem de biblioteca-alexandria-c01..c11 (usado por build_storyboards.py). Estilo documental + biblioteca de motion graphics.
Tempos em SEGUNDOS da narração (captions.json); o atraso da cartela entra sozinho. Dentro das peças P(...), ms contados da entrada: use c.r(segundo)."""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from doc_kit import P, boneco, txt, fundo, grupo, caminho, valor, bloco, cil, bola, modelo, luz, placa, AMB, VERM, VERDE, OCRE, OURO, MAD, PEDRA, CHAO
SLUG = "biblioteca-alexandria"
IMG = ROOT / f"episodes/{SLUG}/imagens"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
LONGO = json.loads((ROOT / f"episodes/{SLUG}/longo.json").read_text())
RED, CY = "#FF5A50", "#7FE3F2"
BR = "#F2EFE8"
PELE = ["#5A3A28", "#8A5A3C", "#3E281C", "#B9835C"]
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
        s.n, s.d = n, int(delay * 1000) if n > 1 or delay != 1.9 else 0; D = s.d
        s.layers, s.fim = layers, k(fim); s.sc, s.tx, s.so, s.ov, s.fx, s.usadas = [], [], [], [], [], {}
        s.p, s.tit = f"episodes/{SLUG}-c{n:02d}/", LONGO["capitulos"][n - 1]["titulo"]
        if n > 1: s.add("cartela", .2, "title_card", layer=4 if n == 9 else (n - 2) % 3 + 1, title=s.tit); s.so += [dict(id="toque", atMs=250), dict(id="passagem", atMs=1800)]
    def ini(s): return s.sc[-1]["endMs"] if s.sc else 0
    def r(s, seg): return max(0, k(seg) - s.ini())
    def add(s, i, b, tipo, entra=None, **x):
        if entra: x["enter"] = dict(type=entra) if isinstance(entra, str) else entra
        s.sc.append(dict(id=i, sceneType=tipo, startMs=s.ini(), endMs=k(b), **x))
    def img(s, f):
        f = f if f in CRED else "serap1"; s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def fig(s, f, x=.5, y=.5, zoom=1): return {"$": "foto", "src": s.img(f), "credit": CRED[f if f in CRED else "serap1"], "x": x, "y": y, "zoom": zoom}
    def foto(s, i, b, f, de=(.5, .5, 1.05), ate=(.5, .5, 1.18), **x):
        s.add(i, b, "photo", image=s.img(f), credit=CRED[f if f in CRED else "serap1"], **{"from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])}, **x)
    def cam(s, b, p, q, t, u=None): return [dict(atMs=max(0, s.ini() - 300), position=p, target=t), dict(atMs=k(b) + 300, position=q, target=u or t)]
    def pag(s, i, b, f, p, q, t, u=None, **x): s.add(i, b, "page", image=s.img(f), credit=CRED[f if f in CRED else "serap1"], camera=s.cam(b, p, q, t, u), **x)
    def globo(s, i, b, camera, sol, **x): s.add(i, b, "globe", camera=camera, sun=[dict(atMs=k(v[2]) if len(v) > 2 else 0, lon=v[0], lat=v[1]) for v in (sol if isinstance(sol, list) else [sol])], **x)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **x): s.add(i, b, "maquette", camera=s.cam(b, p, q, t, u), objects=objs, **({"base": base or dict(shape="none")} if base or (mood or {}).get("background") == "#04060C" else {}), **({"mood": mood} if mood else {}), **x)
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


# ---------------------------------------------------------------- peças do cenário (a maior parte veio da 1ª versão)
def anda(o, *ch):
    """desloca um grupo: ch = (segundo, dx, dy, dz)"""
    return [dict(i, moves=[dict(atMs=k(a), position=[i["position"][0] + x, i["position"][1] + y, i["position"][2] + z]) for a, x, y, z in ch]) for i in o]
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
def vela(x, z, h=.22, y=.02): return [cil(.035, h, .035, [x, y + h / 2, z], "#F4EEDD"), bola(.04, [x, y + h + .05, z], "#FFC560", glow=3)]
def flor(x, z, cor=BR, y=.02): return [cil(.012, .2, .012, [x, y + .1, z], "#4C8A45"), bola(.06, [x, y + .23, z], cor)]
def calcinha(x, y, z, cor, e=1.0, **a):
    """peça de roupa estilizada: faixas que afinam para baixo"""
    o = [bloco([1.0 * e, .1 * e, .06], [x, y, z], cor)]
    return [dict(i, **a) for i in o + [bloco([w * e, .075 * e, .05], [x, y - (.08 + j * .07) * e, z], cor) for j, w in enumerate((.98, .88, .7, .5, .34, .24))]]
def camisa(x, y, z, cor=BR, e=1.0): return [bloco([.8 * e, 1.0 * e, .08], [x, y - .5 * e, z], cor), bloco([1.35 * e, .3 * e, .07], [x, y - .17 * e, z], cor), bloco([.22 * e, .06 * e, .09], [x, y - .01, z + .01], "#C9C3B5")]
def casa(x, z, e=1.0, cor="#E9E2D3", luz=True):
    o = [bloco([1.2 * e, .8 * e, .9 * e], [x, .02 + .4 * e, z], cor), cil(.02, .5 * e, .95 * e, [x, .02 + 1.05 * e, z], "#A34A32"), bloco([.28 * e, .5 * e, .04], [x, .02 + .25 * e, z + .46 * e], "#FFB765" if luz else "#3A2C22", **({"glow": 1.2} if luz else {}))]
    return o
def tambor(x, z, h=.7, cor="#8A4B2A"): return [cil(.2, h, .14, [x, .02 + h / 2, z], cor), cil(.21, .05, .21, [x, .02 + h, z], "#EADFC8"), cil(.206, .05, .2, [x, .02 + h * .78, z], "#D9D2C2")]
def praia(prof=2.0, larg=7.4):  # areia na frente, mar no fundo
    return [bloco([larg, .06, prof], [0, .05, 2.3 - prof / 2], "#C9AE7C"), bloco([larg, .05, 1.9], [0, .045, 2.3 - prof - .95], "#174F73")]
def onda(z, x=0, l=7.0, y=.09, **a): return bloco([l, .05, .09], [x, y, z], "#DDF1F8", **a)
def comoda(abre, itens=True, cores=CORES):
    """cômoda com a gaveta de baixo que abre em `abre` (segundos)"""
    m = "#7A5236"; o = [bloco([2.6, 1.7, .9], [0, .9, -.3], m), bloco([2.75, .1, 1.05], [0, 1.8, -.3], "#8F6343")]
    o += [bloco([2.4, .44, .06], [0, y, .17], "#93684A") for y in (1.45, .95)] + [bola(.05, [0, y, .24], "#E2C27A") for y in (1.45, .95)]
    g = [bloco([2.4, .44, .06], [0, .42, .17], "#A77853"), bola(.05, [0, .42, .24], "#E2C27A"), bloco([2.3, .06, .8], [0, .24, -.2], "#5D3E29"), bloco([.05, .34, .8], [-1.13, .4, -.2], "#6B4830"), bloco([.05, .34, .8], [1.13, .4, -.2], "#6B4830")]
    if itens: g += [bloco([.36, .2, .5], [-.86 + i * .43, .5, -.2], c) for i, c in enumerate(cores.values())]
    return o + anda(g, (abre, 0, 0, 0), (abre + 1.3, 0, 0, .85))
NOITE = dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", ambient=1.3, angle=.75)
QUENTE = dict(key="#FFD9A8", rim="#9FB4F0", background="#120F14", ambient=.55, angle=.7)
PB = dict(shape="box", size=[7.6, 4.8], color="#3A3427")
def lz(v, x, y, z, i=4, d=4, c="#FFB35C", **a): return dict(type="light", position=[x, y, z], color=c, intensity=i, distance=d, **a)
def giro(a, b, x=2.05, y=1.2, z=.4):  # giroflex: vermelho e azul alternando
    o = []; t = a; j = 0
    while t < b: o.append(lz(0, x, y, z, 9, 5, "#FF3B30" if j % 2 else "#3B7BFF", fromMs=k(t), untilMs=k(min(b, t + .45)))); t += .45; j += 1
    return o

