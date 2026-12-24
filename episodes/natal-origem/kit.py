#!/usr/bin/env python3
"""Montagem de natal-origem-c01..c10 (usado por build_storyboards.py). Estilo documental + biblioteca de motion graphics.
Tempos em SEGUNDOS da narração (captions.json); o atraso da cartela entra sozinho. Dentro das peças P(...), ms contados da entrada: use c.r(segundo)."""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from doc_kit import P, boneco, txt, fundo, grupo, caminho, valor, bloco, cil, bola, modelo, luz, placa, AMB, VERM, VERDE, OCRE, OURO, MAD, PEDRA, CHAO
SLUG = "natal-origem"
IMG = ROOT / f"episodes/{SLUG}/imagens"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
LONGO = json.loads((ROOT / f"episodes/{SLUG}/longo.json").read_text())
RED, CY = "#FF5A50", "#7FE3F2"
ROMA, BELEM, ALEX = [12.49, 41.89], [35.2, 31.7], [29.92, 31.2]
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
def vela(x, z, h, **o): return [cil(.07, h, .08, [x, .02 + h / 2, z], "#EDE3CB", **o), bola(.045, [x, h + .1, z], "#FFC25A", glow=2.6, **o)]
def coroa(x, y, z, e=1.0, **o): return [cil(.27 * e, .16 * e, .24 * e, [x, y, z], OURO, **o), *[bola(.055 * e, [x + .25 * e * math.sin(a), y + .14 * e, z + .25 * e * math.cos(a)], "#FFE08A", glow=1.1, **o) for a in (-1.6, -.8, 0, .8, 1.6)]]
def coluna(x, z, h=2.3): return modelo("lp.column", [x, .02, z], h)
def bx(w, d, c=CHAO): return dict(shape="box", size=[w, d], color=c)
def rd(r, c=CHAO): return dict(radius=r, color=c)


class Cap:
    def __init__(s, n, fim, layers, delay=1.9):
        global D
        s.n, s.d = n, int(delay * 1000) if n > 1 else 0; D = s.d
        s.layers, s.fim = layers, k(fim); s.sc, s.tx, s.so, s.ov, s.fx, s.usadas = [], [], [], [], [], {}
        s.p, s.tit = f"episodes/{SLUG}-c{n:02d}/", LONGO["capitulos"][n - 1]["titulo"]
        if n > 1: s.add("cartela", .2, "title_card", layer=(n - 2) % 4 + 1 if n < 9 else 4, title=s.tit); s.so += [dict(id="toque", atMs=250), dict(id="passagem", atMs=1800)]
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
