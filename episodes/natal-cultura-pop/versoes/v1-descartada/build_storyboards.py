#!/usr/bin/env python3
"""Monta os storyboards documentais de natal-cultura-pop-c01..c07.

  python3 episodes/natal-cultura-pop/build_storyboards.py

Todos os tempos aqui são em SEGUNDOS da narração (os do captions.json); o atraso da voz (cartela) entra ao salvar.
"""
import json
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "natal-cultura-pop"
RED, CY, AMB, VERDE = "#FF5A50", "#7FE3F2", "#FFC46B", "#2E7D4F"
CRED = json.loads((ROOT / f"episodes/{SLUG}/creditos.json").read_text())
NEVE, CHAO, MADEIRA = "#E8EEF4", "#2A313B", "#6B4A2C"

# Os tempos foram marcados na 1ª gravação (tempos-base.json). Se a narração for regravada, cada tempo é levado para a
# mesma palavra na gravação nova; onde o texto mudou, interpola entre as palavras vizinhas.
BASE = json.loads((ROOT / f"episodes/{SLUG}/tempos-base.json").read_text())
MAPA = [(0, 0)]


def carrega_mapa(n):
    novas = json.loads((ROOT / f"episodes/{SLUG}-c0{n}/audio/captions.json").read_text())
    velhas = BASE[f"c0{n}"]
    pts = [(0, 0)]
    for a, b, k in SequenceMatcher(None, [w[0] for w in velhas], [w["text"].strip() for w in novas], autojunk=False).get_matching_blocks():
        for i in range(k):
            pts += [(velhas[a + i][1], novas[b + i]["startMs"]), (velhas[a + i][2], novas[b + i]["endMs"])]
    MAPA[:] = sorted(set(pts))


def ms(s):
    t = s * 1000
    antes = [p for p in MAPA if p[0] <= t][-1] if t > 0 else MAPA[0]
    depois = next((p for p in MAPA if p[0] > t), None)
    if depois is None or t < 0: return round(antes[1] + t - antes[0])
    return round(antes[1] + (t - antes[0]) * (depois[1] - antes[1]) / (depois[0] - antes[0]))


def lv(*k): return [dict(atMs=ms(a), value=v) for a, v in k]
def T(a, b, t, **k): return dict(startMs=ms(a), endMs=ms(b), text=t, **k)
def L(a, b, t, x=770, y=230, **k): return T(a, b, t, position="free", x=x, y=y, **k)
def S(i, a, dur=None, **k): return dict(id=i, atMs=ms(a), **({"durationMs": round(dur * 1000)} if dur else {}), **k)
def pin(lon, lat, t, a, b=None, **k): return dict(at=[lon, lat], text=t, atMs=ms(a), **({"untilMs": ms(b)} if b else {}), **k)
def conta(de, ate, a, b, **k): return dict({"from": de, "to": ate, "startMs": ms(a), "endMs": ms(b)}, **k)
def mv(*k): return [dict(atMs=ms(a), position=p) for a, p in k]


class Cap:
    def __init__(s, n, delay, fim, layers, cartela=None):
        carrega_mapa(n)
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
def tv(c, f, x, z, h=.86, r=0, y=.55):
    """televisão de tubo com uma imagem real na tela"""
    w = h * 1.5
    return [bloco([w + .55, .5, .7], [x, .27, z], MADEIRA), bloco([w + .3, h + .32, .6], [x, y + h / 2 + .06, z], "#4A3524"),
            dict(type="image", image=c.img(f), height=h, position=[x, y, z + .37], rotationY=r), luz([x, y + h / 2, z + 1.5], "#BFD8FF", 7, 3.6)]
def arvore(x, z, h=2.1): return [pinheiro(x, z, h), luz([x + .1, h * .55, z + .7], "#FFC46B", 5, 2.6), bloco([.09, 0, 0], [x, h + .06, z], "#FFD36B", shape="sphere", glow=1.6)]


NOITE = dict(key="#A8BEE8", rim="#6E8AC4", background="#0A0F1A", level=[dict(atMs=0, value=.7)], ambient=1.1)
CASA = dict(key="#FFCB94", rim="#8FA8D8", background="#17131A", level=[dict(atMs=0, value=.75)], ambient=.5)

# 1 ------------------------------------------------------------------ abertura
c = Cap(1, 0, 55.6, dict(lightAt=[35600, 38600, 40900, 44300]))
c.foto("casa", 3.1, "casa1", (.5, .5, 1.05), (.5, .5, 1.28), look="noite")
c.globo("longe", 6.55, [(2.8, -60, 47, 1.9, .05), (6.8, -12, 48, 1.25, .15)], (120, -20), clouds=lv((0, .2)), exposure=1.3,
        pins=[pin(-87.7, 42.1, "Kevin", 2.9, 5.0, color=AMB, size=22, side="left"), pin(2.35, 48.86, "A família", 3.6, size=22)],
        routes=[dict(points=[[-87.7, 42.1], [-60, 52], [-25, 54], [2.35, 48.86]], startMs=ms(2.9), endMs=ms(5.2), airplane=True)])
c.maq("tv", 11.8, [2.7, 1.5, 6.6], [-.3, 1.15, 3.3], [.1, 1.05, 0],
      [*tv(c, "final", 0, -.4, 1.0), modelo("furn.lampRoundFloor", [-1.75, .02, -.4], 1.9), luz([-1.7, 1.7, .1], "#FFB35C", 6, 3), modelo("furn.loungeSofa", [1.9, .02, .9], .9, -1.9)],
      dict(radius=2.7, color="#3A3038"), CASA, fov=31, blur=1.2, focusAt=[0, 1, 0])
c.foto("preto_branco", 15.8, "final", (.45, .45, 1.08), (.45, .4, 1.35))
c.maq("falso", 22.2, [-2.6, 1.6, 7.4], [.7, 1.8, 6.6], [.45, 1.15, 0],
      [host("detetive", [-.95, .02, .2], (0, "parado"), (18.0, "apontando"), (20.4, "em_panico"), scale=.86, lit=.14), modelo("furn.desk", [.55, .02, -.2], .85), placa("CENA 1 · DIA 1", [.55, .92, .15], 1.45, .5, 54, fromMs=ms(19.3)),
       bloco([.05, 2.2, .05], [2.0, 1.1, -.9], "#7F8894"), bloco([.5, .32, .4], [1.95, 2.25, -.75], "#11151C"), luz([1.5, 2.0, .2], "#FFF1D6", 9, 4.5)],
      dict(radius=2.7, color="#242A33"), dict(ambient=.3, beam=.24, key="#E8EDF6"), fov=30, blur=1.4)
c.foto("poster", 24.4, "poster46", (.5, .5, 1.02), (.5, .5, 1.12), layout="card")
c.maq("cozinha", 27.45, [-2.4, 1.7, 6.8], [1.4, 1.5, 6.0], [.1, .95, 0],
      [modelo("furn.kitchenStove", [-1.5, .02, -.7], 1.0), modelo("furn.kitchenSink", [-.4, .02, -.7], 1.0), modelo("furn.kitchenFridgeBuiltIn", [1.6, .02, -.7], 2.1), dict(type="image", image=c.img("george_mary"), height=.62, position=[-.35, 1.06, -.45]),
       luz([-.3, 1.5, .5], "#BFD8FF", 5, 2.6), modelo("lp.goblin", [.55, .02, .6], .95, 3.5), modelo("lp.goblin", [-1.2, .02, .8], .8, 2.6)],
      dict(radius=2.6, color="#39424E"), dict(key="#C9FFD8", rim="#7CF0B8", ambient=.5, level=lv((0, .7))), fov=31, blur=1.2)
