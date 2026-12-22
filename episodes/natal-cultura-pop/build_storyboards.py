#!/usr/bin/env python3
"""Monta os storyboards documentais de natal-cultura-pop-c01..c07.

  python3 episodes/natal-cultura-pop/build_storyboards.py

Todos os tempos aqui são em SEGUNDOS da narração (os do captions.json); o atraso da voz (cartela) entra ao salvar.
"""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "natal-cultura-pop"
RED, CY, AMB, VERDE = "#FF5A50", "#7FE3F2", "#FFC46B", "#2E7D4F"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
NEVE, CHAO, MADEIRA = "#E8EEF4", "#2A313B", "#6B4A2C"

ms = lambda s: round(s * 1000)
def lv(*k): return [dict(atMs=ms(a), value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=ms(a), endMs=ms(b), text=t, **k)
def L(a, b, t, x=770, y=230, **k): return T(a, b, t, position="free", x=x, y=y, **k)
def S(i, a, dur=None, **k): return dict(id=i, atMs=ms(a), **({"durationMs": round(dur * 1000)} if dur else {}), **k)
def pin(lon, lat, t, a, b=None, **k): return dict(at=[lon, lat], text=t, atMs=ms(a), **({"untilMs": ms(b)} if b else {}), **k)
def conta(de, ate, a, b, **k): return dict({"from": de, "to": ate, "startMs": ms(a), "endMs": ms(b)}, **k)
def mv(*k): return [dict(atMs=ms(a), position=p) for a, p in k]


class Cap:
    def __init__(s, n, delay, fim, layers, cartela=None):
        lay = {k: ([ms(x / 1000) for x in v] if k == "lightAt" else [dict(p, atMs=ms(p["atMs"] / 1000)) for p in v] if k == "pay" else v) for k, v in layers.items()}
        s.n, s.d, s.fim, s.layers, s.cartela = n, round(delay * 1000), fim, lay, cartela
        s.sc, s.tx, s.so, s.usadas, s.t = [], [], [], {}, 0
        s.p = f"episodes/{SLUG}-c0{n}/"
    def add(s, i, b, tipo, **k):
        s.sc.append(dict(id=i, sceneType=tipo, startMs=ms(s.t), endMs=ms(b), **k)); s.t = b
    def img(s, f):
        s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def cred(s, f): return {k: CRED[f][k] for k in ("title", "author", "source", "license", "url")}
    def foto(s, i, b, f, de=(.5, .5, 1.06), ate=(.5, .5, 1.18), **k):
        s.add(i, b, "photo", image=s.img(f), credit=s.cred(f), **{**k, "from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])})
    def globo(s, i, b, camera, sol, **k):
        a = s.t
        chaves = [dict(atMs=ms(x[0]), lon=x[1], lat=x[2], alt=x[3], tilt=x[4]) for x in camera]
        s.add(i, b, "globe", camera=chaves, sun=[dict(atMs=ms(a) - 300, lon=sol[0], lat=sol[1])], **k)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **k):
        a = s.t
        cam = [dict(atMs=ms(a) - 300, position=p, target=t), dict(atMs=ms(b) + 300, position=q, target=u or t)]
        s.add(i, b, "maquette", camera=cam, objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **k)
    def salva(s, titulo):
        T_ = {"atMs", "startMs", "endMs", "untilMs", "fromMs"}
        def f(x):
            if isinstance(x, dict): return {k: (max(0, v + s.d) if k in T_ else [y + s.d for y in v] if k == "lightAt" else f(v)) for k, v in x.items()}
            return [f(y) for y in x] if isinstance(x, list) else x
        cenas, textos, sons, camadas = f(s.sc), f(s.tx), f(s.so), f(s.layers)
        assert abs(s.t - s.fim) < 1e-6, (s.n, s.t, s.fim)
        if s.d:
            cenas.insert(0, dict(id="cartela", sceneType="title_card", startMs=0, endMs=s.d, layer=s.cartela, title=titulo))
            sons = [S("toque", .25), S("passagem", s.d / 1000 - .1), *sons]
        out = ROOT / s.p
        sb = dict(slug=f"{SLUG}-c0{s.n}", title=titulo, formato="documental", badge="HISTORIA", arco="investigacao", durationMs=ms(s.fim) + s.d,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=camadas, scenes=cenas, texts=textos, sounds=sons)
        (out / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1) + "\n")
        (out / "broll").mkdir(exist_ok=True)
        (out / "broll/manifest.json").write_text(json.dumps({g + ".jpg": dict(s.cred(g), file=f"{s.p}broll/{g}.jpg") for g in s.usadas}, ensure_ascii=False, indent=1) + "\n")
        for g in s.usadas:
            src = ROOT / f"episodes/{SLUG}/imagens/{g}.jpg"
            if src.exists(): (out / f"broll/{g}.jpg").write_bytes(src.read_bytes())


def host(v, pos, *poses, **k): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=ms(a), pose=p) for a, p in poses], **k)
def bloco(size, pos, cor, **k): return dict(type="block", size=size, position=pos, color=cor, **k)
def modelo(m, pos, h, r=0, **k): return dict(type="model", model=m, position=pos, height=h, rotationY=r, **k)
def placa(t, pos, w=1.4, h=.42, px=60, bg="#0D1117", glow=.45, **k): return dict(type="panel", text=t, width=w, height=h, px=px, background=bg, position=pos, glow=glow, **k)
def luz(pos, cor="#FFB35C", i=6, d=4.5, **k): return dict(type="light", position=pos, color=cor, intensity=i, distance=d, **k)
def pinheiro(x, z, h=1.6, **k): return modelo("lp.tree_pine", [x, .02, z], h, **k)
def arvore(x, z, h=2.1): return [pinheiro(x, z, h), luz([x + .1, h * .55, z + .7], "#FFC46B", 5, 2.6), bloco([.09, 0, 0], [x, h + .06, z], "#FFD36B", shape="sphere", glow=1.6)]
def neve(w=4.8, d=3.4): return bloco([w, .05, d], [0, .04, 0], NEVE)
def tv(c, f, x, z, h=.86, y=.55):
    """televisão de tubo com uma imagem real na tela"""
    w = h * 1.5
    return [bloco([w + .55, .5, .7], [x, .27, z], MADEIRA), bloco([w + .3, h + .32, .6], [x, y + h / 2 + .06, z], "#4A3524"),
            dict(type="image", image=c.img(f), height=h, position=[x, y, z + .37]), luz([x, y + h / 2, z + 1.5], "#BFD8FF", 7, 3.6)]
def presente(x, z, s=.4, cor=RED, fita="#F4EFE6", y=.02, **k):
    return [bloco([s, s * .8, s], [x, y + s * .4, z], cor, **k), bloco([s * .16, s * .82, s * 1.02], [x, y + s * .405, z], fita, **k), bloco([s * 1.02, s * .82, s * .16], [x, y + s * .405, z], fita, **k),
            bloco([s * .13, 0, 0], [x - s * .1, y + s * .88, z], fita, shape="sphere", **k), bloco([s * .13, 0, 0], [x + s * .1, y + s * .88, z], fita, shape="sphere", **k)]
DEITADO = [dict(atMs=0, value=1.5708)]
FRENTE = dict(shape="cylinder", tilt=DEITADO, rotationY=1.5708)  # disco virado para a câmera
def trem(x, z, s=1.0, y=.05, anda=None):
    """locomotiva a vapor de blocos, de lado, com a frente para a direita; anda=(t0, t1, dx) desloca tudo"""
    F, C, V = "#1B2027", "#2E3742", "#B7352E"
    P = [([.3, 1.7, .3], [.25, .72, 0], F, "cylinder", 1), ([.31, .08, .31], [.95, .72, 0], C, "cylinder", 1), ([.2, .03, .2], [1.11, .72, 0], "#C9D2DA", "cylinder", 1), ([.09, .06, .09], [1.14, 1.1, 0], "#FFE9B8", "sphere", 0),
         ([.62, .95, .72], [-.85, .88, 0], F, "box", 0), ([.76, .07, .86], [-.85, 1.39, 0], C, "box", 0), ([.3, .3, .02], [-.85, 1.05, .365], "#FFC46B", "box", 0), ([.12, .36, .09], [.82, 1.16, 0], F, "cylinder", 0), ([.13, .2, .15], [.2, 1.08, 0], C, "cylinder", 0),
         ([2.5, .12, .5], [-.05, .4, 0], V, "box", 0), ([.34, .2, .62], [1.2, .2, 0], V, "box", 0), ([.95, .62, .7], [-1.75, .66, 0], C, "box", 0), ([.8, .14, .5], [-1.75, 1.0, 0], "#0B0E12", "box", 0)]
    R = [(-.55, .26), (0, .26), (.55, .26), (.98, .16), (-1.5, .18), (-2.0, .18)]
    def m(p): return {} if not anda else dict(moves=mv((anda[0], p), (anda[1], [p[0] + anda[2], p[1], p[2]])))
    out = []
    for sz, p, cor, sh, d in P:
        q = [x + p[0] * s, y + p[1] * s, z + p[2] * s]
        out.append(bloco([v * s for v in sz] if sh != "sphere" else [sz[0] * s, 0, 0], q, cor, **({"shape": sh} if sh != "box" else {}), **({"tilt": DEITADO} if d else {}), **({"glow": 1.5} if cor in ("#FFE9B8", "#FFC46B") else {}), **m(q)))
    for rx, r in R:
        q = [x + rx * s, y + r * s, z + .33 * s]
        out.append(bloco([r * s, .07 * s, r * s], q, "#7F8894", shape="cylinder", tilt=DEITADO, rotationY=1.5708, **m(q)))
    return out
def casa(x=0, z=0, s=1.0, acesas=(0, 1, 2, 3, 4, 5, 6, 7, 8), y=.06):
    """a casa de tijolos de Esqueceram de Mim em maquete (vale enquanto as fotos casa1..casa4 não chegam)"""
    B, W, N, V = "#8C3B2E", "#F4EFE6", "#E8EEF4", "#24433A"
    o = []
    def b(sz, p, cor, **k): o.append(bloco([v * s for v in sz], [x + p[0] * s, y + p[1] * s, z + p[2] * s], cor, **k))
    b([3.0, 1.36, .9], [0, .68, 0], B); b([3.12, .07, 1.02], [0, 1.39, 0], W); b([3.0, .2, .86], [0, 1.52, 0], "#3B3A40"); b([2.7, .16, .6], [0, 1.69, 0], "#3B3A40"); b([2.74, .06, .64], [0, 1.79, 0], N)
    for cx in (-1.2, 1.2): b([.24, .6, .3], [cx, 1.95, -.05], B); b([.3, .06, .36], [cx, 2.27, -.05], N)
    jan = [(-1.15, 1.02), (-.58, 1.02), (0, 1.02), (.58, 1.02), (1.15, 1.02), (-1.15, .42), (-.62, .42), (.62, .42), (1.15, .42)]
    for i, (jx, jy) in enumerate(jan):
        b([.3, .4, .03], [jx, jy, .455], W); b([.24, .34, .03], [jx, jy, .465], "#FFC46B" if i in acesas else "#1B2430", **({"glow": 1.35} if i in acesas else {}))
        b([.02, .34, .03], [jx, jy, .475], W); b([.24, .02, .03], [jx, jy, .475], W)
        for d in (-.2, .2): b([.07, .4, .03], [jx + d, jy, .455], V)
    b([.62, .08, .34], [0, .82, .58], W); b([.7, .05, .4], [0, .88, .58], N)
    for d in (-.25, .25): b([.045, .78, .045], [d, .4, .7], W, shape="cylinder")
    b([.28, .62, .04], [0, .33, .46], "#7A1F1F"); b([.075, .02, .075], [0, .5, .49], "#2E7D4F", **FRENTE); b([.7, .08, .3], [0, .04, .62], "#B9B5AB")
    for i in range(16): b([.026, 0, 0], [-1.5 + i * .2, 1.33, .54], (RED, "#FFD36B", VERDE)[i % 3], shape="sphere", glow=1.7)
    for d in (-1.0, -.6, .6, 1.0): b([.16, 0, 0], [d, .1, .62], "#2F5A3A", shape="sphere"); b([.1, 0, 0], [d, .21, .62], N, shape="sphere")
    return o


