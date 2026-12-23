#!/usr/bin/env python3
"""Peças e créditos dos storyboards de ano-sem-verao-c01..c08 (usado por build_storyboards.py).
Todos os tempos são em SEGUNDOS da narração (captions.json); o atraso da cartela entra sozinho."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EP = "ano-sem-verao"
IMG = ROOT / f"episodes/{EP}/imagens"
CRED_F = json.loads((ROOT / f"episodes/{EP}/creditos.json").read_text())
class _Cred(dict):
    def __missing__(s, f): print("✖ imagem sem crédito:", f); return dict(title=f, author="?", source="?", license="?", url="https://example.com", year="")
CRED = _Cred(CRED_F)
BR, RED = "#F2EFE8", "#FF5A50"
PELE = ["#5A3A28", "#8A5A3C", "#3E281C", "#B9835C"]
D = 0


MAPA = None  # [(antes_ms, depois_ms)]: quando a narração é regravada, os tempos do build seguem as palavras
def remapa(slug):
    """liga os tempos escritos no build (narração v1) à narração atual, palavra por palavra"""
    global MAPA
    import difflib, re
    ep = Path(__file__).resolve().parents[1] / slug; v1 = ep / "versoes_captions_v1.json"
    if not v1.exists(): MAPA = None; return
    a, b = (json.loads(f.read_text()) for f in (v1, ep / "audio/captions.json")); w = lambda c: [re.sub(r"\W", "", x["text"].lower()) for x in c]
    MAPA = [(0, 0)] + [(a[m.a + i][q], b[m.b + i][q]) for m in difflib.SequenceMatcher(None, w(a), w(b), False).get_matching_blocks() for i in range(m.size) for q in ("startMs", "endMs")]
    MAPA.append((a[-1]["endMs"] + 60000, b[-1]["endMs"] + 60000))
def segue(ms):
    if not MAPA: return ms
    for (x0, y0), (x1, y1) in zip(MAPA, MAPA[1:]):
        if x0 <= ms <= x1: return y0 + (y1 - y0) * (ms - x0) / max(1, x1 - x0)
    return ms
def k(s): return max(0, int(round(segue(s * 1000))) + D)
def lv(*p): return [dict(atMs=k(a), value=v) for a, v in p]
def T(a, b, t, **x): return dict(startMs=k(a), endMs=k(b), text=t, **x)
def S(i, a, **x): return dict(id=i, atMs=k(a), **x)
def gc(*p): return [dict(atMs=k(a), lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in p]
def pin(at, t, a, **x): return dict(at=at, text=t, atMs=k(a), **{"size": 20, **x})


class Cap:
    def __init__(s, n, delay, fim, layers):
        global D
        remapa(f"{EP}-c{n:02d}")
        D = delay; s.n, s.d, s.layers, s.fim = n, delay, layers, k(fim)
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/{EP}-c{n:02d}/"
    def add(s, i, b, tipo, **x):
        a = s.sc[-1]["endMs"] if s.sc else 0
        s.sc.append(dict(id=i, sceneType=tipo, startMs=a, endMs=b, **x))
    def ini(s): return s.sc[-1]["endMs"] if s.sc else 0
    def cartela(s, layer, t, b=.2, i="cartela"): s.add(i, k(b), "title_card", layer=layer, title=t)
    def img(s, f): s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def foto(s, i, b, f, de, ate, **x):
        pass
        s.add(i, k(b), "photo", image=s.img(f), credit=CRED[f], **{"from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])}, **x)
    def retrato(s, i, b, f, side="right"): s.add(i, k(b), "portrait", image=s.img(f), credit=CRED[f], side=side)
    def pagina(s, i, b, f, p, q, t, u):
        a = s.ini(); s.add(i, k(b), "page", image=s.img(f), credit=CRED[f], camera=[dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=k(b) + 300, position=q, target=u)])
    def globo(s, i, b, camera, sol, **x): s.add(i, k(b), "globe", camera=camera, sun=[dict(atMs=0, lon=sol[0], lat=sol[1])], **x)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **x):
        a = s.ini(); e = k(b); mood = claro(mood)
        s.add(i, e, "maquette", camera=[dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=e + 300, position=q, target=u or t)], objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **x)
    def salva(s):
        out = ROOT / s.p; (out / "broll").mkdir(parents=True, exist_ok=True)
        s.sc[-1]["endMs"] = s.fim
        tit = json.loads((ROOT / f"episodes/{EP}/longo.json").read_text())["capitulos"][s.n - 1]["titulo"]
        sb = dict(slug=f"{EP}-c{s.n:02d}", title=tit, formato="documental", badge="HISTORIA", arco="investigacao", durationMs=s.fim,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=s.layers, scenes=s.sc, texts=s.tx, sounds=s.so)
        (out / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1) + "\n")
        (out / "broll/manifest.json").write_text(json.dumps({f + ".jpg": dict(c, file=f"{s.p}broll/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for f in s.usadas:
            for nome in (f"{f}.jpg", f"{f}_fg.webp", f"{f}_bg.jpg"):
                if (IMG / nome).exists(): (out / "broll" / nome).write_bytes((IMG / nome).read_bytes())


# ---------------------------------------------------------------- peças
def ate(o, a=None, b=None):
    x = {}
    if a is not None: x["fromMs"] = k(a)
    if b is not None: x["untilMs"] = k(b)
    return [dict(i, **x) for i in o]
def anda(o, *ch):
    """desloca um grupo: ch = (segundo, dx, dy, dz)"""
    return [dict(i, moves=[dict(atMs=k(a), position=[i["position"][0] + x, i["position"][1] + y, i["position"][2] + z]) for a, x, y, z in ch]) for i in o]
def host(v, pos, *poses, **x): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=k(a), pose=p) for a, p in poses], **x)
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
def claro(m):
    """revisores acharam as maquetes escuras: fundo e luz ambiente sobem juntos"""
    m = dict(m or {}); h = m.get("background", "#0E131B"); m["background"] = "#" + "".join(f"{min(255, int(int(h[j:j + 2], 16) * 1.9 + 8)):02X}" for j in (1, 3, 5))
    m["ambient"] = round(min(2, m.get("ambient", .35) * 1.35 + .25), 2); return m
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
def saco(x, z, y=.02, e=1.0): return [cil(.17 * e, .3 * e, .22 * e, [x, y + .15 * e, z], "#BFA473"), bola(.12 * e, [x, y + .32 * e, z], "#AD9262")]
def sacos(x0, z, n, dx=.42, y=.02, e=1.0):
    r = dict(repeat=dict(count=n, step=[dx, 0, 0])); return [cil(.17 * e, .3 * e, .22 * e, [x0, y + .15 * e, z], "#BFA473", **r), bola(.12 * e, [x0, y + .32 * e, z], "#AD9262", **r)]
# só a família "blocky" assenta no chão e aparece no tamanho certo (worker/soldier somem; mini_* flutuam)
ELENCO = dict(worker="b", soldier="j", mini_male_a="f", mini_male_b="m", mini_male_c="k", mini_male_d="c", mini_male_e="c", mini_male_f="m", mini_female_a="e", mini_female_b="e", mini_female_c="e", mini_female_d="e", mini_female_e="i")
def gente(m, x, z, h=1.0, r=0, y=.02, **a): return modelo("lp.blocky_" + ELENCO[m[3:]], [x, y, z], h, r, **a)
ESC = dict(key="#FFE2B8", rim="#5F78A8", background="#07090D", ambient=.16)
DIA = dict(key="#FFE9C8", rim="#A9BEDC", background="#161B22", ambient=.6, angle=.75)


# ---------------------------------------------------------------- peças deste vídeo
R = lambda i, m, a=0.0, b=1.0: a + (b - a) * ((i * 7919 + 13) % m) / m
def vulcao(x=0, z=0, e=1.0, cor="#3B3430", topo=.42, h=1.9):
    """cone em camadas; topo = raio da boca"""
    n = 9; o = []; r0 = 1.9
    for i in range(n):
        a = r0 + (topo - r0) * (i / n) ** .72; b = r0 + (topo - r0) * ((i + 1) / n) ** .72
        o.append(cil(b * e, h / n * e, a * e, [x, .02 + h * e * (i + .5) / n, z], cor if i % 2 else "#463D37"))
    return o + [cil(topo * .82 * e, .03, topo * .82 * e, [x, .03 + h * e, z], "#FF5A1F", glow=2.2)]
def fogo(x, z, y, h, r=.13, a=None, b=None, ate_x=None):
    """coluna de fogo: bolas que sobem em sequência"""
    o = []
    for i in range(12):
        q = i / 11; xx = x + ((ate_x - x) * q if ate_x is not None else 0) + .05 * math.sin(i * 2.1)
        c = ["#FFD27A", "#FF9A3D", "#FF5A1F", "#C9361A"][min(3, i // 3)]
        o.append(bola(r * (1.0 + .5 * q), [xx, y + h * q, z + .04 * math.cos(i * 1.7)], c, glow=2.0 - q, **({"fromMs": k(a + 1.1 * q)} if a is not None else {}), **({"untilMs": k(b)} if b is not None else {})))
    return o
def fumaca(x, z, y, r=.9, n=16, cor="#4A4542", a=None, dy=.0, glow=0):
    o = []
    for i in range(n):
        t = i * 2.4; d = r * math.sqrt((i + .5) / n)
        b = bola(.26 + .16 * R(i, 7), [x + d * math.cos(t), y + .22 * R(i, 5) + dy, z + .6 * d * math.sin(t)], cor if i % 3 else "#5D5652", **({"glow": glow} if glow else {}))
        if a is not None: b["fromMs"] = k(a + i * .09)
        o.append(b)
    return o
def flocos(n, w, d, h, t0, dur, cor="#F4F7FB", r=.03, v=.5):
    """neve ou cinza caindo sem parar"""
    o = []
    for i in range(n):
        x, z = R(i, 37, -w / 2, w / 2), R(i, 23, -d / 2, d / 2); f = R(i, 17); y0 = .1 + h * f
        # cada floco cai a partir da sua altura, some no chão e recomeça no alto
        ch = []; t = t0; y = y0; vel = v * (.7 + .6 * R(i, 11))
        while t < t0 + dur:
            tf = t + (y - .05) / vel; ch += [dict(atMs=k(t), position=[x, y, z]), dict(atMs=k(tf), position=[x + .12 * math.sin(i), .05, z])]
            t = tf + .04; y = h
        o.append(dict(bola(r * (.7 + .6 * R(i, 13)), [x, y0, z], cor, glow=.25), moves=ch))
    return o
def chuva(n, w, d, h, t0, dur, cor="#9DB8D6"):
    return [dict(i, shape="box", size=[.012, .2, .012]) for i in flocos(n, w, d, h, t0, dur, cor, .03, 4.2)]
def milho(nx, nz, dx=.42, dz=.5, x=0, z=0, y=.02, h=.62, cor="#5E9A3C", neve=None):
    o = []; X = x - (nx - 1) * dx / 2
    for j in range(nz):
        zz = z - (nz - 1) * dz / 2 + j * dz; r = dict(repeat=dict(count=nx, step=[dx, 0, 0]))
        o += [cil(.018, h, .025, [X, y + h / 2, zz], cor, **r), *[cil(a, h * .3, .012, [X, y + h * q, zz], cor, **r) for q, a in ((.42, .1), (.68, .12), (.98, .08))], cil(.035, .16, .035, [X + .05, y + h * .72, zz + .03], "#E8C24A", **r)]
        if neve is not None: o += ate([bloco([.24, .03, .07], [X, y + h * .9, zz], "#F4F7FB", **r), bola(.05, [X, y + h, zz], "#F4F7FB", **r)], neve)
    return o
def soldados(n, x0, z, dx=.62, cor="#A8322B", *ch, espada=False):
    """fileira de fardas (sem rosto), com chapéu e mosquete ou espada erguida"""
    o = []
    for i in range(n):
        x = x0 + i * dx
        arma = [bloco([.035, .62, .02], [x - .24, .98, z + .1], "#DDE4EC", glow=.35), bloco([.14, .03, .04], [x - .24, .67, z + .1], "#E2B84A"), bloco([.2, .07, .07], [x - .17, .6, z + .06], cor)] if espada else [bloco([.03, .78, .03], [x + .17, .62, z + .02], "#5A3A22"), bloco([.012, .2, .012], [x + .17, 1.1, z + .02], "#C9CFD6")]
        p = [cil(.12, .34, .15, [x, .5, z], cor), cil(.075, .34, .09, [x - .06, .19, z], "#E9E4D8"), cil(.075, .34, .09, [x + .06, .19, z], "#E9E4D8"), bola(.1, [x, .77, z], PELE[i % 4]), cil(.085, .17, .1, [x, .92, z], "#15171B"), *arma]
        o += anda(p, *ch) if ch else p
    return o
def lareira(x=0, z=-1.2, a=1):
    return [bloco([1.5, 1.25, .4], [x, .64, z], "#6B625A"), bloco([1.75, .12, .55], [x, 1.32, z], "#8A7F74"), bloco([.8, .72, .1], [x, .42, z + .18], "#140D0A"), *[bola(.1 + .04 * (i % 2), [x - .2 + i * .1, .2 + .09 * (i % 3), z + .27], ["#FF8A2B", "#FFC05A", "#FF5A1F"][i % 3], glow=2.2 * a) for i in range(5)], lz(0, x, .6, z + .9, 7 * a, 4.5, "#FF9A4A")]
def janela(x, z=-1.6, w=.9, h=1.2, y=1.35, luz="#5F7FB0"):
    return [bloco([w + .14, h + .14, .06], [x, y, z], "#4A3322"), bloco([w, h, .07], [x, y, z + .01], luz, glow=.35), bloco([.04, h, .09], [x, y, z + .02], "#4A3322"), bloco([w, .04, .09], [x, y, z + .02], "#4A3322")]
def salao(jan=True):
    return [bloco([7.0, .1, 4.0], [0, .06, 0], "#5B3E28"), bloco([7.0, 2.7, .12], [0, 1.4, -1.75], "#5C3B3B"), bloco([3.0, .02, 1.9], [0, .12, .35], "#7C2E2A"), *lareira(0, -1.45), *(janela(-2.3) + janela(2.3) if jan else [])]
def cadeira(x, z, r=0, cor="#3F5A47"):
    return [bloco([.6, .3, .55], [x, .27, z], cor), bloco([.6, .75, .12], [x, .55, z - .26], cor), *[bloco([.1, .3, .5], [x + d, .5, z], cor) for d in (-.3, .3)]]
def sentado(x, z, cor, pele=0, cabelo="#2A1A12", e=1.0, vestido=False):
    o = [cil(.12 * e, .46 * e, (.24 if vestido else .16) * e, [x, .62 * e, z + .02], cor), bola(.13 * e, [x, .98 * e, z + .04], "#E3B895"), bola(.135 * e, [x, 1.03 * e, z - .025], cabelo), *[bola(.017 * e, [x + d * e, .97 * e, z + .165 * e], "#1A130E") for d in (-.045, .045)]]
    return o + ([cil(.18 * e, .3 * e, .32 * e, [x, .3 * e, z + .26], cor)] if vestido else [bloco([.13 * e, .12 * e, .4 * e], [x + d * e, .44 * e, z + .22], "#23262C") for d in (-.09, .09)])
def sol(x=0, y=1.6, z=0, r=.85, cor="#FF8A3D", glow=1.1, manchas=True, **a):
    m = [(-.3, .22, .1), (-.14, .28, .06), (.3, -.1, .12), (.42, -.2, .05), (.05, -.42, .07), (-.45, -.18, .05)]
    return [bola(r, [x, y, z], cor, glow=glow, **a)] + ([bola(q * r, [x + a_ * r, y + b * r, z + r * math.sqrt(max(0, 1 - a_ * a_ - b * b)) * .95], "#2A0D06", **a) for a_, b, q in m] if manchas else [])
def monstro(x, z, e=1.0, r=0, cor="#3B434E", pele="#CDBF86"):
    """a criatura do livro: alta, pele amarelada, cabelo preto comprido, casaco remendado. Olhos apagados: ela não nasce má"""
    p = [cil(.27, .95, .4, [0, 1.12, 0], cor), bola(.3, [0, 1.52, 0], cor), *[cil(.1, .62, .12, [d, .36, 0], "#1F242B") for d in (-.16, .16)], *[cil(.09, .85, .08, [d, 1.13, .04], cor) for d in (-.4, .4)], *[bola(.1, [d, .68, .06], pele) for d in (-.4, .4)],
         cil(.1, .14, .1, [0, 1.77, 0], pele), bola(.2, [0, 1.95, .03], pele), bola(.21, [0, 2.01, -.04], "#15100C"), *[cil(.07, .46, .05, [d, 1.83, -.02], "#15100C") for d in (-.17, .17)], *[bola(.024, [d, 1.95, .218], "#1A130E") for d in (-.07, .07)], bloco([.12, .012, .02], [.02, 2.07, .2], "#7A3B2E"), bloco([.09, .014, .02], [0, 1.85, .2], "#6B4A3A"),
         bloco([.2, .2, .03], [.12, 1.2, .3], "#5A4A3E"), bloco([.16, .22, .03], [-.14, .85, .35], "#4A5A6B")]
    return [dict(i, size=[v * e for v in i["size"]], position=[x + i["position"][0] * e, .02 + i["position"][1] * e, z + i["position"][2] * e]) for i in p]
def porta(x, z=-.9, cor="#6B4630", luz=True):
    return [bloco([1.9, 2.3, .16], [x, 1.17, z], "#8F8678"), bloco([.9, 1.7, .08], [x, .87, z + .08], cor), bola(.04, [x + .32, .85, z + .15], "#D9B45A"), *([bloco([.42, .42, .05], [x + .68, 1.45, z + .09], "#FFB765", glow=1.3)] if luz else [])]
def barco(x, z, n=6, e=1.0, vela=False):
    o = [bloco([1.9, .26, .62], [0, .2, 0], "#6B4630"), bloco([1.96, .05, .7], [0, .34, 0], "#9A6B44"), *[bloco([.3, .24, .5], [d, .23, 0], "#5A3A26") for d in (-1.02, 1.02)]]
    for i in range(n): o += [cil(.06, .3, .11, [-.75 + i * 1.5 / max(1, n - 1), .5, .06 * (-1) ** i], ["#C9B48A", "#7E3B32", "#3F5A6B", "#E2DCCB"][i % 4]), bola(.075, [-.75 + i * 1.5 / max(1, n - 1), .72, .06 * (-1) ** i], "#E3B895")]
    if vela: o += [cil(.03, 1.7, .03, [0, 1.15, 0], "#5A3A26"), bloco([1.1, 1.0, .03], [.1, 1.4, 0], "#EFE8D6")]
    return [dict(i, size=[v * e for v in i["size"]], position=[x + i["position"][0] * e, .02 + i["position"][1] * e, z + i["position"][2] * e]) for i in o]
AGUA = lambda w=7.4, d=4.4, c="#2A6F96": [bloco([w, .06, d], [0, .05, 0], c, glow=.3), *[bloco([.7, .008, .03], [-3 + (i * 1.37) % 6.2, .085, -1.8 + (i * .77) % 3.6], "#7CA9C4") for i in range(14)]]
FOGO = dict(key="#FFB27A", rim="#FF6A3A", background="#120807", ambient=.35, angle=.8)
SALAO = dict(key="#FFC88F", rim="#6E8AC4", background="#0C0A0C", ambient=.5, angle=.8)
CINZA = dict(key="#D8D2C8", rim="#8E9AA8", background="#15171A", ambient=.8, angle=.8)

def massa(x0, z0, linhas, col, dx, dz, t0=None, passo=.25, cores=("#C9B48A", "#7E3B32", "#D9D2C0", "#3F5A6B"), e=.6, ate_=None):
    """multidão de bonecos em fileiras; com t0, as fileiras chegam uma a uma"""
    o = []
    for l in range(linhas):
        for c_ in range(4):
            q = len(range(c_, col, 4)); f = fila(x0 + c_ * dx + (.5 * dx if l % 2 else 0), z0 + l * dz, q, 4 * dx, cores[(c_ + l) % len(cores)], c_ + l, e * (1 - .06 * (c_ % 3)))
            o += ate(f, None if t0 is None else t0 + l * passo, ate_)
    return o