c.foto("ny", 31.2, "rockefeller", (.5, .62, 1.05), (.5, .5, 1.22), look="vivo")
c.foto("fbi", 35.4, "hoover", (.5, .45, 1.03), (.5, .4, 1.14), layout="card", look="contraste")
c.foto("q_vizinho", 38.4, "pa", (.5, .5, 1.06), (.45, .5, 1.24), look="noite")
c.foto("q_homem", 40.75, "george", (.5, .35, 1.1), (.5, .3, 1.4), look="escuro")
c.foto("q_south", 44.1, "parker_stone", (.5, .45, 1.04), (.5, .42, 1.16))
c.maq("promessa", 50.9, [1.7, 1.6, 7.6], [.5, 1.35, 5.4], [.75, .95, 0],
      [bloco([1.1, .7, .8], [0, .37, 0], "#3A4350"), bloco([.62, .02, .82], [0, .74, 0], "#F4EFE6", rotationY=.25), bloco([.42, .012, .05], [0, .756, -.2], RED, rotationY=.25), luz([0, 1.35, .5], "#FFD9A0", 7, 2.6, fromMs=ms(46.7)),
       host("padrao", [-1.15, .02, -.2], (0, "parado"), (47.6, "em_panico"), scale=.84, lit=.08)],
      dict(radius=2.2, color="#242A33"), dict(level=lv((43.8, .02), (44.7, .55), (46.6, .5), (47.4, 1)), ambient=.22, beam=.24, focus=[0, .8, 0]), fov=30, blur=1.2, focusAt=[0, .8, 0])
c.foto("pista", 55.6, "casa1", (.5, .5, 1.3), (.5, .55, 1.75), look="noite")
c.tx = [T(.35, 2.95, "Esqueceram de Mim", eyebrow="A casa de verdade", size=44), T(7.0, 9.4, "Paris", eyebrow="Enquanto isso", size=52),
        T(12.3, 15.6, "Outro filme", eyebrow="Dentro do filme", size=52), L(16.2, 19.0, "O gângster?", x=740, y=170, size=42), L(19.2, 22.0, "Filmado em um dia", x=740, y=170, size=36),
        T(24.55, 27.3, "Gremlins", eyebrow="1984 · a TV da cozinha", size=50), T(27.65, 31.0, "Esqueceram de Mim 2", eyebrow="1992", size=44), T(31.4, 35.2, "Relatório do FBI", eyebrow="1947", size=46),
        T(35.55, 38.25, "Por que tem nome de fantasma?", position="top", size=36), T(38.55, 40.6, "Quem é ele?", position="top", size=40), T(40.85, 43.95, "South Park era um cartão?", position="top", size=36),
        L(44.35, 47.0, "Foi um fracasso", x=700, y=210, eyebrow="Guarde essa", eyebrowColor="accent", size=44), L(47.25, 50.7, "Um papel esquecido", x=700, y=210, color="accent", size=40), T(51.4, 55.2, "A primeira pista", eyebrow="Está nesta casa", size=46)]
c.so = [S("impacto", .05), S("passagem", 2.9), S("motor", 3.2, 2.4, volume=.5), S("clique", 6.9), S("passagem", 11.5), S("passagem", 15.6), S("clique", 19.3), S("impacto", 22.4, volume=.7), S("passagem", 27.3), S("impacto", 31.4, volume=.7),
        S("toque", 35.6), S("toque", 38.6), S("toque", 40.9), S("subida", 42.5, 1.7), S("impacto", 44.3), S("impacto", 47.4, volume=.7), S("passagem", 50.8)]
c.salva("Não é o filme do gângster")

# 2 ------------------------------------------------------------------ a casa
c = Cap(2, 1.9, 90.5, dict(already=4), 1)
c.foto("casa3", 2.65, "casa3", (.5, .5, 1.05), (.5, .5, 1.16))
c.foto("warner", 6.75, "warner", (.5, .3, 1.05), (.5, .25, 1.22))
c.maq("orcamento", 14.6, [-2.4, 1.6, 7.3], [1.2, 1.9, 6.5], [.5, 1.1, 0],
      [dict(type="crowd", models=["lp.coin"], height=.42, area=[2.6, 2.6], round=True, max=70, clear=.9, natural=False, count=lv((6.5, 12), (10.5, 70)), position=[-.5, .02, 0]),
       host("padrao", [-.5, .02, 0], (0, "parado"), (8.8, "em_panico"), scale=.86, lit=.1), placa("US$ 10 mi", [1.45, .02, .2], 1.3, .42, 60, untilMs=ms(8.3)), placa("US$ 14,7 mi", [1.45, .02, .2], 1.5, .48, 60, bg="#8E2B2B", fromMs=ms(8.3))],
      dict(radius=2.6), dict(level=lv((0, .9), (12.7, .9), (13.5, .03)), ambient=.32, beam=.2, focus=[0, .8, 0]), fov=31, blur=1.2)
c.foto("fox", 22.55, "fox", (.45, .5, 1.05), (.55, .5, 1.22))
c.maq("fora", 26.4, [2.4, 1.6, 7.2], [-.8, 1.7, 6.6], [0, 1.0, 0],
      [modelo("furn.tableRound", [0, .02, 0], .8), modelo("lp.pizza", [0, .82, 0], .16), host("padrao", [-1.05, .02, .1], (0, "em_panico"), (24.5, "apontando"), scale=.78, lit=.2),
       host("jornalista", [1.5, .02, .3], (0, "andando"), scale=.78, lit=.16, moves=mv((22.8, [.95, .02, .2]), (24.3, [3.2, .02, .6])), untilMs=ms(24.35)),
       host("aviador", [2.9, .02, .4], (0, "andando"), (25.7, "parado"), scale=.78, lit=.2, flip=True, moves=mv((24.4, [3.0, .02, .5]), (25.7, [1.05, .02, .2])), fromMs=ms(24.4)), luz([0, 1.6, .7], "#FFB35C", 6, 3)],
      dict(radius=2.7, color="#3A3038"), CASA, fov=31, blur=1.4)
c.foto("bilheteria", 32.0, "casa4", (.5, .5, 1.06), (.52, .5, 1.24), look="vivo")
c.foto("culkin", 40.3, "culkin", (.5, .4, 1.02), (.5, .36, 1.16), layout="card")
c.globo("winnetka", 44.8, [(40.0, -92, 40, 1.0, .1), (44.2, -87.75, 42.0, .26, .45)], (-60, 5), clouds=lv((40, .4), (43, .1)), countries=["United States of America"], pins=[pin(-87.73, 42.1, "Winnetka", 41.6, size=22)])
c.maq("ginasio", 49.85, [3.0, 2.5, 8.2], [-1.2, 2.1, 7.0], [0, 1.0, 0],
      [bloco([5.6, .04, 3.4], [0, .03, 0], "#B9823F"), bloco([5.3, .012, .05], [0, .06, 1.4], "#F4EFE6"), bloco([.05, .012, 3.2], [0, .06, 0], "#F4EFE6"), bloco([.08, 2.1, .08], [2.45, 1.05, -.9], "#7F8894"), bloco([.95, .6, .05], [2.2, 2.05, -.9], "#F4EFE6", rotationY=-.5), bloco([.2, .04, .2], [2.05, 1.8, -.72], RED, shape="cylinder"),
       bloco([2.5, .06, 1.9], [-.5, .08, 0], "#7A2F33"), bloco([2.5, 1.5, .08], [-.5, .8, -.95], "#C9B48A"), bloco([.08, 1.5, 1.9], [-1.75, .8, 0], "#B8A27A"), modelo("furn.loungeSofa", [-.75, .11, -.55], .62), modelo("furn.lampRoundFloor", [.45, .11, -.6], 1.25), luz([-.4, 1.2, .3], "#FFB35C", 6, 2.6), modelo("furn.speaker", [1.35, .05, .7], .6), host("explorador", [1.7, .05, .5], (0, "apontando"), scale=.62, lit=.2, flip=True)],
      dict(shape="box", size=[6.2, 3.8], color=CHAO), dict(ambient=.45, focus=[0, .7, 0], angle=.62), fov=32, blur=1.2)
