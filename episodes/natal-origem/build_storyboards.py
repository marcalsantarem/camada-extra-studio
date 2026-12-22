#!/usr/bin/env python3
"""Monta os storyboards documentais de natal-origem-c01..c06 (python3 episodes/natal-origem/build_storyboards.py).
Tempos escritos no relógio da fala (captions.json); salva() soma o atraso da cartela."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SLUG = "natal-origem"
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
def placa(t, pos, w, h=.44, px=60, cor="#0D1117", **k): return dict(type="panel", text=t, position=pos, width=w, height=h, px=px, background=cor, **k)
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
SOL, PRES = "sol_busto", "natividade_david"
MAD, PEDRA, CHAO = "#6B4A2C", "#CFC6B4", "#2A313B"

# 1 ------------------------------------------------------------------ gancho
c = Cap(1, 0, dict(lightAt=[20200, 22900, 25400, 28100]), "A página do ano 354")
c.pag("pagina", 4850, "dedicatio", [-.5, -1.3, 3.6], [.1, .1, 2.6], [0, .3, 0], [0, -.05, 0])
c.pag("livro", 9250, "dezembro", [.9, -.5, 3.3], [.1, .3, 2.3], [0, -.1, 0], [-.05, .35, 0], light="right")
c.foto("nao_jesus", 11250, PRES, (.5, .55, 1.05), (.5, .6, 1.16), look="escuro")
c.ficha("invicto", 14000, ["Calendário de 354", "25 de dezembro"], "Nascimento do", [(x, 12500 + i * 110) for i, x in enumerate("Invicto")], "dezembro", size=130)
c.foto("sol", 15600, "gema", (.49, .47, 1.7), (.49, .46, 2.4), look="vivo")
c.foto("pagao", 20050, pick("callet", "corrida"), (.4, .55, 1.06), (.6, .5, 1.24))
c.foto("q1", 22750, "boneco", (.5, .42, 1.05), (.5, .4, 1.25))
c.foto("q2", 25300, SOL, (.5, .4, 1.05), (.55, .32, 1.3))
c.foto("q3", 27900, "anunciacao", (.55, .3, 1.05), (.6, .28, 1.25))
c.maq("promessa", 33900, [1.6, 1.5, 7.6], [.5, 1.7, 6.4], [1.0, 1.15, 0],
      [modelo("furn.table", [-1.05, .02, 0], .85, .2), modelo("furn.books", [-1.0, .88, 0], .42, .5), host("detetive", [.4, .02, .5], (A0, "parado"), (30100, "apontando"), scale=.86, lit=.1, flip=True)],
      dict(radius=2.2, color="#242A33"), dict(level=lv((27700, .02), (28500, 1)), ambient=.24, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.foto("biblia", 36300, pick("sinaiticus", "biblia"), (.4, .25, 1.6), (.45, .35, 1.9), look="escuro")
c.globo("belem", 39400, gc((36000, 25, 38, 1.4, .1), (39700, 35.2, 31.8, .3, .45)), (100, 5), clouds=lv((A0, .25)), exposure=.95, pins=[dict(at=BELEM, text="Belém", atMs=37600, size=22)])
c.foto("magos", 42750, "magos", (.5, .3, 1.05), (.5, .6, 1.3))
c.foto("gruta", 48250, "gruta", (.5, .55, 1.05), (.5, .62, 1.3), look="escuro")
c.globo("clemente", 53950, gc((47900, 24, 36, 1.2, .1), (54200, 29.9, 31.3, .32, .45)), (100, 0), clouds=lv((A0, .2)), exposure=.95, countries=["Egypt"], pins=[dict(at=ALEX, text="Alexandria", atMs=49900, size=22, side="left")])
c.maq("palpites", 61200, [-2.4, 1.7, 7.6], [1.3, 1.9, 6.8], [.1, 1.15, 0],
      [host("cientista", [-1.75, .02, .3], (A0, "parado"), (54000, "apontando"), (58800, "parado"), scale=.86, lit=.16),
       placa("20 MAIO", [-.45, .02, .1], 1.25, .5, cor="#0F4A2C", post=True, fromMs=54600), placa("20 ABRIL", [.85, .02, .3], 1.25, .5, cor="#0F4A2C", post=True, fromMs=56900), placa("21 ABRIL", [2.12, .02, .1], 1.25, .5, cor="#0F4A2C", post=True, fromMs=57800)],
      dict(radius=2.9, color=CHAO), dict(ambient=.42, focus=[0, .9, 0], angle=.6), fov=31, blur=1.4)
c.foto("sem_dia", 64850, "natividade_bart", (.45, .35, 1.04), (.5, .75, 1.35))
c.foto("roma", 68000, "saturno_1890", (.5, .55, 1.04), (.3, .5, 1.22))
c.tx = [T(250, 4700, "Ano 354", eyebrow="Calendário romano · cópia de 1620", size=56), T(5900, 9150, "25 de dezembro", eyebrow="Um aniversário", size=48), T(9350, 11100, "Não é Jesus", size=48),
        T(14050, 15500, "O deus Sol", color="primary", size=56), T(16500, 19950, "Natal pagão?", size=56),
        T(20200, 22700, "Por que presentes em dezembro?", position="top", size=36), T(22900, 25250, "O que o deus Sol faz aqui?", position="top", size=36), T(25420, 27850, "E o que março tem a ver?", position="top", size=36),
        T(28850, 33500, "A segunda linha", eyebrow="Guarde essa", eyebrowColor="accent", position="free", x=745, y=240, size=42),
        T(42800, 48000, "Nenhuma data", eyebrow="Gruta da Natividade, Belém", size=48), T(48400, 53700, "Clemente de Alexandria", eyebrow="Por volta do ano 200", size=42),
        T(58850, 61000, "Dezembro: nada", color="primary", position="top", size=40), T(61400, 64600, "Sem dia marcado", size=46), T(65500, 67900, "Dezembro, ocupado", eyebrow="Templo de Saturno, Roma", size=44)]
c.so = [S("impacto", 0), S("passagem", 4600), S("clique", 12500), S("impacto", 13950), S("toque", 20200), S("toque", 22900), S("toque", 25400), S("subida", 26400, durationMs=1700), S("impacto", 28150), S("passagem", 36000), S("impacto", 42900, volume=.7),
        S("vento", 42900, durationMs=5000, volume=.7), S("passagem", 48000), S("clique", 54600), S("clique", 56900), S("clique", 57800), S("subida", 63200, durationMs=1700), S("impacto", 65500, volume=.8)]
c.salva()

# 2 ------------------------------------------------------------------ Saturnália
D = 1900
c = Cap(2, D, dict(already=4, pay=[dict(layer=1, atMs=73700)]), "A semana do avesso", 1)
c.foto("forum", 6550, pick("templo_saturno", "forum1909"), (.35, .5, 1.05), (.6, .5, 1.22))
c.maq("casa", 13350, [-3.0, 2.4, 7.4], [1.8, 2.0, 6.8], [0, .8, 0],
      [coluna(-2.5, -1.2), coluna(-.85, -1.4), coluna(.85, -1.4), coluna(2.5, -1.2), modelo("furn.tableRound", [.6, .02, -.1], .62), modelo("lp.cheese", [.45, .64, -.05], .16), modelo("lp.apple", [.8, .64, .1], .14), modelo("lp.watermelon", [.75, .64, -.3], .16),
       modelo("lp.blocky_b", [-.35, .02, -.5], 1.15, .9), modelo("lp.blocky_c", [1.65, .02, .1], 1.15, -1.2), modelo("lp.blocky_d", [.75, .02, -1.0], 1.15, 0),
       host("soldado_romano", [-1.5, .02, .1], (A0, "andando"), (8000, "segurando"), scale=.76, lit=.16, moves=[dict(atMs=6300, position=[-2.6, .02, .3]), dict(atMs=8000, position=[-1.45, .02, .1])]), luz([.4, 1.7, .6], i=4)],
      dict(shape="box", size=[6.6, 4], color="#4A3A2A"), dict(ambient=.5, key="#FFC98A", focus=[0, .6, 0], angle=.6), fov=32, blur=1.4, reconstruction=True)
c.foto("saturnalia", 16650, pick("callet", "rei_bebe"), (.5, .5, 1.05), (.55, .45, 1.2))
c.foto("saturno", 20850, "templo_nicolle", (.5, .45, 1.25), (.55, .45, 1.45), look="sepia")
c.foto("escravo", 25200, "escravo", (.5, .3, 1.05), (.5, .25, 1.12), layout="card")
c.maq("pileo", 31500, [2.0, 1.4, 6.6], [-1.1, 1.8, 5.8], [.55, 1.2, 0],
      [cil(.42, .9, .55, [0, .47, 0], PEDRA), cil(.05, .62, .42, [0, 1.25, 0], "#B5573A"), bola(.09, [0, 1.56, 0], "#B5573A"), cil(.45, .1, .45, [0, .97, 0], "#97452D")],
      dict(radius=2.1, color="#242A33"), dict(level=lv((24900, .15), (27100, .15), (27900, 1)), ambient=.28, beam=.2, focus=[0, 1.1, 0]), fov=30, blur=1.4, focusAt=[0, 1.2, 0])
c.foto("dado", 34200, "dado", (.48, .52, 1.3), (.48, .52, 1.65))
c.pag("mesa_dados", 37000, "dezembro", [-.9, -.7, 1.9], [-.45, -.25, 1.6], [-.35, -.1, 0], light="right")
c.foto("rei", 40750, "rei_bebe", (.5, .5, 1.04), (.62, .35, 1.45))
c.maq("ordem", 44850, [-1.9, 1.7, 7.2], [1.2, 1.5, 6.4], [0, 1.1, 0],
      [bloco([1.5, .42, 1.2], [0, .23, -.3], MAD), host("padrao", [0, .44, -.2], (A0, "parado"), (40800, "apontando"), (42443, "pulando"), scale=.72, lit=.16), *coroa(0, 1.93, -.17, 1.1), modelo("lp.blocky_a", [-1.6, .02, .5], .9, .9), modelo("lp.blocky_a", [1.6, .02, .4], .9, -.9),
       modelo("lp.blocky_e", [-1.0, .02, 1.1], .9, 2.4), modelo("lp.barrel", [1.5, .02, -.9], .75), bloco([.9, .35, .9], [1.15, .2, 1.05], "#2F7FB5")],
      dict(radius=2.6, color="#4A2B2B"), dict(ambient=.45, focus=[0, .9, 0]), fov=31, blur=1.4)
c.maq("firma", 49750, [2.6, 1.8, 7.4], [.9, 1.7, 6.3], [.2, 1.15, 0],
      [bloco([2.4, .3, 1.5], [-.5, .17, 0], "#5A3A78"), placa("FESTA DA FIRMA", [-.5, .85, -.75], 2.3, .5, 58, "#8E2B2B", glow=.5, post=True), cil(.025, 1.0, .03, [-.1, .82, .45], "#222831"), bola(.08, [-.1, 1.36, .45], "#C9CED6"),
       host("padrao", [-.55, .32, .15], (A0, "pulando"), (47300, "segurando"), scale=.7, lit=.2), modelo("furn.speaker", [-1.9, .02, .3], 1.0, .3), modelo("lp.blocky_d", [1.35, .02, .9], .85, -1.0), modelo("lp.blocky_f", [1.9, .02, .2], .85, -1.2),
       luz([-.9, 1.7, 1.0], "#FF4FA0", 6), luz([.9, 1.6, .8], "#46C8FF", 5)],
      dict(radius=2.8, color="#2B2540"), dict(ambient=.42, key="#FFD9F0", focus=[-.2, 1, 0]), fov=31, blur=1.4)
c.maq("velas", 54850, [-1.8, 1.0, 5.2], [1.0, 1.2, 4.5], [0, .55, 0], [o for k, (x, z, h) in enumerate([(-1.3, .1, .8), (-.85, .55, .5), (-.45, -.2, 1.0), (0, .4, .62), (.4, -.25, .85), (.85, .4, .55), (1.25, 0, .95)]) for o in vela(x, z, h, fromMs=49000 + (k * 520 if k else 0))] +
      [luz([0, 1.2, .8], "#FFB35C", 7, 5)], dict(radius=2.1, color="#33261C"), dict(level=lv((A0, .12)), ambient=.25, beam=.06, focus=[0, .5, 0]), fov=30, blur=2.2)
c.foto("brinquedo", 57250, "carrinho", (.45, .5, 1.15), (.4, .5, 1.35))
c.foto("boneco", 61650, "boneco2", (.5, .2, 1.02), (.5, .12, 1.3))
c.foto("pente", 64150, "pente", (.5, .15, 1.0), (.5, .1, 1.1), layout="card")
c.foto("papagaio", 69350, "papagaio", (.45, .2, 1.02), (.42, .12, 1.3))
c.foto("magos", 73550, "magos", (.6, .55, 1.15), (.45, .5, 1.4))
c.foto("antes", 78300, "panini", (.5, .5, 1.05), (.55, .55, 1.25))
c.maq("resumo", 83650, [-2.2, 1.7, 7.0], [1.5, 1.7, 6.2], [.15, .9, 0],
      [bloco([.7, .5, .6], [-1.5, .27, .2], "#B23A3A", fromMs=78300), bloco([.12, .52, .62], [-1.5, .27, .2], OURO, fromMs=78300), *vela(-.7, .5, .7, fromMs=79200), modelo("furn.tableRound", [.35, .02, -.3], .6, fromMs=79750), modelo("lp.cake", [.35, .62, -.3], .4, fromMs=79750),
       host("detetive", [1.55, .02, .3], (A0, "parado"), (81700, "segurando"), scale=.8, lit=.16)],
      dict(radius=2.6, color=CHAO), dict(ambient=.4, focus=[0, .7, 0], angle=.6), fov=31, blur=1.4)
DIAS = [placa(str(17 + i), [-2.0 + i * .5, .62, .25 - .02 * i], .44, .5, 74, "#8E5A1C", glow=.5, fromMs=84700 + i * 660) for i in range(7)] + [placa("24", [1.5, .62, .1], .44, .5, 74, "#20262F"), placa("25", [2.02, .95, .1], .5, .6, 84, "#8E2B2B", glow=.2)]
c.maq("dias", 93250, [-2.9, 1.5, 6.4], [1.5, 1.4, 6.0], [-.6, .85, 0], [*DIAS, bloco([4.9, .34, .7], [0, .19, 0], MAD), bloco([.5, .3, .6], [2.02, .5, -.02], MAD)],
      dict(shape="box", size=[5.8, 2.6], color="#242A33"), dict(ambient=.4, focus=[0, .7, 0], angle=.62), u=[.7, .85, 0], fov=31, blur=1.2)
c.foto("dono", 96000, "solar", (.5, .16, 1.4), (.5, .15, 1.9))
c.tx = [T(550, 4500, "17 de dezembro", eyebrow="Fórum Romano · foto de 1909" if pick("templo_saturno", "forum1909") == "forum1909" else "Fórum Romano", size=48), T(4700, 6400, "Tudo parado", size=44), T(8100, 11600, "O dono serve", position="top", size=40),
        T(13300, 16500, "Saturnália", size=60), T(17500, 20600, "Templo de Saturno", eyebrow="Ao fundo, em Roma", size=44), T(21600, 25000, "Todos iguais. Por uns dias", eyebrow="Menino escravizado · estátua romana", size=42),
        T(28450, 31300, "Píleo", eyebrow="O gorro da liberdade", position="free", x=790, y=270, size=56), T(31650, 34050, "Dado romano", size=44), T(34300, 36850, "Dados na página de dezembro", eyebrow="Calendário de 354", size=36),
        T(37800, 40600, "Rei por sorteio", eyebrow="Quadro do século 17", size=46), T(49900, 54600, "19 de dezembro", eyebrow="O dia dos presentes", size=48), T(57450, 59450, "Boneco de barro", eyebrow="Mais antigo que o Natal", size=42),
        T(61850, 63950, "A lista de Marcial", eyebrow="Poeta romano", size=44), T(65600, 69100, "Com dedicatória", size=44), T(71950, 73400, "Os Reis Magos", size=44), T(73650, 78100, "Roma já trocava presentes", color="secondary", size=42),
        T(81700, 83500, "Resolvido?", position="top", size=44), T(89250, 92900, "Para no dia 23", eyebrow="Saturnália", position="top", size=44), T(93350, 95800, "O dono do 25", size=46)]
c.so += [S("impacto", 550, volume=.7), S("passagem", 6300), S("impacto", 13350), S("impacto", 27200, volume=.7), S("clique", 32700), S("passagem", 44600), S("clique", 47681), *[S("toque", 49900 + k * 520, volume=.35) for k in range(7)],
         S("subida", 71800, durationMs=1700), S("impacto", 73700), S("clique", 78375), S("clique", 79200), S("clique", 79800), *[S("clique", 84700 + i * 660, volume=.5) for i in range(7)], S("impacto", 93400)]
c.salva()

# 3 ------------------------------------------------------------------ Sol
c = Cap(3, D, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=73050)]), "O aniversário do Sol", 2)
c.foto("ceu", 3600, "aurora", (.5, .3, 1.05), (.65, .05, 1.25), look="vivo")
c.globo("inverno", 13300, gc((3300, 5, 28, 2.7, 0), (13600, 14, 52, 1.7, .05)), [(-20, -23.4, 3300), (120, -23.4, 13600)], clouds=lv((A0, .3)), exposure=1.2)
ARCO = [dict(atMs=a, position=[x, y, -.7]) for a, x, y in [(13000, -1.9, 2.1), (14700, -.9, 1.35), (16400, 0, .95), (17500, 0, .95), (19000, .9, 1.45), (20700, 1.9, 2.3)]]
c.maq("baixo", 20250, [-1.6, 1.3, 7.4], [1.2, 1.5, 6.6], [0, 1.2, 0], [dict(type="block", shape="sphere", size=[.34, 0, 0], color="#FFB03A", glow=2.2, moves=ARCO), dict(type="light", color="#FFB35C", intensity=9, distance=6, moves=ARCO),
      coluna(-2.0, .1, 1.7), coluna(-1.0, .3, 1.7), coluna(1.0, .3, 1.7), coluna(2.0, .1, 1.7)], dict(shape="box", size=[5.6, 3], color="#3A2F2A"), dict(level=lv((13000, .5), (16500, .08), (20600, .8)), ambient=.35, background="#171225", focus=[0, .8, 0]), fov=31, blur=1.2)
c.foto("nascimento", 25050, "lairesse", (.5, .7, 1.1), (.3, .25, 1.5))
c.foto("aureliano", 29900, pick("aur_anverso", "aureliano"), (.4, .5, 1.05), (.27, .5, 1.35))
c.globo("imperio", 37250, gc((29600, 14, 42, 1.5, .1), (37500, 20, 40, 1.15, .15)), (20, 5), clouds=lv((A0, .12)), exposure=1.2, pins=[dict(at=ROMA, text="Roma", atMs=30300, size=20), dict(at=[38.27, 34.55], text="Palmira", atMs=33100, size=20), dict(at=[4.4, 48.9], text="Gália", atMs=34300, size=20, side="left")],
        routes=[dict(points=[ROMA, [26, 40.5], [38.27, 34.55]], startMs=31900, endMs=33100, color=RED), dict(points=[ROMA, [8.5, 45.5], [4.4, 48.9]], startMs=33500, endMs=34400, color=RED)])
c.foto("invicto", 43000, "solar", (.5, .3, 1.05), (.5, .15, 1.7))
c.maq("templo", 51250, [-3.4, 1.4, 7.4], [1.8, 1.9, 6.8], [.1, 1.2, 0],
      [bloco([4.4, .2, 2.4], [0, .12, -.3], PEDRA), bloco([4.0, .2, 2.1], [0, .32, -.35], PEDRA), *[modelo("lp.column", [x, .42, .45], 1.5) for x in (-1.6, -.8, .8, 1.6)], *[modelo("lp.column", [x, .42, -1.1], 1.5) for x in (-1.6, 1.6)],
       bloco([3.9, .22, 2.1], [0, 2.02, -.35], PEDRA), cil(.36, .08, .36, [0, 1.15, -.5], "#FFB03A", glow=0), bola(.34, [0, 1.25, -.5], "#FFB03A", glow=2.0, fromMs=44900), luz([0, 1.3, .2], "#FFB35C", 8, 5, fromMs=44900),
       host("soldado_romano", [2.35, .02, 1.0], (A0, "parado"), (47900, "apontando"), scale=.62, lit=.16, flip=True)],
      dict(shape="box", size=[6.6, 4], color="#3A332A"), dict(key="#FFC98A", ambient=.45, focus=[0, .9, 0], angle=.62, level=lv((42700, .3), (44800, .3), (45600, 1))), fov=32, blur=1.3, reconstruction=True)
c.foto("festa", 53750, pick("callet", "rei_bebe"), (.6, .5, 1.3), (.4, .5, 1.5))
c.maq("emenda", 58450, [2.2, 1.6, 7.2], [-.8, 1.6, 6.4], [.1, .85, 0],
      [modelo("furn.loungeSofa", [-.3, .02, -.4], .95), host("padrao", [-.35, .3, .15], (A0, "segurando"), (56000, "pulando"), scale=.62, lit=.2), modelo("lp.tree_pine", [-1.9, .02, -.5], 1.7), modelo("furn.tableCoffee", [1.45, .02, .5], .42), modelo("lp.cake", [1.45, .44, .5], .35),
       placa("25 DEZ", [.95, .35, -.7], 1.0, .42, 60, "#0F4A2C", glow=.4, post=True), placa("1 JAN", [2.1, .35, -.5], .9, .42, 60, "#8E2B2B", glow=.4, post=True, fromMs=54600), luz([-1.7, 1.2, .5], "#FFB35C", 4)],
      dict(radius=2.9, color="#33402E"), dict(ambient=.45, focus=[0, .7, 0]), fov=31, blur=1.5)
c.foto("moeda", 63400, "raios", (.49, .49, 1.7), (.48, .45, 2.4), look="vivo")
c.foto("corrida", 69300, "corrida", (.4, .65, 1.05), (.75, .62, 1.5))
c.foto("lado_sol", 75450, "gema", (.49, .46, 2.4), (.49, .47, 1.5), look="vivo")
c.foto("sol_justica", 81150, "sol_justica", (.5, .3, 1.0), (.5, .25, 1.12), layout="card")
c.maq("por_cima", 87450, [-1.9, 1.5, 6.6], [1.1, 1.6, 5.8], [0, 1.15, 0],
      [dict(type="image", image=c.img("sol_face"), height=1.9, position=[0, .12, -.35]), dict(type="image", image=c.img(PRES), height=1.9, moves=[dict(atMs=81000, position=[2.6, .12, .1]), dict(atMs=82300, position=[2.3, .12, .1]), dict(atMs=84300, position=[.5, .12, .1])])],
      dict(shape="box", size=[6.2, 2.4], color="#242A33"), dict(ambient=.4, focus=[0, 1, 0], angle=.62), fov=31, blur=1.0, focusAt=[0, 1.1, 0], reconstruction=True)
c.foto("pausa", 91350, "arco_const", (.5, .55, 1.05), (.48, .58, 1.35), look="noite")
c.ficha("conta", 95750, ["Outra teoria", "Nenhuma festa pagã"], "Uma conta", [("?", 92000), ("+", 92900), ("9", 93988)], "biblia", size=150)
c.tx = [T(4900, 9200, "Dias mais curtos", eyebrow="Dezembro, hemisfério norte", size=44), T(9450, 13000, "Solstício de inverno", eyebrow="A noite mais longa", size=44), T(14550, 17300, "25 de dezembro", eyebrow="Solstício no calendário romano", position="top", size=44),
        T(22900, 24900, "Nasce o Sol", size=50), T(26000, 29700, "Aureliano", eyebrow="Imperador, ano 270", size=52), T(30150, 32900, "Império em pedaços", size=42), T(35200, 37050, "Unido de novo", eyebrow="Quatro anos depois", size=42),
        T(39050, 42800, "Sol Invicto", eyebrow="O padroeiro", size=60), T(43300, 47600, "Ano 274", eyebrow="Templo novo em Roma", position="top", size=48), T(49200, 51100, "25 de dezembro", eyebrow="A data mais aceita", position="top", size=44),
        T(58650, 63200, "Coroa de raios", eyebrow="Imperador em moeda romana", size=46), T(66950, 69100, "30 corridas", eyebrow="Só no dia 25", size=52), T(71700, 75250, "Um deus de luz", eyebrow="De um lado", size=48), T(76100, 80900, "Sol da Justiça", eyebrow="Do outro: Jesus · Dürer", size=46),
        T(84950, 87250, "A teoria famosa", position="top", size=42), T(89300, 91150, "Existe outra", color="primary", size=48)]
c.so += [S("vento", 3700, durationMs=9000, volume=.6), S("impacto", 9600, volume=.6), S("subida", 16400, durationMs=1800), S("impacto", 25113, volume=.7), S("passagem", 32000), S("passagem", 33500), S("impacto", 39250), S("impacto", 44920), S("clique", 54600), S("passagem", 63200),
         S("subida", 71200, durationMs=1700), S("impacto", 73050), S("passagem", 82300, durationMs=1700), S("impacto", 84400, volume=.7), S("vento", 87500, durationMs=3600, volume=.7), S("clique", 92000), S("clique", 92900), S("impacto", 93988)]
c.salva()

# 4 ------------------------------------------------------------------ março
c = Cap(4, D, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=60100)]), "A conta de março", 3)
c.foto("papiro", 5850, "papiro", (.45, .4, 1.1), (.55, .5, 1.45), look="escuro")
c.foto("morte", 10350, "crucif_ang", (.5, .3, 1.02), (.5, .08, 1.25))
c.foto("marco", 15300, "crucificacao", (.5, .35, 1.02), (.5, .3, 1.15), layout="card")
c.globo("equinocio", 19900, gc((15000, 40, 12, 2.7, 0), (20200, 14, 22, 2.2, 0)), [(-20, 0, 15000), (-75, 0, 20200)], clouds=lv((A0, .25)), exposure=1.2)
c.foto("africano", 25850, "biblia", (.7, .8, 1.5), (.4, .6, 1.75), look="sepia")
c.globo("criacao", 29950, gc((25600, -30, 10, 3.6, 0), (30200, 20, 20, 2.4, 0)), [(170, 5, 25600), (70, 5, 30200)], clouds=lv((A0, .5)), exposure=1.3)
GIRO = [dict(atMs=30300 + int(i * 5900 / 24), position=[1.75 * math.sin(math.tau * i / 24), .24, 1.35 * math.cos(math.tau * i / 24)]) for i in range(25)]
c.maq("volta", 40350, [-2.0, 3.6, 6.4], [1.6, 3.0, 6.0], [0, .55, 0],
      [cil(1.95, .06, 1.95, [0, .05, 0], "#8E5A1C"), cil(1.55, .08, 1.55, [0, .06, 0], "#2A313B"), dict(type="block", shape="sphere", size=[.17, 0, 0], color="#FFC25A", glow=2.2, moves=GIRO), dict(type="light", color="#FFB35C", intensity=4, distance=3, moves=GIRO),
       placa("25 MARÇO", [0, .62, 1.75], 1.4, .46, 62, "#8E2B2B", glow=.35), host("cientista", [0, .1, -.2], (A0, "parado"), (36100, "apontando"), scale=.62, lit=.18)],
      dict(radius=2.7, color="#242A33"), dict(ambient=.4, focus=[0, .4, 0], angle=.62), fov=31, blur=1.0, focusAt=[0, .5, .8])
ALT = [42443, 43090, 43681, 44016, 44352, 44761, 45170, 45931, 46800]
c.maq("nove", 47200, [-2.6, 1.7, 6.8], [1.7, 2.0, 6.6], [-.5, .85, 0],
      [o for i, a in enumerate(ALT) for o in (bloco([.42, .16 + i * .15, .7], [-2.0 + i * .5, .02 + (.16 + i * .15) / 2, 0], "#8E5A1C" if i < 8 else "#8E2B2B", fromMs=a), placa(str(i + 1), [-2.0 + i * .5, .18 + i * .15, .1], .36, .36, 78, "#0D1117", glow=.5, fromMs=a))],
      dict(shape="box", size=[5.6, 2.4], color=CHAO), dict(ambient=.42, focus=[0, .7, 0], angle=.62), u=[.5, 1.0, 0], fov=31, blur=1.0)
c.foto("natal", 51850, "natividade_bart", (.5, .75, 1.05), (.42, 1.0, 1.3))
c.foto("anjo", 57650, "anunciacao", (.35, .25, 1.05), (.7, .5, 1.35))
c.foto("anunciacao", 64800, "anun_memling", (.4, .3, 1.05), (.6, .5, 1.35))
c.foto("furo", 68750, "igreja_noite", (.5, .6, 1.2), (.5, .55, 1.4), look="escuro")
c.globo("duchesne", 75250, gc((68400, 8, 44, 1.3, .1), (75500, 2.6, 48.2, .35, .35)), (20, 5), clouds=lv((A0, .2)), countries=["France"], pins=[dict(at=[2.35, 48.86], text="Paris", atMs=70600, size=20)])
c.maq("estante", 80550, [-2.4, 1.6, 7.2], [1.0, 1.7, 6.0], [0, 1.1, 0],
      [*[modelo("furn.bookcaseOpen", [x, .02, -.9], 2.3) for x in (-2.0, -.95, .1, 1.15)], *[modelo("furn.books", [x, y, -.8], .26, r) for x, y, r in [(-2.0, .95, 0), (-.95, 1.5, .2), (.1, .95, 0), (1.15, 1.5, .1), (-1.0, .4, 0)]], modelo("furn.books", [-1.0, .02, .7], .4, .4), modelo("furn.books", [-.55, .02, 1.0], .3, 1.2),
       host("explorador", [.75, .02, .5], (A0, "parado"), (76700, "segurando"), (78700, "em_panico"), scale=.8, lit=.16)],
      dict(shape="box", size=[5.4, 3.2], color="#3A2A1E"), dict(ambient=.4, key="#FFC98A", focus=[0, .9, 0], angle=.6), fov=31, blur=1.4)
SOBE = lv((A0, 0), (83000, 0), (83900, -.16), (84700, -.14), (85800, .12), (86800, 0), (88900, 0))
def ponta(l, dy): return [dict(atMs=k["atMs"], position=[l * 1.7 * math.cos(k["value"]), 1.25 + dy + l * 1.7 * math.sin(k["value"]), 0]) for k in SOBE]
c.maq("balanca", 88750, [2.4, 1.7, 7.2], [-1.2, 1.9, 6.5], [0, 1.15, 0],
      [cil(.06, 1.2, .3, [0, .62, 0], MAD), dict(type="block", size=[4.1, .1, .6], position=[0, 1.25, 0], color="#D8CDB8", tilt=SOBE), dict(type="block", shape="sphere", size=[.32, 0, 0], color="#FFB03A", glow=1.8, moves=ponta(-1, .4)),
       dict(type="panel", text="25 MARÇO", width=1.25, height=.5, px=50, background="#0F4A2C", moves=ponta(1, .32), glow=.35)],
      dict(radius=2.7, color="#242A33"), dict(level=lv((80200, 1), (86600, 1), (88400, .15)), ambient=.35, focus=[0, 1, 0], angle=.6), fov=31, blur=1.2)
c.pag("volta_livro", 91950, "dedicatio", [.9, .5, 3.4], [.2, -.2, 2.3], [0, 0, 0], light="right")
c.tx = [T(3400, 5700, "Os primeiros cristãos", eyebrow="Evangelho de João, em papiro", size=40), T(8700, 10200, "A morte", color="primary", size=52), T(12800, 15100, "25 de março", eyebrow="Textos do século 3", size=48), T(16550, 19700, "Equinócio", eyebrow="Dia igual à noite", size=50),
        T(20300, 25600, "Júlio Africano", eyebrow="Ano 221", size=46), T(26000, 27650, "A criação", size=46), T(27850, 29700, "E a concepção", size=46), T(31800, 35700, "Vida em anos exatos", position="top", size=42), T(36100, 40100, "Começa e termina aqui", position="top", size=40),
        T(40600, 43500, "+ 9 meses", position="top", size=48), T(43700, 46900, "Contando", position="top", size=40), T(47250, 51700, "25 de dezembro", size=52), T(53700, 57450, "O aviso a Maria", size=44), T(57700, 59900, "Anunciação", size=50), T(60100, 64500, "25 de março, até hoje", color="secondary", size=44),
        T(71700, 75050, "Louis Duchesne", eyebrow="Padre e historiador, 1889", size=44), T(76850, 80300, "Nenhum autor antigo", position="top", size=42), T(80950, 82950, "Duas teorias", position="top", size=44), T(86950, 88500, "Dois buracos", color="primary", position="top", size=44)]
c.so += [S("impacto", 8818, volume=.8), S("impacto", 12900, volume=.6), S("passagem", 15100), S("vento", 25700, durationMs=4200, volume=.6), S("toque", 30300), S("toque", 36200), *[S("clique", a, volume=.6) for a in ALT], S("impacto", 47261), S("subida", 58200, durationMs=1800), S("impacto", 60100),
         S("passagem", 64700), S("impacto", 78700, volume=.7), S("passagem", 83100), S("passagem", 84900), S("impacto", 86950, volume=.7), S("subida", 88900, durationMs=2200)]
c.salva()

# 5 ------------------------------------------------------------------ o livro
c = Cap(5, D, dict(already=4, alreadyPaid=[1, 2, 3]), "Um livro, duas festas", 4)
c.foto("roma354", 4000, "quirinal", (.5, .6, 1.05), (.5, .7, 1.25))
c.pag("valentino", 10400, "dedicatio", [-.3, .9, 3.6], [0, -.1, 1.9], [0, .7, 0], [0, .05, 0])
c.pag("copia", 14650, "natales", [.7, -.9, 2.8], [-.2, .5, 2.2], [0, -.2, 0], [0, .6, 0], light="right")
c.ficha("linha1", 21250, ["Calendário de 354", "25 de dezembro"], "Festas de dezembro", [(x, 17700 + i * 60) for i, x in enumerate("N INVICTI")] + [("·", 19500)] + [(x, 19681 + i * 90) for i, x in enumerate("CM XXX")], "dezembro", size=84)
c.pag("dezembro", 25100, "dezembro", [.8, .2, 3.4], [.1, .9, 2.4], [0, 0, 0], [0, .75, 0])
c.foto("falta", 32550, SOL, (.55, .3, 1.5), (.5, .4, 1.04))
c.maq("paginas", 38850, [-2.4, 2.2, 6.4], [.9, 2.3, 5.2], [-.3, 1.3, 0], [dict(type="book", left=c.img("dezembro"), right=c.img("natales")), host("detetive", [-1.95, .02, -.2], (A0, "parado"), (33400, "apontando"), scale=.88, lit=.14)],
      dict(radius=2.7, color="#242A33"), dict(ambient=.26, beam=.2, focus=[0, 1.2, 0], level=lv((A0, .42))), u=[0, 1.35, 0], fov=30, blur=1.2)
c.ficha("linha2", 44650, ["Lista de mártires", "25 de dezembro"], "Primeira linha", [(x, 42011 + i * 45) for i, x in enumerate("NATUS CHRISTUS")], "natales", size=72)
c.maq("juntos", 49750, [1.5, 1.5, 6.6], [-.5, 1.6, 5.3], [0, 1.2, 0], [dict(type="image", image=c.img("sol_face"), height=1.9, position=[-1.05, .12, 0], rotationY=.22), dict(type="image", image=c.img(PRES), height=1.9, position=[1.05, .12, 0], rotationY=-.22, fromMs=45700), *vela(-2.25, .35, .7), *vela(2.25, .35, .55), coluna(-2.3, -.6, 1.9), coluna(2.3, -.6, 1.9)],
      dict(shape="box", size=[5.4, 2.4], color="#242A33"), dict(level=lv((44400, .1), (45100, 1)), ambient=.32, beam=.2, focus=[0, 1, 0], angle=.62), fov=30, blur=.8, focusAt=[0, 1.1, 0], reconstruction=True)
c.globo("roma336", 56450, gc((49400, 12, 44, 1.2, .1), (56700, 12.5, 41.95, .22, .5)), (-150, 0), clouds=lv((A0, .15)), exposure=1.2, countries=["Italy"], pins=[dict(at=ROMA, text="Roma", atMs=53700, size=24)])
c.foto("quem", 60750, "inverno", (.5, .5, 1.05), (.65, .4, 1.3), look="vivo")
c.foto("hip1", 63900, "sol_justica", (.5, .25, 1.05), (.5, .15, 1.4))
c.foto("hip2", 68850, "gema", (.47, .47, 1.6), (.5, .46, 2.1), look="vivo")
c.foto("troca", 73500, "igreja_noite", (.5, .5, 1.05), (.5, .65, 1.4))
if (IMG / "siriaco.jpg").exists(): c.foto("siria", 80300, "siriaco", (.5, .4, 1.05), (.5, .5, 1.35))
else: c.globo("siria", 80300, gc((73200, 25, 40, 1.4, .1), (80600, 40, 37.4, .4, .4)), (100, 5), clouds=lv((A0, .15)), exposure=.95, pins=[dict(at=[40.23, 37.91], text="Amida", atMs=77200, size=20)])
c.maq("testemunha", 86950, [-2.4, 1.6, 7.4], [1.4, 1.7, 6.4], [.1, 1.05, 0],
      [bloco([1.7, .95, .5], [-1.35, .5, -.6], MAD), host("jornalista", [-1.35, .35, -1.0], (A0, "parado"), scale=.8, lit=.14), bloco([.9, .7, .12], [1.15, .37, .75], MAD), bloco([.12, .7, .8], [.72, .37, .4], MAD), bloco([.12, .7, .8], [1.58, .37, .4], MAD),
       host("padrao", [1.15, .02, .3], (A0, "parado"), (83900, "em_panico"), scale=.78, lit=.18), placa("TESTEMUNHA", [1.15, .75, -.4], 1.7, .42, 56, "#8E2B2B", glow=.4, post=True), modelo("lp.column", [-2.4, .02, -.9], 2.0), modelo("lp.column", [-.3, .02, -1.2], 2.0)],
      dict(radius=2.8, color="#3A2A1E"), dict(ambient=.42, focus=[0, .8, 0], angle=.6), fov=31, blur=1.4)
c.pag("veredito", 91450, "dedicatio", [1.7, .3, 3.9], [1.1, 0, 3.5], [1.05, 0, 0], [.95, 0, 0], light="left")
c.foto("luz", 98200, "campo_holanda", (.5, .75, 1.05), (.6, .45, 1.25), look="vivo")
c.globo("saida", 104550, gc((97900, 12.5, 43, .6, .3), (104900, 9, 60, .75, .3)), (-160, -15), clouds=lv((A0, .2)), exposure=1.25, countries=["Norway"], pins=[dict(at=ROMA, text="Roma", atMs=98300, untilMs=101500, size=20)], routes=[dict(points=[ROMA, [11, 48], [9.8, 54], [8, 60.5]], startMs=99800, endMs=103200, color=AMB)])
c.tx = [T(300, 3800, "Presente de luxo", eyebrow="Roma, ano 354", size=46), T(6900, 10200, "Valentino", eyebrow="O dono do livro", size=52), T(10600, 14450, "Cópia da cópia", eyebrow="Desenhos de 1620", size=46), T(18150, 21050, "Nascimento do Invicto", eyebrow="Tradução", size=40),
        T(21450, 24900, "O registro mais antigo", eyebrow="Da festa nesse dia", size=42), T(26950, 29350, "Falta uma palavra", color="primary", size=46), T(29550, 32350, "Quase certo: é ele", size=44), T(36100, 38700, "Lista de mártires", position="top", size=44),
        T(41850, 44500, "Nasce Cristo, em Belém", eyebrow="Tradução", size=44), T(46350, 48000, "Mesmo dia", position="top", size=50), T(48170, 49650, "Mesmo livro", position="top", size=50), T(53650, 56250, "Ano 336", size=60),
        T(57100, 60500, "Quem copiou quem?", position="top", size=48), T(60950, 63700, "O Natal veio depois?", eyebrow="Teoria 1", size=44), T(64000, 68650, "Ou o Sol veio depois?", eyebrow="Teoria 2", size=44),
        T(77000, 80100, "Século 12", eyebrow="Manuscrito de um bispo sírio", size=52), T(80500, 82700, "800 anos depois", position="top", color="primary", size=46), T(90000, 91350, "Não prova", stamp=True, position="free", x=880, y=300, size=48),
        T(94000, 98000, "A volta da luz", eyebrow="O solstício", size=48), T(102000, 104300, "Rumo ao norte", size=44)]
c.so += [S("impacto", 7000, volume=.7), S("clique", 17700), S("clique", 19700), S("impacto", 18318), S("passagem", 32400), S("subida", 40300, durationMs=1700), S("impacto", 42050, volume=1.2), S("impacto", 45100), S("toque", 46500), S("toque", 48170), S("passagem", 49500), S("impacto", 54386, volume=.8),
         S("vento", 56500, durationMs=4200, volume=.8), S("impacto", 77100, volume=.7), S("clique", 83900), S("carimbo", 90000), S("vento", 91600, durationMs=6400, volume=.6), S("passagem", 99800, durationMs=1900)]
c.salva()

# 6 ------------------------------------------------------------------ norte, sala, fechamento
c = Cap(6, D, dict(already=4, alreadyPaid=[1, 2, 3]), "O rei da cerveja", 4)
c.foto("fiorde", 4300, "fiorde2", (.5, .5, 1.05), (.55, .4, 1.22), look="escuro")
c.globo("noruega", 9000, gc((4000, 9, 56, .9, .1), (9300, 8, 60.6, .4, .4)), (-120, -20), clouds=lv((A0, .2)), exposure=1.3, countries=["Norway"], pins=[dict(at=[5.4, 59.9], text="Noruega", atMs=4700, size=22)])
c.foto("chifre", 13000, "chifre", (.45, .5, 1.05), (.6, .5, 1.3))
c.foto("haakon", 16550, "espada", (.5, .15, 1.0), (.5, .1, 1.12), layout="card")
c.foto("saga", 21950, "geiranger", (.4, .5, 1.05), (.6, .4, 1.25), look="escuro")
BARRIS = [modelo("lp.barrel", [x, y, z], .62, i, untilMs=u) for i, (x, y, z, u) in enumerate([(1.0, .02, .5, 31400), (1.6, .02, .1, 31400), (2.15, .02, .6, 30700), (1.3, .62, .3, 30000), (1.9, .62, .35, 29400), (1.6, 1.22, .3, 28900)])]
c.maq("cerveja", 31550, [-2.4, 1.6, 7.4], [1.5, 1.7, 6.6], [.1, 1.0, 0],
      [*BARRIS, bloco([1.2, .3, 1.1], [-1.4, .17, -.2], MAD), bloco([.62, .95, .06], [-1.4, .85, -.2], "#8E2B2B"), host("padrao", [-1.4, .32, -.1], (A0, "apontando"), scale=.74, lit=.16), *coroa(-1.4, 1.86, -.07, 1.1), placa("LEI", [-2.35, .4, -.6], .8, .46, 74, "#8E2B2B", glow=.3, post=True), host("explorador", [.15, .02, .8], (A0, "parado"), (26000, "em_panico"), (28200, "segurando"), (30900, "em_panico"), scale=.68, lit=.18),
       luz([-.35, .7, -.8], "#FF8A3C", 5)],
      dict(radius=3.0, color="#33402E"), dict(ambient=.42, rim="#6E8AC4", focus=[0, .7, 0], angle=.6), fov=31, blur=1.4, reconstruction=True)
c.foto("jul", 35000, "noruega_monet", (.5, .5, 1.05), (.55, .55, 1.25))
c.foto("arvore", 37350, "windsor", (.5, .4, 1.3), (.5, .38, 1.5))
c.foto("estrasburgo", 43000, pick("estr_nave", "estr_1890"), (.45, .45, 1.05), (.3, .35, 1.45))
c.foto("arvore_fam", 48150, "arvore_homer", (.5, .72, 1.5), (.45, .7, 1.8), look="sepia")
SALA = lambda: [cil(1.5, .02, 1.5, [0, .035, .4], "#8E3B3B"), modelo("furn.loungeSofa", [-1.5, .02, -.8], .9), modelo("lp.tree_pine", [1.7, .02, -.7], 2.1), bola(.09, [1.7, 2.12, -.7], "#FFD36B", glow=2.6), *[bola(.05, [1.7 + dx, y, -.7 + dz], cor, glow=1.8) for dx, y, dz, cor in [(-.2, .95, .3, "#FF5A50"), (.18, 1.05, .28, "#FFC46B"), (0, 1.4, .2, "#7FE3F2"), (-.1, 1.7, .12, "#FFC46B"), (.12, 1.6, .14, "#FF5A50"), (.25, .8, .3, "#7FE3F2")]],
                bloco([.5, .36, .45], [.95, .2, .1], "#B23A3A"), bloco([.08, .38, .47], [.95, .2, .1], OURO), bloco([.38, .28, .36], [1.35, .16, .55], "#2F7FB5"), modelo("furn.tableCoffee", [-1.05, .02, .45], .42), modelo("lp.cake", [-1.25, .44, .45], .3), modelo("lp.watermelon", [-.75, .44, .5], .16), luz([1.5, 1.4, .4], "#FFB35C", 5)]
c.maq("sala1", 53850, [-2.8, 1.7, 6.8], [-.2, 1.5, 5.4], [.2, .8, 0], [*SALA(), host("padrao", [.0, .02, .1], (A0, "parado"), (50300, "apontando"), scale=.72, lit=.18)], dict(shape="box", size=[5.8, 3.6], color="#4A3A2A"), dict(ambient=.5, key="#FFC98A", focus=[0, .6, 0], angle=.62), fov=32, blur=1.4)
c.foto("volta_sol", 56750, "aurora", (.6, .2, 1.1), (.7, .02, 1.35), look="vivo")
c.maq("sala2", 61600, [2.9, 1.3, 5.6], [.6, 1.1, 4.6], [1.0, .95, -.2], [*SALA(), bloco([1.1, .08, .7], [.1, .07, 1.0], MAD), *[bloco([.07, .72, .07], [.1 + d * .48, .45, .75], MAD) for d in (-1, 1)], bloco([1.2, .07, .62], [.1, .84, .85], "#B08A4A"), bloco([.95, .66, .04], [.1, .45, .68], "#5A3E22"),
       bloco([.26, .1, .18], [.1, .17, 1.12], "#D9B35B"), bola(.06, [.1, .25, 1.12], "#FFE2A8", glow=1.4), cil(.05, .32, .13, [-.2, .28, 1.02], "#2F5FA5"), bola(.075, [-.2, .5, 1.02], "#E8C3A0"), cil(.05, .38, .13, [.4, .31, 1.02], "#8E5A1C"), bola(.075, [.4, .56, 1.02], "#E8C3A0"), luz([.1, .5, 1.5], "#FFC46B", 2, 2)],
      dict(shape="box", size=[5.8, 3.6], color="#4A3A2A"), dict(ambient=.45, key="#FFC98A", focus=[.6, .6, 0], angle=.62), u=[.3, .55, .4], fov=32, blur=1.4)
c.globo("ironia", 70350, gc((61300, 14, 44, 1.6, .05), (65500, 5, 30, 1.9, .05), (70700, -50, -17, 1.1, .1)), [(150, -23.4, 61300), (150, -23.4, 65500), (300, -23.4, 69000)], clouds=lv((A0, .25)), exposure=1.25, countries=["Brazil"], brazilDetail=False)
c.foto("dia", 75450, PRES, (.5, .5, 1.05), (.5, .6, 1.3))
c.foto("gente", 78200, pick("callet", "preparo"), (.5, .5, 1.05), (.45, .5, 1.2))
c.pag("livro_fim", 82250, "dedicatio", [-.5, -1.0, 3.0], [0, .1, 3.7], [0, 0, 0])
c.foto("fim", 90600, "orion", (.45, .5, 1.04), (.5, .45, 1.16))
c.tx = [T(7650, 8900, "O Jól", eyebrow="Festa de inverno", size=52), T(9850, 12800, "Beber era sagrado", eyebrow="Chifre de beber", size=42), T(13150, 16400, "Haakon, o Bom", eyebrow="Rei da Noruega, século 10", size=44), T(17800, 21700, "Muda a festa de data", eyebrow="A saga do rei", size=42),
        T(23000, 27800, "Mesmo dia do Natal", eyebrow="Jól, por lei", position="top", size=42), T(29200, 31300, "Até acabar o barril", position="top", size=42), T(33100, 34850, "Jul", eyebrow="Natal, em norueguês", size=60), T(38700, 42800, "1539", eyebrow="Catedral de Estrasburgo", size=60),
        T(45250, 48000, "Cristãos do norte", size=44), T(51900, 53700, "Roma", eyebrow="Presente e mesa", position="top", size=48), T(54000, 56600, "O solstício", eyebrow="A data", size=48), T(56850, 58850, "O norte", eyebrow="A árvore", position="top", size=48), T(59050, 61400, "Belém", eyebrow="O presépio", position="top", size=48),
        T(63500, 66700, "Noite mais longa", size=46), T(67700, 70100, "Quase o dia mais longo", eyebrow="Brasil", size=42), T(71000, 73150, "Festa pagã?", size=50), T(80300, 82100, "As duas festas", color="secondary", size=46)]
c.so += [S("vento", 300, durationMs=8000, volume=.7), S("impacto", 7829, volume=.7), S("impacto", 14090, volume=.6), S("clique", 22681), S("clique", 27900), *[S("clique", a, volume=.6) for a in (28900, 29400, 30000, 30700, 31400)], S("impacto", 33340, volume=.6), S("impacto", 38800, volume=.7), S("toque", 51950), S("toque", 54100), S("toque", 56900), S("toque", 59100),
         S("passagem", 65500, durationMs=1900), S("subida", 78400, durationMs=1800), S("impacto", 80295), S("impacto", 85750, volume=.5)]
c.salva()
print("6 storyboards")
