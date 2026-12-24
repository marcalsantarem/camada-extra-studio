#!/usr/bin/env python3
"""Monta os storyboards documentais de ano-novo-origem-c01..c06 (python3 episodes/ano-novo-origem/build_storyboards.py).
Tempos escritos no relógio da fala (captions.json); salva() soma o atraso da cartela."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "ano-novo-origem"
IMG = ROOT / f"episodes/{SLUG}/imagens"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
RED, AMB, CY, OURO = "#FF5A50", "#FFC46B", "#7FE3F2", "#E9B949"
ROMA, BELEM, ALEX = [12.49, 41.89], [35.2, 31.7], [29.92, 31.2]
A0 = -99999  # "desde sempre"


def lv(*k): return [dict(atMs=a, value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=a, endMs=b, text=t, **k)
def S(i, a, **k): return dict(id=i, atMs=a, **k)
def cam(a, b, p, q, t, u=None): return [dict(atMs=a - 300, position=p, target=t), dict(atMs=b + 300, position=q, target=u or t)]
def gc(*k): return [dict(atMs=a, lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in k]
def pick(*n): return next(x for x in n if x in CRED and (IMG / f"{x}.jpg").exists())
def host(v, pos, *poses, **k): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=a, pose=p) for a, p in poses], **k)
def bloco(size, pos, cor, **k): return dict(type="block", size=size, position=pos, color=cor, **k)
def cil(r1, h, r2, pos, cor, **k): return bloco([r1, h, r2], pos, cor, shape="cylinder", **k)
def bola(r, pos, cor, **k): return bloco([r, 0, 0], pos, cor, shape="sphere", **k)
def modelo(m, pos, h, r=0, **k): return dict(type="model", model=m, position=pos, height=h, rotationY=r, **k)
def placa(t, pos, w, h=.44, px=60, cor="#0D1117", **k):
    b = k.pop("border", w >= .8)  # placa pequena vai sem moldura; a letra encolhe até caber
    px = int(min(px * 1.6 if not b else px, (w * 256 - (64 if b else 10)) / (.66 * len(t)), (h * 256 - (52 if b else 6)) * .95))
    return dict(type="panel", text=t, position=pos, width=w, height=h, px=px, background=cor, border=b, **k)
def luz(pos, cor="#FFB35C", i=5, d=4, **k): return dict(type="light", position=pos, color=cor, intensity=i, distance=d, **k)


class Cap:
    def __init__(s, n, delay, layers, titulo, cartela=None):
        s.n, s.d, s.layers, s.titulo = n, delay, layers, titulo
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/{SLUG}-c0{n}/"
        if cartela:
            s.sc.append(dict(id="cartela", sceneType="title_card", startMs=-delay, endMs=200, layer=cartela, title=titulo))
            s.so.append(S("toque", 250 - delay)); s.so.append(S("passagem", -100))
    def ini(s): return s.sc[-1]["endMs"] if s.sc else -s.d
    def add(s, i, b, tipo, **k): s.sc.append(dict(id=i, sceneType=tipo, startMs=s.ini(), endMs=b, **k))
    def img(s, f): s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def foto(s, i, b, f, de=(.5, .5, 1.05), ate=(.5, .5, 1.18), **k):
        s.add(i, b, "photo", image=s.img(f), credit=CRED[f], **{"from": dict(zip("xy", de), scale=de[2]), "to": dict(zip("xy", ate), scale=ate[2])}, **k)
    def pag(s, i, b, f, p, q, t, u=None, **k): s.add(i, b, "page", image=s.img(f), credit=CRED[f], camera=cam(s.ini(), b, p, q, t, u), **k)
    def globo(s, i, b, camera, sol, **k):
        s.add(i, b, "globe", camera=camera, sun=[dict(atMs=x[2] if len(x) > 2 else A0, lon=x[0], lat=x[1]) for x in (sol if isinstance(sol, list) else [sol])], **k)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **k):
        s.add(i, b, "maquette", camera=cam(s.ini(), b, p, q, t, u), objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **k)
    def ficha(s, i, b, cab, rot, letras, fundo=None, **k):
        s.add(i, b, "sheet", header=cab, label=rot, characters=[dict(text=x, atMs=int(a)) for x, a in letras], **({"background": s.img(fundo)} if fundo else {}), **k)
    def salva(s):
        def f(x):
            if isinstance(x, dict): return {k: (max(0, v + s.d) if k in ("atMs", "startMs", "endMs", "untilMs", "fromMs", "redAtMs", "dimAtMs") else [y + s.d for y in v] if k == "lightAt" else f(v)) for k, v in x.items()}
            return [f(y) for y in x] if isinstance(x, list) else x
        out = ROOT / s.p; (out / "broll").mkdir(parents=True, exist_ok=True)
        sb = dict(slug=f"{SLUG}-c0{s.n}", title=s.titulo, formato="documental", badge="HISTORIA", arco="investigacao", durationMs=s.sc[-1]["endMs"] + s.d,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=f(s.layers), scenes=f(s.sc), texts=f(s.tx), sounds=f(s.so))
        novo, arq = json.dumps(sb, ensure_ascii=False, indent=1) + "\n", out / "storyboard.json"
        if not arq.exists() or arq.read_text() != novo: arq.write_text(novo)  # o render só refaz o que mudou
        (out / "broll/manifest.json").write_text(json.dumps({k + ".jpg": dict(c, file=f"{s.p}broll/{k}.jpg") for k, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for k in s.usadas: (out / "broll" / f"{k}.jpg").write_bytes((IMG / f"{k}.jpg").read_bytes())


def vela(x, z, h, **k):
    return [cil(.07, h, .08, [x, .02 + h / 2, z], "#EDE3CB", **k), bola(.045, [x, h + .1, z], "#FFC25A", glow=2.6, **k)]
def coroa(x, y, z, e=1.0, **k):
    return [cil(.27 * e, .16 * e, .24 * e, [x, y, z], OURO, glow=.0, **k), *[bola(.055 * e, [x + .25 * e * math.sin(a), y + .14 * e, z + .25 * e * math.cos(a)], "#FFE08A", glow=1.1, **k) for a in (-1.6, -.8, 0, .8, 1.6)]]
def coluna(x, z, h=2.3): return modelo("lp.column", [x, .02, z], h)
MAD, PEDRA, CHAO = "#6B4A2C", "#CFC6B4", "#2A313B"

MES = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()
AZ, VERM, VERDE, OCRE = "#2B4A6B", "#8E2B2B", "#0F4A2C", "#8E5A1C"
def fila(xs, nomes, y=.02, h=.42, cor=AZ, z=0., **k):
    return [o for x, n in zip(xs, nomes) for o in (bloco([.4, h, .5], [x, y + h / 2, z], cor if isinstance(cor, str) else cor(n), **k), placa(n, [x, y + .06, z + .27], .37, .28, 92, "#0D1117", glow=.45, **k))]
def casa(x, z, h=.42, cor="#C9B28A", r=0, **k): return [bloco([.5, h, .42], [x, .02 + h / 2, z], cor, rotationY=r, **k), cil(.0, .26, .42, [x, .15 + h, z], "#9A4B32", rotationY=r, **k)]
def muralha(n, raio, t0, dt, h=.5, falta=(), **k):
    out = []
    for i in range(n):
        if i in falta: continue
        a = math.tau * i / n + math.pi * .75
        out.append(bloco([math.tau * raio / n * .97, h, .22], [raio * math.sin(a), .02 + h / 2, raio * math.cos(a)], PEDRA if i % 2 else "#B9AF9B", rotationY=a, **({"fromMs": int(t0 + i * dt)} if t0 else {}), **k))
        if i % 2: out.append(bloco([.2, .16, .24], [raio * math.sin(a), .02 + h + .08, raio * math.cos(a)], PEDRA, rotationY=a, **({"fromMs": int(t0 + i * dt)} if t0 else {}), **k))
    return out
SEGEDA, VENEZA, FLOR, PISA, PARIS = [-1.5, 41.35], [12.33, 45.44], [11.25, 43.77], [10.4, 43.72], [2.35, 48.86]
ALDEIA = lambda: [o for x, z, h, r in [(-.8, -.3, .42, .2), (-.15, -.75, .5, -.1), (.55, -.4, .4, .3), (.9, .25, .38, -.3), (.1, .1, .55, .1), (-.55, .5, .36, -.2)] for o in casa(x, z, h, r=r)]
FIM = lv((A0, 1))

# 1 ------------------------------------------------------------------ gancho
c = Cap(1, 0, dict(lightAt=[24850, 28550, 31600, 35050]), "Um ano de 445 dias")
c.foto("cesar", 5600, "cesar", (.5, .2, 1.35), (.5, .17, 1.75), look="contraste")
c.foto("roma", 11650, "forum2", (.45, .5, 1.05), (.6, .45, 1.22))
c.foto("fogos", 15400, "fogos3", (.5, .5, 1.05), (.52, .4, 1.25), look="vivo")
c.globo("ceu", 24700, gc((15000, -10, 5, 3.4, 0), (24900, -48, -12, 2.4, .05)), [(20, -23, 15000), (-60, -23, 24900)], clouds=lv((A0, .35)), exposure=1.25)
c.pag("q1", 28400, "dezembro", [.5, .9, 2.9], [0, 1.0, 2.0], [0, .5, 0], [0, .85, 0])
c.maq("q2", 31450, [-2.6, 2.0, 6.4], [-1.2, 1.7, 5.6], [0, .5, 0], [*ALDEIA(), *muralha(20, 1.75, 0, 0, falta=(15, 16, 17))], dict(radius=2.7, color="#5A4A34"), dict(ambient=.45, key="#FFC98A", focus=[0, .5, 0], angle=.6), fov=30, blur=1.6, reconstruction=True)
c.foto("q3", 34900, "carlos", (.5, .3, 1.15), (.5, .27, 1.45))
PLACA = lambda t, t0=None: [cil(.05, 1.5, .06, [1.15, .77, -.1], "#5A3E22"), placa("ANO PASSADO", [1.15, 1.32, .0], 1.7, .46, 58, VERDE, glow=.4), placa(t, [1.15, .82, .0], 1.0, .4, 80, "#0D1117", glow=.6, **({"fromMs": t0} if t0 else {}))]
ESTRADA = lambda: [bloco([5.6, .03, 1.1], [0, .04, .55], "#7A6648"), *[bloco([.34, .01, .06], [-2.4 + i * .8, .065, .55], "#CDBE9C") for i in range(7)], modelo("lp.tree_oak", [-2.0, .02, -.8], 1.7), modelo("lp.tree_pine", [2.3, .02, -.9], 1.9), modelo("lp.rock_small", [.3, .02, -.5], .3)]
c.maq("promessa", 40850, [-1.9, 1.5, 7.4], [.4, 1.6, 6.2], [.2, 1.0, 0], [*ESTRADA(), *PLACA("1244"), host("explorador", [-.7, .06, .45], (A0, "andando"), (36900, "apontando"), scale=.82, lit=.14, moves=[dict(atMs=34900, position=[-2.1, .06, .5]), dict(atMs=36900, position=[-.55, .06, .45])])],
      dict(shape="box", size=[6, 3.4], color="#33402E"), dict(level=lv((34700, .05), (35700, 1)), ambient=.28, beam=.2, focus=[.2, 1, 0], angle=.6), fov=31, blur=1.4)
c.pag("parede", 44000, "cal_frances", [-.7, -.4, 3.4], [.1, .1, 2.6], [0, .1, 0], light="right")
c.tx = [T(2950, 5400, "445 dias", eyebrow="Um ano só", size=66), T(5800, 8500, "46 a.C.", eyebrow="Fórum Romano", size=54), T(8700, 11450, "+80 dias", color="primary", size=60), T(12700, 15200, "1º de janeiro", size=54), T(18900, 23300, "Um dia comum", eyebrow="Para o céu", size=48),
        T(24850, 28300, "Por que dezembro é dez?", position="top", size=38), T(28550, 31350, "O que um muro fez?", position="top", size=38), T(31600, 34700, "Por que um menino?", position="top", size=38), T(40950, 43900, "Pista nº 1", eyebrow="Calendário de parede, 1816", size=46)]
c.so = [S("impacto", 0), S("impacto", 3050), S("passagem", 5450), S("passagem", 11500), S("vento", 15500, durationMs=8800, volume=.6), S("impacto", 23761, volume=.6), S("toque", 24850), S("toque", 28550), S("toque", 31600), S("subida", 33400, durationMs=1600), S("impacto", 35050), S("passagem", 40700)]
c.salva()

# 2 ------------------------------------------------------------------ o mês dez
D = 1900
XS = [-2.31 + i * .42 for i in range(12)]
CORM = lambda n: OCRE if n in MES[8:] else AZ
c = Cap(2, D, dict(already=4, pay=[dict(layer=1, atMs=15600)]), "O mês dez que é doze", 1)
NUM = lambda ts: [placa(str(7 + i), [XS[8 + i], .72, .1], .4, .42, 96, VERM, glow=.5, **({"fromMs": t} if t else {})) for i, t in enumerate(ts)]
c.maq("meses", 8450, [2.6, 1.3, 5.6], [1.2, 1.4, 5.2], [1.1, .5, 0], [*fila(XS, MES, cor=CORM), *NUM([1027, 3250, 5284, 7443])], dict(shape="box", size=[5.8, 2.0], color=CHAO), dict(ambient=.45, focus=[.8, .5, 0], angle=.62), fov=30, blur=1.0)
c.maq("comeco", 13000, [-3.0, 1.6, 6.6], [-1.4, 1.6, 6.0], [-.7, .6, 0], [*fila(XS, MES, cor=CORM), *NUM([0, 0, 0, 0]), placa("INÍCIO", [0, 0, 0], .95, .36, 74, VERDE, glow=.6, moves=[dict(atMs=8300, position=[XS[2], .75, .1]), dict(atMs=11600, position=[XS[2], .75, .1]), dict(atMs=12350, position=[XS[0], .75, .1])])],
      dict(shape="box", size=[5.8, 2.0], color=CHAO), dict(ambient=.45, focus=[-.4, .5, 0], angle=.62), fov=31, blur=1.0)
c.foto("marte", 18800, "marte", (.5, .6, 1.0), (.5, .55, 1.25), look="contraste")
c.foto("guerra", 22600, "luta", (.4, .5, 1.05), (.6, .5, 1.25), look="sepia")
c.foto("neve", 28800, "campo_holanda", (.45, .55, 1.05), (.55, .5, 1.22))
c.foto("semnome", 33400, "floresta_jan", (.45, .5, 1.05), (.6, .5, 1.25))
c.maq("limbo", 40150, [2.3, 1.6, 6.8], [-.7, 1.5, 5.8], [.0, .8, 0],
      [modelo("furn.loungeSofa", [-.3, .02, -.4], 1.0), host("padrao", [-.35, .32, .15], (A0, "segurando"), (36300, "em_panico"), (38200, "parado"), scale=.64, lit=.2), modelo("furn.tableCoffee", [1.35, .02, .6], .42), modelo("lp.cake", [1.2, .44, .6], .32), modelo("lp.watermelon", [1.65, .44, .55], .18), modelo("lp.tree_pine", [-2.0, .02, -.5], 1.8), modelo("furn.lampRoundFloor", [1.0, .02, -.8], 1.5),
       placa("DIA ?", [2.05, .4, -.5], .9, .5, 90, VERM, glow=.5, post=True), luz([-1.8, 1.3, .5], "#FFB35C", 4)], dict(radius=2.9, color="#33402E"), dict(ambient=.45, focus=[0, .7, 0]), fov=31, blur=1.4)
c.pag("janeiro", 43750, "janeiro_grav", [-.5, -.3, 3.2], [.1, .2, 2.6], [0, 0, 0], [.1, .2, 0])
c.foto("consules", 50900, "cipiao", (.4, .4, 1.05), (.36, .35, 1.4))
c.globo("rumo", 58600, gc((50600, 12.5, 42, .7, .2), (54000, 8, 42, .95, .15), (58900, -1, 41.2, .5, .25)), (20, 5), clouds=lv((A0, .15)), exposure=1.15, pins=[dict(at=ROMA, text="Roma", atMs=51400, untilMs=55500, size=20)], routes=[dict(points=[ROMA, [6, 43], SEGEDA], startMs=54000, endMs=57300, color=AMB)])
c.tx = [T(4700, 8200, "Contando de março", position="top", size=40), T(9100, 11300, "Os números batem", position="top", size=40), T(13300, 15200, "Marte", eyebrow="Deus da guerra", size=52), T(15450, 18600, "Março: mês 1", color="secondary", size=54), T(19200, 22400, "Volta a guerra", eyebrow="Gravura de 1553", size=44), T(24900, 28600, "Só dez meses", eyebrow="Primeiro calendário, na tradição", size=48),
        T(30500, 33200, "≈ 60 dias sem nome", size=46), T(36200, 39700, "Que dia é hoje?", position="top", size=44), T(40700, 43550, "Janeiro", eyebrow="Gravura do século 17", size=50), T(44700, 48950, "O ano leva o nome deles", eyebrow="Cipião, um cônsul · tela de 1706", size=42), T(49300, 50750, "15 de março", eyebrow="A posse", size=50), T(54700, 58100, "Destino: um muro", position="top", size=44)]
c.so += [*[S("clique", a) for a in (1027, 3250, 5284, 7443)], S("passagem", 11600), S("impacto", 15600), S("passagem", 18700), S("vento", 22700, durationMs=10400, volume=.6), S("clique", 36300), S("passagem", 43600), S("impacto", 49400, volume=.7), S("passagem", 54000, durationMs=1900)]
c.salva()

# 3 ------------------------------------------------------------------ o muro
c = Cap(3, D, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=46200)]), "A culpa é do muro", 2)
c.globo("segeda", 5650, gc((-300, 0, 41, .9, .1), (6000, -1.4, 41.3, .28, .45)), (20, 5), clouds=lv((A0, .15)), exposure=1.1, countries=["Spain"], pins=[dict(at=SEGEDA, text="Segeda", atMs=4300, size=24)])
c.maq("muro", 11250, [-3.2, 2.6, 6.2], [1.8, 2.3, 5.8], [0, .4, 0], [*ALDEIA(), *muralha(22, 1.85, 8300, 105, falta=(19, 20, 21))], dict(radius=2.7, color="#5A4A34"), dict(ambient=.5, key="#FFC98A", focus=[0, .4, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.foto("roma_para", 13000, "relief", (.5, .4, 1.0), (.5, .38, 1.1), layout="card")
c.ficha("tratado", 16800, ["Tratado com Roma", "Hispânia"], "Proibido", [(x, 14350 + i * 70) for i, x in enumerate("CIDADE NOVA")], "inscricao", size=88)
c.maq("brecha", 22950, [2.4, 1.6, 6.6], [-.6, 1.5, 5.8], [.0, 1.0, 0], [*[bloco([.6, .5, .4], [-2.1 + i * .62, .27, -.7], PEDRA if i % 2 else "#B9AF9B") for i in range(6)], *[bloco([.6, .5, .4], [-1.8 + i * .62, .78, -.7], "#B9AF9B" if i % 2 else PEDRA) for i in range(4)],
      host("explorador", [-.85, .02, .3], (A0, "parado"), (18100, "apontando"), (21400, "pulando"), scale=.8, lit=.16), host("soldado_romano", [1.15, .02, .3], (A0, "apontando"), (18900, "parado"), scale=.84, lit=.16, flip=True), modelo("lp.rock_small", [2.0, .02, .8], .3)],
      dict(radius=2.8, color="#5A4A34"), dict(ambient=.45, key="#FFC98A", focus=[0, .8, 0]), fov=31, blur=1.4, reconstruction=True)
c.maq("sindico", 29450, [-2.6, 1.5, 7.0], [.6, 1.8, 7.0], [.1, 1.0, 0], [modelo("lp.building_c", [-2.2, .02, -1.3], 2.6), modelo("lp.building_e", [2.4, .02, -1.6], 2.4), host("padrao", [-1.2, .02, .5], (A0, "segurando"), (24000, "apontando"), (28000, "em_panico"), scale=.76, lit=.18), placa("CONVENÇÃO", [-2.1, .5, .9], 1.05, .4, 62, VERDE, glow=.3, post=True),
      host("soldado_romano", [.75, .02, .5], (A0, "parado"), scale=.8, lit=.18, flip=True), placa("SÍNDICO", [.75, .02, 1.05], .85, .32, 74, "#0D1117", glow=.5), *[host("soldado_romano", [x, .02, z], (A0, "parado"), scale=.72, lit=.14, flip=True, fromMs=27500 + i * 130) for i, (x, z) in enumerate([(1.35, -.25), (1.95, .15), (.45, -.65), (1.1, -.95), (1.8, -.75), (2.45, -.35)])]],
      dict(radius=3.0, color="#2F3A33"), dict(ambient=.45, focus=[0, .8, 0], angle=.6), fov=31, blur=1.3)
c.foto("senado", 35600, "senador", (.5, .3, 1.05), (.5, .22, 1.35), look="contraste")
c.globo("rota", 40150, gc((35300, 8, 42, 1.0, .1), (40400, 2, 41.5, .75, .2)), (20, 5), clouds=lv((A0, .15)), exposure=1.15, pins=[dict(at=ROMA, text="Roma", atMs=35800, size=20), dict(at=SEGEDA, text="Segeda", atMs=36500, size=20, side="left")], routes=[dict(points=[ROMA, [6, 43], SEGEDA], startMs=36200, endMs=39200, color=RED)])
c.maq("posse", 47050, [2.4, 1.6, 6.2], [-1.0, 1.5, 5.0], [-1.0, .6, 0], [*fila(XS, MES, cor=lambda n: OCRE if n in ("JAN", "MAR") else AZ), placa("POSSE", [0, 0, 0], .95, .38, 78, VERM, glow=.6, moves=[dict(atMs=40000, position=[XS[2], .75, .1]), dict(atMs=45350, position=[XS[2], .75, .1]), dict(atMs=46250, position=[XS[0], .75, .1])])],
      dict(shape="box", size=[5.8, 2.0], color=CHAO), dict(ambient=.42, focus=[-1, .5, 0], angle=.62), u=[-1.7, .6, 0], fov=31, blur=1.0)
c.foto("jano", 49950, "jano_prata", (.5, .48, 1.05), (.5, .46, 1.3), look="vivo")
c.maq("legioes", 54100, [-3.0, 1.9, 6.8], [1.0, 1.6, 6.2], [0, .7, 0], [*[host("soldado_romano", [-2.2 + k * .88 + (f % 2) * .4, .02, .1 - f * .75], (A0, "andando"), scale=.56 - f * .02, lit=.1) for f in range(3) for k in range(5 + (f == 0))], host("soldado_romano", [0, .02, 1.05], (A0, "andando"), (52500, "apontando"), scale=.78, lit=.16)],
      dict(shape="box", size=[6.2, 4], color="#5A4A34"), dict(ambient=.45, key="#FFC98A", focus=[0, .5, 0], angle=.62), fov=31, blur=1.3, reconstruction=True)
c.foto("mata", 59700, "estrada", (.4, .6, 1.08), (.55, .65, 1.35), look="vivo")
c.foto("elefantes", 65900, "zama", (.45, .5, 1.05), (.65, .3, 1.45))
c.foto("atropelo", 71200, "zama", (.6, .7, 1.7), (.35, .8, 1.45))
c.foto("ruina", 75100, "ruinas", (.4, .5, 1.05), (.65, .5, 1.2))
c.foto("apagada", 80800, "coliseu", (.5, .5, 1.05), (.45, .55, 1.3))
def cai(i, x): a = 83000 + (i * 7 % 12) * 70; return dict(moves=[dict(atMs=80500, position=[x, .5, 0]), dict(atMs=a, position=[x, .5, 0]), dict(atMs=a + 380, position=[x + (.3 if i % 2 else -.25), .13, .35 + (i % 3) * .28])])
c.maq("quebra", 85000, [-2.2, 1.5, 6.4], [1.2, 1.4, 5.6], [0, .4, 0], [bloco([5.3, .26, .6], [0, .15, 0], MAD), *[placa(n, [0, 0, 0], .4, .44, 84, AZ if i % 2 else OCRE, glow=.4, **cai(i, XS[i])) for i, n in enumerate(MES)]], dict(shape="box", size=[5.9, 2.8], color=CHAO), dict(ambient=.4, focus=[0, .4, 0], angle=.62), fov=31, blur=1.0)
c.tx = [T(600, 3300, "154 a.C.", eyebrow="Espanha", size=56), T(8650, 11050, "7 km de muro", position="top", size=44), T(13200, 15000, "O acordo", position="top", size=40), T(19700, 22700, "A brecha", position="top", size=46), T(27800, 29300, "Reunião encerrada", size=42),
        T(29800, 32700, "Guerra", eyebrow="Decisão do Senado", color="primary", size=52), T(33000, 35400, "Cônsul? Só em março", size=42), T(37200, 39900, "Atraso na guerra", position="top", size=42), T(41000, 45100, "153 a.C.", position="top", size=50), T(45500, 46900, "Nova posse", position="top", size=44), T(47250, 49800, "Jano", eyebrow="Dois rostos: um olha para trás", color="secondary", size=52),
        T(50500, 53900, "Nobilior", eyebrow="O cônsul apressado", position="top", size=46), T(54400, 57500, "Mata fechada", size=44), T(57800, 59500, "−6 mil", color="primary", size=60), T(60900, 65700, "Numância", eyebrow="Elefantes na guerra · século 16", size=48), T(68500, 71000, "Fogo amigo", eyebrow="Os elefantes eram de Roma", color="primary", size=50),
        T(71700, 74900, "Sobrou a data", size=48), T(78500, 80600, "A data vai sumir", size=44)]
c.so += [S("impacto", 4300, volume=.7), *[S("clique", 8400 + i * 420, volume=.5) for i in range(5)], S("impacto", 11693), S("clique", 14400), S("passagem", 22800), S("impacto", 27943), S("impacto", 30125), S("passagem", 36200, durationMs=1900), S("passagem", 45350), S("impacto", 46200), S("passagem", 49800), S("impacto", 54625),
         S("impacto", 57943, volume=.7), S("subida", 62700, durationMs=1700), S("impacto", 64397), S("impacto", 68704, volume=.8), S("vento", 71300, durationMs=9000, volume=.6), S("impacto", 77329, volume=.7), S("impacto", 83386)]
c.salva()

# 4 ------------------------------------------------------------------ 445
c = Cap(4, D, dict(already=4, alreadyPaid=[1, 2]), "Por decreto", 3)
def orb(t0, dur, n=24, r=(1.9, 1.35), k=1.0): return [dict(atMs=t0 + int(i * dur / n), position=[r[0] * math.sin(math.tau * k * i / n), .62, r[1] * math.cos(math.tau * k * i / n)]) for i in range(n + 1)]
def sistema(t0, dur, k=1.0): return [bola(.42, [0, .72, 0], "#FFB03A", glow=2.2), luz([0, 1.0, .3], "#FFB35C", 9, 6), cil(1.98, .02, 1.98, [0, .05, 0], "#3B4654"), cil(1.9, .03, 1.9, [0, .05, 0], "#1C222B"), dict(type="block", shape="sphere", size=[.17, 0, 0], color="#4C8FD6", glow=.5, moves=orb(t0, dur, k=k)), dict(type="light", color="#7FE3F2", intensity=2, distance=2, moves=orb(t0, dur, k=k))]
c.maq("orbita", 6800, [-1.8, 3.0, 6.4], [1.4, 2.6, 5.8], [0, .5, 0], sistema(-300, 6800, .95), dict(radius=2.7, color="#242A33"), dict(ambient=.3, focus=[0, .5, 0], background="#0B0F1A"), fov=31, blur=.8)
c.pag("extra", 11750, "inscricao2", [-.6, -.4, 3.0], [.1, .1, 2.4], [0, 0, 0], light="right")
c.foto("politico", 17200, "busto_homem", (.5, .35, 1.05), (.5, .3, 1.35), look="contraste")
XE = [-2.52 + i * .42 for i in range(13)]
c.maq("elastico", 25050, [-2.4, 1.6, 6.6], [1.6, 1.6, 6.2], [0, .7, 0],
      [*fila(XE[:9], [str(i) for i in range(1, 10)]), *fila(XE[9:12], ["10", "11", "12"], untilMs=23350), *fila(XE[12:], ["+1"], cor=VERDE, fromMs=19700, untilMs=21300), placa("AMIGO NO PODER", [-1.0, .85, -.1], 2.3, .46, 78, VERDE, glow=.5, untilMs=21250), placa("INIMIGO NO PODER", [-1.0, .85, -.1], 2.5, .46, 78, VERM, glow=.5, fromMs=21250)],
      dict(shape="box", size=[6.2, 2.2], color=CHAO), dict(ambient=.45, focus=[0, .5, 0], angle=.62), fov=31, blur=1.0)
c.maq("acrescimos", 28600, [2.0, 1.4, 6.6], [.4, 1.5, 5.6], [0, 1.0, 0], [*[bloco([3.6, .3 + i * .3, .5], [0, .17 + i * .15, -.7 - i * .5], "#39424E") for i in range(3)], *[modelo(f"lp.blocky_{'abcdef'[(i * 5 + j) % 6]}", [-1.4 + i * .56, .32 + j * .3, -.7 - j * .5], .62) for j in range(3) for i in range(6)], host("padrao", [-.6, .02, .5], (A0, "pulando"), scale=.76, lit=.2), placa("+23", [.75, .75, .5], .95, .6, 130, "#0D1117", color="#FF5A50", glow=1.0, post=True)],
      dict(radius=2.8, color="#2E5A33"), dict(ambient=.5, focus=[0, .8, 0]), fov=31, blur=1.4)
c.foto("chefe", 32800, "cesar", (.5, .3, 1.02), (.5, .22, 1.35), look="escuro")
c.globo("longe", 37550, gc((32500, 14, 42, 1.4, .1), (37800, 20, 38, 1.2, .15)), (30, 0), clouds=lv((A0, .12)), exposure=1.15, pins=[dict(at=ROMA, text="Roma", atMs=33000, size=20), dict(at=[4.4, 47.5], text="Gália", atMs=33900, size=20, side="left"), dict(at=ALEX, text="Egito", atMs=35300, size=20)], routes=[dict(points=[ROMA, [8.5, 45.5], [4.4, 47.5]], startMs=33100, endMs=34000, color=RED), dict(points=[ROMA, [21, 37], ALEX], startMs=34300, endMs=35400, color=RED)])
c.foto("tres_meses", 41100, "quirinal", (.5, .6, 1.05), (.55, .7, 1.25))
c.foto("colheita", 44900, "trigo", (.5, .6, 1.05), (.35, .72, 1.35))
c.foto("volta", 48850, "cesar_denario", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
c.maq("alcanca", 52600, [-2.0, 1.5, 6.4], [.8, 1.5, 5.8], [.2, .7, 0], [bloco([5.0, .06, .5], [0, .06, .1], "#7A6648"), placa("CALENDÁRIO", [1.6, .45, .0], 1.5, .46, 64, VERM, glow=.4, post=True), dict(type="block", shape="sphere", size=[.33, 0, 0], color="#FFB03A", glow=2.2, moves=[dict(atMs=48700, position=[-2.1, .5, .1]), dict(atMs=50200, position=[-1.9, .5, .1]), dict(atMs=51800, position=[.45, .5, .1])]), dict(type="light", color="#FFB35C", intensity=6, distance=4, moves=[dict(atMs=48700, position=[-2.1, .8, .6]), dict(atMs=50200, position=[-1.9, .8, .6]), dict(atMs=51800, position=[.45, .8, .6])])],
      dict(shape="box", size=[5.8, 2.2], color="#1C222B"), dict(ambient=.35, focus=[0, .5, 0], angle=.62), fov=31, blur=1.0)
XF = [-2.94 + i * .42 for i in range(15)]
c.maq("conta", 61500, [-3.0, 1.7, 7.0], [1.6, 1.6, 6.8], [0, .6, 0], [*fila(XF[:2], MES[:2]), *fila(XF[2:3], ["+23"], cor=VERM, h=.62, fromMs=53450), *fila(XF[3:12], MES[2:11]), *fila(XF[12:14], ["+67", "DIAS"], cor=VERM, h=.62, fromMs=56450), *fila(XF[14:], ["DEZ"])],
      dict(shape="box", size=[6.9, 2.2], color=CHAO), dict(ambient=.45, focus=[0, .5, 0], angle=.66), fov=32, blur=.8)
c.foto("total", 67450, "cesar", (.5, .19, 1.5), (.5, .17, 1.85), look="contraste")
c.maq("quatro", 72800, [-1.8, 1.4, 6.2], [1.0, 1.4, 5.6], [0, .7, 0], [o for i in range(4) for o in (bloco([.8, .5 + (.12 if i == 3 else 0), .7], [-1.5 + i, .27 + (.06 if i == 3 else 0), 0], VERDE if i == 3 else AZ, fromMs=68450 + i * 550 if i < 3 else 70700), placa("366" if i == 3 else "365", [-1.5 + i, .12, .38], .7, .36, 100, "#0D1117", glow=.6, fromMs=68450 + i * 550 if i < 3 else 70700))],
      dict(shape="box", size=[5.0, 2.2], color=CHAO), dict(ambient=.45, focus=[0, .5, 0], angle=.6), fov=30, blur=1.0)
c.foto("moeda", 76900, "cesar_moeda", (.5, .5, 1.25), (.5, .5, 1.65), look="vivo")
c.foto("cicero", 81650, "cicero", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
c.foto("lira", 86950, "lira", (.6, .5, 1.05), (.86, .68, 2.0))
c.foto("media", 92200, "ruina_noite", (.5, .6, 1.05), (.45, .5, 1.3), look="vivo")
c.tx = [T(900, 3250, "355 dias", eyebrow="O ano romano", position="top", size=54), T(3450, 6500, "Faltam 10", position="top", color="primary", size=48), T(9600, 11550, "+1 mês", eyebrow="De vez em quando", size=54), T(12200, 15000, "Sacerdote e político", eyebrow="Busto romano", size=42), T(19350, 21050, "Ano esticado", position="top", size=42), T(23450, 24850, "Ano encolhido", position="top", color="primary", size=42), T(26700, 28500, "Bota mais!", size=46), T(28900, 32600, "Pontífice máximo", eyebrow="O cargo", size=46),
        T(34600, 37300, "Anos de guerra", size=44), T(38350, 40900, "3 meses de erro", color="primary", size=48), T(42900, 44700, "Colher o quê?", size=46), T(45200, 48650, "46 a.C.", eyebrow="César em moeda romana", size=54), T(52800, 55400, "Antes", position="top", size=40, eyebrow="355 + 23"), T(56300, 58300, "Mais dois meses", position="top", size=42), T(58500, 61300, "+90", position="top", color="primary", size=60),
        T(62250, 64500, "445 dias", size=70), T(64700, 67250, "Recorde da História", size=44), T(70700, 72600, "Ano bissexto", position="top", size=44), T(73900, 76700, "45 a.C.", eyebrow="Moeda de Júlio César", size=56), T(78950, 81450, "Cícero", eyebrow="Orador romano", size=52), T(81900, 84900, "Lira", eyebrow="Carta do céu, 1824", size=48), T(85600, 86800, "Por decreto!", color="accent", size=52), T(90300, 92000, "Idade Média", size=50)]
c.so += [S("vento", 0, durationMs=6500, volume=.6), S("clique", 10454), S("clique", 19750), S("impacto", 21250, volume=.6), S("impacto", 23350, volume=.7), S("impacto", 31386), S("passagem", 33100), S("passagem", 34300), S("impacto", 38897, volume=.6), S("passagem", 48800), S("impacto", 51800, volume=.6), S("clique", 53450), S("clique", 56450), S("subida", 60700, durationMs=1650), S("impacto", 62386),
         *[S("clique", 68450 + i * 550, volume=.6) for i in range(3)], S("clique", 70700), S("impacto", 75340, volume=.7), S("impacto", 85715), S("vento", 87100, durationMs=4800, volume=.7)]
c.salva()

# 5 ------------------------------------------------------------------ a estrada
c = Cap(5, D, dict(already=4, alreadyPaid=[1, 2]), "A estrada para o ano passado", 4)
c.foto("igreja", 7350, "igreja_noite", (.5, .55, 1.15), (.5, .5, 1.4))
c.pag("horas", 9650, "horas", [.3, -.3, 2.6], [0, 0, 2.1], [0, 0, 0])
c.foto("natal", 10950, "natividade_david", (.5, .6, 1.1), (.5, .62, 1.2))
c.foto("anjo", 14850, "anun_memling", (.4, .3, 1.05), (.55, .4, 1.25))
c.foto("pascoa", 18050, "ressurreicao", (.5, .1, 1.05), (.52, .12, 1.25))
c.globo("partida", 24650, gc((17800, 10, 44, 1.2, .1), (24900, 12.3, 45.3, .22, .45)), (30, 5), clouds=lv((A0, .15)), exposure=1.1, countries=["Italy"], pins=[dict(at=VENEZA, text="Veneza", atMs=23450, size=24)])
c.foto("veneza", 30500, "veneza", (.45, .5, 1.05), (.5, .42, 1.3), look="vivo")
c.globo("trecho1", 34000, gc((30200, 12.2, 45.0, .2, .4), (34300, 11.4, 44.0, .16, .4)), (30, 5), clouds=lv((A0, .05)), exposure=1.1, pins=[dict(at=VENEZA, text="Veneza", atMs=30400, size=20), dict(at=FLOR, text="Florença", atMs=32600, size=22)], routes=[dict(points=[VENEZA, [11.6, 44.6], FLOR], startMs=30600, endMs=32700, color=AMB)])
c.foto("florenca", 39700, "florenca", (.4, .5, 1.05), (.6, .4, 1.3), look="vivo")
c.maq("chegou", 42350, [-1.6, 1.6, 7.0], [.4, 1.6, 6.0], [.2, 1.0, 0], [*ESTRADA(), *PLACA("1244"), host("explorador", [-.45, .06, .45], (A0, "em_panico"), scale=.82, lit=.18)], dict(shape="box", size=[6, 3.4], color="#33402E"), dict(ambient=.45, beam=.2, focus=[.2, 1, 0], angle=.6), fov=31, blur=1.4)
c.globo("trecho2", 46350, gc((42000, 11.3, 43.9, .16, .4), (46600, 10.7, 43.75, .13, .4)), (30, 5), clouds=lv((A0, .05)), exposure=1.1, pins=[dict(at=FLOR, text="Florença", atMs=42500, size=20), dict(at=PISA, text="Pisa", atMs=44100, size=24, side="left")], routes=[dict(points=[FLOR, PISA], startMs=43000, endMs=44500, color=AMB)])
c.foto("pisa", 55650, "pisa", (.5, .55, 1.05), (.5, .25, 1.4), look="vivo")
c.globo("franca", 63850, gc((55300, 9, 44, .4, .3), (60000, 4, 47.3, .5, .25), (64100, 2.5, 48.6, .35, .3)), (30, 5), clouds=lv((A0, .1)), exposure=1.1, countries=["France"], pins=[dict(at=PISA, text="Pisa", atMs=55700, untilMs=59500, size=20), dict(at=PARIS, text="França", atMs=58800, size=24)], routes=[dict(points=[PISA, [7.5, 44.3], [4.8, 45.8], PARIS], startMs=56000, endMs=59200, color=AMB)])
PARADAS = [("VENEZA", "1245", 63600), ("FLORENÇA", "1244", 64000), ("PISA", "1246", 64400), ("FRANÇA", "1244", 64800)]
c.maq("paradas", 70500, [-3.0, 1.6, 7.0], [1.6, 1.6, 6.6], [0, .85, 0], [bloco([6.0, .03, 1.0], [0, .04, .7], "#7A6648"), *[o for i, (n, a, t) in enumerate(PARADAS) for o in (placa(n, [-2.1 + i * 1.4, 1.75, -.3], 1.2, .34, 56, VERDE, glow=.4, fromMs=t), placa(a, [-2.1 + i * 1.4, 1.18, -.3], 1.0, .5, 110, VERM if a == "1244" else "#0D1117", glow=.6, fromMs=t), cil(.04, 1.9, .05, [-2.1 + i * 1.4, .97, -.38], "#5A3E22", fromMs=t))],
      host("explorador", [0, 0, 0], (A0, "andando"), (69000, "segurando"), scale=.55, lit=.18, moves=[dict(atMs=65300, position=[-2.6, .06, .6]), dict(atMs=69000, position=[1.5, .06, .6])])], dict(shape="box", size=[6.6, 3], color="#33402E"), dict(ambient=.48, focus=[0, .8, 0], angle=.66), fov=32, blur=1.0)
c.pag("poole", 78650, "cal_junho", [.7, -.7, 2.8], [.2, .8, 2.3], [.1, -.4, 0], [.15, .5, 0], light="right")
c.foto("ate1750", 83250, "florenca2", (.45, .5, 1.05), (.5, .35, 1.3), look="vivo")
c.maq("divida", 90400, [2.4, 1.5, 6.8], [-.4, 1.6, 5.8], [0, 1.0, 0], [bloco([1.5, .75, .7], [0, .4, .1], MAD), placa("DEVO, NÃO NEGO", [0, .82, .15], 1.35, .42, 56, "#EDE3CB", color="#2A1E12", glow=.3), host("padrao", [-1.4, .02, .2], (A0, "segurando"), (87900, "em_panico"), scale=.8, lit=.18), host("jornalista", [1.4, .02, .2], (A0, "parado"), (86800, "apontando"), scale=.8, lit=.18, flip=True), placa("1244", [-1.4, 1.75, -.3], .8, .4, 96, VERM, glow=.6, fromMs=87950), placa("1246", [1.4, 1.75, -.3], .8, .4, 96, "#0D1117", glow=.6, fromMs=88500)],
      dict(radius=2.7, color="#3A2A1E"), dict(ambient=.45, key="#FFC98A", focus=[0, .9, 0]), fov=31, blur=1.4)
c.tx = [T(1300, 4000, "Data suspeita", size=46), T(5500, 7150, "O ano segue a fé", size=42), T(9750, 10800, "25 de dezembro", size=46), T(11300, 14650, "Anunciação", eyebrow="Hans Memling, século 15", size=48), T(15300, 17850, "Data que anda", eyebrow="Páscoa", size=48), T(20900, 24450, "Março de 1245", size=48), T(28150, 30300, "1245", eyebrow="Ano em Veneza", size=72),
        T(37350, 39550, "1244", eyebrow="Ano em Florença", color="primary", size=72), T(47400, 50000, "Mesma festa", eyebrow="Pisa", size=46), T(50500, 53050, "Outra contagem", size=46), T(53300, 55450, "1246", eyebrow="Ano em Pisa", color="accent", size=72), T(60150, 63650, "1244", eyebrow="Ano na corte da França", color="primary", size=72),
        T(67200, 70200, "O cavaleiro, igual", position="top", size=42), T(72700, 76000, "Reginald Poole", eyebrow="Imaginou a viagem em 1921", size=46), T(76750, 78450, "Regras de verdade", eyebrow="Calendário do século 13", size=42), T(81050, 83050, "Até 1750", size=56), T(85000, 86600, "Prazo: 1 ano", position="top", size=44)]
c.so += [S("impacto", 2481, volume=.6), S("passagem", 9600), S("passagem", 10900), S("passagem", 14800), S("vento", 18200, durationMs=6300, volume=.6), S("impacto", 28400), S("passagem", 30600), S("impacto", 37600), S("subida", 38200, durationMs=1700), S("impacto", 39950), S("passagem", 43000), S("impacto", 53500), S("passagem", 56000, durationMs=1900), S("impacto", 60300), *[S("clique", p[2] + 250, volume=.7) for p in PARADAS], S("clique", 77704), S("impacto", 81200, volume=.6), S("clique", 87950), S("clique", 88500)]
c.salva()

# 6 ------------------------------------------------------------------ o rei
c = Cap(6, D, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=20200)]), "O rei de catorze anos", 3)
LYON, VIENNE, SAMOA = [4.84, 45.76], [4.87, 45.52], [-171.8, -13.7]
c.globo("reino", 9300, gc((-300, 3, 47, .8, .1), (3300, 4.6, 46, .3, .35), (9600, 4.85, 45.65, .12, .4)), (30, 5), clouds=lv((A0, .08)), exposure=1.1, countries=["France"], pins=[dict(at=LYON, text="Lyon: Natal", atMs=3250, size=27), dict(at=VIENNE, text="Vienne: 25 de março", atMs=5950, size=27, side="left")])
c.foto("lyon", 13300, "lyon", (.45, .5, 1.05), (.55, .42, 1.25))
c.pag("ordem", 17050, "cal_frances", [.8, -.6, 3.0], [.1, .2, 2.5], [0, 0, 0], light="right")
c.foto("carlos", 21750, "carlos", (.5, .32, 1.1), (.5, .26, 1.5))
c.maq("mae", 26500, [-1.9, 1.5, 6.2], [1.0, 1.7, 5.4], [0, 1.0, 0], [bloco([2.0, .3, 1.5], [0, .17, 0], "#5A2B3A"), bloco([.8, 1.5, .12], [-.35, 1.05, -.45], "#8E2B2B"), bloco([.8, .4, .6], [-.35, .5, -.15], "#8E2B2B"), modelo("lp.blocky_b", [-.35, .7, -.1], .75), *coroa(-.35, 1.47, -.1, .62), modelo("lp.blocky_e", [.65, .32, -.25], 1.35, -.3), placa("REI", [-.35, .1, .8], .6, .3, 84, "#0D1117", glow=.5), placa("MÃE", [.7, .1, .8], .7, .3, 84, VERM, glow=.6, fromMs=24150)],
      dict(radius=2.4, color="#2B2540"), dict(ambient=.45, key="#FFD9A8", focus=[0, .9, 0]), fov=30, blur=1.3, reconstruction=True)
c.foto("janeiro", 32400, "jan_tapete", (.5, .55, 1.05), (.5, .45, 1.35), look="vivo")
c.foto("londres", 38900, "westminster", (.4, .5, 1.05), (.6, .5, 1.25))
c.maq("corte", 45400, [2.6, 1.6, 6.6], [-1.2, 1.5, 6.0], [0, .6, 0], [*fila(XS[:3], MES[:3], cor=VERM, untilMs=43100), *fila(XS[3:], MES[3:]), placa("1751", [.4, .95, -.2], 1.1, .5, 110, "#0D1117", glow=.6)], dict(shape="box", size=[5.8, 2.2], color=CHAO), dict(ambient=.45, focus=[0, .5, 0], angle=.62), fov=31, blur=1.0)
c.foto("brasil", 51050, "rio", (.45, .5, 1.05), (.55, .45, 1.28))
c.globo("samoa", 60100, gc((50800, 170, -15, 2.4, 0), (55000, 184, -15, 1.3, .1), (60400, 172, -20, 1.7, .05)), (-170, -23), clouds=lv((A0, .2)), exposure=1.2, countries=["Australia"], pins=[dict(at=SAMOA, text="Samoa", atMs=54600, size=24), dict(at=[147, -30], text="Austrália", atMs=57600, size=22, side="left")])
c.maq("sexta", 68300, [-2.0, 1.5, 6.6], [1.4, 1.6, 5.8], [.1, .95, 0], [bloco([4.6, .3, .9], [.4, .17, -.2], MAD), placa("QUI 29", [-.95, .4, -.1], 1.1, .75, 84, AZ, glow=.4), placa("SEX 30", [.4, .4, -.1], 1.1, .75, 84, VERM, glow=.5, untilMs=63300), placa("SÁB 31", [1.75, .4, -.1], 1.1, .75, 84, AZ, glow=.4, fromMs=63900), host("padrao", [-2.0, .02, .5], (A0, "parado"), (63900, "em_panico"), (66800, "apontando"), scale=.76, lit=.18), modelo("lp.tree_palm", [2.6, .02, -.7], 2.0)],
      dict(shape="box", size=[6.2, 3], color="#C9B28A"), dict(ambient=.5, focus=[0, .8, 0], angle=.62), fov=34, blur=1.2)
c.foto("r_senado", 73050, "senador", (.5, .25, 1.05), (.5, .22, 1.3), look="contraste")
c.foto("r_cesar", 77250, "cesar", (.5, .22, 1.15), (.5, .19, 1.45), look="contraste")
c.foto("r_carlos", 81750, "carlos", (.5, .32, 1.05), (.5, .28, 1.3))
c.globo("ceu_fim", 84050, gc((81500, -45, -12, 2.6, 0), (84300, -52, -12, 2.2, 0)), (110, -23), clouds=lv((A0, .2)), exposure=1.3)
c.foto("festa", 90300, "fogos2", (.5, .5, 1.05), (.6, .4, 1.25), look="vivo")
c.maq("fim", 95600, [-1.6, 2.2, 6.6], [.6, 2.0, 6.0], [0, .4, 0], [*ALDEIA(), *muralha(22, 1.85, 0, 0, falta=(13, 14, 15, 16)), luz([0, .9, .2], "#FFB35C", 4, 3)], dict(radius=2.8, color="#4A3D2C"), dict(ambient=.32, key="#FF9A5A", focus=[0, .4, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.tx = [T(700, 3000, "1564", eyebrow="França", size=60), T(7000, 9100, "35 km de distância", size=42), T(9400, 13000, "Agosto de 1564", eyebrow="Lyon, em foto de 1890", size=44), T(13400, 16850, "Uma data só", eyebrow="Calendário francês, 1816", size=46), T(17950, 19850, "Carlos IX", eyebrow="Retrato de François Clouet", size=48), T(20050, 21600, "14 anos", color="secondary", size=66), T(24550, 26300, "Catarina de Médici", position="top", size=44), T(28700, 32200, "Janeiro", eyebrow="Tapeçaria dos meses", size=48),
        T(33550, 38700, "1752", eyebrow="Londres, século 18", size=60), T(43000, 45200, "282 dias", position="top", color="primary", size=58), T(46300, 50800, "Festa nacional", eyebrow="Brasil, 14 de janeiro de 1890", size=48), T(53500, 57200, "2011", size=60), T(66000, 68100, "Um dia a menos", position="top", size=44),
        T(69900, 72850, "O Senado", eyebrow="153 a.C. · a pressa", size=50), T(73850, 77050, "Júlio César", eyebrow="45 a.C. · a reforma", size=50), T(78500, 81550, "Carlos IX", eyebrow="1564 · a volta", size=50), T(90700, 93900, "O muro de Segeda", eyebrow="Inacabado", size=46)]
c.so += [S("clique", 3363), S("clique", 6068), S("passagem", 9200), S("impacto", 17909, volume=.7), S("subida", 18500, durationMs=1600), S("impacto", 20200), S("clique", 24215), S("impacto", 33738, volume=.7), S("impacto", 43150), S("passagem", 45400), S("passagem", 51000, durationMs=1900), S("impacto", 63300), S("impacto", 66829, volume=.6), S("toque", 71420), S("toque", 73977), S("toque", 78556), S("vento", 81800, durationMs=2300, volume=.6), S("impacto", 84400, volume=.7), S("subida", 90400, durationMs=2000, volume=.5)]
c.salva()
print("6 storyboards")