c.maq("piscina", 54.0, [-2.6, 2.4, 7.4], [1.0, 2.0, 6.4], [0, .8, 0],
      [bloco([4.4, .5, .12], [0, .27, -1.25], "#C7D4DC"), bloco([4.4, .22, .12], [0, .13, 1.25], "#C7D4DC"), bloco([.12, .5, 2.5], [-2.2, .27, 0], "#C7D4DC"), bloco([.12, .5, 2.5], [2.2, .27, 0], "#C7D4DC"),
       bloco([4.3, .3, 2.4], [0, .17, 0], "#2F7FB5", moves=mv((49.8, [0, .02, 0]), (52.6, [0, .19, 0]))), modelo("furn.cabinetBedDrawerTable", [-1.3, .22, -.5], .6, .4, tilt=lv((49.8, .1), (52, -.12), (54, .1))), modelo("lp.barrel", [1.35, .2, -.4], .75, tilt=lv((49.8, -.2), (52, .15), (54, -.1))), modelo("furn.lampRoundTable", [.7, .3, .5], .4, tilt=lv((49.8, .4), (52, .1), (54, .45))),
       host("padrao", [0, .1, .1], (0, "em_panico"), scale=.72, lit=.18)],
      dict(shape="box", size=[5.2, 3.3], color=CHAO), dict(key="#CFE4FF", rim="#6EC3E8", ambient=.5, focus=[0, .5, 0], angle=.6), fov=31, blur=1.2)
c.foto("quadra", 58.15, "ginasio", (.5, .55, 1.04), (.5, .5, 1.18))
c.foto("aranha", 61.45, "aranha", (.5, .5, 1.05), (.5, .5, 1.3), look="escuro")
c.foto("columbus", 65.95, "columbus", (.5, .4, 1.02), (.5, .38, 1.14), layout="card")
c.foto("chevy", 72.35, "chevy", (.5, .4, 1.04), (.5, .38, 1.2))
c.maq("velho", 78.7, [-2.2, 1.4, 7.4], [.8, 1.5, 6.0], [.35, 1.0, 0],
      [bloco([4.6, .05, 3.2], [0, .04, 0], NEVE), pinheiro(-1.9, -.9, 2.0), pinheiro(1.9, -.8, 1.7), modelo("lp.hooded_adventurer", [-.55, .07, -.4], 1.75, .15), bloco([.05, 1.35, .05], [.1, .75, -.05], MADEIRA, tilt=lv((0, -.12))), bloco([.42, .42, .04], [.18, .28, -.02], "#9AA7B4"),
       modelo("lp.fence", [1.2, .06, .75], .5), modelo("lp.mini_male_b", [1.05, .07, 1.1], .62, 3.6), modelo("lp.mini_female_c", [1.6, .07, 1.05], .58, 3.8), luz([-.7, 1.2, -1.2], "#7FA0FF", 8, 4)],
      dict(shape="box", size=[4.8, 3.4], color=CHAO), dict(NOITE, level=lv((72, .05), (74.9, .1), (75.8, .8)), ambient=.7), fov=30, blur=1.4)
c.foto("marley", 84.25, "leech_marley2", (.5, .35, 1.03), (.5, .3, 1.2), layout="card")
c.foto("ligacao", 90.5, "george", (.5, .35, 1.08), (.5, .32, 1.3), look="escuro")
c.tx = [T(.3, 2.5, "1990", eyebrow="Esqueceram de Mim", size=56), T(2.85, 6.6, "Menos de US$ 10 milhões", eyebrow="O combinado", size=42), L(12.0, 14.3, "Cancelado", stamp=True, x=790, y=230, size=40),
        T(14.8, 18.3, "John Hughes", eyebrow="Roteirista", size=46), T(18.5, 22.3, "Cópia escondida", eyebrow="Entregue à Fox", size=44), T(26.7, 31.7, "US$ {n} milhões", eyebrow="Bilheteria", size=50, counter=conta(18, 470, 29.4, 31.2)),
        T(32.3, 37.8, "US$ 110 mil", eyebrow="Macaulay Culkin, 1990", size=46), T(38.0, 40.1, "US$ 4,5 milhões", eyebrow="Dois anos depois", color="primary", size=46),
        T(54.1, 57.9, "Primeira classe", eyebrow="Quadra de outra escola", size=44), T(58.4, 61.2, "Sem truque", eyebrow="Tarântula", size=46), T(61.65, 65.7, "Chris Columbus", eyebrow="Guarde esse nome", size=46),
        T(66.2, 72.0, "Chevy Chase", eyebrow="Férias Frustradas de Natal", size=46), L(75.0, 78.4, "Assassino?", x=780, y=170, size=44), T(79.0, 84.0, "Marley", eyebrow="Um Conto de Natal, 1843", size=52), T(84.45, 87.2, "O homem da TV", size=46), T(87.4, 90.1, "Já chego nele", color="primary", size=44)]
c.so = [S("impacto", .05), S("clique", 8.3), S("subida", 11.0, 1.7), S("impacto", 13.0), S("carimbo", 12.0, volume=.8), S("passagem", 14.4), S("clique", 18.6), S("toque", 24.4), S("subida", 29.3, 1.8), S("impacto", 31.2, volume=.7), S("impacto", 38.0, volume=.8),
        S("passagem", 40.2), S("toque", 41.6), S("clique", 47.0), S("passagem", 49.8), S("passagem", 53.9), S("impacto", 60.1, volume=.8), S("toque", 61.7), S("vento", 72.3, 6.2, volume=.8), S("impacto", 75.8), S("impacto", 79.0, volume=.7), S("toque", 84.5)]
c.salva("A casa que cabia numa escola")

# 3 ------------------------------------------------------------------ o fantasma
c = Cap(3, 1.9, 105.7, dict(already=4, pay=[dict(layer=1, atMs=90200)]), 1)
c.globo("londres", 3.55, [(-.3, -6, 50, 1.1, .1), (3.4, -.6, 51.3, .27, .45)], (110, 0), clouds=lv((0, .5), (2.5, .2)), exposure=1.3, countries=["United Kingdom"], pins=[pin(-.12, 51.5, "Londres", .4, size=24)])
c.foto("dickens", 8.55, "dickens", (.42, .45, 1.05), (.4, .42, 1.2))
c.foto("strand", 11.3, "strand", (.5, .5, 1.06), (.5, .5, 1.24), look="sepia")
c.maq("visita", 18.75, [2.6, 1.7, 7.2], [-.4, 1.5, 5.9], [.1, 1.0, 0],
      [modelo("furn.bedDouble", [-1.15, .02, -.2], .75, .5), modelo("lp.mini_male_e", [-.95, .55, -.1], .8, .9), bloco([.05, 2.0, .9], [2.0, 1.02, -.7], "#3E2C1E", rotationY=.9),
       modelo("lp.ghost", [1.0, .3, .1], 1.0, -.5, fromMs=ms(14.2), moves=mv((14.2, [1.9, .3, -.5]), (16.2, [.75, .35, .25]))), luz([1.0, 1.2, .8], "#9FE8FF", 9, 3.4, fromMs=ms(14.2)), modelo("furn.lampRoundTable", [-2.0, .02, .6], .5), luz([-1.9, .7, .8], "#FFB35C", 3, 1.8)],
      dict(radius=2.7, color="#2A2630"), dict(NOITE, level=lv((11, .5), (14, .35), (17.6, .15)), ambient=.8), fov=30, blur=1.2)
c.foto("jacob", 24.0, "leech_marley", (.5, .35, 1.02), (.45, .3, 1.24), layout="card")
c.foto("livro", 31.6, "carol_titulo", (.5, .5, 1.04), (.5, .5, 1.2))
c.maq("molde", 39.6, [-3.0, 1.9, 8.2], [2.2, 1.9, 7.4], [0, .95, 0],
      [*[bloco([.62, .4, .62], [x, .22, 0], "#3A4350", shape="cylinder") for x in (-1.9, 0, 1.9)], modelo("lp.chest", [-1.9, .44, 0], .7), luz([-1.9, 1.6, .8], "#8FB4FF", 6, 2.4, fromMs=ms(33.6)), modelo("lp.ghost_skull", [0, .5, 0], .8, 0), luz([0, 1.6, .8], "#9FE8FF", 7, 2.4, fromMs=ms(35.8)),
       pinheiro(1.9, 0, 1.3) | dict(position=[1.9, .44, 0]), luz([1.9, 1.6, .8], "#FFC46B", 8, 2.6, fromMs=ms(37.3)), placa("FECHADO", [-1.9, .02, .95], 1.35, .36, 54), placa("SUSTO", [0, .02, .95], 1.1, .36, 54, fromMs=ms(35.7)), placa("MUDA TUDO", [1.9, .02, .95], 1.5, .36, 52, fromMs=ms(37.2))],
      dict(shape="box", size=[6.4, 3.0], color=CHAO), dict(ambient=.35, level=lv((31, .25)), focus=[0, .8, 0], angle=.62), fov=31, blur=1.0)