def kevin(c, i, b, f, foto, p, q, t, extra=(), acesas=range(9), look="vivo"):
    """foto real da casa se ela já estiver em imagens/; senão, a maquete"""
    if (ROOT / f"episodes/{SLUG}/imagens/{f}.jpg").exists(): return c.foto(i, b, f, *foto, look=look)
    c.maq(i, b, p, q, t, [neve(6.0, 4.0), *casa(0, -.5, 1.0, tuple(acesas)), pinheiro(-2.35, -.5, 2.1), pinheiro(2.4, -.7, 2.4), pinheiro(-2.6, -1.4, 1.7), luz([0, 1.1, 1.0], "#FFC46B", 6, 3.4), *extra], dict(shape="box", size=[6.2, 4.2], color=CHAO), dict(NOITE, ambient=1.25), fov=31, blur=.9)


def trilho(w=5.2, z=0): return [bloco([w, .05, .05], [0, .05, z + .3], "#7F8894"), bloco([w, .05, .05], [0, .05, z - .3], "#7F8894"), bloco([.1, .04, .95], [-w / 2 + .15, .03, z], MADEIRA, repeat=dict(count=16, step=[(w - .3) / 15, 0, 0]))]
def robo(x, z, anda):
    M, C = "#8D99A6", "#5B6672"
    P = [([.62, .7, .4], [0, 1.0, 0], M, 0), ([.4, .36, .36], [0, 1.56, 0], M, 0), ([.3, .1, .3], [0, 1.36, 0], C, 0), ([.3, .06, .02], [0, 1.6, .19], "#FF4A3D", 1.8), ([.16, .62, .2], [-.42, .98, .1], C, 0), ([.16, .62, .2], [.42, .98, .1], C, 0), ([.2, .62, .24], [-.17, .34, 0], C, 0), ([.2, .62, .24], [.17, .34, 0], C, 0), ([.5, .1, .24], [0, .68, 0], "#3E4752", 0), ([.09, .09, .02], [.15, 1.15, .21], "#FFC46B", 1.4)]
    out = []
    for i, (sz, p, cor, g) in enumerate(P):
        q = [x + p[0], p[1], z + p[2]]; n = 8
        out.append(bloco(sz, q, cor, moves=mv(*[(anda[0] + (anda[1] - anda[0]) * k / n, [q[0] + anda[2] * k / n, q[1] + (.06 if k % 2 else 0), q[2]]) for k in range(n + 1)]), **({"glow": g} if g else {})))
    return out
def ipod(x, y, z, s, tela=None):
    out = [bloco([.62 * s, 1.04 * s, .1 * s], [x, y + .52 * s, z], "#D3D9DF"), bloco([.2 * s, .02 * s, .2 * s], [x, y + .3 * s, z + .055 * s], "#8E98A3", **FRENTE), bloco([.075 * s, .03 * s, .075 * s], [x, y + .3 * s, z + .06 * s], "#D3D9DF", **FRENTE)]
    out.append(dict(type="image", image=tela, height=.31 * s, position=[x, y + .56 * s, z + .07 * s]) if tela else bloco([.5 * s, .38 * s, .02], [x, y + .77 * s, z + .055 * s], "#7FC4FF", glow=1.0))
    return out


NOITE = dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", level=[dict(atMs=0, value=.8)], ambient=1.0)
CASA = dict(key="#FFCB94", rim="#8FA8D8", background="#17131A", level=[dict(atMs=0, value=.85)], ambient=.55)
FESTA = dict(key="#FFE0B0", rim="#7FB0D8", background="#12171F", level=[dict(atMs=0, value=.9)], ambient=.5)

# 1 ------------------------------------------------------------------ abertura
c = Cap(1, 0, 55.4, dict(lightAt=[32900, 36000, 38900, 42400]))
kevin(c, "abertura", 3.0, "casa1", ((.5, .5, 1.05), (.5, .5, 1.26)), [-1.5, 1.5, 7.4], [.2, 1.2, 5.4], [0, .95, -.3])
c.foto("sofa", 6.5, "sofa", (.5, .55, 1.05), (.5, .5, 1.2))
c.maq("vespera", 13.6, [-2.3, 1.7, 7.4], [1.1, 1.6, 6.2], [0, 1.0, 0],
      [neve(), placa("23", [-1.25, .75, .2], 1.0, .9, 150, bg="#8E2B2B"), placa("24", [0, .75, .2], 1.0, .9, 150, bg="#24303C", glow=.2), placa("25", [1.25, .75, .2], 1.0, .9, 150, bg="#24303C", glow=.2), *[bloco([.06, .75, .06], [x, .4, .15], MADEIRA) for x in (-1.25, 0, 1.25)],
       host("padrao", [-2.05, .07, .5], (0, "parado"), (9.2, "apontando"), (11.4, "pulando"), scale=.72, lit=.2), *[modelo("lp.tree_pine", [x, .07, -.9], h, fromMs=ms(11.3 + i * .25)) for i, (x, h) in enumerate(((-1.9, 1.5), (-.6, 1.9), (.7, 1.7), (1.9, 2.0)))], luz([-1.25, 1.3, 1.3], "#FFC46B", 8, 3, fromMs=ms(11.3))],
      dict(shape="box", size=[5.4, 3.4], color=CHAO), NOITE, fov=31, blur=1.0)
c.foto("natal", 17.3, "sala", (.5, .5, 1.05), (.42, .5, 1.22))
kevin(c, "kevin", 19.6, "casa2", ((.5, .5, 1.1), (.5, .5, 1.3)), [.5, 1.05, 5.9], [-.3, 1.05, 5.1], [-.85, .95, -.2], [host("padrao", [.95, .06, .75], (0, "em_panico"), scale=.42, lit=.25)], acesas=(4,))
c.foto("grinch", 20.95, "whoville", (.5, .5, 1.06), (.55, .5, 1.15), look="vivo")
c.maq("trem", 22.6, [-1.6, 1.2, 6.4], [.4, 1.2, 5.8], [.1, .8, 0], [neve(5.2, 3.4), *trilho(5.0), *trem(-.4, 0, .95, .09, (20.6, 22.9, .9)), *[pinheiro(x, z, h) for x, z, h in ((-2.0, -1.2, 1.7), (-.5, -1.4, 2.0), (1.0, -1.3, 1.7), (2.1, -1.2, 2.0))]], dict(shape="box", size=[5.4, 3.6], color=CHAO), NOITE, fov=31, blur=1.0)
c.foto("escritorio", 24.8, "dunder", (.5, .5, 1.05), (.55, .45, 1.18))
c.foto("todo_ano", 29.0, "chicago", (.5, .5, 1.05), (.5, .5, 1.25), look="vivo")
c.maq("bastidor", 32.6, [2.8, 1.9, 7.2], [-1.6, 1.9, 6.8], [.1, 1.0, 0],
      [bloco([2.2, 1.7, .08], [-.3, .87, 0], "#7A2F33"), bloco([2.5, .12, .4], [-.3, 1.78, .06], "#F4EFE6"), bloco([.22, .4, .22], [.35, 2.0, 0], "#5A2327"), bloco([.13, .04, .13], [-.3, .72, .08], "#2F8F5B", **FRENTE), *[bloco([.045, 0, 0], [-1.4 + i * .22, 1.69, .2], (RED, "#FFD36B", VERDE)[i % 3], shape="sphere", glow=1.7) for i in range(11)], bloco([.5, .9, .1], [-.3, .47, .02], "#F4EFE6"), *[bloco([.4, .45, .1], [x, 1.15, .02], "#FFC46B", glow=1.3) for x in (-.95, .35)], bloco([.07, 1.7, .07], [.5, .85, -.6], MADEIRA, tilt=lv((0, .35))), bloco([.07, 1.7, .07], [-1.0, .85, -.6], MADEIRA, tilt=lv((0, -.35))),
       bloco([.05, 2.3, .05], [1.9, 1.15, .6], "#7F8894"), bloco([.5, .34, .4], [1.85, 2.3, .6], "#11151C"), luz([1.4, 2.0, 1.2], "#FFF1D6", 9, 4.5), host("explorador", [1.25, .02, -.5], (0, "andando"), scale=.8, lit=.2, flip=True)],
      dict(radius=2.7), FESTA, fov=31, blur=1.2)
c.foto("q_compra", 35.75, "estrela_arnold", (.5, .5, 1.02), (.5, .5, 1.16))
c.foto("q_trem", 38.6, "trem2", (.5, .5, 1.05), (.6, .5, 1.25))
c.foto("q_palavra", 42.0, "cobie", (.55, .45, 1.05), (.6, .42, 1.2))
c.maq("promessa", 47.8, [1.6, 1.7, 7.4], [-.4, 1.4, 6.0], [0, .9, 0],
      [*presente(0, 0, 1.15), luz([0, 1.7, .9], "#FFD9A0", 9, 3), *arvore(-1.6, -.9, 2.0), *arvore(1.7, -1.0, 1.7), *presente(-1.2, .5, .4, VERDE), *presente(1.25, .45, .34, "#2F6FB5"), host("padrao", [-1.75, .02, .6], (0, "parado"), (44.9, "apontando"), scale=.7, lit=.16)],
      dict(radius=2.5, color="#3A3038"), dict(CASA, level=lv((41.8, .15), (43.2, .9))), fov=30, blur=1.3)
c.globo("chicago", 51.0, [(47.5, -98, 41, 1.1, .08), (50.8, -87.8, 42.0, .3, .42)], (-150, 5), clouds=lv((47, .3), (50, .1)), exposure=1.35, countries=["United States of America"], pins=[pin(-87.73, 42.1, "Winnetka", 48.8, size=22)])
kevin(c, "voce_conhece", 55.4, "casa3", ((.5, .5, 1.05), (.5, .5, 1.3)), [1.2, 1.7, 7.6], [-1.3, 1.25, 5.8], [-.9, 1.0, -.3])
c.tx = [L(.45, 2.75, "Natal na cultura pop", x=420, y=28, size=42), T(3.3, 6.2, "Phoebe, em Friends", eyebrow="1995 · o sofá do Central Perk", size=42), L(9.3, 13.1, "Dia 23 vira Natal", x=740, y=110, size=44, color="primary"),
        L(17.55, 19.3, "Esqueceram de Mim", x=70, y=60, size=42), T(19.75, 20.8, "O Grinch", size=48), T(21.05, 22.45, "Expresso Polar", size=46), T(22.75, 24.6, "The Office", size=48), T(25.4, 28.7, "Anos 90 e 2000", size=48), L(29.4, 32.3, "Por trás das câmeras", x=70, y=60, size=38),
        T(32.95, 35.45, "Qual compra?", eyebrow="Schwarzenegger", position="top", size=40), T(36.05, 38.35, "Cadê o trem?", eyebrow="Expresso Polar", position="top", size=40), T(38.95, 41.75, "Qual palavra?", eyebrow="How I Met Your Mother", position="top", size=40), L(43.4, 47.4, "Guarde este presente", x=690, y=120, size=36), L(51.4, 55.0, "A casa do Kevin", x=70, y=60, eyebrow="Primeira parada", size=44)]
c.so = [S("impacto", .05, volume=.7), S("passagem", 2.9), S("clique", 9.2), S("toque", 11.4), S("passagem", 13.5), S("passagem", 19.5, volume=.6), S("motor", 21.0, 1.5, volume=.4), S("passagem", 24.7), S("toque", 32.95), S("toque", 36.05), S("toque", 38.95), S("subida", 40.5, 1.7), S("impacto", 42.4), S("passagem", 47.7), S("toque", 48.9), S("impacto", 51.2, volume=.6)]
c.salva("Feliz véspera da véspera")

