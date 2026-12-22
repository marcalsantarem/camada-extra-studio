#!/usr/bin/env python3
"""Monta os storyboards documentais de el-nino-2026-c01..c06 (python3 episodes/el-nino-2026/build_storyboards.py)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RED, CY, AMB = "#FF5A50", "#7FE3F2", "#FFC46B"
PAITA, SECHURA, JAC, CE = [-81.11, -5.09], [-80.6, -5.9], [118, -3], [-39.3, -5.2]
CRED = json.loads((ROOT / "episodes/el-nino-2026/creditos.json").read_text())


def lv(*k): return [dict(atMs=a, value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=a, endMs=b, text=t, **k)
def S(i, a, **k): return dict(id=i, atMs=a, **k)
def cam(a, b, p, q, t, u=None): return [dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=b + 300, position=q, target=u or t)]
def gc(*k): return [dict(atMs=max(0, a), lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in k]


class Cap:
    def __init__(s, n, delay, dur, layers):
        s.n, s.d, s.dur, s.layers = n, delay, dur, layers
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/el-nino-2026-c0{n}/"
    def add(s, i, b, tipo, **k):
        a = s.sc[-1]["endMs"] if s.sc else 0
        s.sc.append(dict(id=i, sceneType=tipo, startMs=a, endMs=b, **k)); return a
    def img(s, f):
        s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def foto(s, i, b, f, de=(.5, .5, 1.06), ate=(.5, .5, 1.18), **k):
        c = CRED[f]; k = {**k, "from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])}
        s.add(i, b, "photo", image=s.img(f), credit=c, **k)
    def globo(s, i, b, camera, sol, **k):
        s.add(i, b, "globe", camera=camera, sun=[dict(atMs=x[2] if len(x) > 2 else 0, lon=x[0], lat=x[1]) for x in (sol if isinstance(sol, list) else [sol])], **k)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **k):
        a = s.sc[-1]["endMs"] if s.sc else 0
        s.add(i, b, "maquette", camera=cam(a, b, p, q, t, u), objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **k)
    def salva(s, titulo):
        out = ROOT / s.p
        sb = dict(slug=f"el-nino-2026-c0{s.n}", title=titulo, formato="documental", badge="CIENCIA", arco="investigacao", durationMs=s.dur,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=s.layers, scenes=s.sc, texts=s.tx, sounds=s.so)
        (out / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1) + "\n")
        (out / "broll/manifest.json").write_text(json.dumps({f + ".jpg": dict(c, file=f"{s.p}broll/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for f in s.usadas:
            src = ROOT / "episodes/el-nino-2026/imagens" / f"{f}.jpg"
            if src.exists(): (out / "broll" / f"{f}.jpg").write_bytes(src.read_bytes())
            for suf in ("_fg.webp", "_bg.jpg"):
                x = src.with_name(f + suf)
                if x.exists(): (out / "broll" / x.name).write_bytes(x.read_bytes())


def desloca(c, de, d):
    def f(x):
        if isinstance(x, dict): return {k: (v + d if k in ("atMs", "startMs", "endMs", "untilMs") and v >= de else [y + d for y in v] if k == "lightAt" else f(v)) for k, v in x.items()}
        return [f(y) for y in x] if isinstance(x, list) else x
    c.sc, c.tx, c.so, c.layers, c.dur = f(c.sc), f(c.tx), f(c.so), f(c.layers), c.dur + d


def host(v, pos, *poses, **k): return dict(type="host", variant=v, position=pos, poses=[dict(atMs=a, pose=p) for a, p in poses], **k)
def bloco(size, pos, cor, **k): return dict(type="block", size=size, position=pos, color=cor, **k)
def modelo(m, pos, h, r=0, **k): return dict(type="model", model=m, position=pos, height=h, rotationY=r, **k)


def banheira(agua_quente, forca, extra=()):
    """o Pacífico numa banheira: Ásia à esquerda, América à direita, ventilador na ponta da América"""
    louca = "#E7E2D8"
    return [bloco([5.2, .9, 1.7], [0, .47, 0], "#1E5C8A"), bloco([5.5, 1.05, .1], [0, .53, -.9], louca), bloco([5.5, .5, .1], [0, .25, .9], louca),
            bloco([.12, 1.05, 1.8], [-2.72, .53, 0], louca), bloco([.12, 1.05, 1.8], [2.72, .53, 0], louca),
            dict(type="block", size=[2.3, .16, 1.62], position=[0, .95, 0], color="#E8622C", moves=[dict(atMs=a, position=[x, .95, 0]) for a, x in agua_quente]),
            dict(type="fan", position=[3.55, .02, -.1], rotationY=3.1416, scale=1.05, power=forca),
            dict(type="panel", text="ÁSIA", width=1.0, height=.36, px=54, background="#0D1117", position=[-2.1, 1.12, -.9], glow=.4),
            dict(type="panel", text="AMÉRICA", width=1.3, height=.36, px=54, background="#0D1117", position=[1.9, 1.12, -.9], glow=.4), *extra]


BB = dict(shape="box", size=[9.2, 4.2], color="#2A313B")

def luz(*k, **x): return dict(level=lv(*k), **x)
def tomate(pos, r, **k):  # tomate: esfera vermelha + folhas
    x, y, z = pos
    return [dict(type="block", shape="sphere", size=[r, 0, 0], color="#D7352B", position=[x, y + r, z], **k), dict(type="block", shape="cylinder", size=[.03 * r / .5, .28 * r / .5, .05 * r / .5], color="#3E7A35", position=[x, y + 2 * r + .1 * r, z], **k),
            *[dict(type="block", size=[.5 * r, .05 * r, .16 * r], color="#4C9142", position=[x, y + 1.98 * r, z], rotationY=a, **k) for a in (0, 1.05, 2.1)]]
CASAS = ["lp.building_a", "lp.building_b", "lp.building_e", "lp.building_g"]
def lago(t0, passo, n=7, r0=.45, dr=.42):  # respingo e ondas: discos concêntricos que aparecem do centro para fora
    o = [bloco([3.55, .1, 3.55], [0, .06, 0], "#15496B", shape="cylinder")]
    for i in range(n):
        r = r0 + i * dr; y = .1 + (n - i) * .006
        o += [bloco([r, .03, r], [0, y, 0], "#BFE6F5", shape="cylinder", fromMs=t0 + i * passo), bloco([r - .07, .032, r - .07], [0, y + .0015, 0], "#15496B", shape="cylinder", fromMs=t0 + i * passo)]
    return o
def torneira(abre, ate, alto):  # torneira gigante em cima da cidade; abre = ms em que a água cai
    metal = "#AEB6C2"
    return [bloco([.16, 1.9, .16], [-2.35, 2.2, -.2], metal, shape="cylinder"), bloco([2.4, .3, .3], [-1.2, 3.1, -.2], metal), bloco([.2, .5, .2], [0, 2.95, -.2], metal, shape="cylinder"), bloco([.07, .35, .07], [-.75, 3.4, -.2], metal, shape="cylinder"), bloco([.8, .1, .16], [-.75, 3.6, -.2], "#C2382E"),
            *([bloco([.15, 2.7, .2], [0, 1.4, -.2], "#5DB4E0", shape="cylinder", fromMs=abre), dict(type="block", size=[5.0, .9, 3.0], color="#2B7DB0", moves=[dict(atMs=0, position=[0, -.45, 0]), dict(atMs=abre, position=[0, -.45, 0]), dict(atMs=ate, position=[0, -.45 + alto, 0])])] if abre else [])]
TUPA, LAJ, CAX, AMP, SBO = [-53.84, -29.08], [-51.96, -29.47], [-51.18, -29.17], [-53.47, -25.92], [-56.0, -28.66]
SP, POC, BPI, MAN = [-46.63, -23.55], [-46.56, -21.79], [-43.83, -22.47], [-60.02, -3.1]

D = 1900
# 1 ------------------------------------------------------------------ gancho
c = Cap(1, 0, 46900, dict(lightAt=[19000, 22200, 25380, 28380]))
c.globo("chega", 7300, gc((0, -57, -22, 1.35, .05), (7600, -53.84, -29.05, .3, .42)), (120, 5), clouds=lv((0, .55)), exposure=1.25, countries=["Brazil"], pins=[dict(at=TUPA, text="Tupanciretã", atMs=4250, size=20)])
RUA = [("lp.building_a", -2.0, -.9), ("lp.building_b", -1.0, -1.1), ("lp.building_g", .1, -1.0), ("lp.building_e", 1.2, -1.1), ("lp.building_a", 2.1, -.7), ("lp.building_b", -1.6, .7), ("lp.building_g", -.4, .8), ("lp.building_a", .9, .75), ("lp.building_b", 1.9, .7)]
TETO = [dict(type="block", size=[.8, .05, .6], color=cor, tilt=lv((t, 0), (t + 1900, g)), moves=[dict(atMs=0, position=[x, 1.0, z]), dict(atMs=t, position=[x, 1.0, z]), dict(atMs=t + 900, position=[x + 1.4, 2.2, z + .4]), dict(atMs=t + 2300, position=[x + 6, 2.9, z + 1.2])]) for x, z, t, cor, g in
        [(-2.0, -.9, 8300, "#A34A32", 5), (-1.0, -1.1, 8900, "#8C5A3C", 7), (.1, -1.0, 9100, "#A34A32", 6), (1.2, -1.1, 9500, "#7D3B2A", 8), (-1.6, .7, 8700, "#8C5A3C", 6), (-.4, .8, 9300, "#A34A32", 7), (.9, .75, 9800, "#7D3B2A", 5)]]
c.maq("vento", 14850, [-3.6, 1.9, 7.4], [2.6, 2.6, 7.0], [.1, .6, 0], [*[modelo(m, [x, .02, z], .95, .2 * i) for i, (m, x, z) in enumerate(RUA)], *TETO, modelo("lp.tree_oak", [-2.7, .02, .1], 1.1), modelo("lp.tree_oak", [2.8, .02, .1], 1.0)],
      dict(shape="box", size=[6.8, 3.8], color="#27331F"), dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", ambient=1.4, angle=.7, focus=[0, .4, 0], level=lv((7000, .55), (8200, .55), (8300, 2.2), (8420, .5), (9700, .5), (9780, 2.4), (9950, .6), (12500, .9))), fov=33, blur=1.3, reconstruction=True)
c.foto("prefeito", 18850, "am1", (.5, .5, 1.05), (.55, .48, 1.2))
c.foto("q_mar", 21950, "underway", (.55, .5, 1.1), (.72, .52, 1.5))
c.foto("q_agua", 23650, "ca1", (.5, .5, 1.06), (.5, .5, 1.14))
c.foto("q_seca", 25150, "seca1", (.5, .6, 1.06), (.5, .55, 1.14))
c.maq("q_tomate", 28100, [-1.0, 1.4, 6.6], [.6, 1.5, 6.0], [0, .85, 0], [bloco([.95, .5, 1.05], [0, .27, 0], "#39424E", shape="cylinder"), *tomate([0, .5, 0], .52)], dict(radius=2.0, color="#242A33"), dict(ambient=.35, beam=.22, focus=[0, .9, 0]), fov=28, blur=1.5)
c.maq("promessa", 33050, [1.6, 1.5, 8], [.4, 1.7, 6.8], [1.1, 1.2, 0],
      [bloco([1.3, 1.5, .1], [-1.15, 1.25, -.5], "#E9E4DA"), bloco([1.3, .32, .12], [-1.15, 1.85, -.48], "#B3261E"), dict(type="panel", text="AUGE", width=1.0, height=.5, px=88, background="#E9E4DA", color="#B3261E", position=[-1.15, .78, -.4], glow=.25), host("cientista", [.45, .02, .5], (0, "parado"), (31000, "apontando"), scale=.86, lit=.1)],
      dict(radius=2.2, color="#242A33"), dict(level=lv((28000, .02), (28800, 1)), ambient=.26, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.globo("ele", 39600, gc((32700, -185, 4, 1.9, .1), (39900, -98, -3, 1.5, .1)), (-150, 0), clouds=lv((0, .45)), exposure=1.15, routes=[dict(points=[[150, 0], [-170, 1], [-130, 0], [-84, -3]], startMs=33400, endMs=38500, color=RED)])
c.foto("recorde", 46900, "underway", (.6, .5, 1.03), (.7, .52, 1.32), look="vivo")
c.tx = [T(300, 3950, "20 de novembro de 2026", eyebrow="3 e pouco da manhã", size=40), T(4200, 7100, "Interior do RS", size=42), T(10700, 14550, "8.600 casas", eyebrow="Quase todas danificadas", size=54),
        T(14950, 16950, "O prefeito", eyebrow="Foto: RS, 2024", size=42), T(17150, 18700, "“A cidade acabou”", eyebrow="Foto: RS, 2024", size=50), T(18850, 21750, "Por que um mar tão longe mexe aqui?", position="top", size=36), T(22050, 24950, "Por que afoga um e seca o outro?", position="top", size=36), T(25230, 27950, "E o que o tomate tem a ver?", position="top", size=36),
        T(29250, 32750, "Não é o pior dia", eyebrow="O dia do auge", eyebrowColor="accent", position="free", x=760, y=230, size=42), T(33200, 35200, "El Niño", eyebrow="O nome dele", size=60), T(37600, 43900, "O mais intenso desde 1950", eyebrow="Organização Meteorológica Mundial", size=44), T(44120, 46600, "No auge agora", color="primary", size=50)]
c.so = [S("impacto", 0), S("vento", 6900, durationMs=7500, volume=1.1), S("impacto", 8300), S("impacto", 9780, volume=.8), S("impacto", 17200, volume=.7), S("toque", 19000), S("toque", 22200), S("toque", 25380), S("subida", 26500, durationMs=1800), S("impacto", 28380), S("passagem", 32700), S("impacto", 33300, volume=.7), S("impacto", 40100, volume=.7), S("impacto", 44150)]
c.salva("Três palavras do prefeito")

# 2 ------------------------------------------------------------------ o que é, como se forma
c = Cap(2, D, 96300, dict(already=4, pay=[dict(layer=1, atMs=87700)]))
c.add("cartela", 2100, "title_card", layer=1, title="Mar quente no lugar errado")
c.globo("faixa", 11900, gc((1800, -190, 14, 2.3, .05), (12200, -132, -2, 1.45, .12)), (-150, 5), clouds=lv((0, .35)), exposure=1.15, routes=[dict(points=[[-179, 0], [-160, 0], [-140, 0], [-120, 0], [-95, -1], [-82, -3]], startMs=5000, endMs=9000, color=RED)], pins=[dict(at=[-150, 0], text="Linha do Equador", atMs=8500, size=18)])
c.foto("pescadores", 16250, "reed", (.35, .5, 1.08), (.45, .5, 1.24))
c.foto("porto", 20500, "paita", (.5, .5, 1.05), (.45, .5, 1.2), look="sepia")
c.foto("batismo", 25700, "totora", (.5, .5, 1.0), (.5, .5, 1.12), look="sepia", layout="card")
c.maq("normal", 37900, [3.6, 2.7, 8.6], [-.9, 2.9, 8.0], [.4, .9, 0], banheira([(0, .6), (34700, .6), (37300, -1.45)], lv((0, 0), (30200, 0), (31400, 1))), BB, dict(ambient=.5, focus=[0, .6, 0], angle=.62), fov=34, blur=1.4, focusAt=[0, .9, .3])
c.maq("fraco", 47950, [-2.6, 2.6, 8.4], [2.6, 2.4, 7.6], [.2, .95, 0], banheira([(0, -1.45), (42000, -1.45), (47200, 1.45)], lv((37000, 1), (40000, 1), (41500, .05))), BB, dict(ambient=.5, focus=[0, .6, 0], angle=.62, level=lv((37000, .95), (41000, .7), (47000, 1))), fov=33, blur=1.4, focusAt=[0, .9, .3])
c.maq("laco", 54250, [4.6, 1.6, 5.4], [2.4, 1.9, 5.2], [1.9, 1.15, 0], banheira([(0, 1.4)], lv((47500, .5), (53800, .04))), BB, dict(ambient=.4, key="#FFB077", focus=[1.6, .8, 0], level=lv((47500, .9), (54000, .55))), fov=32, blur=1.8, focusAt=[2.4, 1.1, .3])
c.foto("graus", 61000, "underway", (.62, .5, 1.04), (.8, .52, 1.6), look="vivo")
FOGO = [dict(type="light", position=[x, .35, .5], color="#FF7A35", intensity=6, distance=3) for x in (-1.2, -.3)]
c.maq("panela", 67500, [-1.8, 2.7, 7.6], [1.2, 2.4, 6.9], [.15, 1.0, 0],
      [modelo("lp.campfire", [-.75, .02, 0], .5), bloco([1.35, .95, 1.2], [-.75, 1.05, 0], "#4A5362", shape="cylinder"), bloco([1.27, .05, 1.27], [-.75, 1.51, 0], "#E8622C", shape="cylinder"), bloco([.8, .1, .16], [-2.4, 1.3, 0], "#4A5362"), bloco([.5, .1, .16], [.75, 1.3, 0], "#4A5362"), *FOGO,
       host("padrao", [1.75, .02, .5], (0, "parado"), (64900, "em_panico"), scale=.8, lit=.18, flip=True)], dict(radius=2.9, color="#2A313B"), dict(ambient=.4, focus=[-.3, 1, 0]), fov=32, blur=1.4)
c.globo("ceu", 73300, gc((67200, -128, -2, 1.7, .1), (73600, -80, -24, 1.35, .2)), (-85, 0), clouds=lv((67200, .3), (73000, .7)), exposure=1.15, routes=[dict(points=[[-125, 0], [-118, -10], [-108, -20], [-98, -26]], startMs=69000, endMs=72800, color=AMB)])
JATO = [[-105, -25], [-90, -29], [-75, -28], [-60, -28], [-45, -31], [-30, -34]]
c.globo("jato", 80500, gc((73000, -76, -26, 1.25, .2), (80800, -58, -28, .85, .25)), (-70, 0), clouds=lv((0, .3)), exposure=1.15, countries=["Brazil"], routes=[dict(points=JATO, startMs=73600, endMs=77000, color=CY)], pins=[dict(at=[-72, -28], text="Jato subtropical", atMs=76100, size=20, color=CY)])
c.globo("empaca", 87450, gc((80200, -58, -23, 1.15, .1), (87700, -56, -21, 1.0, .1)), (-60, 0), clouds=lv((80000, .3), (86500, .75)), exposure=1.15, countries=["Brazil"], brazilDetail=True,
        routes=[dict(points=JATO, startMs=0, endMs=1, color=CY), dict(points=[[-66, -44], [-61, -38], [-56, -32.5]], startMs=80700, endMs=82600, color="#7FA8FF"), dict(points=[[-62, -5], [-61, -13], [-57, -20], [-53, -28]], startMs=83700, endMs=86700, color=AMB)],
        pins=[dict(at=[-56, -32.5], text="Frente fria", atMs=81900, size=19), dict(at=[-62, -5], text="Umidade", atMs=84200, size=19)])
c.foto("quintal", 92300, "ca2", (.5, .5, 1.04), (.55, .62, 1.3))
c.foto("falta", 96300, "seca1", (.5, .5, 1.04), (.6, .6, 1.2))
c.tx = [T(5000, 11650, "Mar quente no lugar errado", eyebrow="El Niño", size=42), T(12250, 14900, "Pescadores do Peru", eyebrow="Quem deu o nome", size=42), T(18850, 20300, "O peixe sumia", size=46), T(23500, 25500, "El Niño", eyebrow="O menino", size=60),
        T(27700, 31400, "O Pacífico", eyebrow="Uma banheira gigante", size=44), T(33400, 37650, "O vento empurra o mar quente", size=40), T(40050, 41900, "O vento enfraquece", color="primary", size=46), T(42100, 47700, "A água quente volta", size=44), T(52600, 54050, "Um alimenta o outro", size=42),
        T(54500, 57400, "+0,5 °C", eyebrow="Já é El Niño · mapa de junho de 2026", size=56), T(57600, 60850, "+{n} °C", eyebrow="Medido em novembro de 2026", size=56, color="primary", counter={"from": .5, "to": 3.2, "startMs": 57700, "endMs": 59600, "decimals": 1}),
        T(64650, 67300, "5 mil km de mar", eyebrow="O tamanho da panela", size=48), T(69000, 73000, "Muda o vento lá no alto", size=42), T(77950, 80300, "Fica mais forte", eyebrow="Com El Niño", size=46), T(82350, 86900, "As frentes frias empacam", position="free", x=64, y=585, color="primary", size=38), T(87600, 91600, "Do Pacífico até aqui", eyebrow="Aeroporto de Porto Alegre, 2024", size=48), T(94400, 96000, "Falta em outro lugar", size=44)]
c.so = [S("toque", 250), S("passagem", 1800), S("impacto", 5000, volume=.7), S("passagem", 11600), S("impacto", 23600, volume=.6), S("vento", 30200, durationMs=7600), S("subida", 45200, durationMs=1800), S("impacto", 47200, volume=.7), S("vento", 48000, durationMs=5500, volume=.7), S("impacto", 59600), S("clique", 61800), S("vento", 67600, durationMs=5500), S("passagem", 73200), S("impacto", 82400, volume=.8), S("subida", 85900, durationMs=1700), S("impacto", 87700), S("passagem", 92200)]
c.salva("Mar quente no lugar errado")

# 3 ------------------------------------------------------------------ a volta ao mundo
c = Cap(3, D, 80900, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=45550)]))
c.add("cartela", 2100, "title_card", layer=2, title="Metade afoga, metade seca")
c.globo("gira", 5250, gc((1800, -130, 5, 2.8, 0), (5500, -85, -15, 1.9, .05)), (-110, 0), clouds=lv((0, .5)))
c.foto("atacama", 12500, "bloomL", (.5, .5, 1.05), (.5, .5, 1.22))
c.foto("manchas", 14600, "bloom", (.63, .6, 1.5), (.62, .68, 2.3), look="vivo")
c.foto("flores", 16250, "flor10", (.5, .5, 1.04), (.5, .5, 1.14), look="vivo")
c.globo("equador", 20250, gc((15900, -72, -20, .9, .15), (20500, -79.5, -2, .4, .4)), (-80, 0), clouds=lv((0, .55)), countries=["Ecuador"], pins=[dict(at=[-79.5, -1.8], text="Equador", atMs=18200, size=20)])
c.foto("eq_agua", 24700, "equ", (.5, .5, 1.04), (.5, .5, 1.16))
c.foto("peru", 29700, "fen98", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
c.globo("papua", 39550, gc((29400, 238, -3, 1.6, .05), (35000, 150, -6, 1.1, .15), (39900, 144, -6.3, .6, .3)), [(240, 0, 29400), (150, 0, 35000)], clouds=lv((29000, .4), (34000, .12)), exposure=1.2, countries=["Papua New Guinea"], pins=[dict(at=[143.5, -6.2], text="Papua-Nova Guiné", atMs=32600, size=20)])
SOBE = lv((0, 0), (41200, 0), (43300, -.2), (48600, -.17))
c.maq("gangorra", 48550, [-3.0, 1.9, 8.2], [1.6, 2.3, 7.4], [.1, 1.05, 0],
      [bloco([.02, .95, .55], [0, .49, 0], "#8E2B2B", shape="cylinder"), dict(type="block", size=[5, .1, .8], position=[0, 1.02, 0], color="#D8CDB8", tilt=SOBE),
       *[dict(type="block", shape="sphere", size=[r, 0, 0], color="#8FA6BD", moves=[dict(atMs=0, position=[-1.6 + dx, 2.7 + dy, 0]), dict(atMs=41300, position=[-1.6 + dx, 2.7 + dy, 0]), dict(atMs=43800, position=[1.9 + dx, 2.3 + dy, 0])]) for dx, dy, r in [(0, 0, .36), (.38, -.04, .28), (-.38, -.05, .26), (.1, .2, .28)]],
       dict(type="panel", text="ÁSIA", width=1, height=.36, px=54, background="#6E4A22", position=[-2.05, .02, 1.05], glow=.4), dict(type="panel", text="AMÉRICA", width=1.3, height=.36, px=54, background="#1E5C8A", position=[2.05, .02, 1.05], glow=.4),
       host("explorador", [.05, .02, -1.15], (0, "parado"), (41600, "apontando"), (45000, "parado"), scale=1.0, lit=.16)],
      dict(shape="box", size=[7.4, 3.8], color="#2A313B"), dict(ambient=.45, focus=[0, .9, 0], angle=.62), fov=33, blur=1.4, focusAt=[0, 1, .2])
c.globo("africa", 54700, gc((48200, 10, 4, 1.7, .05), (55000, 36, 2, .85, .15)), (30, 5), clouds=lv((0, .45)), exposure=1.15, countries=["Somalia", "Ethiopia", "Kenya", "Uganda", "S. Sudan", "Rwanda", "Burundi", "Tanzania"])
c.foto("maldivas", 57300, "PIA21166", (.5, .45, 1.0), (.5, .5, 1.12), layout="card")
c.foto("ciclone", 60250, "iss074e0573450", (.45, .5, 1.06), (.55, .45, 1.2))
c.foto("calor", 65050, "iss074e0556690", (.5, .55, 1.04), (.5, .5, 1.25), look="vivo")
c.globo("fome", 71150, gc((64700, 40, 5, 2.4, 0), (71500, 95, 10, 2.1, .05)), [(160, 0, 64700), (190, 0, 71000)], clouds=lv((0, .3)), exposure=1.2)
c.globo("nosso", 80900, gc((70800, -50, 0, 1.9, 0), (81200, -54, -14, 1.2, .06)), (-60, -10), clouds=lv((0, .25)), countries=["Brazil"], brazilDetail=True, pins=[dict(at=[-53.5, -28.5], text="Sobra água", atMs=75500, size=24, color=CY), dict(at=[-60, -4], text="Falta água", atMs=77400, size=24, color=AMB)])
c.tx = [T(2300, 5050, "Onde abre, onde fecha", size=42), T(5600, 8900, "O deserto mais seco", size=44), T(9100, 12300, "Atacama", eyebrow="24 de outubro de 2026 · do espaço", size=48), T(12500, 14100, "São flores", size=54), T(14650, 16050, "Choveu aqui", eyebrow="Atacama, outra florada", size=46),
        T(20350, 24500, "Mais de 60 mortos", eyebrow="Equador, 2026 · foto dos anos 1980", size=46), T(26800, 29500, "150 mil casos de dengue", eyebrow="Peru, 2026 · foto de 1998", size=42), T(36000, 39350, "{n} milhão precisa de comida", eyebrow="Fontes de água secando", size=44, counter={"from": 0, "to": 1.2, "startMs": 36100, "endMs": 37800, "decimals": 1}),
        T(41200, 44900, "O calor arrasta as nuvens", size=42), T(45550, 48250, "Afoga um, seca o vizinho", color="secondary", size=42), T(51400, 54450, "8 países com enchentes", eyebrow="Leste da África", size=46), T(54900, 57100, "Maldivas", size=50), T(57350, 60050, "1º em quase 150 anos", eyebrow="Maldivas · imagem ilustrativa", size=46),
        T(62100, 64850, "O mês mais quente", eyebrow="Novembro de 2026 · recorde global", color="primary", size=46), T(67100, 70900, "+{n} milhões", eyebrow="De pessoas com fome aguda · ONU", size=54, counter={"from": 0, "to": 49, "startMs": 67100, "endMs": 68900}), T(79300, 80700, "É o nosso", size=54)]
c.so = [S("toque", 250), S("passagem", 1800), S("impacto", 5300, volume=.6), S("impacto", 14700, volume=.6), S("passagem", 16000), S("vento", 16300, durationMs=8000), S("impacto", 20400, volume=.7), S("passagem", 29400, durationMs=1900), S("impacto", 36000, volume=.6), S("subida", 43700, durationMs=1700), S("impacto", 45550), S("passagem", 48300), S("vento", 54700, durationMs=5400), S("impacto", 62100, volume=.8), S("impacto", 67100, volume=.7), S("toque", 75500), S("toque", 77400), S("impacto", 79400)]
c.salva("Metade afoga, metade seca")

# 4 ------------------------------------------------------------------ o Sul
c = Cap(4, D, 93900, dict(already=4, alreadyPaid=[1, 2]))
c.add("cartela", 2100, "title_card", layer=3, title="Abriram a torneira no Sul")
VILA = [modelo(m, [x, .02, z], h, r) for m, x, z, h, r in [("lp.building_a", -1.9, -.9, .8, .2), ("lp.building_b", -.9, -1.0, .75, 0), ("lp.building_g", 1.0, -1.0, .8, .1), ("lp.building_e", 1.9, -.7, 1.1, .3), ("lp.building_b", -1.7, .6, .7, -.2), ("lp.building_a", 1.6, .6, .75, .4), ("lp.tree_oak", -.8, .7, .7, 0), ("lp.tree_oak", 2.4, .2, .8, 0), ("lp.sedan", .7, .9, .3, 1.2)]]
CHAO = dict(shape="box", size=[5.4, 3.3], color="#2F4027")
c.maq("torneira", 5700, [-3.4, 2.5, 8.4], [-1.6, 2.6, 8.0], [-.2, 1.5, 0], [*VILA, *torneira(0, 0, 0)], CHAO, dict(ambient=.45, focus=[0, .8, 0], angle=.66), fov=34, blur=1.3, focusAt=[0, 1, 0])
c.foto("ceu", 11750, "iss072e617674", (.55, .55, 1.12), (.65, .5, 1.3))
c.maq("abriu", 16950, [-1.8, 2.7, 8.2], [1.4, 2.4, 7.2], [-.1, 1.45, 0], [*VILA, *torneira(15450, 17300, .62)], CHAO, dict(ambient=.45, focus=[0, .8, 0], angle=.66, level=lv((11500, .9), (15300, .55), (15600, 1))), fov=34, blur=1.3, focusAt=[0, 1, 0])
c.globo("taquari", 21050, gc((16600, -53, -25, .8, .1), (21300, -51.96, -29.4, .22, .5)), (-45, 0), clouds=lv((0, .5)), countries=["Brazil"], pins=[dict(at=LAJ, text="Lajeado", atMs=18700, size=20)])
c.foto("lajeado", 26750, "am2", (.5, .5, 1.04), (.45, .42, 1.2))
c.foto("raio", 33050, "iss073e0111251", (.6, .5, 1.1), (.68, .52, 1.6))
c.foto("pelotas", 36950, "pel1", (.4, .5, 1.05), (.35, .5, 1.25), look="vivo")
c.globo("novembro", 43300, gc((36600, -53, -26, .7, .15), (40400, -53.8, -29, .34, .4), (43000, -53.6, -27.6, .42, .3), (43600, -53.6, -27.2, .42, .3)), (-45, 0), clouds=lv((0, .4)), countries=["Brazil"], pins=[dict(at=TUPA, text="Tupanciretã", atMs=39600, size=20)])
c.globo("ampere", 50450, gc((42900, -53.6, -26.4, .42, .3), (46500, -53.5, -25.9, .24, .45), (50700, -53.4, -25.8, .2, .48)), (-45, 0), clouds=lv((0, .4)), countries=["Brazil"], pins=[dict(at=AMP, text="Ampére", atMs=47000, size=20), dict(at=[-53.47, -25.75], text="Santa Izabel do Oeste", atMs=48400, size=18, side="left")])
c.foto("parana", 55250, "am3", (.5, .5, 1.04), (.6, .55, 1.2))
c.foto("uruguai", 63550, "iss074e0046046", (.45, .5, 1.05), (.4, .55, 1.3), look="contraste")
c.foto("soma", 70550, "rm1", (.35, .7, 1.25), (.55, .55, 1.08), look="contraste")
c.maq("culpa", 78450, [1.7, 1.5, 7.8], [.5, 1.7, 6.7], [1.0, 1.2, 0], [bloco([1.5, 1.0, .1], [-1.15, 1.3, -.5], "#0E131B"), dict(type="panel", text="CULPADO?", width=1.5, height=.6, px=70, background="#8E2B2B", position=[-1.15, 1.0, -.42], glow=.35), host("detetive", [.45, .02, .5], (0, "parado"), (74200, "apontando"), scale=.86, lit=.12)],
      dict(radius=2.2, color="#242A33"), dict(level=lv((70200, .05), (71000, 1)), ambient=.28, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.globo("prepara", 83100, gc((78100, -60, -18, 1.1, .1), (83400, -54, -28, .6, .3)), (-50, 0), clouds=lv((78200, .1), (82800, .95)), exposure=1.1, countries=["Brazil"])
P6 = [[x, .035, z] for x in (-.3, .3) for z in (-.32, 0, .32)]
def dado(x, y, z, l, cor="#EFEBE2"): return [bloco([l, l, l], [x, y + l / 2, z], cor), *[dict(type="block", shape="sphere", size=[.085 * l, 0, 0], color="#B3261E", position=[x + a * l, y + l + .005, z + b * l]) for a, _, b in P6], *[dict(type="block", shape="sphere", size=[.085 * l, 0, 0], color="#20262F", position=[x + a * l, y + l / 2 + b * l, z + l / 2 + .005]) for a, _, b in P6]]
c.maq("dado", 90050, [-2.2, 3.0, 7.2], [1.0, 3.2, 6.2], [.1, .9, 0], [*dado(-.8, .02, 0, 1.15), *dado(.95, .02, .55, .6), *dado(1.05, .02, -.6, .6), host("padrao", [2.15, .02, .1], (0, "parado"), (87800, "em_panico"), scale=.78, lit=.18, flip=True)], dict(radius=2.9, color="#20493A"), dict(ambient=.45, focus=[-.2, .7, 0], angle=.6), fov=31, blur=1.3)
c.foto("proximo", 93900, "iss073e0120414", (.5, .5, 1.05), (.5, .5, 1.25))
c.tx = [T(2300, 5500, "Em cima da sua casa", size=42), T(5950, 9000, "Paulo Nobre", eyebrow="Climatologista do Inpe", size=44), T(15350, 16800, "Abriu a torneira", color="primary", size=46), T(17050, 20850, "Julho", eyebrow="2026", size=60), T(22100, 26550, "Mais de 20 metros", eyebrow="Arroio do Meio, no Taquari · 2024", size=46),
        T(26950, 28250, "Setembro", size=60), T(29600, 32850, "159 mm em um dia", eyebrow="Caxias do Sul · raios do espaço", size=48), T(33950, 36750, "+ de 500 mil afetados", eyebrow="No estado · Pelotas em 2024", size=44), T(37050, 39350, "Novembro", eyebrow="O mês mais duro", size=60), T(43500, 46600, "Paraná", eyebrow="Três dias depois", size=52), T(46850, 50300, "Enxurrada nas ruas", eyebrow="Sudoeste do Paraná", size=46),
        T(50550, 55050, "14 mil afetados", eyebrow="Paraná, 2026 · foto: RS, 2024", size=46), T(55350, 57000, "Dezembro", size=60), T(58500, 63300, "{n}ª vez", eyebrow="No mesmo ano · bacia do rio Uruguai", size=60, counter={"from": 1, "to": 16, "startMs": 58600, "endMs": 60800}), T(65700, 70300, "A terra já está cheia", eyebrow="Região de Porto Alegre, 2024", size=44),
        T(73900, 78300, "Não do jeito que parece", position="free", x=745, y=190, size=38), T(78550, 82850, "Ele prepara o céu", size=46), T(85800, 89850, "O seis sai mais vezes", eyebrow="Dado viciado", size=44), T(91400, 93700, "Não foi só no Sul", size=46)]
c.so = [S("toque", 250), S("passagem", 1800), S("vento", 5700, durationMs=5800, volume=.7), S("subida", 13700, durationMs=1700), S("impacto", 15450), S("passagem", 16700), S("impacto", 17100, volume=.6), S("impacto", 26950, volume=.7), S("vento", 27000, durationMs=5800), S("impacto", 37050, volume=.8), S("impacto", 50600, volume=.6), S("impacto", 55350, volume=.7), S("impacto", 60800), S("vento", 63600, durationMs=6500, volume=.7), S("impacto", 71000, volume=.8), S("subida", 81300, durationMs=1600), S("clique", 83800), S("clique", 88000), S("passagem", 89900)]
c.salva("Abriram a torneira no Sul")

# 5 ------------------------------------------------------------------ Sudeste, Norte, tomate
c = Cap(5, D, 78300, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=66950)]))
c.add("cartela", 2100, "title_card", layer=3, title="Do Tietê ao tomate")
c.foto("sp", 7200, "iss073e0982063", (.5, .5, 1.05), (.48, .5, 1.35))
c.globo("chuva_sp", 10800, gc((6900, -47.5, -22, .5, .3), (11000, -46.6, -23.5, .16, .5)), (-45, 0), clouds=lv((0, .8)), countries=["Brazil"], pins=[dict(at=SP, text="São Paulo", atMs=7300, size=20)])
FILA = [modelo(m, [x, .1, z], .42, 1.5708) for i, z in enumerate((-.75, 0, .75)) for m, x in zip((["lp.sedan", "lp.van", "lp.taxi", "lp.suv", "lp.sedan", "lp.truck"] * 2)[i:i + 6], (-2.6, -1.6, -.6, .4, 1.4, 2.4))]
c.maq("marginal", 20600, [-4.2, 1.5, 6.2], [1.4, 3.0, 7.6], [.1, .5, 0], [bloco([6.4, .06, 2.6], [0, .05, 0], "#30353D"), *FILA, dict(type="block", size=[6.3, .5, 2.5], color="#7A5638", moves=[dict(atMs=0, position=[0, -.22, 0]), dict(atMs=10800, position=[0, -.22, 0]), dict(atMs=15000, position=[0, .06, 0])]), modelo("lp.skyscraper_a", [-2.2, .02, -1.75], 2.2), modelo("lp.skyscraper_b", [-.9, .02, -1.8], 1.7), modelo("lp.building_h", [.5, .02, -1.75], 1.5), modelo("lp.skyscraper_c", [2.0, .02, -1.8], 2.4)],
      dict(shape="box", size=[6.8, 4.4], color="#2A313B"), dict(key="#A8BEE8", rim="#FF8A66", background="#0A0F1A", ambient=.9, angle=.7, focus=[0, .3, 0], level=lv((0, .8))), fov=33, blur=1.3, reconstruction=True)
c.globo("minas", 28500, gc((20300, -46.6, -23, .5, .3), (28800, -46.56, -21.8, .17, .5)), (-45, 0), clouds=lv((0, .6)), countries=["Brazil"], pins=[dict(at=POC, text="Poços de Caldas", atMs=21800, size=20)])
c.foto("chuva_mg", 33550, "iss073e0332020", (.5, .5, 1.05), (.5, .5, 1.25))
c.globo("piraí", 40600, gc((33200, -45, -22, .42, .3), (40900, -43.83, -22.45, .16, .5)), (120, 0), clouds=lv((0, .4)), exposure=1.25, countries=["Brazil"], pins=[dict(at=BPI, text="Barra do Piraí", atMs=35000, size=20)])
c.globo("sobe", 45900, gc((40300, -45, -20, .8, .1), (46200, -60, -3.3, .5, .3)), (-60, 0), clouds=lv((40000, .4), (44500, .05)), countries=["Brazil"], brazilDetail=True, pins=[dict(at=MAN, text="Manaus", atMs=43900, size=20)])
c.foto("amazonas", 49450, "PIA26196", (.5, .5, 1.05), (.45, .5, 1.25))
c.foto("barco", 54500, "seca1", (.55, .6, 1.08), (.6, .62, 1.3), look="natural")
MESA = bloco([1.7, .8, 1.9], [-.7, .42, 0], "#39424E", shape="cylinder")
c.maq("tomate", 60600, [-2.2, 2.0, 7.0], [.4, 1.9, 6.4], [.2, 1.15, 0], [MESA, *tomate([-.7, .82, 0], .5), *tomate([-1.55, .82, .35], .32), *tomate([.15, .82, .45], .32), host("explorador", [1.7, .02, .4], (0, "parado"), (56900, "apontando"), scale=.84, lit=.18, flip=True)], dict(radius=2.9, color="#242A33"), dict(ambient=.4, focus=[-.2, 1, 0]), fov=31, blur=1.4)
c.maq("preco", 66750, [.9, 1.9, 6.8], [-.1, 1.8, 5.6], [-.1, 1.25, 0], [MESA, *tomate([-.7, .82, 0], .5), dict(type="panel", text="+43%", width=1.2, height=.55, px=110, background="#8E2B2B", position=[.45, .84, .75], glow=.4, fromMs=61700, untilMs=64900), dict(type="panel", text="+172%", width=1.6, height=.75, px=130, background="#B3261E", position=[.5, .84, .75], glow=.6, fromMs=64950)], dict(radius=2.9, color="#242A33"), dict(ambient=.4, focus=[-.2, 1, 0]), fov=31, blur=1.4)
c.globo("salada", 74350, gc((66400, -140, -2, 1.7, .05), (74600, -58, -14, 1.2, .1)), (-100, 0), clouds=lv((0, .3)), exposure=1.15, countries=["Brazil"], routes=[dict(points=[[-150, 0], [-125, -8], [-100, -20], [-75, -27], [-50, -23]], startMs=70600, endMs=73600, color=RED)])
c.foto("acabou", 78300, "iss070e090457", (.5, .55, 1.05), (.5, .5, 1.2))
c.tx = [T(2350, 4900, "E o Sudeste?", size=48), T(5250, 8300, "16 de dezembro", eyebrow="São Paulo · do espaço, em 2025", size=44), T(8500, 10700, "20 dias de chuva em 3", size=42), T(13250, 16600, "{n} km de fila", eyebrow="A cidade para", color="primary", size=52, counter={"from": 0, "to": 1200, "startMs": 13300, "endMs": 15800}), T(16800, 18900, "SP → Brasília", eyebrow="Mais que", size=44),
        T(23000, 28300, "120 mm em 2 horas", eyebrow="Minas Gerais", size=48), T(28800, 33200, "12 cm de água", eyebrow="Tempestade vista do espaço", size=48), T(36300, 40300, "O morro desce", eyebrow="Rio de Janeiro, 17 de dezembro", size=44), T(43050, 45750, "A torneira fecha", eyebrow="Região Norte", size=46), T(46300, 49250, "Amazônia seca", eyebrow="Satélite, na seca de 2023", size=44), T(50700, 54300, "101 mil famílias", eyebrow="Amazonas, 2026 · foto: Ceará", size=46),
        T(57000, 60400, "Colheita atrasada", eyebrow="Clima", position="free", x=80, y=150, size=40), T(66950, 69900, "IBGE vê o El Niño", eyebrow="No preço dos alimentos frescos", size=44), T(70650, 74100, "Do Pacífico à salada", size=44), T(76900, 78100, "Acabou?", size=54)]
c.so = [S("toque", 250), S("passagem", 1800), S("impacto", 5400, volume=.6), S("vento", 7300, durationMs=6000), S("impacto", 13300, volume=.8), S("motor", 13300, durationMs=5500, volume=.5), S("passagem", 20300), S("impacto", 23000, volume=.7), S("vento", 28500, durationMs=5000), S("impacto", 36300, volume=.6), S("passagem", 40300), S("impacto", 46300, volume=.6), S("toque", 54800), S("clique", 61700), S("impacto", 64950), S("impacto", 66950, volume=.8), S("passagem", 70500), S("subida", 74700, durationMs=1900)]
c.salva("Do Tietê ao tomate")

# 6 ------------------------------------------------------------------ a pedra no lago
c = Cap(6, D, 110000, dict(already=4, alreadyPaid=[1, 2, 3]))
c.add("cartela", 2100, "title_card", layer=4, title="A pedra no lago")
c.globo("auge", 9650, gc((1800, -170, 3, 1.8, .05), (9900, -112, -2, 1.35, .12)), (-140, 0), clouds=lv((0, .35)), exposure=1.15, routes=[dict(points=[[170, 0], [-160, 1], [-125, 0], [-84, -2]], startMs=2300, endMs=5200, color=RED)])
c.foto("maio", 14150, "rm1", (.5, .5, 1.04), (.5, .5, 1.16))
c.foto("poa", 18350, "ca5", (.5, .5, 1.04), (.45, .6, 1.18))
c.foto("canoas", 19700, "ca3", (.5, .5, 1.04), (.5, .55, 1.1))
c.foto("pelotas", 21350, "pel2", (.5, .5, 1.05), (.5, .5, 1.14))
c.foto("mortos", 26850, "ca6", (.55, .6, 1.05), (.7, .7, 1.25), look="escuro")
c.maq("esfria", 35950, [-2.6, 2.7, 8.6], [1.4, 2.5, 7.8], [.2, .95, 0], banheira([(0, 1.45), (29300, 1.45), (35600, -.6)], lv((26000, .05), (31000, .1), (35000, .7))), BB, dict(ambient=.5, key="#CFE4FF", focus=[0, .6, 0], angle=.62, level=lv((26500, .9))), fov=33, blur=1.4, focusAt=[0, .9, .3])
c.foto("pior", 38350, "rm2", (.5, .5, 1.04), (.5, .5, 1.2))
MARGEM = [modelo(m, [x, .02, z], h, r) for m, x, z, h, r in [("lp.building_a", 3.75, -.7, .7, -.3), ("lp.building_b", 3.95, .25, .65, -.4), ("lp.building_g", 3.5, 1.2, .65, -.6), ("lp.tree_oak", 3.35, -1.45, .8, 0), ("lp.tree_oak", 4.2, .8, .8, 0)]]
PEDRA = dict(type="model", model="lp.rock_large", height=.45, moves=[dict(atMs=0, position=[0, 3.4, 0]), dict(atMs=43300, position=[0, 3.4, 0]), dict(atMs=44150, position=[0, -.5, 0])], untilMs=44200)
BL = dict(radius=4.7, color="#3A4A33")
c.maq("pedra", 47200, [-2.4, 3.2, 8.6], [-.8, 3.4, 8.2], [.3, .7, 0], [*lago(44150, 1050, 3), PEDRA, *MARGEM, host("cientista", [-3.6, .02, .9], (0, "apontando"), scale=.72, lit=.16)], BL, dict(ambient=.5, focus=[0, .4, 0], angle=.72), fov=36, blur=1.0, focusAt=[0, .3, 0], reconstruction=False)
c.maq("ondas", 54250, [-1.4, 3.0, 8.4], [3.0, 2.0, 6.4], [1.6, .5, 0], [*lago(44150, 1050, 8), *MARGEM, host("cientista", [-3.6, .02, .9], (0, "parado"), scale=.72, lit=.16)], BL, dict(ambient=.5, focus=[1, .4, 0], angle=.72), fov=35, blur=1.0, focusAt=[2, .3, 0])
c.globo("outono", 60900, gc((53900, -60, -20, 1.1, .1), (61200, -53, -28.5, .5, .3)), (-50, 0), clouds=lv((0, .55)), countries=["Brazil"], brazilDetail=True)
c.maq("inpe", 66150, [-2.2, 1.6, 7.4], [-.4, 1.8, 6.6], [.3, 1.2, 0], [modelo("lp.satellite_dish", [-1.2, .02, -.4], 1.9, .5), host("cientista", [.75, .02, .5], (0, "parado"), (63900, "apontando"), scale=.84, lit=.16)], dict(radius=2.4, color="#242A33"), dict(ambient=.38, beam=.2, focus=[-.2, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.maq("planos", 74200, [0, 5.6, 8.6], [0, 4.6, 7.4], [0, .3, 0], [dict(type="crowd", models=CASAS, height=.34, area=[6.4, 4.0], max=360, natural=False, count=lv((66000, 360), (69300, 360), (71600, 18)))], dict(shape="box", size=[6.9, 4.4], color="#2A313B"), dict(ambient=.55, focus=[0, .2, 0], angle=.75, level=lv((66000, 1), (69300, 1), (71600, .7))), fov=36, blur=.8)
c.maq("sms", 83000, [1.9, 1.6, 7.2], [.7, 1.7, 6.1], [.75, 1.25, 0], [bloco([1.25, 2.3, .12], [-.75, 1.2, -.1], "#11161E"), dict(type="panel", text="SMS", width=1.0, height=.3, px=60, background="#1E5C8A", position=[-.75, 1.75, 0], glow=.5), dict(type="panel", text="SEU CEP", width=1.0, height=.36, px=60, background="#2F7A4B", position=[-.75, 1.18, 0], glow=.5, fromMs=77300), dict(type="panel", text="40199", width=1.0, height=.36, px=80, background="#B3261E", position=[-.75, .62, 0], glow=.6, fromMs=80200),
      host("padrao", [.8, .02, .5], (0, "parado"), (77200, "apontando"), scale=.84, lit=.18)], dict(radius=2.4, color="#242A33"), dict(ambient=.4, beam=.2, focus=[-.2, 1, 0]), fov=30, blur=1.3, focusAt=[0, 1.1, 0])
c.foto("alerta", 88500, "iss073e0816985", (.4, .55, 1.08), (.3, .5, 1.3))
c.foto("peru", 92600, "reed", (.3, .5, 1.3), (.42, .5, 1.1))
c.foto("boia", 97400, "boia", (.5, .56, 1.1), (.56, .54, 1.35))
c.maq("calmo", 103500, [2.6, 3.0, 8.2], [.4, 3.6, 8.8], [.6, .4, 0], [*lago(97000, 900, 8), *MARGEM], BL, dict(ambient=.5, focus=[.5, .4, 0], angle=.72, key="#FFB077"), fov=35, blur=1.0, focusAt=[1, .3, 0])
c.foto("fim", 110000, "iss074e0556690", (.5, .5, 1.04), (.5, .5, 1.14), look="escuro")
c.tx = [T(2300, 4500, "O auge é agora", eyebrow="Dezembro e janeiro", color="primary", size=48), T(5700, 9400, "Depois, o mar esfria", size=44), T(11850, 17250, "Maio de 2024", eyebrow="Região metropolitana de Porto Alegre", size=52), T(21450, 23700, "185 mortos", size=56), T(23900, 26650, "2 milhões de afetados", eyebrow="Aeroporto de Porto Alegre, 2024", size=46),
        T(28950, 31900, "Já estava no fim", eyebrow="El Niño, maio de 2024", size=46), T(32150, 35750, "O auge: meses antes", size=44), T(36000, 38200, "A pior água veio depois", color="primary", size=42), T(38500, 42100, "Celeste Saulo", eyebrow="Chefe da OMM", size=44), T(44750, 47000, "O respingo", size=50), T(47250, 50000, "As ondas chegam depois", size=44), T(50350, 53950, "A pedra caiu agora", size=44),
        T(57700, 60700, "Outono de 2027", eyebrow="Efeitos até, pelo menos", size=50), T(63850, 65950, "Avisado desde março", eyebrow="Inpe", size=44), T(67000, 69300, "5.571 municípios", eyebrow="No Brasil", size=48), T(69500, 73900, "284 com plano público", eyebrow="Em novembro", color="primary", size=46), T(79900, 82800, "SMS para 40199", eyebrow="Alerta da Defesa Civil · grátis", position="free", x=745, y=190, size=40),
        T(88700, 92300, "Só quando o peixe sumia", eyebrow="Pescadores do Peru", size=42), T(92750, 95000, "Nós sabemos antes", size=44), T(100850, 104300, "E na sua cidade?", position="top", size=42)]
c.so = [S("toque", 250), S("passagem", 1800), S("impacto", 2400, volume=.7), S("subida", 10000, durationMs=1700), S("impacto", 11900), S("impacto", 21450, volume=.8), S("vento", 27000, durationMs=8500), S("impacto", 36050), S("impacto", 44150, volume=1.1), S("vento", 47200, durationMs=6500, volume=.6), S("impacto", 57700, volume=.6), S("subida", 67700, durationMs=1700), S("impacto", 69500), S("clique", 77300), S("clique", 80200), S("vento", 83000, durationMs=5400, volume=.7), S("passagem", 88300), S("toque", 100850), S("impacto", 103600, volume=.5)]
c.salva("A pedra no lago")