c.foto("dezenas", 43.6, "vhs", (.5, .5, 1.05), (.55, .5, 1.2))
c.foto("scrooge", 48.6, "carol_capa", (.5, .45, 1.03), (.5, .5, 1.16), layout="card")
c.foto("barks", 54.6, "barks", (.5, .4, 1.03), (.5, .36, 1.16), layout="card")
c.maq("cofre", 61.2, [2.4, 2.0, 7.0], [-1.0, 1.7, 6.0], [.3, .9, 0],
      [dict(type="crowd", models=["lp.coin"], height=.36, area=[3.4, 3.4], round=True, max=170, natural=False, count=lv((54.6, 40), (57.5, 170)), position=[0, .02, 0]), bloco([1.5, .5, 1.1], [0, .26, 0], "#D9A441", shape="cylinder"), modelo("lp.chest", [-1.75, .02, -.5], .8, .5),
       host("padrao", [.1, .5, .1], (0, "parado"), (56.0, "pulando"), (59.6, "apontando"), scale=.78, lit=.18), luz([.2, 1.4, 1.0], "#FFD36B", 7, 3)],
      dict(radius=2.5, color="#3A3038"), dict(key="#FFE0A0", ambient=.4), fov=31, blur=1.2)
c.foto("grinch", 66.4, "whoville", (.4, .5, 1.05), (.55, .5, 1.25), look="vivo")
c.foto("carrey", 69.6, "carrey", (.5, .4, 1.05), (.5, .36, 1.2))
c.maq("tortura", 78.2, [-2.5, 1.7, 7.3], [1.2, 1.7, 6.5], [.35, 1.1, 0],
      [host("soldado_guerra", [-1.35, .02, .1], (0, "parado"), (72.4, "apontando"), scale=.9, lit=.16), modelo("furn.chairModernCushion", [.45, .02, -.1], .85, -.5), host("padrao", [.5, .3, .15], (0, "parado"), (73.2, "em_panico"), scale=.72, lit=.18), modelo("furn.bathroomMirror", [1.75, .75, -.6], 1.1, -.4), bloco([.9, .75, .4], [1.75, .39, -.6], "#C7D4DC"),
       bloco([.3, .5, .3], [1.6, .98, -.35], VERDE, shape="cylinder"), luz([1.6, 1.8, .4], "#9CFF9A", 6, 2.6)],
      dict(radius=2.7, color="#2C3A30"), dict(ambient=.35, beam=.22), fov=31, blur=1.4)
c.foto("rua", 82.55, "rua", (.5, .5, 1.05), (.5, .48, 1.22), look="noite")
c.foto("sozinho", 86.3, "arvore_neve", (.5, .5, 1.24), (.5, .5, 1.05), look="noite")
c.maq("abraco", 93.2, [2.4, 1.6, 7.2], [-.6, 1.4, 5.8], [.1, .9, 0],
      [bloco([4.6, .05, 3.2], [0, .04, 0], NEVE), modelo("lp.building_a", [-1.6, .06, -.9], 1.9, .3), luz([-1.1, .9, .2], "#FFB35C", 9, 3.2), modelo("lp.hooded_adventurer", [.1, .07, .2], 1.15, .7, moves=mv((86, [1.4, .07, .5]), (88.2, [.25, .07, .25]))), modelo("lp.mini_male_c", [-.45, .07, .2], 1.05, 1.4), modelo("lp.mini_female_a", [-.2, .07, .7], .62, 1.2), pinheiro(1.9, -.9, 1.7)],
      dict(shape="box", size=[4.8, 3.4], color=CHAO), dict(NOITE, key="#FFD9B0", level=lv((85, .5), (89, .95)), ambient=.8), fov=30, blur=1.2)
c.foto("mesmo", 96.7, "final", (.5, .5, 1.05), (.45, .45, 1.2))
c.foto("banqueiro", 101.1, "banqueiro", (.5, .45, 1.04), (.5, .4, 1.2))
c.foto("contrario", 105.7, "george", (.5, .35, 1.06), (.5, .3, 1.24))
c.tx = [T(.3, 3.3, "1843", eyebrow="Outubro", size=56), T(3.75, 8.3, "Charles Dickens", eyebrow="31 anos", size=46), T(8.75, 11.1, "Seis semanas", eyebrow="Para escrever tudo", size=46), L(14.0, 17.2, "Uma visita", x=800, y=150, size=42), L(17.4, 18.65, "Morto", x=800, y=150, color="accent", size=44),
        T(19.0, 23.7, "Jacob Marley", eyebrow="O antigo sócio", size=46), T(24.15, 26.7, "19 de dezembro", eyebrow="1843", size=46), T(26.9, 28.6, "6.000 cópias", size=50), T(28.8, 31.3, "Esgotado", eyebrow="Em cinco dias", color="primary", size=50),
        T(31.9, 34.9, "O molde", position="top", size=44), T(42.1, 43.4, "Outra roupa", size=44), T(45.9, 48.4, "Scrooge", eyebrow="O avarento de Dickens", size=50), T(48.85, 54.4, "Carl Barks", eyebrow="1947 · Pato Donald", size=46), L(58.0, 61.0, "Tio Patinhas", x=800, y=170, eyebrow="Lá, Uncle Scrooge", size=42),
        T(61.45, 66.2, "O Grinch", eyebrow="Cenário do filme de 2000", size=50), T(66.6, 69.4, "Até 2h30 por dia", eyebrow="Jim Carrey, na maquiagem", size=44), L(72.5, 75.1, "Treino militar", x=800, y=130, size=40), L(75.3, 78.0, "Para um filme infantil", x=740, y=130, size=34),
        T(78.5, 82.3, "O velho Marley", eyebrow="O vizinho do Kevin", size=46), T(82.75, 86.1, "Todos evitam", size=44), L(90.0, 93.0, "Nunca foi fantasma", x=720, y=130, color="primary", size=38), T(93.5, 96.5, "O mesmo molde", eyebrow="O filme da TV", size=46), T(96.9, 100.9, "Senhor Potter", eyebrow="O Scrooge da cidade", size=46), T(101.3, 105.3, "O contrário", size=48)]
c.so = [S("impacto", .05, volume=.7), S("vento", 0, 3.4, volume=.6), S("passagem", 11.1), S("vento", 13.8, 4.5, volume=.8), S("impacto", 17.4), S("impacto", 19.0, volume=.6), S("carimbo", 28.8, volume=.6), S("toque", 33.6), S("toque", 35.8), S("toque", 37.3), S("passagem", 43.5), S("clique", 56.0), S("impacto", 58.0, volume=.6), S("passagem", 61.0),
        S("impacto", 72.4, volume=.7), S("passagem", 78.0), S("subida", 87.8, 1.9), S("impacto", 90.1), S("passagem", 93.0), S("impacto", 101.3, volume=.6)]
c.salva("O vizinho com nome de fantasma")