# 2 ------------------------------------------------------------------ a casa do Kevin
c = Cap(2, 1.9, 92.9, dict(already=4), 1)
c.maq("lista", 7.0, [-2.3, 1.7, 7.0], [1.0, 1.6, 6.0], [.3, 1.0, 0],
      [bloco([1.1, .75, .4], [.2, .42, 0], "#8A4B2A"), bloco([.4, .06, .08], [.2, .84, 0], "#3A2417"), bloco([.7, .5, .3], [1.15, .28, .35], "#2F6FB5"), placa("PASSAPORTE  OK", [1.55, 1.55, -.6], 1.7, .3, 40, bg="#1C2530"), placa("MALAS  OK", [1.55, 1.2, -.6], 1.7, .3, 40, bg="#1C2530", fromMs=ms(4.2)), placa("CRIANÇAS  ?", [1.55, .85, -.6], 1.7, .3, 40, bg="#8E2B2B", fromMs=ms(5.6)),
       host("jornalista", [-1.05, .02, .2], (0, "segurando"), (5.6, "em_panico"), scale=.84, lit=.18)],
      dict(radius=2.7), FESTA, fov=30, blur=1.2)
kevin(c, "e_se", 12.8, "casa2", ((.5, .5, 1.05), (.5, .5, 1.32)), [-2.4, 1.6, 7.8], [.6, 1.3, 5.8], [.1, .9, -.2], [modelo("lp.van", [0, .07, 1.0], .55, 1.57, moves=mv((7.0, [-.2, .07, 1.0]), (8.2, [-.2, .07, 1.0]), (10.8, [4.2, .07, 1.0]))), modelo("lp.suv", [0, .07, 1.35], .5, 1.57, moves=mv((7.0, [-1.6, .07, 1.35]), (8.0, [-1.6, .07, 1.35]), (10.9, [3.6, .07, 1.35])))], acesas=(2,), look="noite")
c.foto("warner", 18.1, "warner", (.5, .3, 1.02), (.5, .28, 1.14), layout="card")
c.maq("planob", 24.2, [-2.2, 1.7, 7.6], [1.4, 1.6, 6.8], [0, 1.0, 0],
      [modelo("lp.building_c", [-1.6, .02, -.6], 1.9), modelo("lp.building_e", [1.6, .02, -.6], 1.9), placa("WARNER", [-1.6, 2.0, -.4], 1.2, .34, 44, bg="#24303C"), placa("FOX", [1.6, 2.0, -.4], .9, .34, 48, bg="#8E2B2B", fromMs=ms(22.2)),
       host("aviador", [0, .02, .7], (0, "andando"), (18.2, "correndo"), (22.6, "parado"), scale=.72, lit=.2, moves=mv((18.1, [-1.3, .02, .7]), (22.4, [1.0, .02, .7]))), *[bloco(sz, [0, 1.0, .85], cor, moves=mv((18.1, [-1.05 + dx, .62 + dy, .9 + dz]), (22.4, [1.25 + dx, .62 + dy, .9 + dz]))) for sz, dx, dy, dz, cor in (([.3, .38, .04], 0, 0, 0, "#F4EFE6"), ([.2, .03, .01], 0, .1, .03, "#8E2B2B"), ([.2, .02, .01], 0, .02, .03, "#7F8894"), ([.2, .02, .01], 0, -.05, .03, "#7F8894"))]],
      dict(shape="box", size=[5.4, 3.4], color=CHAO), NOITE, fov=31, blur=1.0)
c.maq("fora", 28.1, [2.4, 1.6, 7.2], [-.8, 1.7, 6.6], [0, 1.0, 0],
      [bloco([.55, .06, .55], [0, .78, 0], "#8E2B2B", shape="cylinder"), bloco([.06, .74, .06], [0, .4, 0], MADEIRA, shape="cylinder"), modelo("lp.pizza", [0, .82, 0], .07), bloco([.03, .2, .03], [.3, .9, -.1], "#F4EFE6", shape="cylinder"), bloco([.035, 0, 0], [.3, 1.03, -.1], "#FFC46B", shape="sphere", glow=2), host("padrao", [-1.05, .02, .1], (0, "em_panico"), (26.0, "apontando"), scale=.78, lit=.2),
       host("jornalista", [1.5, .02, .3], (0, "andando"), scale=.78, lit=.16, moves=mv((24.5, [.95, .02, .2]), (25.8, [3.2, .02, .6])), untilMs=ms(25.85)),
       host("aviador", [2.9, .02, .4], (0, "andando"), (27.2, "parado"), scale=.78, lit=.2, flip=True, moves=mv((25.9, [2.2, .02, .4]), (27.0, [1.05, .02, .2])), fromMs=ms(25.9)), luz([0, 1.6, .7], "#FFB35C", 6, 3)],
      dict(radius=2.7, color="#3A3038"), CASA, fov=31, blur=1.4)
if (ROOT / f"episodes/{SLUG}/imagens/casa4.jpg").exists(): c.foto("existe", 31.1, "casa4", (.5, .5, 1.06), (.52, .5, 1.22), look="vivo")
else: c.globo("existe", 31.1, [(27.8, -92, 41.5, .5, .2), (31.0, -87.7, 42.1, .2, .45)], (-150, 5), clouds=lv((28, .1)), exposure=1.35, countries=["United States of America"], pins=[pin(-87.73, 42.1, "A casa do Kevin", 28.5, size=24)])
c.maq("ginasio", 36.0, [3.0, 2.5, 8.2], [-1.2, 2.1, 7.0], [0, 1.0, 0],
      [bloco([5.6, .04, 3.4], [0, .03, 0], "#B9823F"), bloco([5.3, .012, .05], [0, .06, 1.4], "#F4EFE6"), bloco([.08, 2.1, .08], [2.45, 1.05, -.9], "#7F8894"), bloco([.95, .6, .05], [2.2, 2.05, -.9], "#F4EFE6", rotationY=-.5), bloco([.2, .04, .2], [2.05, 1.8, -.72], RED, shape="cylinder"),
       bloco([2.5, .06, 1.9], [-.5, .08, 0], "#7A2F33"), bloco([2.5, 1.5, .08], [-.5, .8, -.95], "#C9B48A"), bloco([.08, 1.5, 1.9], [-1.75, .8, 0], "#B8A27A"), modelo("furn.loungeSofa", [-.75, .11, -.55], .62), modelo("furn.lampRoundFloor", [.45, .11, -.6], 1.25), luz([-.4, 1.2, .3], "#FFB35C", 6, 2.6), modelo("furn.speaker", [1.35, .05, .7], .6), host("explorador", [1.7, .05, .5], (0, "apontando"), scale=.62, lit=.2, flip=True)],
      dict(shape="box", size=[6.2, 3.8], color=CHAO), dict(ambient=.45, focus=[0, .7, 0], angle=.62), fov=32, blur=1.0)
c.maq("piscina", 40.2, [-2.6, 2.4, 7.4], [1.0, 2.0, 6.4], [0, .8, 0],
      [bloco([4.4, .5, .12], [0, .27, -1.25], "#C7D4DC"), bloco([4.4, .22, .12], [0, .13, 1.25], "#C7D4DC"), bloco([.12, .5, 2.5], [-2.2, .27, 0], "#C7D4DC"), bloco([.12, .5, 2.5], [2.2, .27, 0], "#C7D4DC"),
       bloco([4.3, .3, 2.4], [0, .17, 0], "#2F7FB5", moves=mv((36.0, [0, .02, 0]), (38.8, [0, .19, 0]))), modelo("furn.cabinetBedDrawerTable", [-1.3, .22, -.5], .6, .4, tilt=lv((36, .1), (38, -.12), (40, .1))), modelo("lp.barrel", [1.35, .2, -.4], .75, tilt=lv((36, -.2), (38, .15), (40, -.1))),
       host("padrao", [0, .1, .1], (0, "segurando"), scale=.72, lit=.18)],
      dict(shape="box", size=[5.2, 3.3], color=CHAO), dict(key="#CFE4FF", rim="#6EC3E8", ambient=.5, focus=[0, .5, 0], angle=.6), fov=31, blur=1.0)
c.maq("quadra", 44.4, [2.6, 2.0, 7.4], [-1.0, 1.7, 6.2], [0, .85, 0],
      [bloco([5.2, .04, 3.2], [0, .03, 0], "#B9823F"), bloco([5.0, .012, .05], [0, .06, 1.35], "#F4EFE6"), bloco([.08, 2.2, .08], [2.35, 1.1, -1.0], "#7F8894"), bloco([.95, .6, .05], [2.1, 2.1, -1.0], "#F4EFE6", rotationY=-.4), bloco([.2, .04, .2], [1.95, 1.85, -.8], RED, shape="cylinder"),
       bloco([3.0, 1.35, .1], [-.55, .74, -.95], "#DDE3E8"), *[bloco([.17, .24, .03], [-1.75 + i * .48, .98, -.88], "#7FC4FF", shape="box", glow=1.1) for i in range(6)], *[modelo("furn.chairModernCushion", [-1.5 + i * .62, .06, -.35], .72, 1.57) for i in range(4)], host("padrao", [-1.5 + .62 * 3 + .75, .06, .2], (0, "apontando"), scale=.7, lit=.2, flip=True), modelo("lp.crate", [-2.0, .06, .7], .4)],
      dict(shape="box", size=[5.8, 3.6], color=CHAO), dict(ambient=.45, focus=[0, .7, 0], angle=.62), fov=31, blur=1.0)
c.foto("fita", 48.8, "fita", (.5, .5, 1.05), (.5, .5, 1.25))
c.maq("falso", 52.4, [-2.6, 1.6, 7.4], [.7, 1.8, 6.6], [.45, 1.15, 0],
      [host("detetive", [-.95, .02, .2], (0, "apontando"), scale=.86, lit=.14), modelo("furn.desk", [.55, .02, -.2], .85), placa("CENA 1 · DIA 1", [.55, .92, .15], 1.6, .5, 42), bloco([.05, 2.2, .05], [2.0, 1.1, -.9], "#7F8894"), bloco([.5, .32, .4], [1.95, 2.25, -.75], "#11151C"), luz([1.5, 2.0, .2], "#FFF1D6", 9, 4.5)],
      dict(radius=2.7, color="#242A33"), dict(ambient=.35, beam=.24, key="#E8EDF6"), fov=30, blur=1.2)
c.foto("bilheteria", 57.55, "culkin", (.5, .5, 1.02), (.5, .5, 1.12), layout="card")
c.globo("polonia", 61.7, [(57.2, 6, 47, 1.2, .05), (61.4, 19.3, 51.6, .42, .35)], (150, 0), clouds=lv((57, .15)), exposure=1.4, countries=["Poland"], pins=[pin(21, 52.2, "Varsóvia", 58.6, size=20)])
c.foto("acervo", 68.0, "acervo", (.5, .5, 1.05), (.5, .45, 1.28))
c.foto("talkboy", 73.95, "talkboy", (.5, .5, 1.05), (.5, .5, 1.25))
c.foto("inventado", 79.4, "talkboy2", (.5, .12, 1.0), (.5, .2, 1.08))
c.maq("prateleira", 84.45, [-2.2, 1.7, 7.4], [1.1, 1.6, 6.2], [0, 1.0, 0],
      [*[bloco([3.6, .06, .5], [0, y, -.6], "#9AA7B4") for y in (.5, 1.05, 1.6)], *[bloco([.06, 1.9, .5], [x, .97, -.6], "#7F8894") for x in (-1.8, 1.8)], *[bloco([.3, .3, .2], [-1.4 + i * .56, y + .18, -.55], "#D9A441" if (i + j) % 2 else "#2F6FB5", untilMs=ms(80.6 + ((i * 5 + j * 3) % 11) * .25)) for j, y in enumerate((.5, 1.05, 1.6)) for i in range(6)],
       placa("ESGOTADO", [0, .62, .0], 1.6, .42, 60, bg="#8E2B2B", fromMs=ms(83.2)), modelo("lp.blocky_c", [-1.1, .02, .8], .8, 3.3), modelo("lp.blocky_b", [-.3, .02, .95], .78, 3.0), modelo("lp.blocky_e", [.6, .02, .85], .76, 3.2), modelo("lp.blocky_i", [1.35, .02, .8], .8, 2.9)],
      dict(shape="box", size=[4.8, 3.2], color=CHAO), FESTA, fov=31, blur=1.0)
