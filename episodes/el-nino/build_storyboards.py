#!/usr/bin/env python3
"""Monta os storyboards documentais de el-nino-c01..c06 (python3 episodes/el-nino/build_storyboards.py)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RED, CY, AMB = "#FF5A50", "#7FE3F2", "#FFC46B"
PAITA, SECHURA, JAC, CE = [-81.11, -5.09], [-80.6, -5.9], [118, -3], [-39.3, -5.2]
CRED = json.loads((ROOT / "episodes/el-nino/creditos.json").read_text())


def lv(*k): return [dict(atMs=a, value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=a, endMs=b, text=t, **k)
def S(i, a, **k): return dict(id=i, atMs=a, **k)
def cam(a, b, p, q, t, u=None): return [dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=b + 300, position=q, target=u or t)]
def gc(*k): return [dict(atMs=max(0, a), lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in k]


class Cap:
    def __init__(s, n, delay, dur, layers):
        s.n, s.d, s.dur, s.layers = n, delay, dur, layers
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/el-nino-c0{n}/"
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
        sb = dict(slug=f"el-nino-c0{s.n}", title=titulo, formato="documental", badge="CIENCIA", arco="investigacao", durationMs=s.dur,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=s.layers, scenes=s.sc, texts=s.tx, sounds=s.so)
        (out / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1) + "\n")
        (out / "broll/manifest.json").write_text(json.dumps({f + ".jpg": dict(c, file=f"{s.p}broll/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for f in s.usadas:
            src = ROOT / "episodes/el-nino/imagens" / f"{f}.jpg"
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
# 1 ------------------------------------------------------------------ abertura
c = Cap(1, 0, 37200, dict(lightAt=[14000, 17000, 19900, 24250]))
c.foto("atacama", 5300, "bloomL", (.5, .5, 1.05), (.5, .5, 1.22))
c.foto("manchas", 7380, "bloom", (.63, .6, 1.5), (.62, .68, 2.3), look="vivo")
c.foto("flores", 9000, "flor", (.5, .55, 1.04), (.5, .55, 1.16), look="vivo")
c.globo("onde", 13850, gc((8700, -120, -8, 2.4, 0), (13600, -71, -25, .5, .35)), (-95, -10), clouds=lv((9000, .6), (13000, .2)), exposure=1.2, countries=["Chile"], pins=[dict(at=[-70.5, -26.5], text="Atacama", atMs=11300)])
c.foto("q_nome", 16850, "paita", (.5, .5, 1.05), (.55, .5, 1.2), look="sepia")
c.foto("q_mar", 19750, "olmos", (.5, .5, 1.05), (.5, .5, 1.16))
c.foto("q_ceara", 23100, "seca1", (.5, .6, 1.06), (.5, .5, 1.2), look="escuro")
c.maq("promessa", 28650, [1.6, 1.5, 8], [.4, 1.7, 6.8], [1.1, 1.2, 0],
      [modelo("lp.satellite_dish", [-1.0, .02, -.5], 1.9, .5), host("cientista", [.35, .02, .5], (0, "parado"), (27200, "em_panico"), scale=.86, lit=.1)],
      dict(radius=2.1, color="#242A33"), dict(level=lv((23900, .02), (24700, 1)), ambient=.24, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.globo("ele", 37200, gc((28300, -185, 4, 1.9, .1), (37500, -98, -3, 1.5, .1)), (-150, 0), clouds=lv((0, .45)), exposure=1.15,
        routes=[dict(points=[[150, 0], [-170, 1], [-130, 0], [-84, -3]], startMs=29500, endMs=35500, color=RED)])
c.tx = [T(420, 5000, "Deserto do Atacama", eyebrow="Outubro de 2026 · visto do espaço", size=44), T(7480, 8900, "São flores", eyebrow="Atacama, em outra florada", size=56),
        T(9100, 13500, "Choveu aqui", eyebrow="O deserto mais seco do mundo", size=48),
        T(13850, 16650, "Por que se chama menino?", position="top", size=36), T(16900, 19550, "Como o mar faz chover no deserto?", position="top", size=36), T(19780, 22900, "E o que o Ceará tem a ver?", position="top", size=36),
        T(24250, 28300, "Um dos maiores da história", eyebrow="Guarde essa", eyebrowColor="accent", position="free", x=745, y=250, size=40), T(27270, 28300, "Ninguém viu", stamp=True, position="free", x=745, y=400, size=34),
        T(29350, 30800, "El Niño", eyebrow="O nome dele", size=60), T(31000, 34200, "A cada 2 a 7 anos", eyebrow="Ele volta", size=44), T(34450, 36900, "Acontecendo agora", color="primary", size=46)]
c.so = [S("impacto", 0), S("passagem", 5000), S("impacto", 7400, volume=.7), S("passagem", 8700), S("toque", 13950), S("toque", 16950), S("toque", 19850), S("subida", 22300, durationMs=1900), S("impacto", 24250), S("carimbo", 27270, volume=.9), S("passagem", 28300), S("impacto", 29500), S("impacto", 34500, volume=.7)]
desloca(c, 6500, 1511)  # a fala "Essas manchas vermelhas..." empurra o resto
c.salva("O deserto que floresceu")

# 2 ------------------------------------------------------------------ o nome
D = 1900
c = Cap(2, D, 54800, dict(already=4, pay=[dict(layer=1, atMs=38750)]))
PIER = [bloco([5.6, .3, 2.6], [0, .17, 0], "#164A6E"), bloco([1.7, .12, 1.1], [-1.75, .82, .1], "#6B4A2C"), *[bloco([.1, .8, .1], [x, .42, z], "#4A331F") for x in (-2.5, -1.05) for z in (-.35, .55)]]
peixe = lambda x, z, a, h=.42, r=1.2: dict(type="model", model="lp.fish", height=h, rotationY=r, moves=[dict(atMs=a, position=[x, -.35, z]), dict(atMs=a + 1500, position=[x, .62, z])])
c.add("cartela", 2100, "title_card", layer=1, title="Um nome de Natal")
c.globo("paita", 8150, gc((1900, -84, -4, 1.5, .1), (7800, -81.2, -5.3, .27, .5)), (-75, 0), clouds=lv((2000, .4), (6000, .15)), countries=["Peru"], pins=[dict(at=PAITA, text="Paita", atMs=3600, size=20)])
c.foto("porto", 12950, "paita", (.5, .5, 1.05), (.45, .5, 1.2), look="sepia")
c.maq("mar_frio", 19350, [-2.4, 1.9, 7.2], [.6, 2.2, 6.6], [.1, .85, 0],
      [*PIER, host("explorador", [-1.75, .88, .1], (0, "parado"), (15200, "pulando"), (16300, "apontando"), scale=.68, lit=.16), *[peixe(x, z, a) for x, z, a in [(.1, .4, 14700), (.9, -.3, 15000), (1.6, .5, 15300), (2.2, -.1, 15600), (.5, -.8, 15900), (1.3, .95, 16200)]]],
      dict(shape="box", size=[6, 3], color="#10324A"), dict(key="#CFE4FF", rim="#6EC3E8", ambient=.55, level=lv((0, .8)), focus=[.2, .4, 0]), fov=31)
c.globo("corrente", 27500, gc((19000, -86, -1, .9, .25), (27800, -81.5, -5.2, .45, .45)), (-75, 0), clouds=lv((0, .2)), countries=["Peru"], pins=[dict(at=PAITA, text="Paita", atMs=19300)],
        routes=[dict(points=[[-83.5, 3.4], [-82.6, 0], [-82, -3], [-81.9, -5.4], [-80.8, -7.6]], startMs=22300, endMs=26000, color=RED)])
c.maq("firma", 31900, [3.0, 1.9, 7.6], [1.3, 1.7, 6.7], [.35, 1.05, 0],
      [modelo("lp.building_e", [-1.1, .02, -.6], 2.5, .1), dict(type="panel", text="MUDAMOS", width=1.7, height=.5, px=70, background="#8E2B2B", position=[-.55, .62, 1.35], glow=.35, fromMs=29600),
       host("padrao", [1.3, .02, .75], (0, "andando"), (29650, "em_panico"), scale=.72, lit=.2, moves=[dict(atMs=27300, position=[2.7, .02, .8]), dict(atMs=29500, position=[1.3, .02, .8])], flip=True)],
      dict(radius=2.7, color="#39424E"), fov=31, blur=1.8)
c.foto("batismo", 39700, "totora", (.5, .5, 1.0), (.5, .5, 1.12), look="sepia", layout="card")
c.add("carrillo", 46100, "sheet", background=c.img("paita"), header=["Sociedade Geográfica", "Lima, 1892"], label="Corrente do", size=120,
      characters=[dict(text=x, atMs=42900 + i * 170) for i, x in enumerate("Niño")])
c.globo("tamanho", 54800, gc((45800, -81.5, -5.2, .3, .45), (55000, -118, -3, 2.3, .05)), (-120, 0), clouds=lv((0, .35)), pins=[dict(at=PAITA, text="Paita", atMs=45900, untilMs=52500)])
c.tx = [T(2350, 6100, "Paita", eyebrow="Norte do Peru", size=52), T(8300, 12700, "Água fria", eyebrow="Quase no Equador", size=44), T(13900, 19000, "Mar frio, mar cheio", size=44),
        T(19500, 25250, "Uma corrente morna", eyebrow="Perto do Natal", size=44), T(25500, 27400, "O peixe vai embora", color="primary", size=44),
        T(37500, 39500, "El Niño", eyebrow="O menino", size=60), T(40100, 45900, "Camilo Carrillo", eyebrow="O capitão que registrou o nome", size=40), T(46300, 50900, "Só uma corrente?", size=44), T(51250, 54500, "Ninguém desconfiava", size=44)]
c.so = [S("toque", 250), S("passagem", 1800), S("vento", 8200, durationMs=5000, volume=.8), S("toque", 14700), S("passagem", 19000), S("impacto", 25500, volume=.7), S("clique", 29600), S("impacto", 38600), *[S("clique", 42900 + i * 170) for i in range(4)], S("subida", 51300, durationMs=2200)]
c.salva("Um nome de Natal")

# 3 ------------------------------------------------------------------ a banheira
c = Cap(3, D, 57700, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=39450)]))
c.add("cartela", 2100, "title_card", layer=2, title="A banheira e o ventilador")
c.maq("normal", 12050, [3.6, 2.7, 8.6], [-.9, 2.9, 8.0], [.4, .9, 0], banheira([(0, .6), (8300, .6), (11200, -1.45)], lv((0, 0), (4200, 0), (5200, 1))), BB, dict(ambient=.5, focus=[0, .6, 0], angle=.62), fov=34, blur=1.4, focusAt=[0, .9, .3])
c.foto("indonesia", 16450, "iss074e0573450", (.45, .5, 1.06), (.55, .45, 1.2))
c.foto("costa", 22950, "iss074e0315662", (.5, .75, 1.08), (.4, .62, 1.24))
c.foto("deserto", 25350, "olmos", (.5, .55, 1.06), (.5, .5, 1.16))
c.maq("fraco", 35200, [-2.6, 2.6, 8.4], [2.6, 2.4, 7.6], [.2, .95, 0], banheira([(0, -1.45), (28900, -1.45), (33800, 1.45)], lv((25000, 1), (26900, 1), (28700, .05))), BB,
      dict(ambient=.5, focus=[0, .6, 0], angle=.62, level=lv((25000, .95), (28500, .7), (34000, 1))), fov=33, blur=1.4, focusAt=[0, .9, .3])
c.globo("troca", 40550, gc((34900, 122, -2, 1.3, .1), (37200, 126, -2, 1.3, .1), (40000, 277, -5, 1.1, .1)), [(125, 0, 0), (125, 0, 37200), (278, 0, 39600)], clouds=lv((35000, .15), (39000, .7)), exposure=1.25,
        pins=[dict(at=JAC, text="Indonésia", atMs=35300, untilMs=38000, size=20), dict(at=PAITA, text="Peru", atMs=38700, size=20)])
c.globo("lago", 47350, gc((40250, -83, -5, 1.1, .1), (45000, -80.7, -5.95, .2, .5), (47650, -80.6, -6, .17, .55)), (-82, 0), clouds=lv((40000, .7), (43500, .1)), exposure=1.25, countries=["Peru"], pins=[dict(at=SECHURA, text="Sechura", atMs=43100, size=20)])
c.foto("areia", 49150, "olmos2", (.5, .55, 1.05), (.5, .55, 1.12))
c.maq("laco", 57700, [4.6, 1.6, 5.4], [2.4, 1.9, 5.2], [1.9, 1.15, 0], banheira([(0, 1.4)], lv((49000, .5), (57000, .04))), BB, dict(ambient=.4, key="#FFB077", focus=[1.6, .8, 0], level=lv((49000, .9), (56500, .5), (57600, .1))), fov=32, blur=1.8, focusAt=[2.4, 1.1, .3])
c.tx = [T(2400, 6200, "O Pacífico", eyebrow="Uma banheira gigante", size=44), T(7000, 11700, "O vento empurra o mar quente", size=40), T(12200, 16100, "Nuvem, depois chuva", eyebrow="Mar quente, ar úmido", size=44),
        T(16650, 22700, "Água gelada do fundo", eyebrow="Peru", size=44), T(23000, 25150, "Daí, o deserto", size=48), T(27150, 30200, "O vento enfraquece", color="primary", size=46), T(30400, 34900, "A água quente volta", size=44),
        T(36900, 38600, "Falta chuva", size=48), T(39350, 40400, "Sobra", size=56), T(42300, 47200, "{n} km de lago", eyebrow="Deserto de Sechura, 1998", size=52, counter={"from": 0, "to": 145, "startMs": 44900, "endMs": 47000}),
        T(47500, 48950, "Onde só havia areia", size=44), T(51300, 53900, "Mar mais quente", size=44), T(54100, 57300, "Vento mais fraco", size=44)]
c.so = [S("toque", 250), S("passagem", 1800), S("vento", 4500, durationMs=7600), S("passagem", 11800), S("impacto", 23000, volume=.6), S("vento", 25000, durationMs=3400), S("subida", 33500, durationMs=1700), S("passagem", 37100, durationMs=1900), S("impacto", 39400), S("passagem", 40300), S("impacto", 45000, volume=.7), S("vento", 49000, durationMs=6000, volume=.7), S("impacto", 57000, volume=.6)]
c.salva("A banheira e o ventilador")

# 4 ------------------------------------------------------------------ a gangorra
c = Cap(4, D, 58200, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=55500)]))
c.add("cartela", 2100, "title_card", layer=3, title="A gangorra do mundo")
c.foto("ceara", 8350, "seca1", (.5, .62, 1.06), (.5, .5, 1.22), look="sepia")
c.foto("grande_seca", 12600, "seca2", (.5, .4, 1.05), (.6, .5, 1.2), look="escuro")
c.globo("mundo", 22100, gc((12300, -30, 5, 2.2, .05), (16500, 60, 14, 2.0, .05), (22400, 96, 20, 1.6, .05)), (62, 8), clouds=lv((0, .15)), exposure=1.15, countries=["India", "China", "Brazil"],
        pins=[dict(at=[78, 21], text="Índia", atMs=14600), dict(at=[108, 33], text="China", atMs=15100), dict(at=[37, 8], text="África", atMs=15800, untilMs=18500, side="left")])
c.foto("silencio", 25450, "olmos2", (.5, .5, 1.1), (.55, .5, 1.24), look="noite")
c.add("walker", 31750, "portrait", image=c.img("walker"), credit=CRED["walker"])
SOBE = lv((0, 0), (35300, 0), (36600, .2), (38200, .2), (39600, -.2), (42500, -.12))
import math
def ponta(lado, dy=.18):  # peso apoiado na ponta da tábua acompanha a inclinação
    return [dict(atMs=k["atMs"], position=[lado * 2.05 * math.cos(k["value"]), 1.02 + dy + lado * 2.05 * math.sin(k["value"]), 0]) for k in SOBE]
c.maq("gangorra", 42150, [-3.0, 1.9, 8.2], [1.6, 2.3, 7.4], [.1, 1.05, 0],
      [bloco([.02, .95, .55], [0, .49, 0], "#8E2B2B", shape="cylinder"), dict(type="block", size=[5, .1, .8], position=[0, 1.02, 0], color="#D8CDB8", tilt=SOBE),
       dict(type="block", shape="sphere", size=[.3, 0, 0], color="#E8622C", moves=ponta(1, .34)), dict(type="block", shape="sphere", size=[.3, 0, 0], color="#2F7FB5", moves=ponta(-1, .34)),
       dict(type="panel", text="ÁSIA", width=1, height=.36, px=54, background="#0D1117", position=[-2.05, .02, 1.05], glow=.4), dict(type="panel", text="AMÉRICA", width=1.3, height=.36, px=54, background="#0D1117", position=[2.05, .02, 1.05], glow=.4),
       host("cientista", [.15, .02, -1.15], (0, "parado"), (33700, "apontando"), (39900, "parado"), scale=1.08, lit=.16)],
      dict(shape="box", size=[7.4, 3.8], color="#2A313B"), dict(ambient=.42, focus=[0, .9, 0], angle=.6), fov=32, blur=1.4, focusAt=[0, 1, .2])
c.add("bjerknes", 46700, "portrait", image=c.img("bjerk"), credit=CRED["bjerk"], side="left")
c.foto("era_o_mar", 53050, "PIA01140", (.6, .5, 1.05), (.75, .52, 1.3), look="natural")
c.globo("mesma", 58200, gc((52700, -62, -6, 1.35, .1), (58500, -60, -5, .95, .15)), (-85, 0), clouds=lv((0, .25)), countries=["Brazil", "Peru"], routes=[dict(points=[PAITA, [-71, -2.6], [-60, -1.6], [-49, -2.6], CE], startMs=54300, endMs=56300, color=AMB)],
        pins=[dict(at=PAITA, text="Mar morno", atMs=54100, side="left", size=20), dict(at=CE, text="Seca", atMs=53300, size=20)])
c.tx = [T(2400, 8000, "1877", eyebrow="Ceará · foto atual", size=60), T(9150, 12400, "Até 500 mil mortos", eyebrow="A Grande Seca · foto atual", size=44), T(12800, 17600, "A mesma falha", eyebrow="Do outro lado do mundo", size=44), T(18350, 21900, "19 milhões ou mais", eyebrow="Mortos, na menor estimativa", size=44),
        T(26900, 31500, "Gilbert Walker", eyebrow="Matemático, na Índia", size=44), T(33650, 38700, "Um lado sobe, o outro desce", eyebrow="Pressão do ar", size=40), T(39900, 42000, "Quem empurra?", color="primary", size=46),
        T(42800, 46500, "Jacob Bjerknes", eyebrow="1969", position="free", x=760, y=560, size=44), T(47400, 52800, "O mar", eyebrow="Quem empurrava", size=60), T(55450, 57900, "A mesma história", size=48)]
c.so = [S("toque", 250), S("vento", 2100, durationMs=10000), S("impacto", 9150, volume=.7), S("impacto", 18350, volume=.8), S("vento", 21900, durationMs=3600), S("passagem", 25200), S("toque", 33700), S("passagem", 36000), S("passagem", 38900), S("passagem", 42000), S("subida", 45500, durationMs=1700), S("impacto", 47350), S("impacto", 55450)]
c.salva("A gangorra do mundo")

# 5 ------------------------------------------------------------------ o gigante
D = 2000
c = Cap(5, D, 59900, dict(already=4, alreadyPaid=[1, 2, 3]))
c.add("cartela", 2200, "title_card", layer=4, title="O gigante que ninguém viu")
SAT = lambda x: [dict(type="block", size=[.34, .34, .44], color="#D8D2C6", moves=[dict(atMs=a, position=[x0 + x[0], y0, .9]) for a, x0, y0 in [(2000, -2.2, 2.0), (9900, 1.5, 2.45)]])] + \
    [dict(type="block", size=[.62, .03, .36], color="#2B4C8C", moves=[dict(atMs=a, position=[x0 + x[0] + s * .52, y0, .9]) for a, x0, y0 in [(2000, -2.2, 2.0), (9900, 1.5, 2.45)]]) for s in (-1, 1)]
c.globo("vigias", 5900, gc((1900, -170, 5, 2.6, 0), (6200, -140, 2, 2.0, .05)), (-150, 5), clouds=lv((0, .5)))
c.maq("satelite", 9850, [-1.6, 1.9, 7.4], [1.0, 1.7, 6.6], [.1, 1.25, 0],
      [*SAT([0]), modelo("lp.satellite_dish", [-1.5, .02, -.5], 1.35, .6), host("cientista", [1.2, .02, .2], (0, "apontando"), scale=.7, lit=.16)], dict(radius=2.5, color="#2A313B"), fov=31, blur=1.4)
c.globo("chichon", 14300, gc((9600, -100, 14, 1.3, .1), (12300, -93.4, 16.9, .3, .4), (14600, -93.3, 17, .24, .45)), (-95, 10), clouds=lv((9800, .4), (12000, .15)), countries=["Mexico"], pins=[dict(at=[-93.23, 17.36], text="El Chichón", atMs=10900, size=20)])
c.foto("veu", 18200, "chich1", (.5, .5, 1.02), (.5, .5, 1.12), layout="card")
c.maq("tela", 26800, [2.6, 1.6, 7.2], [1.2, 1.55, 6.3], [1.0, 1.15, 0],
      [modelo("furn.desk", [-.9, .02, 0], .95), dict(type="block", size=[1.7, 1.15, .16], position=[-.9, 1.58, -.1], color="#1B2129"), dict(type="panel", text="TUDO NORMAL", width=1.5, height=.95, px=50, background="#0E3B2C", color="#7CF0B8", position=[-.9, 1.1, .0], glow=.8),
       host("cientista", [.75, .02, .5], (0, "parado"), (21300, "segurando"), (24400, "parado"), scale=.8, lit=.12), dict(type="light", position=[-.9, 1.6, 1.2], color="#46F0AA", intensity=6, distance=4)],
      dict(radius=2.5, color="#2A313B"), dict(level=lv((18000, .5), (25500, .4), (26700, .02)), ambient=.4, beam=.12, focus=[0, 1, 0]), fov=30, blur=1.6, focusAt=[-.5, 1.3, 0])
c.globo("nao_era", 32750, gc((26500, -170, 0, 1.5, .1), (33000, -100, -2, 1.05, .15)), (-140, 0), clouds=lv((0, .2)), exposure=1.1, routes=[dict(points=[[165, 0], [-150, 1], [-120, 0], [-84, -2]], startMs=27300, endMs=30800, color=RED)])
c.maq("yeti", 38250, [1.9, 1.5, 7.6], [.9, 1.75, 6.4], [.55, 1.3, 0],
      [host("padrao", [-.75, .02, -1.0], (0, "parado"), scale=1.72, lit=.05), dict(type="light", position=[-.9, .5, .6], color="#FF5A3C", intensity=9, distance=4.5, fromMs=34900), host("cientista", [.55, .02, 1.0], (0, "parado"), (36300, "em_panico"), scale=.62, lit=.22)],
      dict(radius=2.5, color="#242A33"), dict(level=lv((32500, .03), (34900, .03), (35600, .75)), ambient=.3, rim="#FF8A66", beam=.16, focus=[-.2, 1, 0]), fov=30, blur=1.2, focusAt=[.2, 1.1, .6])
c.globo("blumenau", 46350, gc((37900, -52, -20, 1.0, .2), (45000, -49.1, -26.9, .24, .5)), (-35, 5), clouds=lv((38000, .5), (43000, .3)), countries=["Brazil"], brazilDetail=True, pins=[dict(at=[-49.07, -26.92], text="Blumenau", atMs=40700, size=20)])
c.foto("boia", 52350, "boia", (.5, .58, 1.05), (.55, .55, 1.32))
c.foto("set97", 56050, "PIA00736", (.6, .52, 1.05), (.7, .55, 1.18))
c.foto("dez97", 59900, "PIA01140", (.62, .52, 1.08), (.78, .55, 1.3))
c.tx = [T(2500, 6900, "1982", eyebrow="Satélites vigiam o mar", size=60), T(10050, 14050, "El Chichón explode", eyebrow="México", size=46), T(14500, 17900, "Satélite ofuscado", eyebrow="Poeira na estratosfera", size=42),
        T(21300, 25000, "Água quente demais", eyebrow="Algumas medições", position="free", x=770, y=200, size=34), T(24700, 26300, "Erro", stamp=True, position="free", x=770, y=320, size=38),
        T(26950, 28300, "Não era", size=60), T(28600, 32500, "Quase 5 °C acima", eyebrow="Outubro de 1982", color="primary", size=52), T(35400, 38000, "Não existe", eyebrow="Havia quem dissesse", position="free", x=800, y=230, size=42),
        T(40700, 44000, "Julho de 1983", eyebrow="Santa Catarina", size=44), T(44200, 46100, "15,34 metros", eyebrow="Nível do rio Itajaí-Açu", size=48), T(49700, 52150, "70 boias", eyebrow="De ponta a ponta do Pacífico", size=52),
        T(52600, 55800, "Setembro", eyebrow="1997 · branco: mar mais quente", size=44), T(56900, 59500, "Dezembro", eyebrow="1997", size=52)]
c.so = [S("toque", 250), S("passagem", 1900), S("impacto", 10000), S("vento", 10000, durationMs=8000), S("clique", 19600), S("carimbo", 24600, volume=.8), S("impacto", 26900, volume=.8), S("subida", 26900, durationMs=1700), S("impacto", 28700), S("impacto", 35000, volume=1.1), S("passagem", 38000), S("impacto", 44200, volume=.8), S("vento", 46400, durationMs=5800, volume=.7), S("subida", 54900, durationMs=1900), S("impacto", 56900, volume=1.2)]
c.salva("O gigante que ninguém viu")

# 6 ------------------------------------------------------------------ agora
D = 1900
c = Cap(6, D, 50000, dict(already=4, alreadyPaid=[1, 2, 3]))
c.add("cartela", 2100, "title_card", layer=4, title="Ele está aqui agora")
c.foto("agora", 7750, "underway", (.6, .5, 1.03), (.72, .52, 1.25), note="imagem de junho de 2026")
c.globo("chance", 13350, gc((7400, -150, 0, 1.9, .05), (13700, -105, -2, 1.3, .1)), (-150, 0), clouds=lv((0, .4)), routes=[dict(points=[[160, 0], [-150, 1], [-120, 0], [-84, -2]], startMs=7500, endMs=11000, color=RED)])
c.globo("brasil", 23650, gc((13000, -54, -12, 1.35, .05), (24000, -52, -17, 1.05, .08)), (-60, -10), clouds=lv((0, .25)), countries=["Brazil"], brazilDetail=True,
        pins=[dict(at=[-53.5, -29.5], text="Mais chuva", atMs=15700, size=22, color=CY), dict(at=[-60, -4], text="Menos chuva", atMs=17200, untilMs=20000, size=22, color=AMB), dict(at=[-42, -6.5], text="Menos chuva", atMs=17900, size=17, color=AMB)])
c.foto("paita", 28100, "reed", (.35, .5, 1.1), (.45, .5, 1.28), look="escuro")
c.foto("pistas", 32600, "boia", (.5, .56, 1.25), (.56, .54, 1.5))
c.foto("florir", 38000, "flor", (.45, .6, 1.25), (.5, .5, 1.04))
c.maq("pergunta", 43400, [-2.6, 1.6, 7.2], [1.2, 1.8, 6.5], [0, 1.1, 0],
      [bloco([2.6, .03, 3], [-1.5, .035, 0], "#8A6A3B"), modelo("lp.cactus", [-2.0, .04, -.5], 1.5), modelo("lp.rock_small", [-1.3, .04, .8], .3), modelo("lp.cactus", [-1.0, .04, -1.0], .9, 1),
       bloco([2.6, .03, 3], [1.5, .035, 0], "#1E5C8A"), modelo("lp.building_e", [1.75, -.55, -.7], 1.6), modelo("lp.sedan", [1.65, -.14, .8], .5, 1.1),
       host("padrao", [0, .05, .4], (0, "parado"), (40300, "apontando"), scale=.8, lit=.2)],
      dict(shape="box", size=[5.8, 3.2], color="#2A313B"), dict(ambient=.5, focus=[0, .7, 0], angle=.6), fov=32, blur=1.4)
c.foto("fim", 50000, "flor10", (.5, .5, 1.04), (.5, .5, 1.14), look="escuro")
c.tx = [T(2350, 7500, "Ele está aqui", eyebrow="El Niño · satélite, junho de 2026", size=50), T(9900, 13100, "{n}% de chance", eyebrow="De chegar a muito forte · NOAA", size=52, counter={"from": 0, "to": 96, "startMs": 9900, "endMs": 11000}),
        T(20150, 23400, "Desta vez, visto chegando", position="top", size=40), T(25950, 27900, "Um nome de Natal", size=44), T(28350, 32400, "Mais de um século de pistas", size=40),
        T(33000, 35200, "Ainda em dezembro", size=44), T(35400, 37700, "O deserto ainda floresce", size=40), T(38750, 43100, "E na sua cidade?", position="top", size=40)]
c.so = [S("toque", 250), S("passagem", 1900), S("impacto", 9900, volume=.7), S("toque", 15700), S("toque", 17200), S("impacto", 20150, volume=.6), S("vento", 23700, durationMs=8800, volume=.7), S("toque", 35400), S("toque", 38750), S("impacto", 43600, volume=.7)]
c.salva("Ele está aqui agora")