# 4 ------------------------------------------------------------------ George
c = Cap(4, 1.9, 87.6, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=1700)]), 2)
c.foto("george", 3.0, "george", (.5, .35, 1.05), (.5, .3, 1.2))
c.foto("stewart", 5.2, "stewart", (.5, .4, 1.03), (.5, .36, 1.12), layout="card")
c.foto("poster", 10.25, "poster46", (.5, .5, 1.02), (.5, .4, 1.2), layout="card")
c.foto("vida", 14.65, "danca", (.5, .5, 1.05), (.5, .45, 1.22))
c.foto("ruina", 19.95, "ruina", (.5, .45, 1.06), (.5, .4, 1.3), look="escuro")
c.foto("clarence", 23.85, "clarence", (.5, .35, 1.02), (.5, .32, 1.16), layout="card")
c.maq("avesso", 29.8, [-2.8, 1.8, 7.8], [2.0, 1.8, 7.0], [0, 1.0, 0],
      [bloco([.04, 2.2, 2.2], [0, 1.12, -.2], "#8FA8C8"), host("pirata", [-1.4, .02, 0], (0, "parado"), (26.0, "em_panico"), scale=.84, lit=.1), luz([-1.4, 1.6, 1.0], "#FF6A5A", 7, 2.6), placa("O MAL QUE FEZ", [-1.45, .02, 1.05], 1.8, .4, 54, bg="#5A1E1E", fromMs=ms(25.4)),
       host("padrao", [1.4, .02, 0], (0, "parado"), (28.2, "pulando"), scale=.84, lit=.1, flip=True), luz([1.4, 1.6, 1.0], "#FFD36B", 8, 2.6, fromMs=ms(28.0)), placa("O BEM QUE FEZ", [1.45, .02, 1.05], 1.8, .4, 54, bg="#1F5A38", fromMs=ms(28.0))],
      dict(shape="box", size=[5.4, 3.0], color=CHAO), dict(ambient=.3, level=lv((23, .45)), focus=[0, .9, 0], angle=.6), fov=31, blur=1.0)
c.foto("neve", 31.75, "neve", (.5, .5, 1.06), (.5, .5, 1.22))
c.foto("flocos", 39.5, "flocos", (.5, .5, 1.05), (.5, .5, 1.25))
c.maq("receita", 46.6, [2.6, 1.8, 7.3], [-1.2, 1.7, 6.6], [.2, 1.0, 0],
      [dict(type="fan", position=[-2.1, .02, .1], rotationY=0, scale=.85, power=lv((39, 0), (43.0, .2), (43.8, 1))), host("explorador", [-.85, .02, .35], (0, "segurando"), (44.2, "apontando"), scale=.8, lit=.18), bloco([.14, .55, .14], [-1.35, .3, .85], RED, shape="cylinder"),
       bloco([2.2, .1, 2.2], [1.2, .06, 0], NEVE, fromMs=ms(43.6)), modelo("lp.tree_pine_tall", [1.7, .1, -.6], 2.0), modelo("lp.tree_pine", [.7, .1, -.9], 1.3), dict(type="crowd", models=["lp.rock_small"], height=.12, area=[2.4, 2.0], max=60, natural=False, count=lv((43.0, 0), (45.8, 60)), position=[1.2, .1, 0]),
       placa("ESPUMA", [-.1, .02, 1.45], .95, .32, 46, fromMs=ms(40.5)), placa("SABÃO", [.9, .02, 1.45], .85, .32, 46, fromMs=ms(41.6)), placa("AÇÚCAR", [1.85, .02, 1.45], .95, .32, 46, fromMs=ms(42.2))],
      dict(shape="box", size=[5.4, 3.4], color=CHAO), dict(key="#DCEBFF", ambient=.5, angle=.6), fov=31, blur=1.0)
c.foto("vaga", 51.65, "pa", (.5, .5, 1.05), (.45, .5, 1.25), look="noite")
c.foto("cotado", 60.0, "stewart", (.5, .36, 1.2), (.5, .33, 1.03), layout="card")
c.foto("origem", 63.25, "par", (.5, .5, 1.05), (.5, .45, 1.2), look="sepia")
c.maq("recusas", 68.9, [-2.4, 1.7, 7.2], [1.3, 1.6, 6.3], [.3, 1.0, 0],
      [host("jornalista", [-1.1, .02, .2], (0, "segurando"), (67.4, "em_panico"), scale=.84, lit=.16), *[bloco([.42, .9, .5], [.2 + i * .78, .47, -.4], "#4A5563") for i in range(3)], *[placa("NÃO", [.2 + i * .78, 1.0, -.2 + i * .02], .62, .34, 54, bg="#8E2B2B", fromMs=ms(a)) for i, a in enumerate((65.6, 66.4, 67.4))], bloco([.4, .22, .55], [-.35, .13, .95], "#F4EFE6")],
      dict(radius=2.6), dict(ambient=.35, beam=.2), fov=31, blur=1.3)
c.foto("livrinho", 75.4, "conto", (.5, .5, 1.02), (.5, .45, 1.2), layout="card")
c.globo("hollywood", 80.0, [(75.1, -90, 39, 1.25, .1), (79.8, -116, 35.5, .5, .4)], (60, 0), clouds=lv((75, .2)), exposure=1.35, countries=["United States of America"], routes=[dict(points=[[-74, 40.7], [-95, 42], [-118.3, 34.1]], startMs=ms(75.7), endMs=ms(78.6), color=AMB)], pins=[pin(-74, 40.7, "Nova York", 75.6, 77.8, size=20), pin(-118.3, 34.1, "Hollywood", 78.2, size=22, side="left")])
c.foto("nasceu", 83.0, "carta", (.5, .5, 1.04), (.5, .45, 1.2))
c.foto("denovo", 87.6, "vhs", (.55, .5, 1.25), (.5, .5, 1.06), look="escuro")
c.tx = [T(1.6, 2.85, "George Bailey", size=48), T(3.2, 5.05, "James Stewart", eyebrow="O ator", size=46), T(8.0, 10.1, "1946", size=56),
        T(10.6, 14.4, "Os sonhos? Depois", eyebrow="George", size=42), T(14.9, 19.7, "Véspera de Natal", size=44), T(20.15, 23.6, "Clarence", eyebrow="Um anjo sem asas", size=48),
        T(31.95, 35.4, "Floco de milho", eyebrow="A neve do cinema", size=46), T(35.6, 39.2, "Barulhento demais", size=44), L(44.0, 46.3, "Silêncio", x=170, y=130, color="primary", size=46), T(46.95, 51.4, "Procura-se um Marley", eyebrow="1990", size=42),
        T(54.6, 59.7, "James Stewart", eyebrow="Um dos cotados", color="primary", size=48), T(60.4, 63.0, "De onde veio?", size=46), L(63.6, 65.5, "Philip Van Doren Stern", x=700, y=130, size=34), T(69.3, 73.1, "200 livrinhos", eyebrow="1943", size=48), T(73.3, 75.2, "Presente de Natal", size=42),
        T(80.2, 82.85, "Era um cartão", size=46), T(83.3, 87.2, "1995", eyebrow="Meio século depois", size=56)]
c.so = [S("impacto", 1.6), S("passagem", 5.0), S("passagem", 19.8), S("toque", 20.3), S("impacto", 25.4, volume=.6), S("impacto", 28.0, volume=.7), S("clique", 33.6), S("clique", 40.5), S("clique", 41.6), S("clique", 42.2), S("vento", 43.4, 3.0, volume=.7), S("subida", 52.7, 1.8), S("impacto", 54.7), S("carimbo", 65.6, volume=.6), S("carimbo", 66.4, volume=.7), S("carimbo", 67.4, volume=.8), S("passagem", 75.3), S("impacto", 80.2, volume=.6), S("subida", 81.5, 1.6), S("impacto", 83.3, volume=.8)]
c.salva("Quem é o homem na TV")

# 5 ------------------------------------------------------------------ o cartão
c = Cap(5, 1.9, 108.3, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=33500)]), 3)
c.maq("graden", 7.4, [-2.3, 1.7, 7.0], [1.2, 1.5, 5.8], [.35, 1.0, 0],
      [modelo("furn.desk", [.4, .02, -.1], .85), modelo("furn.computerScreen", [.85, .87, -.2], .55), bloco([.62, .12, .36], [.15, .93, .12], "#14181F"), bloco([.1, .125, .37], [.15, .935, .12], RED), bloco([.63, .125, .08], [.15, .935, .12], RED), host("jornalista", [-1.1, .02, .2], (0, "parado"), (3.2, "apontando"), scale=.84, lit=.18), *arvore(1.95, -.7, 1.7)],
      dict(radius=2.6), CASA, fov=30, blur=1.3)