if (ROOT / f"episodes/{SLUG}/imagens/columbus.jpg").exists(): c.foto("columbus", 89.9, "columbus", (.5, .4, 1.02), (.5, .38, 1.14), layout="card")
else: c.maq("columbus", 89.9, [-2.2, 1.6, 7.0], [.9, 1.5, 5.8], [.1, .95, 0],
      [bloco([.7, .05, .5], [-.7, .62, 0], "#1B2027"), bloco([.7, .34, .05], [-.7, 1.12, -.24], "#1B2027"), placa("DIRETOR", [-.7, .95, -.2], .72, .26, 34, bg="#1B2027", glow=.6), *[bloco([.05, 1.3, .05], [-.7 + dx, .65, dz], MADEIRA) for dx in (-.37, .37) for dz in (-.24, .24)], host("padrao", [.55, .02, .3], (0, "apontando"), scale=.86, lit=.18, flip=True), bloco([.6, .42, .3], [1.75, 1.35, -.2], "#2B3038"), bloco([.13, .3, .13], [1.38, 1.35, -.2], "#7F8894", shape="cylinder", tilt=DEITADO), *[bloco([.05, 1.2, .05], [1.75 + d, .6, -.2], "#7F8894", tilt=[dict(atMs=0, value=d * .9)]) for d in (-.22, .22)], *arvore(-1.9, -.9, 1.7)],
      dict(radius=2.6), FESTA, fov=30, blur=1.2)
c.foto("fila", 92.9, "shopping", (.5, .5, 1.05), (.5, .5, 1.18), look="vivo")
c.tx = [L(3.5, 6.7, "John Hughes", x=130, y=80, eyebrow="Roteirista", size=38), L(10.9, 12.5, "E se eu esquecesse?", x=70, y=60, size=42), T(13.3, 17.7, "Mais de US$ 14 milhões", eyebrow="Orçamento da Warner", size=42), T(18.7, 23.8, "O plano B", eyebrow="Fox", size=48), L(24.6, 27.8, "Warner: não. Fox: sim.", x=70, y=60, size=36), T(28.7, 30.8, "Winnetka, Illinois", size=46), L(31.6, 35.4, "Cenário no ginásio", x=70, y=60, size=40), L(36.5, 39.6, "O porão: a piscina", x=70, y=60, size=40), L(40.6, 44.1, "O avião: a quadra", x=70, y=60, size=40), T(45.0, 48.3, "O filme de gângster", size=46), L(49.0, 52.2, "Gravado em 1 dia", x=70, y=60, size=40),
        T(52.9, 57.2, "US$ {n} milhões", eyebrow="Do custo à bilheteria", size=50, counter=conta(18, 476, 55.0, 56.8)), T(58.0, 61.3, "Todo Natal na TV", eyebrow="Polônia", size=48), T(62.4, 67.6, "Registro Nacional de Filmes", eyebrow="Biblioteca do Congresso, 2023", size=40), T(70.4, 73.6, "Talkboy", size=54), T(74.5, 79.1, "Primeiro o filme", eyebrow="Depois a loja", size=46), L(80.0, 84.1, "Esgotou no Natal de 1993", x=70, y=60, size=38), T(86.4, 89.6, "Chris Columbus", eyebrow="Diretor", size=48)]
c.so = [S("impacto", .05, volume=.6), S("clique", 4.2), S("clique", 5.6), S("toque", 11.0), S("passagem", 18.0), S("clique", 21.8), S("toque", 25.9), S("passagem", 31.0), S("clique", 36.6), S("passagem", 40.1), S("clique", 49.3), S("subida", 54.9, 1.8), S("impacto", 56.8, volume=.7), S("toque", 58.7), S("passagem", 61.6), S("clique", 70.5), S("clique", 80.8), S("clique", 81.8), S("carimbo", 83.2, volume=.6), S("passagem", 84.4)]
c.salva("A casa do Kevin")

# 3 ------------------------------------------------------------------ o boneco
c = Cap(3, 1.9, 85.0, dict(already=4, pay=[dict(layer=1, atMs=22200)]), 1)
c.foto("natal95", 4.85, "moa2", (.5, .5, 1.05), (.5, .45, 1.22), look="vivo")
c.foto("buzz", 7.9, "buzz", (.6, .5, 1.1), (.68, .5, 1.45))
c.maq("todos", 14.4, [-2.4, 2.4, 7.8], [1.4, 2.0, 6.6], [0, .8, 0],
      [bloco([.9, .6, .9], [0, .32, 0], "#2B2F36", shape="cylinder"), *presente(0, 0, .55, "#5B3FA0", "#8CF07A", y=.62), luz([0, 1.7, .8], "#C9FFD0", 9, 3), dict(type="crowd", models=["lp.blocky_a", "lp.blocky_b", "lp.blocky_c", "lp.blocky_f"], height=.6, area=[4.6, 4.6], round=True, max=46, clear=.8, natural=False, count=lv((7.6, 6), (10.4, 46)), position=[0, .02, 0])],
      dict(radius=2.7), FESTA, fov=31, blur=1.0)
c.maq("cidade", 21.8, [-3.0, 1.9, 7.8], [2.2, 1.8, 7.2], [0, 1.0, 0],
      [*[modelo(f"lp.building_{b}", [x, .02, -1.0], h) for b, x, h in (("a", -2.1, 1.9), ("c", -.8, 2.3), ("e", .6, 2.0), ("g", 2.0, 2.4))], bloco([5.8, .03, 1.1], [0, .03, .5], "#20262E"), host("aviador", [0, .03, .55], (0, "correndo"), scale=.72, lit=.2, moves=mv((14.4, [-2.2, .03, .55]), (21.8, [2.0, .03, .55]))), modelo("lp.taxi", [0, .04, 1.05], .5, 1.57, moves=mv((14.4, [2.4, .04, 1.05]), (20.5, [-2.6, .04, 1.05]))), pinheiro(-1.45, -.35, .8), pinheiro(1.3, -.35, .8)],
      dict(shape="box", size=[6.0, 3.4], color="#DDE5EC"), NOITE, fov=31, blur=1.0)
c.foto("arnold", 26.5, "arnold4", (.5, .4, 1.02), (.5, .36, 1.14), layout="card")
c.maq("robo", 30.15, [2.6, 1.5, 7.2], [-1.2, 1.4, 6.4], [0, .95, 0],
      [*robo(1.7, 0, (26.4, 30.1, -1.35)), *[dict(o, moves=mv((26.4, o["position"]), (30.1, [o["position"][0] - 1.5, *o["position"][1:]]))) for o in presente(-.1, .2, .5, "#5B3FA0", "#8CF07A")], *presente(-1.9, -.7, .4), pinheiro(1.6, -1.0, 1.6)],
      dict(radius=2.7, color="#3A3038"), CASA, fov=31, blur=1.2)
c.maq("turbo", 37.95, [2.2, 1.6, 7.0], [-.8, 1.5, 5.6], [.2, 1.1, 0],
      [bloco([1.3, 1.9, .06], [0, 1.0, -.32], "#B7352E"), bloco([1.3, .12, .6], [0, .08, -.02], "#E8B33C"), bloco([1.3, .34, .08], [0, 1.76, -.29], "#E8B33C"), host("astronauta", [0, .14, 0], (0, "parado"), (31.4, "apontando"), (34.4, "parado"), scale=.74, lit=.2), *[bloco([.05, 1.55, .5], [x, .95, -.05], "#E8B33C") for x in (-.66, .66)], luz([0, 1.4, 1.3], "#FFF1D6", 8, 3), placa("EDIÇÃO DE NATAL", [0, .02, .55], 1.6, .28, 32, bg="#24303C"),
       modelo("furn.televisionModern", [-1.75, .55, -.4], .7, .5), bloco([.9, .5, .5], [-1.75, .27, -.45], MADEIRA), host("cientista", [1.55, .02, .3], (0, "apontando"), scale=.76, lit=.18, flip=True)],
      dict(radius=2.7), FESTA, fov=30, blur=1.2)
c.globo("minnesota", 42.4, [(37.6, -98, 40, 1.1, .08), (42.2, -93.4, 44.6, .3, .42)], (-150, 5), clouds=lv((37, .25), (40, .1)), exposure=1.35, countries=["United States of America"], pins=[pin(-93.1, 44.95, "Saint Paul", 39.4, size=22)])
c.foto("luzes", 47.5, "rice", (.5, .5, 1.05), (.5, .45, 1.2))
c.foto("do_ano", 52.5, "noel2", (.5, .1, 1.02), (.55, .1, 1.14), look="vivo")
c.foto("tb", 54.0, "talkboy", (.5, .5, 1.15), (.5, .5, 1.25))
c.foto("pr", 56.0, "rangers", (.5, .45, 1.08), (.5, .45, 1.18))
c.foto("bz", 57.5, "buzz2", (.3, .5, 1.3), (.3, .5, 1.42))
c.maq("elmo", 67.2, [-1.9, 1.5, 6.4], [1.0, 1.35, 5.0], [.1, .95, 0],
      [*[bloco([r, 0, 0], p, "#D8342B", shape="sphere", tilt=lv(*[(64.6 + i * .12, (.07 if i % 2 else -.07)) for i in range(18)])) for r, p in ((.52, [0, .55, 0]), (.44, [0, 1.3, .02]), (.17, [-.55, .75, .1]), (.17, [.55, .75, .1]), (.2, [-.28, .16, .3]), (.2, [.28, .16, .3]))],
       *[bloco([.13, 0, 0], [x, 1.62, .28], "#F7F7F7", shape="sphere") for x in (-.14, .14)], *[bloco([.05, 0, 0], [x * .95, 1.64, .4], "#11151C", shape="sphere") for x in (-.14, .14)], bloco([.1, 0, 0], [0, 1.45, .45], "#F08A24", shape="sphere"), luz([0, 1.5, 1.4], "#FFE9D0", 7, 3), *presente(-1.6, -.5, .5, VERDE), *arvore(1.7, -.8, 1.9), host("padrao", [1.35, .02, .5], (0, "parado"), (64.8, "apontando"), scale=.66, lit=.18, flip=True)],
      dict(radius=2.5, color="#3A3038"), CASA, fov=30, blur=1.0)
c.foto("preco", 72.5, "noel", (.5, .55, 1.05), (.45, .55, 1.22), look="vivo")
c.maq("milhao", 75.7, [2.4, 2.4, 7.6], [-1.0, 2.8, 8.0], [0, .7, 0],
      [*[bloco([.3, .26, .3], [-2.0 + (i % 11) * .4, .15 + (i // 11) * .27, -.4 + (i % 3) * .1], "#D8342B" if i % 2 else "#B7352E", fromMs=ms(72.6 + i * .05)) for i in range(44)], modelo("lp.delivery_van", [0, .02, 1.0], .85, 1.57, moves=mv((72.4, [-1.8, .02, 1.0]), (75.7, [1.0, .02, 1.0])))],
      dict(shape="box", size=[5.4, 3.4], color=CHAO), FESTA, fov=31, blur=1.0)
c.foto("igual", 79.6, "estrela_arnold", (.5, .5, 1.05), (.5, .5, 1.24))
c.foto("fila2", 82.35, "shopping", (.5, .55, 1.25), (.5, .5, 1.05), look="vivo")
c.foto("hanks", 85.0, "hanks", (.5, .36, 1.02), (.5, .33, 1.12), layout="card")
c.tx = [T(.5, 4.5, "Procurando um presente", eyebrow="Chris Columbus", size=42), T(5.3, 7.6, "Buzz Lightyear", eyebrow="Toy Story", size=48), L(9.2, 13.4, "Todo mundo quer um", x=770, y=90, size=36), L(15.8, 20.8, "Dia 24, em cima da hora", x=130, y=70, size=34), T(22.2, 26.1, "Um Herói de Brinquedo", eyebrow="1996", size=46), L(26.9, 29.7, "O Exterminador", x=130, y=80, size=42), L(31.6, 37.0, "Turbo Man", x=830, y=90, eyebrow="Só existia no filme", size=42),
        T(40.8, 42.2, "Abril", eyebrow="Natal fora de época", size=54), T(43.4, 47.1, "Rice Park", eyebrow="Luzes acesas na primavera", size=46), T(49.9, 52.3, "O brinquedo do ano", size=46), T(52.75, 53.8, "Talkboy", size=46), T(54.2, 55.8, "Power Rangers", size=46), T(56.2, 57.3, "Buzz", size=46), L(60.6, 64.3, "Elmo", x=130, y=90, eyebrow="Natal de 1996", size=52), L(64.6, 66.8, "Ha ha ha!", x=130, y=90, size=44, color="primary"),
        T(67.6, 72.3, "US$ {n}", eyebrow="O Elmo nos anúncios", size=56, counter=conta(29, 1500, 70.0, 71.8)), L(73.0, 75.4, "1 milhão de Elmos", x=130, y=80, size=44), T(76.4, 79.3, "O filme na vida real", size=44), T(82.75, 84.6, "Tom Hanks", size=50)]
c.so = [S("impacto", .05, volume=.6), S("clique", 5.3), S("subida", 8.4, 1.9), S("passagem", 14.3), S("passagem", 21.7), S("impacto", 22.2), S("passagem", 26.4), S("impacto", 31.6, volume=.6), S("toque", 39.4), S("clique", 43.0), S("clique", 52.75), S("clique", 54.2), S("clique", 56.2), S("impacto", 60.6, volume=.7), *[S("toque", 64.7 + i * .5, volume=.6) for i in range(3)], S("subida", 69.9, 1.8), S("impacto", 71.8, volume=.8), S("passagem", 75.6), S("toque", 82.8)]
c.salva("O boneco mais procurado do Natal")
# 4 ------------------------------------------------------------------ o trem
c = Cap(4, 1.9, 99.5, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=86200)]), 1)
c.foto("hanks", 5.3, "hanks2", (.5, .4, 1.02), (.5, .36, 1.14), layout="card")
c.maq("livro", 11.5, [-2.2, 1.7, 7.0], [1.0, 1.6, 5.8], [.2, 1.05, 0],
      [bloco([1.7, 1.25, .16], [.35, .95, 0], "#1F3A5F"), dict(type="image", image=c.img("trem3"), height=.74, position=[.35, .4, .12]), placa("O EXPRESSO POLAR", [.35, 1.2, .1], 1.6, .28, 32, bg="#1F3A5F", color="#FFD36B"), modelo("furn.tableCoffee", [.35, .02, 0], .3), host("cientista", [-1.35, .02, .3], (0, "segurando"), (9.4, "apontando"), scale=.84, lit=.18), placa("DESENHO  NÃO", [1.75, .5, .5], 1.35, .34, 40, bg="#8E2B2B", fromMs=ms(9.5)), luz([.35, 1.7, 1.3], "#FFD9A0", 8, 3)],
      dict(radius=2.6, color="#3A3038"), CASA, fov=30, blur=1.2)
c.foto("bilhao", 17.2, "zemeckis", (.5, .5, 1.05), (.55, .45, 1.2))
c.maq("sala", 25.1, [2.6, 1.8, 7.4], [-1.8, 1.7, 6.6], [0, 1.0, 0],
      [host("padrao", [0, .02, .1], (0, "parado"), (20.8, "andando"), (23.0, "segurando"), scale=.92, lit=.12), *[bloco([.05, 0, 0], [x, y, .32], "#7CF7FF", shape="sphere", glow=1.8, fromMs=ms(23.4 + i * .1)) for i, (x, y) in enumerate(((-.42, 1.15), (.42, 1.15), (-.5, .75), (.5, .75), (0, .95), (-.2, .3), (.2, .3), (0, 1.75)))],
       *[bloco([.05, 1.9, .05], [x, .96, z], "#4B5563") for x, z in ((-2.1, -.6), (2.1, -.6), (-1.5, -1.4), (1.5, -1.4))], *[bloco([.3, .22, .22], [x, 1.95, z], "#11151C") for x, z in ((-2.1, -.6), (2.1, -.6), (-1.5, -1.4), (1.5, -1.4))], *[bloco([.05, 0, 0], [x, 1.95, z + .14], "#FF5A5A", shape="sphere", glow=1.8) for x, z in ((-2.1, -.6), (2.1, -.6), (-1.5, -1.4), (1.5, -1.4))]],
      dict(shape="box", size=[5.4, 3.6], color="#14181F"), dict(ambient=.4, beam=.2, key="#DCE8FF", background="#07090D"), fov=31, blur=1.2)
c.maq("computador", 31.3, [-1.8, 1.7, 6.6], [.8, 1.5, 4.8], [0, 1.1, 0],
      [modelo("furn.desk", [0, .02, 0], .82), bloco([1.75, 1.1, .1], [0, 1.45, -.12], "#11151C"), dict(type="image", image=c.img("polar"), height=.95, position=[0, .93, -.04], fromMs=ms(25.6)), modelo("furn.computerKeyboard", [0, .85, .25], .06), luz([0, 1.5, 1.0], "#A8D0FF", 7, 3), host("explorador", [1.5, .02, .4], (0, "apontando"), scale=.78, lit=.18, flip=True)],
      dict(radius=2.5), dict(FESTA, level=lv((25, .5))), fov=30, blur=1.2)
c.foto("seis", 38.5, "hanks", (.5, .4, 1.02), (.5, .34, 1.16), layout="card")
c.maq("ceia", 42.7, [-2.4, 1.9, 7.4], [1.4, 1.8, 6.6], [0, .95, 0],
      [bloco([3.4, .08, .9], [0, .78, .1], "#8E2B2B"), bloco([3.2, .7, .7], [0, .39, .1], MADEIRA), modelo("lp.cake", [0, .82, .15], .3), modelo("lp.pizza", [-.9, .82, .2], .05), modelo("lp.cupcake", [.9, .82, .2], .24), *[host("padrao", [x, .02, -.55], (38.9 + i * .3, p), scale=.8, lit=.18, flip=i > 2, **({} if i == 0 else dict(fromMs=ms(39 + i * .35)))) for i, (x, p) in enumerate(((-1.7, "parado"), (-.85, "apontando"), (0, "segurando"), (.85, "apontando"), (1.7, "parado")))], luz([0, 1.7, 1.0], "#FFB35C", 9, 4)],
      dict(shape="box", size=[4.8, 3.2], color="#3A3038"), CASA, fov=31, blur=1.2)
c.foto("modelo", 49.8, "trem3", (.45, .5, 1.05), (.6, .45, 1.28), look="vivo")
c.foto("estadio", 54.5, "estadio", (.5, .5, 1.05), (.6, .4, 1.2))
c.maq("menino", 58.65, [-2.4, 1.3, 7.4], [1.2, 1.2, 6.0], [.1, .85, 0],
      [bloco([4.6, .2, 1.3], [.1, .12, -.3], "#8A9099"), *trem(.45, -.3, 1.0, .22), modelo("lp.blocky_c", [-1.35, .02, .9], .95, 2.6), modelo("lp.blocky_e", [-.75, .02, 1.0], .6, 2.9), modelo("lp.tree_autumn", [-2.1, .02, -.9], 1.8), modelo("lp.tree_autumn", [2.4, .02, -1.0], 1.6)],
      dict(shape="box", size=[5.8, 3.6], color="#33402F"), FESTA, fov=31, blur=1.0)
c.foto("autor", 62.5, "allsburg", (.5, .4, 1.02), (.5, .36, 1.14), layout="card")
c.foto("copia", 67.5, "trem2", (.5, .5, 1.04), (.65, .55, 1.3))
c.foto("tender", 71.4, "trem4", (.4, .45, 1.1), (.3, .42, 1.55))
c.maq("numero", 79.4, [-1.8, 1.5, 6.6], [1.0, 1.4, 5.4], [0, 1.0, 0],
      [placa("12", [-.62, .72, 0], 1.12, .95, 170, bg="#11151C", color="#F4EFE6"), placa("25", [.62, .72, 0], 1.12, .95, 170, bg="#11151C", color="#F4EFE6"), bloco([2.7, .1, .3], [0, .62, 0], "#B7352E"), placa("MÊS", [-.62, .2, .12], .9, .3, 36, bg="#8E2B2B", fromMs=ms(72.4)), placa("DIA", [.62, .2, .12], .9, .3, 36, bg="#8E2B2B", fromMs=ms(74.0)), *arvore(-1.8, -.7, 1.8), *arvore(1.8, -.7, 1.8), *[bloco([.06, 0, 0], [-1.3 + i * .29, 1.95 - .12 * (1 - abs(i - 4.5) / 4.5), .1], (RED, "#FFD36B", VERDE)[i % 3], shape="sphere", glow=1.6, fromMs=ms(77.4 + i * .08)) for i in range(10)]],
      dict(radius=2.5), NOITE, fov=30, blur=1.0)
c.foto("irmas", 84.0, "festa_trem", (.5, .5, 1.05), (.42, .5, 1.22))
c.globo("onde", 88.3, [(83.6, -98, 40, 1.1, .08), (87.8, -84.4, 43.0, .28, .42)], (-150, 5), clouds=lv((83, .2), (86, .08)), exposure=1.35, countries=["United States of America"], pins=[pin(-84.18, 43.0, "Owosso", 85.6, size=22)])
c.maq("natal", 95.2, [-2.6, 1.3, 7.6], [1.4, 1.4, 6.8], [0, .8, 0],
      [neve(5.6, 3.6), *trilho(5.4), *trem(-1.2, 0, .85, .09, (88.0, 95.4, 2.6)), *[pinheiro(x, z, h) for x, z, h in ((-2.3, -1.2, 1.7), (-1.1, -1.4, 2.0), (.3, -1.3, 1.6), (1.5, -1.4, 2.1), (2.4, -1.1, 1.5))], luz([.6, 1.1, 1.0], "#FFD9A0", 8, 4)],
      dict(shape="box", size=[5.8, 3.8], color=CHAO), NOITE, fov=31, blur=1.0)
c.foto("proximo", 99.5, "grinchmas", (.5, .5, 1.05), (.5, .45, 1.3), look="vivo")
c.tx = [T(.6, 4.8, "Tom Hanks", eyebrow="O leitor da casa", size=48), T(11.8, 14.6, "Robert Zemeckis", eyebrow="Diretor", size=46), T(15.4, 17.0, "US$ 1 bilhão", eyebrow="O orçamento", size=56, color="primary"), L(20.0, 24.6, "Captura de movimento", x=130, y=70, size=36), L(27.7, 30.9, "2004", x=130, y=90, size=58), T(31.8, 33.8, "6 papéis", size=56), T(34.05, 35.4, "O condutor", size=44), T(35.6, 37.0, "O Papai Noel", size=44), T(37.2, 38.4, "O menino", size=44),
        L(39.3, 42.3, "Todos os parentes", x=130, y=70, size=40), T(43.4, 47.0, "Pere Marquette 1225", eyebrow="O modelo do filme", size=46), T(47.55, 49.6, "Escapou do ferro-velho", size=44), T(50.6, 54.2, "Exposta na universidade", eyebrow="Michigan State, 1957", size=48), T(59.0, 62.2, "Chris Van Allsburg", eyebrow="Autor", size=48), T(65.3, 67.3, "Até o som é dela", size=46), L(77.5, 79.2, "Dia de Natal", x=130, y=70, size=44, color="primary"), T(80.0, 81.3, "Coincidência", eyebrow="As irmãs dela", size=46), T(81.9, 83.8, "1224 · 1225 · 1226", size=46), T(86.4, 88.1, "Michigan", size=46), L(90.2, 94.4, "Todo fim de ano", x=130, y=70, size=42), T(96.4, 99.0, "Quem será?", size=46)]
c.so = [S("impacto", .05, volume=.6), S("clique", 9.5), S("impacto", 15.4, volume=.7), S("clique", 23.4), S("passagem", 25.0), S("clique", 31.8), S("clique", 34.05), S("clique", 35.6), S("clique", 37.2), S("toque", 41.2), S("passagem", 42.6), S("motor", 43.4, 5, volume=.4), S("passagem", 54.4), S("motor", 63.0, 4, volume=.5), S("impacto", 69.9, volume=.6), S("passagem", 71.3, volume=.6), S("clique", 72.4), S("clique", 74.0), S("toque", 77.5), S("impacto", 86.2, volume=.7), S("motor", 88.6, 6, volume=.5), S("vento", 88.4, 6, volume=.4), S("passagem", 95.1)]
c.salva("O trem do Expresso Polar existe")

# 5 ------------------------------------------------------------------ o Grinch
c = Cap(5, 1.9, 92.0, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=63500)]), 1)
c.maq("livro", 3.7, [-1.8, 1.6, 6.4], [.8, 1.4, 5.0], [0, 1.0, 0],
      [bloco([1.25, 1.6, .22], [0, .98, 0], "#B7352E"), bloco([1.17, 1.52, .24], [.05, .98, -.01], "#F4EFE6"), bloco([1.25, 1.6, .03], [0, .98, .13], "#B7352E"), placa("GRINCH", [0, 1.28, .17], 1.05, .32, 52, bg="#1E5A24", glow=.12), bloco([.24, .04, .24], [0, .78, .15], "#FFD36B", **FRENTE), bloco([1.6, .16, .8], [0, .1, 0], MADEIRA), luz([0, 1.7, 1.3], "#FFE0B0", 8, 3), *arvore(-1.6, -.7, 1.8), *presente(1.45, .1, .42, VERDE)],
      dict(radius=2.4, color="#3A3038"), CASA, fov=30, blur=1.3)