c.foto("dupla", 12.4, "parker_stone2", (.5, .45, 1.04), (.5, .42, 1.2))
c.foto("shopping", 17.1, "shopping", (.5, .5, 1.05), (.5, .6, 1.25), look="vivo")
c.maq("meninos", 20.4, [1.8, 1.2, 6.4], [-.8, 1.15, 5.2], [0, .75, 0],
      [bloco([4.4, .05, 2.8], [0, .04, 0], NEVE), *[modelo(m, [-1.2 + i * .8, .07, .3], .95, .1) for i, m in enumerate(("lp.blocky_a", "lp.blocky_d", "lp.blocky_g", "lp.blocky_k"))], pinheiro(-1.9, -.9, 1.7), pinheiro(1.8, -.9, 1.5)],
      dict(shape="box", size=[4.6, 3.0], color=CHAO), dict(NOITE, ambient=1.4, level=lv((0, 1))), fov=30, blur=1.2)
c.maq("copias", 29.3, [-2.2, 2.3, 7.6], [1.6, 3.4, 8.4], [0, .6, 0],
      [bloco([1.0, .5, .6], [0, .27, 0], "#14181F"), bloco([.55, .22, .03], [0, .3, .31], "#F4EFE6"), dict(type="crowd", models=["lp.mini_male_a", "lp.mini_female_b", "lp.mini_male_d", "lp.mini_female_e"], height=.46, area=[5.0, 5.0], round=True, max=260, clear=.85, natural=False, count=lv((20.6, 4), (22.8, 80), (24, 80), (28.6, 260)), position=[0, .02, 0]), luz([0, 1.3, .6], "#FFC46B", 7, 3)],
      dict(radius=2.8), dict(ambient=.45, angle=.6), fov=32, blur=1.0)
c.foto("southpark", 34.8, "parker_stone", (.5, .42, 1.2), (.5, .45, 1.04))
c.foto("simpsons", 42.2, "simpsons_estrela", (.5, .5, 1.05), (.5, .5, 1.24))
c.foto("plano", 48.3, "simpsons_painel", (.5, .5, 1.05), (.45, .5, 1.22))
c.foto("familia", 53.0, "familia_tv", (.5, .5, 1.05), (.5, .5, 1.2), look="sepia")
c.maq("virou", 56.1, [-1.8, 1.5, 6.6], [1.3, 1.6, 6.0], [0, 1.0, 0],
      [*tv(c, "toms2", -.7, -.4, .8), *arvore(1.35, -.2, 1.9), host("cientista", [.55, .02, .7], (0, "parado"), (53.4, "apontando"), scale=.66, lit=.18, flip=True)],
      dict(radius=2.5, color="#3A3038"), CASA, fov=30, blur=1.2)