c.foto("carrey", 9.4, "jimcarrey", (.5, .5, 1.05), (.5, .5, 1.22), look="contraste")
c.foto("quem", 13.8, "whoville", (.4, .5, 1.05), (.6, .5, 1.25), look="vivo")
c.foto("bates", 16.5, "bates", (.5, .4, 1.02), (.5, .38, 1.12), layout="card")
c.maq("vizinhos", 20.8, [-2.4, 1.7, 7.4], [1.4, 1.6, 6.6], [0, 1.0, 0],
      [neve(5.2, 3.4), bloco([1.2, 1.1, .9], [-1.25, .62, -.4], "#D9544A"), bloco([1.4, .14, 1.05], [-1.25, 1.24, -.4], "#F4EFE6"), bloco([.28, .55, .04], [-1.25, .36, .07], "#2F8F5B"), *[bloco([.07, 0, 0], [-1.85 + i * .2, 1.16, .14], (RED, "#FFD36B", VERDE)[i % 3], shape="sphere", glow=1.7) for i in range(7)], *arvore(-2.25, .3, 1.2),
       bloco([1.1, 1.5, .9], [1.35, .82, -.5], "#56606E"), bloco([.9, .35, .8], [1.35, 1.74, -.5], "#3E4752"), bloco([.24, .3, .03], [1.35, 1.25, -.03], "#FFD98A", glow=1.4), modelo("lp.tree_dark", [2.3, .07, -.7], 1.7),
       host("padrao", [-.35, .07, .6], (0, "andando"), (19.0, "segurando"), scale=.66, lit=.2, moves=mv((16.6, [-.7, .07, .6]), (19.0, [.5, .07, .6]))), modelo("lp.cookie", [.72, .5, .85], .16, fromMs=ms(19.0))],
      dict(shape="box", size=[5.6, 3.6], color=CHAO), NOITE, fov=31, blur=1.0)
c.maq("pelo", 24.2, [-2.0, 1.6, 6.4], [.7, 1.4, 5.0], [.1, 1.05, 0],
      [bloco([1.5, .06, .06], [.1, 2.0, -.1], "#7F8894"), *[bloco([.06, 2.0, .06], [.1 + d, 1.0, -.1], "#7F8894") for d in (-.75, .75)], *[bloco([.12, 0, 0], [.1 + .3 * (1 - .35 * abs(i - 2) / 2) * math.cos(a) * (1.15 if i < 3 else 1), .62 + i * .24, .3 * math.sin(a)], ("#5E9A34", "#6FAE3E", "#7CBF48")[(i + k) % 3], shape="sphere") for i in range(5) for k, a in enumerate([j * math.pi / 5 for j in range(10)])],
       *[bloco([.1, 0, 0], [.1 + d * (.42 + j * .07), 1.45 - j * .19, .05], ("#6FAE3E", "#5E9A34")[j % 2], shape="sphere") for d in (-1, 1) for j in range(4)], *[bloco([.13, 0, 0], [.1 + d * .16, .5 - j * .17, .05], ("#6FAE3E", "#7CBF48")[j % 2], shape="sphere") for d in (-1, 1) for j in range(3)],
       bloco([.3, .5, .3], [1.45, .27, .1], "#4FA046", shape="cylinder"), bloco([.31, .05, .31], [1.45, .54, .1], "#7CBF48", shape="cylinder"), host("cientista", [-1.35, .02, .3], (0, "apontando"), scale=.84, lit=.18), *arvore(1.9, -1.0, 1.8), luz([.1, 1.6, 1.4], "#FFE9D0", 9, 3.4)],
      dict(radius=2.5), FESTA, fov=30, blur=1.2)
c.maq("maquiagem", 30.0, [2.2, 1.6, 7.0], [-.8, 1.5, 5.8], [0, 1.05, 0],
      [modelo("furn.bathroomMirror", [-.5, .95, -.7], 1.1), modelo("furn.cabinetBedDrawerTable", [-.5, .02, -.6], .8), *[bloco([.07, 0, 0], [x, y, -.5], "#FFE9B8", shape="sphere", glow=1.7) for x in (-1.15, .15) for y in (1.1, 1.45, 1.8)], modelo("furn.chairDesk", [.5, .02, .2], .95, -.5), host("padrao", [.5, .12, .3], (0, "parado"), scale=.8, lit=.18), *[bloco([.12, .16, .12], [-.75 + i * .22, .92, -.3], cor, shape="cylinder") for i, cor in enumerate(("#4CAF50", "#8BC34A", "#2E7D32"))], luz([-.4, 1.6, .5], "#FFE0B0", 7, 3), host("cientista", [1.7, .02, .5], (0, "apontando"), scale=.76, lit=.18, flip=True)],
      dict(radius=2.6), FESTA, fov=30, blur=1.2)
c.maq("paciencia", 38.7, [-2.2, 1.6, 7.2], [1.1, 1.5, 6.0], [0, .95, 0],
      [bloco([1.15, .03, 1.15], [-.6, .035, .3], "#7A2F33", shape="cylinder"), host("padrao", [-.6, .05, .2], (0, "parado"), scale=.78, lit=.2), *[bloco([.06, .2, .06], [x, .12, .9], "#F4EFE6", shape="cylinder") for x in (-1.3, -.6, .1)], *[bloco([.045, 0, 0], [x, .28, .9], "#FFC46B", shape="sphere", glow=2) for x in (-1.3, -.6, .1)], luz([-.6, .7, 1.3], "#FFB35C", 5, 2.5), host("aviador", [1.35, .02, .3], (0, "apontando"), (33.2, "parado"), (35.8, "apontando"), scale=.84, lit=.18, flip=True), placa("RESPIRA...", [-.6, 1.62, -.4], 1.2, .3, 46, bg="#1C2530", fromMs=ms(33.4)), modelo("furn.plantSmall1", [-2.0, .02, -.2], .6)],
      dict(radius=2.6, color="#3A3038"), CASA, fov=30, blur=1.3)
c.foto("alem", 41.0, "grinchmas", (.5, .5, 1.25), (.5, .5, 1.08), look="vivo")
c.maq("dicionario", 47.4, [2.0, 1.9, 6.6], [-.7, 1.6, 5.2], [0, 1.0, 0],
      [modelo("furn.table", [0, .02, 0], .72), bloco([1.9, .14, 1.0], [0, .81, .05], "#7A2F33"), placa("grinch", [0, 1.13, -.1], 1.8, .46, 76, bg="#F4EFE6", color="#1B2027"), placa("estraga-festa", [0, .89, .36], 1.7, .36, 46, bg="#F4EFE6", color="#8E2B2B", fromMs=ms(43.8)), modelo("furn.lampRoundTable", [-1.0, .74, -.1], .55), luz([-.9, 1.5, .4], "#FFC46B", 7, 3), modelo("furn.bookcaseClosedWide", [1.5, .02, -1.2], 1.7)],
      dict(radius=2.4, color="#3A3038"), CASA, fov=30, blur=1.4)
c.foto("himym", 51.0, "nph", (.55, .45, 1.05), (.65, .4, 1.22))
c.maq("recado", 56.2, [-2.0, 1.6, 6.8], [.8, 1.5, 5.6], [.1, 1.0, 0],
      [modelo("furn.tableRound", [.5, .02, 0], .8), modelo("furn.radio", [.5, .82, 0], .34), bloco([.05, 0, 0], [.72, 1.08, .16], "#FF5A5A", shape="sphere", glow=2), luz([.5, 1.4, .8], "#FFD9A0", 6, 2.6), placa("#@$%&!", [.6, 1.5, -.3], 1.5, .46, 90, bg="#8E2B2B", fromMs=ms(53.6)), host("jornalista", [-1.0, .02, .3], (0, "parado"), (53.6, "em_panico"), scale=.84, lit=.18), modelo("furn.plantSmall2", [1.7, .02, -.5], .7)],
      dict(radius=2.5, color="#3A3038"), CASA, fov=30, blur=1.3)
c.maq("troca", 66.6, [2.4, 1.7, 7.4], [-1.2, 1.6, 6.4], [0, 1.0, 0],
      [modelo("furn.loungeSofa", [1.0, .02, -.2], .8, -.3), modelo("lp.blocky_i", [.7, .34, .05], .72, -.5), modelo("lp.blocky_f", [1.35, .34, .0], .72, -.5), modelo("furn.loungeChairRelax", [-1.5, .02, -.2], .9, .5), host("padrao", [-1.15, .02, .5], (0, "apontando"), scale=.84, lit=.18), placa("#@$%&!", [0, 1.62, -.7], 1.6, .46, 90, bg="#8E2B2B", untilMs=ms(63.45)), placa("GRINCH", [0, 1.62, -.7], 1.6, .46, 90, bg="#2E7D32", fromMs=ms(63.5)), modelo("furn.lampRoundFloor", [2.1, .02, -.6], 1.4), luz([1.9, 1.4, .3], "#FFB35C", 6, 3), bloco([3.0, .03, 1.3], [0, .035, .7], "#7A2F33")],
      dict(shape="box", size=[5.2, 3.3], color="#3A3038"), CASA, fov=31, blur=1.2)
c.foto("entende", 68.8, "cobie", (.6, .42, 1.2), (.7, .42, 1.32))
c.maq("lily", 74.4, [-2.4, 1.7, 7.4], [1.3, 1.6, 6.4], [0, 1.0, 0],
      [modelo("furn.loungeSofaCorner", [-1.4, .02, -.5], .8), *[dict(o, untilMs=ms(71.9)) for o in arvore(.4, -.6, 2.0)], *[dict(o, untilMs=ms(72.5)) for o in presente(-.35, .1, .36)], *[dict(o, untilMs=ms(73.0)) for o in presente(1.05, 0, .3, VERDE)], *[bloco([.06, 0, 0], [-2 + i * .45, 2.0, -1.2], (RED, "#FFD36B", VERDE)[i % 3], shape="sphere", glow=1.7, untilMs=ms(71.2 + i * .1)) for i in range(10)],
       host("jornalista", [1.6, .02, .5], (0, "andando"), (71.0, "correndo"), scale=.8, lit=.2, moves=mv((68.8, [-.9, .02, .7]), (70.6, [.6, .02, .7]), (72.6, [.2, .02, .7]), (74.4, [2.5, .02, .7])))],
      dict(shape="box", size=[5.4, 3.3], color="#3A3038"), CASA, fov=31, blur=1.1)
c.foto("titulo", 78.7, "grinchmas2", (.4, .5, 1.05), (.5, .5, 1.18), look="vivo")
c.foto("classico", 84.8, "whoville2", (.6, .5, 1.3), (.6, .5, 1.05), look="vivo")
c.foto("office", 92.0, "dunder", (.5, .5, 1.05), (.55, .45, 1.2))
c.tx = [T(.6, 3.5, "1957", eyebrow="O livro", size=58), T(4.0, 7.2, "Jim Carrey", eyebrow="A assinatura, em Hollywood", size=50), T(7.75, 9.2, "2000", eyebrow="O filme", size=58), T(10.6, 13.4, "A cidade é de verdade", eyebrow="Universal Studios", size=44), T(14.3, 16.2, "Vizinho: Psicose", eyebrow="O Motel Bates", size=44), L(17.0, 20.4, "Vizinhos de estúdio", x=130, y=70, size=40), L(21.4, 24.0, "Pelo de iaque", x=60, y=60, eyebrow="A roupa do Grinch", size=44), L(25.2, 27.6, "2h30 por dia", x=130, y=80, size=46), L(27.95, 29.8, "{n} dias", x=130, y=80, size=54, color="primary", counter=conta(1, 92, 28.0, 29.1)), L(31.6, 35.0, "Treino de paciência", x=800, y=70, eyebrow="Jim Carrey", size=36), T(48.6, 50.7, "2006", eyebrow="How I Met Your Mother", size=54), L(58.0, 60.6, "Ted, o narrador", x=130, y=70, size=36), T(67.2, 68.6, "Todo mundo entende", size=42), L(69.2, 73.8, "Lily leva o Natal embora", x=130, y=70, size=36), T(75.3, 78.4, "Como Lily Roubou o Natal", eyebrow="Temporada 2", size=42), T(82.0, 84.5, "Basta o nome", size=48), T(86.4, 90.8, "The Office", eyebrow="Próxima parada: 2005", size=50)]
c.so = [S("impacto", .05, volume=.6), S("passagem", 9.3), S("toque", 14.3), S("clique", 19.0), S("passagem", 20.7), S("subida", 27.8, 1.3), S("impacto", 29.1, volume=.6), S("toque", 33.4), S("passagem", 40.9), S("clique", 43.8), S("toque", 48.6), S("clique", 51.6), S("impacto", 53.6, volume=.7), S("subida", 61.8, 1.7), S("impacto", 63.5), S("passagem", 68.7), *[S("clique", t, volume=.7) for t in (71.2, 71.9, 72.5, 73.0)], S("toque", 75.3), S("passagem", 84.7)]
c.salva("A palavra que virou Grinch")

# 6 ------------------------------------------------------------------ The Office
c = Cap(6, 1.9, 120.0, dict(already=4, alreadyPaid=[1, 2, 3]), 4)
c.foto("dez2005", 4.7, "estudio", (.5, .5, 1.05), (.5, .5, 1.2))
c.maq("pequena", 9.6, [-2.4, 1.8, 7.4], [1.0, 1.7, 6.0], [0, .95, 0],
      [*tv(c, "dunder", 0, -.6, .95), modelo("lp.blocky_a", [-.8, .02, 1.1], .7, 3.1), modelo("lp.blocky_j", [.7, .02, 1.2], .7, 3.0), modelo("furn.loungeSofa", [1.9, .02, .4], .75, -.8), modelo("furn.pottedPlant", [-1.8, .02, -.4], 1.1)],
      dict(radius=2.6), CASA, fov=30, blur=1.2)
c.foto("natal_ep", 12.2, "van", (.5, .5, 1.05), (.55, .5, 1.2))
c.maq("limite", 16.7, [2.4, 2.0, 7.4], [-1.0, 1.8, 6.4], [0, .95, 0],
      [*[modelo("furn.desk", [x, .02, -.3], .75) for x in (-1.3, 1.3)], *[modelo("furn.computerScreen", [x, .78, -.35], .42) for x in (-1.3, 1.3)], *arvore(-2.2, -1.1, 1.8), *arvore(2.2, -1.1, 1.8), *presente(-.45, .3, .34), *presente(.1, .45, .28, VERDE), *presente(.55, .25, .32, "#2F6FB5"), placa("LIMITE  US$ 20", [0, 1.85, -.6], 1.9, .4, 48, bg="#8E2B2B", fromMs=ms(14.7)), *[modelo("furn.chairDesk", [x, .02, .5], .8, 3.14) for x in (-1.3, 1.3)]],
      dict(shape="box", size=[5.2, 3.3], color="#333A44"), FESTA, fov=31, blur=1.1)
c.foto("gasta", 20.4, "carell", (.5, .45, 1.05), (.48, .42, 1.2))
c.foto("ipod", 22.2, "ipod", (.5, .5, 1.1), (.5, .5, 1.22))
c.maq("luva", 26.5, [-1.9, 1.5, 6.6], [.9, 1.4, 5.2], [.1, 1.0, 0],
      [bloco([.6, .7, .6], [.4, .37, 0], "#2B2F36", shape="cylinder"), bloco([.56, .62, .14], [.4, 1.14, 0], "#C9702B"), bloco([.28, .14, .28], [.4, 1.45, 0], "#C9702B", **FRENTE), bloco([.2, .4, .13], [.02, 1.2, 0], "#C9702B", tilt=[dict(atMs=0, value=.55)]), bloco([.1, .13, .1], [-.09, 1.37, 0], "#C9702B", **FRENTE), bloco([.62, .14, .18], [.4, .8, 0], "#F4EFE6"), *[bloco([.06, .02, .06], [.4 + dx, 1.2 + dy, .075], "#F4EFE6", **FRENTE) for dx, dy in ((-.14, .1), (.14, .1), (0, -.1), (0, .3), (-.16, -.2), (.16, -.2))], luz([.4, 1.8, 1.1], "#FFE9D0", 8, 3), host("padrao", [-1.05, .02, .3], (0, "parado"), (25.2, "em_panico"), scale=.86, lit=.16)],
      dict(radius=2.4), FESTA, fov=30, blur=1.3)
c.maq("ladrao", 35.8, [2.5, 2.0, 7.6], [-1.3, 1.7, 6.6], [0, .95, 0],
      [bloco([2.6, .08, .9], [0, .72, 0], MADEIRA), bloco([2.2, .66, .6], [0, .36, 0], "#4A3524"), *presente(-.8, .0, .34, VERDE, y=.77), *presente(.85, .0, .34, "#2F6FB5", y=.77), *[dict(o, moves=mv((30.0, o["position"]), (31.2, [o["position"][0] - 1.35, o["position"][1] + .1, o["position"][2]]), (32.9, [o["position"][0] - 1.35, o["position"][1] + .1, o["position"][2]]), (34.3, [o["position"][0] + 1.35, o["position"][1] + .1, o["position"][2]]))) for o in ipod(0, .77, .1, .62)],
       host("jornalista", [-2.1, .02, .1], (0, "parado"), (30.0, "segurando"), (32.9, "em_panico"), scale=.82, lit=.18), host("aviador", [2.1, .02, .1], (0, "parado"), (32.9, "segurando"), scale=.82, lit=.18, flip=True), luz([0, 1.8, 1.0], "#FFE0B0", 8, 3.6)],
      dict(shape="box", size=[5.0, 3.2], color="#333A44"), FESTA, fov=31, blur=1.1)
c.foto("todo_quer", 37.9, "ipods", (.55, .5, 1.05), (.68, .52, 1.3))
c.maq("bule", 44.2, [-1.7, 1.6, 6.2], [.8, 1.4, 4.8], [0, 1.0, 0],
      [bloco([.75, .7, .75], [0, .37, 0], "#3A2E2A", shape="cylinder"), bloco([.36, 0, 0], [0, 1.06, 0], "#2F9A9A", shape="sphere"), bloco([.2, .06, .24], [0, 1.4, 0], "#257C7C", shape="cylinder"), bloco([.06, 0, 0], [0, 1.47, 0], "#F4EFE6", shape="sphere"), bloco([.05, .42, .09], [.46, 1.12, 0], "#2F9A9A", shape="cylinder", tilt=[dict(atMs=0, value=-.75)]), *[bloco([.035, .24, .035], [-.46, 1.06, 0], "#2F9A9A", shape="cylinder")], *[bloco([.14, .035, .035], [-.4, y, 0], "#2F9A9A") for y in (.95, 1.17)],
       luz([0, 1.6, 1.2], "#FFD9A0", 9, 3), placa("PARA PAM", [0, .28, .8], 1.2, .32, 40, bg="#F4EFE6", color="#7A2F33"), *presente(-1.4, -.4, .4), *arvore(1.6, -.8, 1.9), *[bloco([.24, .16, .02], [x, y, .78], "#F4EFE6", fromMs=ms(t)) for x, y, t in ((-.75, .12, 40.4), (.75, .12, 41.0))]],
      dict(radius=2.4, color="#3A3038"), CASA, fov=30, blur=1.4)
c.foto("pam", 48.5, "fischer", (.5, .3, 1.02), (.5, .26, 1.12), layout="card")
c.maq("neve", 57.1, [-2.7, 1.6, 7.8], [1.6, 1.5, 6.8], [0, .9, 0],
      [neve(5.4, 3.5), modelo("lp.building_b", [0, .06, -1.3], 2.0), modelo("lp.sedan", [-1.9, .07, -.7], .6, .4), modelo("lp.suv", [1.9, .07, -.7], .65, -.4), host("padrao", [-1.6, .07, .6], (0, "apontando"), (53.0, "correndo"), (55.0, "pulando"), scale=.74, lit=.2), host("jornalista", [1.55, .07, .6], (0, "correndo"), (53.4, "apontando"), (55.4, "em_panico"), scale=.74, lit=.2, flip=True),
       *[bloco([.1, 0, 0], [0, .9, .7], "#FFFFFF", shape="sphere", moves=mv((t, [a, .8, .7]), (t + .35, [(a + b) / 2, 1.35, .7]), (t + .7, [b, .8, .7])), fromMs=ms(t), untilMs=ms(t + .75)) for t, a, b in ((49.4, -1.3, 1.3), (50.9, 1.3, -1.3), (52.6, -1.3, 1.3), (53.6, 1.3, -1.3), (54.6, -1.3, 1.3), (55.5, 1.3, -1.3))]],
      dict(shape="box", size=[5.6, 3.7], color=CHAO), NOITE, fov=31, blur=1.0)