c.foto("toms", 60.3, "toms", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("elenco", 66.2, "seinfeld", (.5, .4, 1.05), (.5, .38, 1.18))
RELOGIO = lambda extra: [bloco([3.6, 2.4, .12], [0, 1.22, -.8], "#7B6A55"), bloco([.34, 0, 0], [0, 1.25, -.62], "#8A6A3B", shape="sphere"), bloco([.16, .3, .12], [0, 1.62, -.62], "#8A6A3B"), bloco([.03, .03, .12], [0, 1.82, -.7], "#D8D2C6"), modelo("furn.table", [1.25, .02, -.1], .6), *extra]
c.maq("saco", 72.45, [2.2, 1.6, 7.0], [.5, 1.5, 5.2], [.3, 1.15, 0], RELOGIO([host("padrao", [-1.2, .02, .3], (0, "parado"), (69.2, "apontando"), scale=.8, lit=.18)]), dict(radius=2.4, color="#3A3038"), CASA, fov=30, blur=1.0, focusAt=[0, 1.2, -.4])
c.maq("porque", 76.8, [-1.6, 1.5, 5.6], [-.5, 1.5, 4.6], [.1, 1.2, 0], RELOGIO([host("padrao", [-1.0, .02, .4], (0, "em_panico"), scale=.76, lit=.18), host("cientista", [1.0, .02, .6], (0, "apontando"), scale=.84, lit=.18, flip=True)]), dict(radius=2.4, color="#3A3038"), CASA, fov=31, blur=1.0)
c.foto("sala_seinfeld", 81.3, "toms2", (.5, .5, 1.2), (.45, .5, 1.04))
c.foto("poste", 85.1, "poste", (.5, .5, 1.02), (.5, .4, 1.14), layout="card")
c.foto("festa", 89.35, "festivus_forca", (.5, .5, 1.05), (.5, .5, 1.22))
c.foto("governador", 93.05, "mansao_gov", (.5, .5, 1.05), (.52, .5, 1.24))
c.maq("cano", 98.7, [2.6, 1.7, 7.4], [-1.2, 1.6, 6.4], [0, 1.1, 0],
      [bloco([.05, 2.5, .05], [0, 1.27, 0], "#C9D2DA", shape="cylinder"), bloco([.4, .1, .4], [0, .07, 0], "#9AA7B4", shape="cylinder"), host("padrao", [-1.2, .02, .3], (0, "apontando"), scale=.72, lit=.18), host("aviador", [1.2, .02, .3], (0, "pulando"), scale=.72, lit=.18, flip=True), host("detetive", [-.75, .02, -1.0], (0, "parado"), scale=.72, lit=.14), host("jornalista", [.8, .02, -1.0], (0, "parado"), scale=.72, lit=.14)],
      dict(radius=2.4, color="#3A3038"), dict(ambient=.4, beam=.3), fov=30, blur=1.2)
c.foto("decide", 103.75, "tv_velha", (.5, .5, 1.05), (.5, .5, 1.25), look="escuro")
c.foto("ela_fez", 108.3, "final", (.45, .45, 1.2), (.5, .5, 1.05))
c.tx = [L(.2, 3.4, "1995", x=130, y=110, size=56), L(3.7, 7.2, "Brian Graden", x=130, y=110, eyebrow="Executivo da Fox", size=38), T(9.8, 12.2, "Trey Parker e Matt Stone", size=38), T(12.9, 16.9, "Jesus × Papai Noel", eyebrow="O roteiro do cartão", size=44), L(20.9, 25.9, "{n} amigos", x=130, y=110, size=46, counter=conta(0, 80, 21.0, 22.6)), L(26.1, 29.0, "Cópia da cópia", x=130, y=110, size=40),
        T(29.5, 33.1, "Agosto de 1997", size=44), T(33.3, 34.65, "South Park", color="primary", size=52), T(35.0, 38.1, "Os Simpsons", size=48), T(38.3, 42.0, "Dezembro de 1989", eyebrow="Primeiro episódio", size=44), T(44.0, 48.1, "O Natal era o plano B", size=42),
        T(48.8, 52.8, "A TV conta o Natal", size=44), L(53.1, 55.9, "1997", x=880, y=150, size=56), T(56.3, 60.1, "Seinfeld", eyebrow="A lanchonete da série", size=50), T(60.5, 66.0, "Dan O'Keefe", eyebrow="Roteirista, fora da foto", size=44), L(66.5, 69.9, "Festivus", x=800, y=120, size=48), L(70.1, 72.3, "Relógio, saco, prego", x=760, y=120, size=36),
        T(77.0, 81.0, "Entrou na série", eyebrow="Dezembro de 1997", size=44), T(81.5, 84.9, "Zero enfeite", eyebrow="Um poste de alumínio", size=46), T(87.6, 89.2, "De verdade", size=46), T(89.6, 92.9, "Casa do governador", eyebrow="Wisconsin", size=42), L(93.3, 98.4, "23 de dezembro", x=790, y=120, size=40), T(101.4, 103.6, "Ela decide", color="primary", size=48), T(104.2, 107.9, "Foi com este", size=46)]
c.so = [S("impacto", .05, volume=.7), S("clique", 5.6), S("passagem", 12.2), S("impacto", 13.4, volume=.6), S("toque", 17.6), S("subida", 20.6, 2.0), S("clique", 23.6), S("clique", 24.6), S("clique", 26.2), S("clique", 27.2), S("subida", 31.5, 1.8), S("impacto", 33.4), S("passagem", 34.7), S("impacto", 38.3, volume=.6), S("passagem", 53.0), S("impacto", 54.6, volume=.7), S("passagem", 66.1), S("clique", 70.9), S("impacto", 72.7, volume=.5), S("clique", 82.0), S("impacto", 87.8, volume=.6), S("vento", 89.4, 3.4, volume=.6), S("impacto", 101.5), S("subida", 105.8, 2.0)]
c.salva("O cartão que virou South Park")

# 6 ------------------------------------------------------------------ o papel
c = Cap(6, 2.0, 133.9, dict(already=4, alreadyPaid=[1, 2, 3]), 4)
c.foto("times", 6.3, "timessq", (.5, .5, 1.05), (.45, .5, 1.22), look="escuro")
c.maq("vazio", 11.25, [-2.5, 2.0, 7.6], [1.4, 1.8, 6.6], [.3, .9, 0],
      [*[modelo("furn.chairModernCushion", [x, .02, z], .62, 3.14) for z in (-.7, .1, .9) for x in (-1.7, -.85, 0, .85, 1.7)], host("padrao", [0, .28, .12], (0, "parado"), (8.2, "em_panico"), scale=.5, lit=.16), bloco([3.4, 1.5, .08], [0, 1.35, -1.9], "#D8D2C6"), luz([0, 1.3, -1.1], "#DDE6F2", 8, 3.6)],
      dict(shape="box", size=[5.0, 4.2], color="#3A2328"), dict(ambient=.4, level=lv((6, .7), (9, .35))), fov=31, blur=1.0)
c.foto("capra", 16.45, "capra", (.5, .4, 1.04), (.5, .36, 1.2))
c.foto("hoover", 21.6, "hoover", (.5, .42, 1.03), (.5, .4, 1.14), layout="card", look="contraste")
c.foto("vilao", 25.85, "banqueiro", (.5, .45, 1.05), (.5, .4, 1.25), look="contraste")
c.foto("anjo", 27.95, "clarence", (.5, .3, 1.05), (.5, .28, 1.16), layout="card")
c.foto("tv70", 35.6, "tv_laranja", (.5, .5, 1.05), (.5, .5, 1.25))
c.foto("arquivo", 42.75, "gavetas", (.5, .5, 1.05), (.4, .5, 1.3))
c.maq("um_papel", 50.2, [1.5, 1.9, 5.8], [.3, 1.7, 3.9], [.55, .75, 0],
      [modelo("furn.desk", [0, .02, 0], .8), bloco([.42, .012, .56], [.05, .83, .05], "#F4EFE6", rotationY=.2), *[bloco([.28, .006, .02], [.05, .842, -.1 + i * .08], "#7F8894", rotationY=.2) for i in range(4)], modelo("furn.books", [-.62, .82, -.05], .22), modelo("furn.lampSquareTable", [.68, .82, -.15], .5), luz([.5, 1.35, .3], "#FFC98A", 6, 2.2)],
      dict(radius=1.9, color="#2A2630"), dict(level=lv((42, .2), (45, .55), (48.5, .5)), ambient=.25, beam=.22), fov=30, blur=1.4, focusAt=[.05, .83, .05])
c.foto("gaveta", 55.5, "gaveta", (.5, .5, 1.05), (.55, .5, 1.35), look="escuro")
c.foto("livre", 60.75, "danca", (.5, .5, 1.2), (.5, .5, 1.04))
c.foto("emissora", 63.4, "emissora", (.5, .5, 1.05), (.55, .5, 1.2))
CIDADES = [(-74, 40.7, "Nova York", 63.8), (-118.2, 34, "Los Angeles", 64.4), (-87.6, 41.9, "Chicago", 65.0), (-96.8, 32.8, "Dallas", 65.7), (-122.3, 47.6, "Seattle", 66.5), (-84.4, 33.7, "Atlanta", 67.3), (-105, 39.7, "Denver", 68.6), (-80.2, 25.8, "Miami", 69.4)]
c.globo("canais", 72.2, [(63.1, -97, 38, 1.1, .02), (72.5, -96, 38.5, .78, .06)], (75, 0), clouds=lv((63, .08)), exposure=1.45, countries=["United States of America"], pins=[pin(lo, la, n, t, size=17, color=AMB, **({"side": "left"} if n in ("Los Angeles", "Seattle") else {})) for lo, la, n, t in CIDADES])
c.maq("carteira", 76.8, [-2.4, 1.7, 7.4], [1.3, 1.7, 6.4], [0, 1.05, 0],
      [host("padrao", [0, .02, .5], (0, "em_panico"), scale=.82, lit=.18), bloco([.34, .05, .24], [.75, .05, 1.2], "#6B3A24"), *[placa(t, p, 1.15, .42, 50, bg=b, post=True, rotationY=r) for t, p, b, r in (("É ELE!", [-1.75, .02, -.4], "#8E2B2B", .35), ("É ELE!", [1.75, .02, -.4], "#8E2B2B", -.35), ("ESSE AÍ", [-.75, .02, -1.2], "#1F5A38", .15), ("EU VI!", [.8, .02, -1.2], "#1F5A38", -.15))],
       modelo("lp.mini_male_f", [-1.5, .02, .4], .8, 1.0), modelo("lp.mini_female_d", [1.55, .02, .45], .78, -1.0)],
      dict(radius=2.6), dict(ambient=.42, beam=.18), fov=31, blur=1.2)
c.foto("tradicao", 80.2, "iawl", (.5, .5, 1.05), (.5, .5, 1.22))
c.maq("sala", 85.2, [2.4, 1.9, 7.4], [-.8, 1.6, 5.6], [0, .95, 0],
      [*tv(c, "final", 0, -1.1, .9), modelo("furn.loungeSofa", [0, .02, 1.0], .75, 3.14), modelo("lp.mini_male_c", [-.4, .3, .95], .75, 3.14), modelo("lp.mini_female_a", [.4, .3, .95], .72, 3.14), *arvore(1.75, -.7, 2.0), modelo("furn.rugRound", [0, .03, .2], .03)],
      dict(radius=2.7, color="#3A3038"), CASA, fov=31, blur=1.0)
c.foto("em84", 88.95, "george_mary", (.5, .45, 1.05), (.5, .42, 1.2))
c.foto("em90", 92.65, "paris2", (.5, .5, 1.05), (.5, .5, 1.22), look="vivo")
c.foto("em92", 96.65, "rockefeller", (.5, .4, 1.3), (.5, .55, 1.06), look="vivo")
c.foto("columbus", 104.15, "columbus", (.5, .38, 1.14), (.5, .4, 1.02), layout="card")
c.foto("passando", 110.45, "luzes", (.5, .5, 1.05), (.5, .5, 1.24))
c.foto("outro_papel", 114.15, "conto", (.5, .45, 1.03), (.5, .4, 1.2), layout="card")
c.maq("metade", 121.85, [-2.6, 1.9, 7.6], [1.8, 1.8, 6.8], [0, 1.05, 0],
      [dict(type="image", image=c.img("danca"), height=.95, position=[-1.45, .5, 0]), bloco([1.6, .5, .6], [-1.45, .27, 0], "#1F5A38"), dict(type="image", image=c.img("conto"), height=1.15, position=[1.5, .5, 0]), bloco([1.2, .5, .6], [1.5, .27, 0], "#5A1E1E"), *[bloco([.05, 1.5, .05], [1.02 + i * .24, 1.2, .3], "#9AA7B4", fromMs=ms(117.6)) for i in range(5)],
       host("detetive", [0, .02, .5], (0, "parado"), (114.6, "segurando"), (117.6, "apontando"), scale=.78, lit=.16)],
      dict(shape="box", size=[5.2, 2.8], color=CHAO), dict(ambient=.45, angle=.6, focus=[0, .8, 0]), fov=31, blur=.8)
c.foto("em93", 127.35, "gavetas", (.4, .5, 1.3), (.5, .5, 1.06), look="escuro")
c.foto("fim", 133.9, "iawl", (.5, .5, 1.22), (.5, .5, 1.05))
c.tx = [T(.4, 3.0, "Dezembro de 1946", eyebrow="Nova York · foto de 1943", size=44), T(3.2, 6.1, "A estreia", size=46), L(8.2, 11.0, "− US$ {n} mil", x=780, y=140, color="accent", size=46, counter=conta(0, 525, 8.3, 10.4)), T(11.8, 16.2, "Frank Capra", eyebrow="O diretor · 3 Oscars", size=46),
        T(16.75, 21.4, "1947", eyebrow="Relatório do FBI", size=56), T(21.8, 25.6, "Truque comunista?", size=44), T(28.2, 33.1, "Qualquer mês do ano", eyebrow="Na TV, desde os anos 50", size=42), T(33.3, 35.4, "Mas não no Natal", size=44), T(36.1, 39.9, "A regra", eyebrow="Registro de autor, EUA", size=44), T(40.1, 42.6, "28 anos", color="primary", size=56),
        L(45.3, 48.2, "1946 + 28", x=790, y=190, size=46), L(48.4, 50.0, "1974", x=790, y=190, color="accent", size=56), T(52.9, 55.3, "Esquecido", stamp=True, position="free", x=790, y=300, size=44), T(55.8, 58.4, "Domínio público", size=46), T(60.95, 63.2, "Um presente", eyebrow="Para as emissoras", size=44),
        T(63.7, 67.0, "Centenas de canais", size=42), T(67.2, 69.9, "De tarde e de noite", size=42), T(70.1, 72.0, "Todo dezembro", color="primary", size=46), T(77.1, 80.0, "Virou tradição", size=46), T(85.4, 88.7, "1984", eyebrow="Gremlins", size=56), T(88.9, 92.4, "1990", eyebrow="Esqueceram de Mim", size=56), T(92.8, 96.4, "1992", eyebrow="Esqueceram de Mim 2", size=56),
        T(97.0, 99.5, "Chris Columbus", size=46), T(99.7, 101.9, "Escreveu", eyebrow="Gremlins", size=46), T(102.1, 104.0, "Dirigiu", eyebrow="Esqueceram de Mim 1 e 2", size=46), T(106.7, 110.2, "Só estava passando", size=42), T(112.6, 114.0, "Outro papel", size=46),
        L(114.5, 116.6, "Imagens: livres", x=130, y=90, size=34), L(116.9, 121.6, "História: protegida", x=760, y=90, size=34), T(122.1, 127.1, "1993", eyebrow="Direitos do conto", size=56), T(127.7, 130.2, "Um papel soltou", size=42), T(130.4, 133.5, "Um cartão prendeu", size=42)]
c.so = [S("impacto", .05), S("passagem", 6.2), S("subida", 8.2, 2.0), S("impacto", 10.4, volume=.8), S("impacto", 17.4, volume=.7), S("carimbo", 21.9, volume=.4), S("toque", 26.2), S("clique", 28.2), S("clique", 33.4), S("clique", 43.0), S("subida", 46.6, 1.8), S("impacto", 48.6), S("carimbo", 52.9), S("passagem", 55.4), *[S("toque", t, volume=.6) for *_, t in CIDADES], S("impacto", 77.2, volume=.6),
        S("impacto", 85.5, volume=.6), S("impacto", 89.2, volume=.6), S("impacto", 93.0, volume=.6), S("passagem", 104.0), S("clique", 113.0), S("impacto", 117.6), S("passagem", 121.7), S("impacto", 127.7, volume=.6), S("impacto", 130.4, volume=.6)]
c.salva("O papel esquecido")

# 7 ------------------------------------------------------------------ fechamento
c = Cap(7, 1.9, 61.6, dict(already=4, alreadyPaid=[1, 2, 3]), 4)
c.foto("repete", 4.15, "luzes2", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("simone", 9.9, "simone1", (.5, .45, 1.04), (.5, .4, 1.2))
c.foto("lennon", 12.8, "lennon", (.5, .5, 1.05), (.5, .45, 1.18))
c.foto("disco", 17.2, "simone2", (.5, .42, 1.18), (.5, .45, 1.03))
c.maq("ouvido", 22.1, [-2.2, 1.6, 7.0], [1.1, 1.5, 6.0], [.2, 1.0, 0],
      [modelo("furn.radio", [-.9, .72, -.2], .5), bloco([1.0, .7, .6], [-.9, .37, -.2], MADEIRA), host("padrao", [.35, .02, .3], (0, "parado"), (17.8, "em_panico"), (20.2, "pulando"), scale=.82, lit=.18), *arvore(1.75, -.6, 1.9), modelo("furn.speaker", [-1.9, .02, 0], 1.0, .3)],
      dict(radius=2.5, color="#3A3038"), CASA, fov=30, blur=1.3)
c.globo("polonia", 27.8, [(21.8, 8, 48, 1.3, .05), (27.6, 19.5, 51.3, .42, .35)], (150, 0), clouds=lv((21, .15)), exposure=1.4, countries=["Poland"], pins=[pin(21, 52.2, "Varsóvia", 23.4, size=20)])
c.foto("sem_kevin", 31.2, "varsovia2", (.5, .5, 1.05), (.5, .45, 1.2), look="vivo")
c.maq("protesto", 36.4, [-2.4, 2.0, 7.4], [1.5, 2.7, 7.8], [0, .8, 0],
      [dict(type="crowd", models=["lp.mini_male_a", "lp.mini_female_b", "lp.mini_male_c", "lp.mini_female_f"], height=.5, area=[4.6, 4.6], round=True, max=200, clear=.5, natural=False, count=lv((31, 8), (33.6, 200)), position=[0, .02, 0]), placa("CADÊ O KEVIN?", [0, .02, 0], 1.9, .55, 60, bg="#8E2B2B", post=True)],
      dict(radius=2.6), dict(ambient=.5, angle=.6), fov=31, blur=1.0)
c.maq("volta", 45.8, [.6, 1.3, 4.6], [2.2, 2.0, 8.0], [0, .95, 0],
      [*tv(c, "casa1", 0, -1.1, .9), modelo("furn.loungeSofaCorner", [.2, .02, 1.0], .75, 3.14), modelo("lp.mini_male_d", [-.45, .3, .9], .78, 3.14), modelo("lp.mini_female_e", [.1, .3, .95], .74, 3.14), modelo("lp.mini_male_b", [.55, .3, .95], .55, 3.14), *arvore(-1.8, -.7, 2.0), modelo("lp.shiba", [1.3, .02, .5], .5, 2.6)],
      dict(radius=2.8, color="#3A3038"), CASA, fov=31, blur=1.0)
c.foto("kevin", 47.8, "casa2", (.5, .5, 1.05), (.5, .5, 1.14))
c.foto("papel", 52.8, "final", (.45, .45, 1.2), (.5, .5, 1.04))
c.foto("sua_casa", 61.6, "arvore_neve", (.5, .5, 1.04), (.5, .5, 1.2))
c.tx = [T(2.6, 4.0, "Repete", size=50), T(6.5, 9.7, "Então É Natal", eyebrow="Simone, 1995", size=46), T(10.1, 12.65, "Happy Xmas", eyebrow="John Lennon e Yoko Ono", size=46), T(13.0, 16.9, "1 milhão de cópias", eyebrow="Mais de", size=42), T(27.95, 31.0, "Sem Kevin", eyebrow="Natal de 2010", size=46), L(31.4, 34.6, "{n} mil", x=130, y=110, size=54, counter=conta(0, 90, 31.4, 33.4)),
        L(34.8, 36.2, "Voltou", x=130, y=110, color="primary", size=50), T(53.4, 57.6, "E na sua casa?", size=44)]
c.so = [S("impacto", 2.7, volume=.6), S("passagem", 9.8), S("toque", 13.0), S("clique", 17.8), S("passagem", 22.0), S("subida", 31.2, 2.2), S("impacto", 33.5, volume=.6), S("toque", 34.9), S("passagem", 36.3), S("impacto", 42.2, volume=.6), S("toque", 53.4)]
c.salva("O outro esquecido")