c.foto("audiencia", 63.2, "banner", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("fora", 65.8, "dunder", (.55, .45, 1.28), (.5, .5, 1.05))
c.foto("video", 70.5, "ipod_menu", (.5, .4, 1.02), (.5, .34, 1.16), layout="card")
c.maq("loja", 77.0, [2.2, 1.7, 7.2], [-.9, 1.5, 5.8], [0, 1.1, 0],
      [modelo("furn.desk", [0, .02, .1], .8), bloco([2.2, 1.35, .1], [0, 1.6, -.15], "#11151C"), placa("LOJA DIGITAL", [0, 1.95, -.02], 2.0, .32, 36, bg="#1D4A7D", glow=.12), *[bloco([.55, .4, .03], [x, 1.55, -.07], cor, glow=1.1, fromMs=ms(t)) for x, cor, t in ((-.68, "#E8B33C", 71.4), (0, "#4FB286", 72.2), (.68, "#D9544A", 73.0))], placa("SÉRIES DA NBC", [0, .95, -.02], 1.9, .32, 36, bg="#24303C", glow=.12, fromMs=ms(73.4)), host("explorador", [1.7, .02, .5], (0, "apontando"), (74.0, "pulando"), scale=.76, lit=.18, flip=True), luz([0, 1.6, 1.0], "#A8D0FF", 7, 3), *presente(-1.6, .4, .4)],
      dict(radius=2.5), FESTA, fov=30, blur=1.2)
c.maq("manha", 83.9, [-2.2, 1.7, 7.2], [.6, 1.3, 5.0], [.1, .9, 0],
      [bloco([1.7, .03, 1.7], [0, .035, .1], "#7A2F33", shape="cylinder"), *arvore(-1.4, -.8, 2.3), modelo("furn.loungeSofa", [1.7, .02, -.8], .8, -.4), *[dict(o, untilMs=ms(81.4)) for o in presente(.1, .2, .8)], *ipod(.1, .05, .2, 1.05), luz([.1, 1.4, 1.2], "#FFE9B8", 9, 3), host("padrao", [1.25, .02, .5], (0, "parado"), (81.0, "pulando"), (82.6, "segurando"), scale=.68, lit=.18, flip=True), *presente(-1.0, .2, .34, VERDE)],
      dict(radius=2.5, color="#3A3038"), CASA, fov=30, blur=1.2)
c.maq("dentro", 90.6, [-1.4, 1.4, 6.0], [.35, 1.25, 3.6], [0, 1.15, 0],
      [*ipod(0, .05, 0, 1.7, c.img("penn")), luz([0, 1.3, 1.5], "#CFE4FF", 6, 3), *arvore(-1.6, -1.0, 1.45), *arvore(1.6, -1.0, 1.45)],
      dict(radius=2.3, color="#3A3038"), CASA, fov=30, blur=1.6)
c.foto("baixadas", 94.0, "laptop", (.55, .35, 1.08), (.5, .5, 1.25))
c.foto("nobre", 99.7, "penn", (.5, .5, 1.25), (.5, .5, 1.05))
c.foto("carell2", 105.4, "carell2", (.5, .45, 1.05), (.5, .42, 1.2))
c.maq("todos_ipod", 111.0, [2.6, 2.1, 7.8], [-1.6, 1.8, 7.0], [0, .8, 0],
      [neve(5.0, 3.2), *[o for i, x in enumerate((-1.9, -.95, 0, .95, 1.9)) for o in (modelo(f"lp.blocky_{'abcif'[i]}", [x, .07, -.1], .95), *[dict(p, fromMs=ms(106.4 + i * .5)) for p in ipod(x + .34, .25, .5, .46)])], *arvore(-1.4, -1.1, 1.9), *arvore(1.4, -1.1, 1.9), luz([0, 1.6, 1.2], "#FFD9A0", 9, 4)],
      dict(shape="box", size=[5.4, 3.5], color=CHAO), NOITE, fov=31, blur=1.0)
c.foto("ferias", 113.7, "sala", (.5, .5, 1.05), (.45, .5, 1.2))
c.foto("certo", 120.0, "ipod", (.5, .5, 1.25), (.5, .5, 1.06))
c.tx = [T(.4, 4.3, "Dezembro de 2005", size=50), L(5.8, 9.2, "Será que continua?", x=830, y=80, size=36), T(10.1, 11.9, "Festa de Natal", eyebrow="Temporada 2", size=46), T(17.6, 20.1, "US$ {n}", eyebrow="Michael Scott, o chefe", size=58, counter=conta(20, 400, 18.0, 19.4)), T(20.75, 21.95, "Um iPod", eyebrow="Lembra do presente?", size=48), L(22.7, 26.1, "Uma luva de cozinha", x=130, y=80, size=42), L(33.6, 35.6, "Amigo ladrão", x=130, y=80, size=44), T(44.9, 48.2, "Pam fica com o bule", eyebrow="Jenna Fischer", size=44), L(52.7, 56.7, "Neve falsa, guerra real", x=130, y=80, size=38),
        T(58.0, 60.6, "Quase 10 milhões", eyebrow="Audiência nos EUA", size=50), T(61.0, 63.0, "Recorde da temporada", size=42), T(66.7, 70.2, "O iPod com vídeo", eyebrow="Outubro de 2005", size=46), L(80.4, 83.0, "25 de dezembro", x=830, y=80, size=38), L(88.2, 90.2, "Um iPod no iPod", x=100, y=60, size=36), T(91.5, 93.8, "Entre as mais baixadas", size=44), T(94.6, 97.2, "Quinta à noite", eyebrow="Janeiro de 2006", size=48), T(97.65, 99.5, "9 temporadas", size=52, color="primary"), T(101.4, 105.0, "Steve Carell", size=50), T(115.2, 119.4, "O presente certo", size=48, color="primary")]
c.so = [S("impacto", .05, volume=.8), S("passagem", 9.5), S("clique", 14.7), S("subida", 17.9, 1.5), S("impacto", 19.4, volume=.7), S("toque", 20.75), S("clique", 25.2), S("passagem", 30.0), S("passagem", 32.9), S("toque", 38.4), S("passagem", 48.4), S("vento", 48.6, 8, volume=.4), *[S("clique", t + .7, volume=.7) for t in (49.4, 50.9, 52.6, 53.6, 54.6, 55.5)], S("subida", 58.0, 1.4), S("impacto", 59.4, volume=.7), S("clique", 71.4), S("clique", 72.2), S("clique", 73.0), S("toque", 81.4), S("passagem", 83.8), *[S("toque", 106.4 + i * .5, volume=.5) for i in range(5)], S("impacto", 117.1, volume=.6)]
c.salva("O presente de 400 dólares")

# 7 ------------------------------------------------------------------ o tatu
def tatu(x, y, z, s, **k):
    B, C = "#A98B6B", "#C9AE8C"
    o = [bloco([r * s, .13 * s, r * s], [x - .42 * s + i * .14 * s, y + .5 * s, z], C if i % 2 else B, shape="cylinder", tilt=DEITADO, **k) for i, r in enumerate((.3, .4, .45, .46, .43, .36))]
    o += [bloco([.2 * s, 0, 0], [x + .6 * s, y + .58 * s, z], B, shape="sphere", **k), bloco([.09 * s, .3 * s, .04 * s], [x + .82 * s, y + .52 * s, z], C, shape="cylinder", tilt=[dict(atMs=0, value=1.75)], **k), bloco([.035 * s, 0, 0], [x + .7 * s, y + .66 * s, z + .16 * s], "#11151C", shape="sphere", **k),
          bloco([.05 * s, .2 * s, .05 * s], [x + .5 * s, y + .84 * s, z], C, **k), bloco([.02 * s, .3 * s, .18 * s], [x + .6 * s, y + .9 * s, z], RED, shape="cylinder", **k), bloco([.2 * s, .07 * s, .2 * s], [x + .6 * s, y + .74 * s, z], "#F7F7F7", shape="cylinder", **k), bloco([.055 * s, 0, 0], [x + .6 * s, y + 1.07 * s, z], "#F7F7F7", shape="sphere", **k),
          bloco([.09 * s, .5 * s, .02 * s], [x - .72 * s, y + .4 * s, z], B, shape="cylinder", tilt=[dict(atMs=0, value=-1.2)], **k), *[bloco([.1 * s, .2 * s, .12 * s], [x + dx * s, y + .1 * s, z + dz * s], B, **k) for dx in (-.3, .28) for dz in (-.2, .2)]]
    return o


c = Cap(7, 1.9, 84.0, dict(already=4, alreadyPaid=[1, 2, 3]), 1)
c.foto("sofa", 4.2, "sofa2", (.6, .55, 1.2), (.5, .5, 1.05))
c.foto("friends", 7.4, "friends_logo", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("ross", 11.4, "ross", (.6, .45, 1.05), (.62, .4, 1.2))
c.foto("noel", 14.2, "noel", (.5, .55, 1.2), (.42, .55, 1.05), look="vivo")
c.maq("fantasias", 20.3, [2.4, 1.7, 7.2], [-.9, 1.5, 5.8], [0, 1.0, 0],
      [bloco([3.0, .06, .06], [0, 1.9, -.7], "#9AA7B4"), *[bloco([.06, 1.9, .06], [x, .96, -.7], "#7F8894") for x in (-1.5, 1.5)], *[bloco([.44, .75, .12], [x, 1.45, -.7], cor) for x, cor in ((-1.15, "#5B3FA0"), (1.15, "#2F6FB5"))], placa("PAPAI NOEL  ACABOU", [0, 1.42, -.6], 1.75, .34, 33, bg="#8E2B2B", fromMs=ms(16.4)), host("detetive", [-1.55, .02, .4], (0, "parado"), (19.2, "em_panico"), scale=.8, lit=.18), *tatu(.35, .02, .3, 1.0, fromMs=ms(19.25)), luz([.4, 1.5, 1.5], "#FFE9D0", 8, 3, fromMs=ms(19.25))],
      dict(radius=2.6), FESTA, fov=30, blur=1.2)
c.maq("historia", 29.2, [-2.2, 1.6, 7.2], [.9, 1.4, 5.6], [0, .85, 0],
      [bloco([1.8, .03, 1.8], [0, .035, .1], "#7A2F33", shape="cylinder"), *tatu(-.55, .04, .3, 1.05), modelo("lp.blocky_e", [1.25, .04, .5], .75, -1.2), modelo("furn.loungeSofa", [1.4, .02, -.9], .8, -.2), bloco([1.0, .5, .4], [-.4, .27, -1.0], MADEIRA), bloco([.9, .05, .1], [-.4, .62, -1.0], "#D9B45A"), *[bloco([.025, .26 if i == 4 else .18, .025], [-.8 + i * .1, .74 if i != 4 else .78, -1.0], "#F4EFE6", shape="cylinder") for i in range(9)], *[bloco([.03, 0, 0], [-.8 + i * .1, .87 if i != 4 else .95, -1.0], "#FFC46B", shape="sphere", glow=2, fromMs=ms(26.4 + i * .15)) for i in range(9)], luz([-.4, 1.2, -.3], "#FFB35C", 7, 3), *arvore(-2.0, -.8, 1.7)],
      dict(radius=2.6, color="#3A3038"), CASA, fov=30, blur=1.3)
c.foto("inventa", 34.5, "perk2", (.5, .5, 1.05), (.55, .5, 1.22))
c.foto("seinfeld", 41.2, "seinfeld", (.45, .5, 1.05), (.4, .45, 1.22))
c.foto("poste", 45.8, "poste", (.5, .5, 1.02), (.5, .45, 1.12), layout="card")
c.foto("comemora", 48.8, "comemora", (.5, .4, 1.02), (.5, .36, 1.12), layout="card")
c.foto("data", 55.6, "toms", (.5, .5, 1.05), (.55, .5, 1.24))
kevin(c, "r_casa", 57.45, "casa1", ((.5, .5, 1.1), (.5, .5, 1.2)), [-1.2, 1.3, 6.4], [-.5, 1.2, 5.6], [0, .95, -.3])
c.foto("r_boneco", 59.25, "buzz2", (.32, .5, 1.25), (.32, .5, 1.36))
c.foto("r_trem", 60.45, "trem2", (.6, .5, 1.15), (.65, .5, 1.28))
c.foto("r_grinch", 61.85, "whoville", (.5, .5, 1.1), (.5, .5, 1.18), look="vivo")
c.foto("r_ipod", 63.25, "ipods", (.7, .52, 1.3), (.7, .52, 1.4))
c.maq("r_tatu", 69.5, [-1.6, 1.3, 6.0], [.9, 1.2, 5.2], [0, .75, 0],
      [neve(4.6, 3.0), *tatu(0, .07, .2, 1.15), *arvore(-1.6, -.8, 1.8), *arvore(1.7, -.9, 2.0), *presente(-1.15, .5, .32), luz([0, 1.5, 1.6], "#FFD9A0", 8, 3.6)],
      dict(radius=2.7), NOITE, fov=30, blur=1.3)
c.foto("todo_ano", 75.0, "sala", (.5, .5, 1.05), (.5, .5, 1.22))
c.foto("fim", 84.0, "casa_clara", (.5, .5, 1.2), (.5, .5, 1.05), look="vivo")
c.tx = [T(.4, 3.8, "23 de dezembro", size=48), T(5.4, 7.2, "2000", eyebrow="Friends", size=56), T(8.3, 11.1, "Ross e o Hanukkah", eyebrow="David Schwimmer", size=44), L(20.6, 23.4, "O Tatu de Natal", x=130, y=80, size=44, color="primary"), L(26.5, 28.8, "Aula de Hanukkah", x=130, y=80, size=40), T(32.3, 34.2, "A gente adota", size=46), T(35.1, 37.6, "1997", eyebrow="Seinfeld", size=56), T(38.6, 40.8, "Festivus", size=54), T(41.6, 45.1, "A árvore é um poste", size=44), T(46.2, 48.5, "Hoje, na vida real", size=44), T(51.5, 54.9, "23 de dezembro", size=54, color="primary"), L(55.75, 57.3, "O Kevin", x=560, y=24, size=44), T(57.55, 59.0, "O boneco", size=46), T(59.25, 60.3, "O trem", size=46), T(60.55, 61.7, "O Grinch", size=46), T(61.95, 63.1, "O iPod", size=46), L(63.6, 66.6, "Viraram tradição", x=440, y=70, size=44, color="primary")]
c.so = [S("impacto", .05, volume=.6), S("passagem", 4.1), S("clique", 16.4), S("subida", 17.6, 1.6), S("impacto", 19.25, volume=.7), S("toque", 26.4), S("passagem", 34.4), S("toque", 38.6), S("clique", 41.4), S("impacto", 51.6, volume=.7), *[S("clique", t, volume=.7) for t in (55.7, 57.5, 59.3, 60.5, 61.9, 63.3)], S("passagem", 69.4, volume=.6)]
c.salva("O tatu e a véspera da véspera")
