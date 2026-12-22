#!/usr/bin/env python3
"""Monta os storyboards documentais de ano-de-branco-c01..c06 (python3 episodes/ano-de-branco/build_storyboards.py).
Todos os tempos abaixo são em SEGUNDOS da narração (captions.json); o atraso da cartela entra sozinho."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EP = "ano-de-branco"
IMG = ROOT / f"episodes/{EP}/imagens"
WC = "https://commons.wikimedia.org/wiki/File:"
def cr(t, a, l, u, y): return dict(title=t, author=a, source="Wikimedia Commons", license=l, url=WC + u, year=y)
CRED = {
    "altar": cr("Umbanda é declarada patrimônio imaterial do Rio de Janeiro", "Tânia Rêgo/Agência Brasil", "CC BY 2.0", "Umbanda_%C3%A9_declarada_patrim%C3%B4nio_imaterial_do_Rio_de_Janeiro_%2830867828775%29.jpg", "2016"),
    "guia": cr("Umbanda é declarada patrimônio imaterial do Rio de Janeiro", "Tânia Rêgo/Agência Brasil", "CC BY 2.0", "Umbanda_%C3%A9_declarada_patrim%C3%B4nio_imaterial_do_Rio_de_Janeiro_%2830235532184%29.jpg", "2016"),
    "copa": cr("Rio New Year Fireworks", "Porto Bay Hotels & Resorts", "CC BY 2.0", "Rio_New_Year_Fireworks.jpg", "2004"),
    "presente": cr("Presente para Iemanjá, Praia do Rio Vermelho", "Fabio Rodrigues Pozzebom/ABr", "CC BY 3.0 BR", "Presente_para_Iemanja_Praia_do_Rio_Vermelho3.jpg", "2008"),
    "oferenda": cr("Oferenda para Yemanja", "Toluaye", "Domínio público", "Oferenda_para_Yemanja.JPG", "2008"),
    "tata": cr("Tancredo da Silva Pinto", "Reprodução de livro, autor não identificado", "autoria não identificada", "Tata_Tancredo_da_Silva_Pinto.jpg", "s.d."),
    "terreiro": cr("Salão do Axé Ilê Obá, São Paulo", "Thiagodutramorais", "CC BY-SA 4.0", "AX%C3%89_IL%C3%8A_OB%C3%81_08.jpg", "2016"),
    "afonja": cr("Terreiro Ilê Axé Opô Afonjá, Salvador", "Antônio Milena/ABr", "CC BY 3.0 BR", "Barracao_do_Opo_Afonja.jpeg", "2003"),
    "oxala": cr("Estátua de Oxalá, Costa do Sauípe", "Isha", "CC BY 3.0", "Oxal%C3%A1.jpg", "s.d."),
    "roma": cr("Capodanno romano", "Zabbo", "CC BY-SA 3.0", "Capodanno_romano.jpg", "2012"),
}
def ia(t): return dict(title=t, author="Camada Extra", source="Gemini", site="imagem gerada por IA", license="Gerada para o canal", url="https://gemini.google.com")
for n, tt in dict(familia_fogos="Família de branco na virada", praia_branco="Praia de branco na virada", sete_ondas="Pulando ondas na virada", varal_amarelo="Calcinha amarela no varal", cinco_cores="As cinco cores da virada", gaveta="A gaveta de baixo", roupa_separada="A roupa da virada").items(): CRED["ia_" + n] = ia(tt)
(ROOT / f"episodes/{EP}/creditos.json").write_text(json.dumps(CRED, ensure_ascii=False, indent=1) + "\n")
BR, RED = "#F2EFE8", "#FF5A50"
COPA = [-43.18, -22.975]
PELE = ["#5A3A28", "#8A5A3C", "#3E281C", "#B9835C"]
CORES = dict(amarelo="#F2C230", vermelho="#D3342B", rosa="#F08DB0", verde="#3FA35B", azul="#4C8FD6")
D = 0


def k(s): return max(0, int(round(s * 1000)) + D)
def lv(*p): return [dict(atMs=k(a), value=v) for a, v in p]
def T(a, b, t, **x): return dict(startMs=k(a), endMs=k(b), text=t, **x)
def S(i, a, **x): return dict(id=i, atMs=k(a), **x)
def gc(*p): return [dict(atMs=k(a), lon=lo, lat=la, alt=al, tilt=ti) for a, lo, la, al, ti in p]
def pin(at, t, a, **x): return dict(at=at, text=t, atMs=k(a), **{"size": 20, **x})


class Cap:
    def __init__(s, n, delay, fim, layers):
        global D
        D = delay; s.n, s.d, s.layers, s.fim = n, delay, layers, k(fim)
        s.sc, s.tx, s.so, s.usadas = [], [], [], {}
        s.p = f"episodes/{EP}-c0{n}/"
    def add(s, i, b, tipo, **x):
        a = s.sc[-1]["endMs"] if s.sc else 0
        s.sc.append(dict(id=i, sceneType=tipo, startMs=a, endMs=b, **x))
    def ini(s): return s.sc[-1]["endMs"] if s.sc else 0
    def cartela(s, layer, t, b=.2, i="cartela"): s.add(i, k(b), "title_card", layer=layer, title=t)
    def img(s, f): s.usadas[f] = CRED[f]; return f"{s.p}broll/{f}.jpg"
    def foto(s, i, b, f, de, ate, **x):
        if f.startswith("ia_"): x["reconstruction"] = True
        s.add(i, k(b), "photo", image=s.img(f), credit=CRED[f], **{"from": dict(x=de[0], y=de[1], scale=de[2]), "to": dict(x=ate[0], y=ate[1], scale=ate[2])}, **x)
    def pagina(s, i, b, f, p, q, t, u):
        a = s.ini(); s.add(i, k(b), "page", image=s.img(f), credit=CRED[f], camera=[dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=k(b) + 300, position=q, target=u)])
    def globo(s, i, b, camera, sol, **x): s.add(i, k(b), "globe", camera=camera, sun=[dict(atMs=0, lon=sol[0], lat=sol[1])], **x)
    def maq(s, i, b, p, q, t, objs, base=None, mood=None, u=None, **x):
        a = s.ini(); e = k(b)
        s.add(i, e, "maquette", camera=[dict(atMs=max(0, a - 300), position=p, target=t), dict(atMs=e + 300, position=q, target=u or t)], objects=objs, **({"base": base} if base else {}), **({"mood": mood} if mood else {}), **x)
    def salva(s):
        out = ROOT / s.p; (out / "broll").mkdir(parents=True, exist_ok=True)
        s.sc[-1]["endMs"] = s.fim
        tit = json.loads((ROOT / f"episodes/{EP}/longo.json").read_text())["capitulos"][s.n - 1]["titulo"]
        sb = dict(slug=f"{EP}-c0{s.n}", title=tit, formato="documental", badge="HISTORIA", arco="investigacao", durationMs=s.fim,
                  audio=dict(narration=s.p + "audio/narration.mp3", captions=s.p + "audio/captions.json", delayMs=s.d, ambience=s.p + "audio/ambiente.wav"),
                  layers=s.layers, scenes=s.sc, texts=s.tx, sounds=s.so)
        (out / "storyboard.json").write_text(json.dumps(sb, ensure_ascii=False, indent=1) + "\n")
        (out / "broll/manifest.json").write_text(json.dumps({f + ".jpg": dict(c, file=f"{s.p}broll/{f}.jpg") for f, c in s.usadas.items()}, ensure_ascii=False, indent=1) + "\n")
        for f in s.usadas: (out / "broll" / f"{f}.jpg").write_bytes((IMG / f"{f}.jpg").read_bytes())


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
def placa(t, pos, w=1.4, h=.42, px=54, bg="#0D1117", cor="#F4EFE6", **x): return dict(type="panel", text=t, position=pos, width=w, height=h, px=px, background=bg, color=cor, **{"glow": .35, **x})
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
def relogio(t0, t1):  # disco com ponteiros quase na meia-noite
    o = [cil(1.25, .12, 1.25, [0, 1.75, -.4], "#1A212B")]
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

# 1 ---------------------------------------------------------------- gancho
c = Cap(1, 0, 54.4, dict(lightAt=[16200, 18800, 23000, 26100]))
c.foto("fogos", 6.2, "copa", (.45, .22, 1.04), (.5, .62, 1.1))
c.foto("iguais", 11.0, "ia_praia_branco", (.72, .55, 1.3), (.42, .55, 1.12))
MIX = ["#C2473B", "#3F6FA8", "#D9A441", "#4E8A5A", "#8A5AA0"]
c.maq("branco", 16.05, [-2.6, 2.3, 7.2], [1.2, 1.9, 6.0], [0, .6, .5], [*praia(3.0), *ate(povo(5, 15, .44, -.2, .5, MIX), None, 14.5), *ate(povo(5, 15, .44, -.2, .5), 14.5), onda(-.85), onda(-1.3, .3)], PB,
      dict(NOITE, level=lv((10, .55), (14.3, .55), (14.5, 1.9), (15.4, 1.15)), focus=[0, .4, .8]), fov=33, blur=1.3)
c.foto("q_branco", 18.65, "guia", (.45, .45, 1.06), (.5, .5, 1.16))
BATIDA = lambda a, b: [*casa(-1.2, -.3, 1.35), modelo("lp.police_car", [1.7, .02, .5], .85, -1.2), *tambor(-.1, .9, .55), *giro(a, b, 1.7, 1.3, .6), modelo("lp.tree_palm", [-2.6, .02, -.9], 2.3)]
c.maq("q_policia", 22.85, [3.2, 1.7, 7.0], [1.6, 1.5, 6.2], [.1, .7, 0], BATIDA(18.3, 23.4), bx(7, 4, "#2A2620"), dict(NOITE, level=lv((18, .5), (23, .6)), focus=[0, .4, 0]), fov=32, blur=1.3, reconstruction=True)
VARAL = [cil(.05, 2.5, .05, [-2.5, 1.25, 0], "#6B5038"), cil(.05, 2.5, .05, [2.5, 1.25, 0], "#6B5038"), bloco([5.0, .02, .02], [0, 2.3, 0], "#D8D2C4")]
c.foto("q_calcinha", 26.0, "ia_varal_amarelo", (.5, .5, 1.02), (.5, .45, 1.3))
c.maq("promessa", 31.7, [1.8, 1.5, 7.8], [.6, 1.6, 6.8], [.9, 1.2, 0], [placa("PAZ", [-1.2, 1.9, -.4], 1.7, .72, 96, "#F2EFE8", "#1A212B"), placa("+  ?", [-1.2, 1.08, -.4], 1.7, .72, 96, "#B3261E", fromMs=k(28.6), glow=.6), host("detetive", [.5, .02, .4], (0, "parado"), (28.3, "apontando"), scale=.86, lit=.1, flip=True)],
      dict(radius=2.3, color="#242A33"), dict(level=lv((25.8, .02), (26.6, 1)), ambient=.26, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.3, focusAt=[0, 1.2, 0])
c.foto("paz", 37.4, "ia_familia_fogos", (.5, .5, 1.04), (.42, .62, 1.3))
c.foto("tambor", 41.4, "terreiro", (.62, .55, 1.25), (.3, .5, 1.45))
c.foto("flor", 43.0, "presente", (.45, .7, 1.05), (.48, .66, 1.18))
c.maq("batida", 44.8, [-2.8, 1.3, 6.2], [-1.8, 1.3, 5.6], [.2, .7, 0], BATIDA(42.6, 45.3), bx(7, 4, "#2A2620"), dict(NOITE, level=lv((42, .6)), focus=[0, .4, 0]), fov=32, blur=1.3, reconstruction=True)
c.pagina("sambista", 47.8, "tata", [.35, -.3, 2.3], [.1, .3, 1.85], [0, .1, 0], [0, .45, 0])
c.foto("dono", 54.4, "afonja", (.5, .5, 1.05), (.52, .5, 1.28))
c.tx = [T(.3, 2.4, "31 de dezembro", eyebrow="Copacabana, Rio", size=48), T(16.05, 18.5, "Por que branco?", position="top", size=40), T(18.7, 22.7, "Da batida policial à festa?", position="top", size=38), T(22.9, 25.8, "E a calcinha amarela?", position="top", size=40),
        T(28.4, 31.5, "Um segundo sentido", eyebrow="O branco tem", eyebrowColor="accent", position="free", x=790, y=210, size=38), T(34.3, 37.0, "Paz", eyebrow="A primeira camada", size=60), T(49.9, 53.6, "Caso de polícia", eyebrow="A fé", color="primary", size=48)]
c.so = [S("impacto", 0), S("vento", .3, durationMs=5500, volume=.8), S("impacto", 1.4, volume=.6), S("impacto", 3.2, volume=.5), S("subida", 12.8, durationMs=1700), S("impacto", 14.5), S("toque", 16.2), S("toque", 18.8), S("toque", 23.0), S("subida", 24.3, durationMs=1700), S("impacto", 26.1), S("passagem", 31.6), S("impacto", 40.8, volume=.6), S("impacto", 43.1, volume=.8), S("clique", 45.0), S("impacto", 52.4)]
c.salva()

# 2 ---------------------------------------------------------------- terreiros e polícia
c = Cap(2, 1900, 91.4, dict(already=4))
c.cartela(2, "Nossas coisas estão com a polícia")
c.foto("terreiro", 5.1, "terreiro", (.5, .5, 1.03), (.54, .48, 1.3))
c.globo("atlantico", 15.3, gc((4.8, 8, 0, 1.7, .05), (15.6, -34, -9, 1.35, .1)), (-20, 0), clouds=lv((0, .4)), exposure=1.1, routes=[dict(points=p, startMs=k(a), endMs=k(a + 3.6)) for a, p in ((5.6, [[2.4, 6.4], [-15, -2], [-38.5, -12.97]]), (6.2, [[13.2, -8.8], [-12, -17], [-43.2, -22.9]]), (6.8, [[-15.6, 11.9], [-30, 5], [-44.3, -2.5]]))])
c.globo("jeitos", 28.2, gc((15, -40, -13, .95, .05), (22, -44, -16, .95, .05), (28.5, -46, -20, .85, .08)), (-50, -10), clouds=lv((0, .15)), exposure=1.1, countries=["Brazil"],
        pins=[pin([-38.5, -12.97], "Candomblé", 15.6), pin([-34.9, -8.05], "Xangô", 17.8), pin([-44.3, -2.53], "Casa de mina", 20.0, side="left"), pin([-51.2, -30.03], "Batuque", 22.4, side="left"), pin([-43.2, -22.9], "Umbanda", 25.3, color="#FFC46B")])
c.foto("altar", 35.1, "altar", (.7, .45, 1.3), (.35, .42, 1.3))
CASAS = [*casa(-2.3, -.4, .85), *casa(-.8, -.9, .85, "#D9E4E6"), *casa(.8, -.9, .85, "#EADBC0"), *casa(2.3, -.4, .85, "#E4D3D3")]
c.maq("visita", 42.5, [-3.0, 2.8, 7.8], [1.6, 1.9, 6.8], [0, .6, -.1], [*CASAS, *pessoa(-2.3, .5), *pessoa(-.8, .1, pele=1), *pessoa(.8, .1, pele=2), *pessoa(2.3, .5, pele=3), dict(modelo("lp.police_car", [5, .02, 1.3], .75, -1.57), moves=[dict(atMs=k(38.6), position=[6.5, .02, 1.3]), dict(atMs=k(41.2), position=[.1, .02, 1.3])]), *giro(39, 43, .1, 1.1, 1.3)],
      bx(7.4, 4.6, "#2A2620"), dict(NOITE, level=lv((35, .8), (39, .55), (43, .4)), focus=[0, .3, 0]), fov=33, blur=1.3, reconstruction=True)
c.foto("epoca", 46.3, "terreiro", (.3, .45, 1.35), (.42, .48, 1.2), look="noite")
c.maq("levam", 52.9, [2.8, 2.1, 7.0], [-1.0, 1.7, 6.4], [.1, .6, .2], [*casa(-1.9, -.5, 1.4), modelo("lp.truck", [2.2, .02, .1], 1.15, 1.57), *[x for j, (o, a) in enumerate([(tambor(-1.1, .7, .5), 46.8), (tambor(-1.1, .7, .65), 48.4), ([modelo("lp.chest", [-1.1, .02, .7], .42)], 50.0)]) for x in ate(anda(o, (a, 0, 0, 0), (a + 2.2, 2.5, .1, -.2)), a - .4, a + 2.3)], *pessoa(-2.9, .9), *pessoa(-2.4, 1.3, pele=2), *giro(46, 53.4, 2.2, 1.5, .8)],
      bx(7.4, 4.4, "#2A2620"), dict(NOITE, level=lv((46, .7)), focus=[0, .3, 0]), fov=33, blur=1.3, reconstruction=True)
ALTAR = [bloco([1.7, .7, .8], [-.5, .37, -.2], BR), bloco([1.2, .35, .6], [-.5, .9, -.3], BR), *vela(-1.1, .05, .24, .72), *vela(.1, .05, .24, .72), *flor(-.8, -.2, BR, 1.08), *flor(-.65, -.25, "#F0C9D4", 1.08), *flor(-.2, -.2, BR, 1.08), cil(.16, .3, .1, [-.48, 1.23, -.3], "#D9B45A")]
c.maq("prova", 59.5, [-1.8, 1.5, 6.6], [.4, 1.5, 5.4], [.3, .85, 0], [*ALTAR, placa("PROVA Nº 1", [-.5, .45, .26], 1.5, .4, 54, "#B3261E", fromMs=k(57.6), glow=.5), lz(0, -.5, 1.6, .7, 3), host("detetive", [1.25, .02, .2], (0, "parado"), (56.6, "apontando"), scale=.72, lit=.1, flip=True)], dict(radius=2.4, color="#2A2620"), dict(ambient=.35, beam=.2, focus=[0, .8, 0]), fov=31, blur=1.4, reconstruction=True)
c.maq("avo", 67.9, [-2.4, 1.2, 5.6], [-.9, 1.1, 4.4], [.1, .75, 0], [*casa(1.7, -1.0, 1.6), *pessoa(-.25, .3, BR, 0, 1.75, turb=True), *pessoa(.45, .5, "#E8C6CF", 1, 1.05), lz(0, .3, 1.7, 1.2, 4)], dict(radius=2.7, color="#2A2620"), dict(QUENTE, level=lv((59, .5), (61, .8))), fov=30, blur=1.6, reconstruction=True)
c.maq("campanha", 74.3, [2.6, 1.6, 6.8], [.2, 1.4, 5.4], [0, .7, 0], [*pessoa(0, .9, BR, 1, 1.7, turb=True), *ate(povo(1, 6, .62, .15, .5, e=1.25), 70.8), *ate(povo(1, 8, .6, -.45, .5, e=1.25), 71.8), *ate(povo(1, 9, .6, -1.05, .5, e=1.25), 72.8)], bx(6.8, 4, "#2A2620"), dict(QUENTE, level=lv((67, .5), (73, 1.1))), fov=31, blur=1.5, reconstruction=True)
VIT = [bloco([1.1, .8, .8], [x, .42, 0], "#39424E") for x in (-2.0, 0, 2.0)] + [modelo("lp.column", [x, .02, -1.2], 2.4) for x in (-3.0, -1.0, 1.0, 3.0)]
def sobe(o, dy): return [dict(i, position=[i["position"][0], i["position"][1] + dy, i["position"][2]]) for i in o]
c.maq("museu", 85.1, [-3.2, 1.8, 7.4], [1.8, 1.7, 6.6], [0, 1.1, 0], [*VIT, *sobe(tambor(-2.0, 0, .6), .8), *sobe(tambor(2.0, 0, .5, "#5E3A24"), .8), cil(.24, .42, .13, [0, 1.05, 0], "#D9B45A"), *[lz(0, x, 2.1, .5, 3, 2.5) for x in (-2, 0, 2)], placa("MAGIA NEGRA", [0, 2.35, -.9], 2.5, .52, 66, "#241B1B", "#B9AFA2", untilMs=k(82.9), glow=.1), placa("NOSSO SAGRADO", [0, 2.35, -.9], 2.9, .56, 66, "#F2EFE8", "#1A212B", fromMs=k(83.2), glow=.8)],
      bx(7.6, 4), dict(QUENTE, level=lv((74, .5), (82.6, .5), (83.3, 1.2)), focus=[0, .8, 0]), fov=33, blur=1.3, reconstruction=True)
c.foto("viatura", 87.6, "altar", (.4, .42, 1.5), (.45, .35, 1.3), look="escuro")
c.foto("cor", 91.4, "guia", (.55, .72, 1.5), (.48, .5, 1.15))
c.tx = [T(3.3, 5.0, "O terreiro", eyebrow="A casa da fé", size=50), T(5.6, 9.6, "Atlântico", eyebrow="A travessia forçada", size=46), T(9.8, 12.6, "A fé veio junto", size=44), T(28.3, 31.2, "Umbanda", eyebrow="Rio, começo do século 20", size=50), T(31.4, 34.9, "Orixás, caboclos e santos", size=40), T(38.7, 42.2, "Fés diferentes, mesma batida", position="top", size=36),
        T(42.8, 46.1, "1890 – 1946", eyebrow="Rio de Janeiro", size=56), T(50.5, 52.7, "Prova de crime", color="primary", size=46), T(54.0, 56.0, "Coleção “Magia Negra”", eyebrow="Nome dado na época", position="free", x=700, y=120, size=34),
        T(62.4, 65.0, "“Nas mãos da polícia”", eyebrow="Iyá Davina, a avó", size=42), T(65.2, 67.7, "Iyá Davina", eyebrow="Mãe de santo", size=44), T(68.0, 70.8, "Mãe Meninazinha de Oxum", eyebrow="A neta", size=40),
        T(75.8, 79.9, "{n} peças", eyebrow="Museu da República", size=56, counter=dict(**{"from": 0, "to": 519}, startMs=k(75.8), endMs=k(77.6)))]
c.so = [S("toque", -1.7), S("passagem", 0), S("vento", 5.2, durationMs=8000, volume=.7), *[S("clique", a) for a in (15.6, 17.8, 20.0, 22.4)], S("impacto", 25.3, volume=.6), S("motor", 38.8, durationMs=2600, volume=.6), S("impacto", 41.3), S("impacto", 46.4, volume=.7), S("impacto", 54.0, volume=.7), S("carimbo", 57.6), S("vento", 60, durationMs=6000, volume=.4), S("impacto", 74.3, volume=.9), S("subida", 81.4, durationMs=1700), S("impacto", 83.2), S("motor", 85.2, durationMs=2200, volume=.5), S("impacto", 89.9)]
c.salva()

# 3 ---------------------------------------------------------------- Oxalá, Iemanjá
c = Cap(3, 1900, 58.3, dict(already=4, pay=[dict(layer=1, atMs=k(4.6))]))
c.cartela(1, "O dono do branco")
c.foto("cores", 2.8, "guia", (.4, .4, 1.3), (.5, .5, 1.12))
c.foto("oxala", 7.2, "oxala", (.45, .55, 1.04), (.45, .28, 1.1))
B = "#A8653C"
c.maq("barro", 13.2, [-2.2, 1.5, 5.4], [1.4, 1.5, 4.6], [0, .85, 0], [cil(.95, .16, .95, [0, .1, 0], "#5B4636"), cil(.7, .1, .7, [0, .23, 0], "#7A5A40"), *ate([bola(.34, [0, .5, 0], B)], None, 8.0), *ate([cil(.3, .6, .4, [0, .58, 0], B)], 8.0, 9.0), *ate([cil(.16, .95, .4, [0, .75, 0], B)], 9.0), *ate([bola(.23, [0, 1.4, 0], B)], 10.0), *[bola(.12, [x, .1, z], B) for x, z in ((-1.4, .5), (1.3, .7), (1.5, .2))]], dict(radius=2.1, color="#2A2620"), dict(QUENTE, beam=.25, level=lv((7, .5), (10, 1.1))), fov=29, blur=1.6, reconstruction=True)
c.foto("cajado", 16.0, "oxala", (.5, .3, 1.5), (.48, .42, 1.2))
c.foto("sexta", 23.9, "afonja", (.4, .52, 1.12), (.58, .52, 1.3))
RODA = [i for j in range(11) for i in pessoa(2.05 * math.cos(math.pi * (.98 + j * .104)), 2.0 * math.sin(math.pi * (.98 + j * .104)) + .5, [BR, "#E6DCC6", "#C9D9E6"][j % 3], j, 1.0)]
c.maq("iniciacao", 33.2, [-1.8, 2.3, 6.8], [1.2, 1.8, 5.6], [0, .6, 0], [*casa(0, -2.2, 1.5), *RODA, *anda(pessoa(0, -.9, "#FFFFFF", 0, 1.35, turb=True), (26.4, 0, 0, -.3), (30.6, 0, 0, 1.2)), lz(0, 0, 2, 1, 4)], dict(radius=3.3, color="#4A3828"), dict(QUENTE, beam=.25, level=lv((23, .5), (28.6, .6), (31.2, 1.3))), fov=32, blur=1.4, reconstruction=True)
c.foto("mar", 40.7, "presente", (.45, .72, 1.03), (.55, .48, 1.15))
c.foto("oferenda", 43.3, "oferenda", (.3, .75, 1.35), (.5, .55, 1.2))
c.foto("ondas", 49.9, "ia_sete_ondas", (.5, .7, 1.25), (.5, .5, 1.02))
c.globo("copa", 58.3, gc((49.6, -44, -20, 1.2, .05), (58.6, COPA[0], COPA[1], .2, .3)), (110, 10), clouds=lv((0, .3)), exposure=1.35, countries=["Brazil"])
c.tx = [T(4.5, 7.0, "Oxalá", eyebrow="O dono do branco", color="primary", size=56), T(10.9, 13.0, "O orixá da criação", size=42), T(20.6, 23.6, "O branco das sextas", eyebrow="Bahia", size=42), T(16.4, 19.8, "Sexta-feira", eyebrow="O dia de Oxalá", size=50), T(26.5, 29.4, "Iniciação", eyebrow="Candomblé", size=48),
        T(37.0, 40.5, "Iemanjá", eyebrow="Rainha do mar", size=58), T(45.1, 47.2, "{n} ondas", size=56, counter=dict(**{"from": 1, "to": 7}, startMs=k(45.3), endMs=k(47.1))), T(55.9, 58.2, "Copacabana", size=54)]
c.so = [S("toque", -1.7), S("impacto", 4.6), S("vento", 7.3, durationMs=5000, volume=.4), S("impacto", 10.0, volume=.5), S("subida", 28.9, durationMs=1700), S("impacto", 30.7, volume=.8), S("vento", 33.2, durationMs=9500, volume=.9), *[S("clique", 45.3 + i * .33, volume=.5) for i in range(7)], S("vento", 47.5, durationMs=3500, volume=.6), S("subida", 53.9, durationMs=1700), S("impacto", 55.8)]
c.salva()

# 4 ---------------------------------------------------------------- Tata Tancredo
c = Cap(4, 1900, 88.1, dict(already=4, alreadyPaid=[1]))
c.cartela(2, "O sambista que ocupou a praia")
c.pagina("retrato", 4.0, "tata", [-.4, -.5, 2.4], [.1, .25, 1.9], [0, -.15, 0], [0, .42, 0])
c.globo("cantagalo", 8.7, gc((3.7, -44, -20, .8, .05), (9, -42.4, -21.95, .22, .3)), (-60, -10), clouds=lv((0, .2)), exposure=1.1, countries=["Brazil"], pins=[pin([-42.37, -21.98], "Cantagalo", 4.4)])
c.foto("tata", 12.7, "terreiro", (.62, .45, 1.45), (.58, .45, 1.2))
c.maq("samba", 19.9, [-2.8, 1.8, 7.2], [1.6, 1.7, 6.2], [0, .8, 0], [*tambor(-1.6, .9, .7, "#B3261E"), *tambor(-.95, 1.05, .55, "#F2EFE8"), *tambor(1.0, 1.05, .6, "#B3261E"), *tambor(1.65, .9, .7, "#F2EFE8"), *povo(2, 9, .62, -.5, .55, ["#B3261E", BR], e=1.3), cil(.03, 1.9, .03, [0, .95, -1.2], "#D9B45A"), placa("DEIXA FALAR", [0, 1.95, -1.15], 2.3, .6, 72, "#B3261E", glow=.5)], bx(7, 4), dict(QUENTE, level=lv((12, .8), (15, 1.2))), fov=33, blur=1.3, reconstruction=True)
c.maq("radio", 25.1, [2.0, 1.5, 5.8], [-.6, 1.5, 4.8], [0, 1.0, 0], [bloco([2.6, .75, 1.1], [0, .4, 0], "#5D3E29"), modelo("furn.radio", [0, .78, 0], .95), lz(0, .9, 1.4, 1.4, 4)], dict(radius=2.2, color="#242A33"), dict(QUENTE, beam=.25), fov=30, blur=1.4, reconstruction=True)
c.maq("moedas", 33.6, [-2.8, 1.8, 7.0], [.8, 1.7, 6.0], [.1, .8, 0], [modelo("furn.radio", [-2.0, .02, .1], 1.2, .4), *casa(1.6, -.4, 1.6), *[modelo("lp.coin", [-1.3, 1, .5], .3, moves=[dict(atMs=k(25.6 + i * .5), position=[-1.5, .9, .6]), dict(atMs=k(26.2 + i * .5), position=[-.1, 1.7, .7]), dict(atMs=k(26.9 + i * .5), position=[.75 + (i % 5) * .38, .05 + .26 * (i // 5), 1.0])], fromMs=k(25.6 + i * .5)) for i in range(13)]], bx(6.8, 4), dict(QUENTE, beam=.2), fov=32, blur=1.3)
c.maq("esconder", 42.5, [-3.4, 2.2, 7.4], [2.6, 2.0, 6.6], [-1.2, .6, 0], [*casa(-2.4, -.4, 1.1, "#8B857A", False), modelo("lp.police_car", [-1.0, .02, .9], .7, 2.2, untilMs=k(39.2)), modelo("lp.tree_dark", [-3.2, .02, .4], 1.7), modelo("lp.tree_dark", [-1.6, .02, -1.2], 1.8), *ate(povo(5, 8, .42, -1.1, .55, x0=.4), 39.0), *ate([lz(0, 1.8, 2.6, .8, 8, 6)], 39.0), *ate([*vela(.6, 1.7), *vela(1.5, 1.8), *vela(2.4, 1.75)], 39.0)], bx(7.6, 4.4, "#2A2620"), dict(NOITE, level=lv((33, .45), (39, .45), (39.2, 1.3)), focus=[.6, .3, 0]), u=[1.2, .6, 0], fov=33, blur=1.3)
c.pagina("rosto", 48.5, "tata", [-.3, .5, 1.85], [.15, .42, 1.5], [0, .42, 0], [0, .44, 0])
c.globo("vitrine", 53.9, gc((48.2, -43.5, -22.3, .45, .1), (54.2, COPA[0], COPA[1], .16, .4)), (110, 10), clouds=lv((0, .1)), exposure=1.5, pins=[pin(COPA, "Copacabana", 51.2)])
PRAIA50 = [*praia(3.0), *povo(4, 11, .58, .1, .56, e=1.05), onda(-.85), onda(-1.2, .3), onda(-1.6, -.2), *[modelo("lp.tree_palm", [x, .05, 2.2], 1.7) for x in (-3.4, 3.4)]]
VELAS = [i for j in range(9) for i in vela(-2.9 + j * .72, 1.95 if j % 2 else 2.1, .2, .08)]
c.maq("rito", 60.8, [-3.0, 1.7, 7.4], [1.4, 1.4, 6.2], [0, .5, .6], [*PRAIA50, *ate(VELAS, 56.4), *ate([lz(0, x, .7, 1.9, 2.5, 2.4) for x in (-2, 0, 2)], 56.4), *[i for j in range(8) for i in ate(flor(-2.4 + j * .7, -.62, BR if j % 2 else "#F0C9D4", .08), 58.5)]], PB, dict(NOITE, level=lv((53, .5), (57, .75))), fov=33, blur=1.4, reconstruction=True)
c.foto("flores", 64.1, "presente", (.42, .7, 1.1), (.5, .5, 1.05))
c.maq("jornal", 72.5, [1.8, 1.6, 6.8], [.3, 1.6, 5.8], [.5, 1.05, 0], [bloco([1.9, 2.3, .06], [-.9, 1.35, -.3], "#E9E4D6"), placa("EDITORIAL", [-.9, 2.2, -.25], 1.6, .36, 66, "#E9E4D6", "#1A1A1A", glow=.2), *[bloco([1.6 if i % 4 else 1.2, .045, .02], [-.9, 1.85 - i * .13, -.25], "#8F897B") for i in range(11)], host("jornalista", [1.3, .02, .2], (0, "segurando"), (69.5, "apontando"), scale=.8, lit=.12, flip=True)], dict(radius=2.4, color="#242A33"), dict(ambient=.4, beam=.2, focus=[0, 1, 0], level=lv((63.6, .1), (64.6, 1))), fov=31, blur=1.3, reconstruction=True)
c.maq("incendio", 83.4, [-2.6, 1.9, 7.4], [1.4, 1.8, 6.6], [0, .75, .3], [*praia(3.0), onda(-.85), onda(-1.2, .3), onda(-1.6, -.2), *vela(0, 1.0, .3, .08), lz(0, 0, .8, 1.2, 4, 3), dict(modelo("lp.firetruck", [5, .08, .4], 1.1, -1.57), moves=[dict(atMs=k(76.4), position=[7, .08, .4]), dict(atMs=k(78.6), position=[1.6, .08, .4])]), host("jornalista", [-1.4, .08, 1.0], (0, "parado"), (75.0, "em_panico"), (80.8, "parado"), scale=.72, lit=.18)], PB, dict(NOITE, level=lv((72, .9)), focus=[0, .4, .6]), fov=33, blur=1.3)
c.foto("pegou", 88.1, "copa", (.78, .6, 1.6), (.55, .58, 1.08))
c.tx = [T(6.5, 8.5, "1904", eyebrow="Nascimento", size=60), T(9.6, 12.5, "Tata", eyebrow="Grande sacerdote", size=60), T(16.7, 19.7, "A pioneira do Estácio", eyebrow="Escola de samba", size=40), T(21.1, 24.9, "“General da Banda”", eyebrow="Na voz de Blecaute", size=44), T(27.6, 31.4, "Confederação de umbanda", eyebrow="Paga com o samba", size=40),
        T(36.5, 38.8, "Escondido", size=44), T(39.1, 42.3, "À vista de todos", color="primary", size=46), T(45.6, 48.3, "Anos 1950", eyebrow="Começo dos", size=54), T(54.2, 56.4, "Umbandistas", eyebrow="31 de dezembro", size=44), T(66.3, 72.2, "1952", eyebrow="O Globo, editorial", size=58, position="free", x=820, y=110), T(74.0, 76.8, "Risco de incêndio?", size=44)]
c.so = [S("toque", -1.7), S("impacto", 2.0), S("passagem", 4.0), S("impacto", 12.8, volume=.6), S("impacto", 13.5, volume=.4), S("impacto", 14.2, volume=.5), S("clique", 20.2), *[S("clique", 26.9 + i * .5, volume=.6) for i in range(13)], S("vento", 34, durationMs=4500, volume=.6), S("impacto", 39.0), S("impacto", 45.6, volume=.7), S("passagem", 48.5), S("vento", 53.9, durationMs=10000, volume=.8), S("carimbo", 66.4, volume=.7), S("motor", 76.5, durationMs=2200, volume=.6), S("subida", 84.4, durationMs=1700), S("impacto", 86.4)]
c.salva()

# 5 ---------------------------------------------------------------- como se espalhou
c = Cap(5, 1900, 90.0, dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=k(73.4))]))
c.cartela(2, "A roupa que se espalhou sozinha")
c.foto("pais", 5.6, "copa", (.5, .35, 1.04), (.55, .6, 1.16))
CHEGA = [("#C2473B", -3.2, 1.9, -.9, 1.35, 6.4, 0), ("#3F6FA8", 3.3, 1.8, .9, 1.35, 7.4, 1), ("#D9A441", -3.0, 2.2, -.1, 1.6, 8.6, 2)]
c.foto("porta", 12.7, "ia_praia_branco", (.5, .5, 1.04), (.2, .68, 1.45))
c.globo("praias", 20.2, gc((12.4, -43.4, -22.9, .3, .15), (20.5, -43.2, -22.88, .13, .35)), (110, 10), clouds=lv((0, .1)), exposure=1.5)
c.globo("pampulha", 28.4, gc((19.9, -44, -22, .8, .05), (23, -44, -20.5, .5, .1), (28.7, -43.98, -19.85, .2, .3)), (110, 10), clouds=lv((0, .15)), exposure=1.4, countries=["Brazil"], pins=[pin([-43.98, -19.85], "Lagoa da Pampulha", 25.0)])
VE = anda(pessoa(-3.2, 1.9, "#C2473B", 1, 1.25), (31.6, 0, 0, 0), (34.6, 2.4, 0, 0), (37.4, 2.7, 0, -.1))
c.maq("passando", 39.3, [-3.4, 1.6, 6.8], [-.6, 1.5, 6.0], [0, .6, .4], [*praia(3.0), bloco([7.4, .09, .8], [0, .06, 1.95], "#6E6A63"), onda(-.85), onda(-1.3, .3), *povo(2, 9, .6, -.3, .55, e=1.05, x0=-1.6), *[i for j in range(6) for i in flor(-1.2 + j * .6, .55, BR, .08)], *vela(-.6, .75, .2, .08), *vela(.9, .75, .2, .08), lz(0, .2, .8, .9, 3, 3), *VE], PB, dict(NOITE, level=lv((28, .8), (37.8, .8), (38.6, 1.2))), fov=33, blur=1.4, reconstruction=True)
c.foto("voltou", 42.5, "ia_praia_branco", (.5, .5, 1.5), (.55, .5, 1.3))
c.maq("teatro", 51.7, [3.0, 2.3, 7.4], [-1.2, 1.9, 6.4], [0, .7, 0], [bloco([7, .5, 1.0], [0, .27, -1.7], "#5D3E29"), bloco([1.3, 2.6, .2], [-2.9, 1.4, -1.9], "#8E1F1F"), bloco([1.3, 2.6, .2], [2.9, 1.4, -1.9], "#8E1F1F"), *[bloco([.42, .5, .1], [-2.4 + i * .6, .3, z + .3], "#7A1F1F") for i in range(9) for z in (-.4, .5)], *[modelo("lp.mini_" + ("fe" if (i + j) % 2 else "") + "male_" + "abcdef"[(i * 2 + j) % 6], [-2.4 + i * .6, .02, z], .85, 3.14, moves=[dict(atMs=k(43.6 + .22 * abs(i - 4) + j * .7 + n * .32), position=[-2.4 + i * .6, .02 + (.12 if n % 2 else 0), z]) for n in range(24)]) for i in range(9) for j, z in enumerate((-.4, .5))], host("padrao", [0, .02, 1.5], (0, "parado"), (43.0, "pulando"), (50.0, "parado"), scale=.62, lit=.2)], bx(7.6, 4.8), dict(QUENTE, level=lv((42, .9)), angle=.8), fov=33, blur=1.2)
G = lambda x, y, z: [x, y, z]
c.maq("gangorra", 64.6, [-2.4, 1.7, 7.4], [2.0, 1.8, 6.8], [0, 1.1, 0], [cil(.05, .8, .5, [0, .42, 0], "#39424E"), dict(bloco([5.2, .12, .7], [0, .88, 0], "#8F6343"), tilt=lv((51, 0), (56.4, 0), (57.4, .13), (60.2, .13), (61.8, -.13), (63.4, 0))), dict(placa("ANOS 1950", [-1.8, 1.3, 0], 1.7, .62, 76, "#F2EFE8", "#1A212B"), moves=[dict(atMs=k(a), position=[-1.8, y, 0]) for a, y in ((56.4, 1.3), (57.4, 1.07), (60.2, 1.07), (61.8, 1.53), (63.4, 1.3))]), dict(placa("ANOS 1970", [1.8, 1.3, 0], 1.7, .62, 76, "#B3261E"), moves=[dict(atMs=k(a), position=[1.8, y, 0]) for a, y in ((56.4, 1.3), (57.4, 1.53), (60.2, 1.53), (61.8, 1.07), (63.4, 1.3))])], dict(radius=3.2, color="#242A33"), dict(ambient=.45, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.2)
c.maq("semente", 70.4, [-1.4, 1.5, 5.0], [.6, 2.9, 7.6], [0, .5, 0], [*pessoa(0, .6, BR, 0, 1.0), *ate(povo(1, 7, .5, .1, .5), 66.4), *ate(povo(1, 11, .5, -.4, .5), 67.4), *ate(povo(3, 13, .5, -1.9, .5), 68.2), *ate(povo(2, 11, .5, 1.1, .5), 69.0)], bx(7.4, 4.8, "#4A4232"), dict(QUENTE, level=lv((64, .5), (68.6, 1.2))), fov=33, blur=1.3)
c.foto("fe", 74.7, "guia", (.42, .42, 1.28), (.5, .5, 1.06))
c.foto("convite", 80.0, "ia_familia_fogos", (.4, .65, 1.35), (.5, .5, 1.04))
c.maq("comoda", 86.75, [2.8, 1.8, 7.0], [.7, 1.6, 6.3], [.3, 1.2, 0], [*[dict(i, position=[i["position"][0] - .7, *i["position"][1:]], **({"moves": [dict(m, position=[m["position"][0] - .7, *m["position"][1:]]) for m in i["moves"]]} if "moves" in i else {})) for i in comoda(99)], host("explorador", [1.6, .02, .5], (0, "parado"), (83.2, "apontando"), scale=.8, lit=.14, flip=True), placa("PAZ", [-.7, 2.15, -.2], 1.0, .5, 80, "#F2EFE8", "#1A212B", untilMs=k(84.0)), placa("DINHEIRO?", [-.7, 2.15, -.2], 1.9, .5, 80, "#F2C230", "#1A212B", fromMs=k(84.1), untilMs=k(85.5)), placa("AMOR?", [-.7, 2.15, -.2], 1.3, .5, 80, "#D3342B", fromMs=k(85.5))], dict(radius=2.6, color="#242A33"), dict(ambient=.4, beam=.2, focus=[0, .8, 0]), fov=31, blur=1.3)
c.foto("gaveta", 90.0, "ia_gaveta", (.5, .5, 1.02), (.52, .5, 1.25))
c.tx = [T(5.8, 8.0, "Ninguém de fora", size=44), T(8.3, 10.8, "Uma flor", eyebrow="De qualquer crença", size=44), T(14.8, 17.3, "Ramos e Botafogo", eyebrow="Praias do Rio", size=42), T(17.5, 20.0, "Flamengo e Ilha", eyebrow="Praias do Rio", size=42), T(22.7, 25.3, "Belo Horizonte", eyebrow="Sem mar", size=46), T(32.0, 35.4, "Quem só passava", size=42), T(37.7, 39.2, "E gostou", size=42), T(47.0, 51.4, "E ninguém sabe quem puxou", position="top", size=36), T(87.0, 89.3, "A gaveta de baixo", size=42), T(39.6, 42.3, "No ano seguinte", size=44), T(54.3, 56.6, "As fontes discordam", position="top", size=38), T(75.0, 78.0, "Nenhuma lei. Nenhuma campanha.", size=36), T(78.2, 79.9, "Convite", color="primary", size=52)]
c.so = [S("toque", -1.7), S("impacto", 3.5, volume=.6), S("vento", 5.8, durationMs=6500, volume=.6), S("passagem", 12.7), S("clique", 15.0), S("clique", 16.4), S("clique", 17.6), S("clique", 18.6), S("impacto", 25.0, volume=.6), S("vento", 28.6, durationMs=9000, volume=.6), S("impacto", 39.3, volume=.6), *[S("clique", 43.4 + i * .4, volume=.45) for i in range(17)], S("impacto", 57.2, volume=.6), S("impacto", 61.6, volume=.6), S("subida", 71.6, durationMs=1700), S("impacto", 73.4), S("impacto", 78.4, volume=.6), S("clique", 88.2)]
c.salva()

# 6 ---------------------------------------------------------------- cores, clímax
c = Cap(6, 1900, 126.3, dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=k(68.8))]))
c.cartela(3, "A gaveta de baixo")
c.foto("varal", 6.8, "ia_varal_amarelo", (.5, .42, 1.35), (.5, .5, 1.02))
c.foto("gaveta", 10.7, "ia_gaveta", (.55, .5, 1.05), (.5, .52, 1.4))
QD = [("amarelo", 10.8), ("vermelho", 12.9), ("rosa", 14.8), ("verde", 17.0), ("azul", 19.5)]
c.foto("cinco", 21.7, "ia_cinco_cores", (.5, .5, 1.0), (.5, .5, 1.05))
c.maq("cardapio", 25.8, [1.8, 1.6, 6.4], [.4, 1.6, 5.6], [.4, 1.15, 0], [bloco([2.0, 2.3, .08], [-.9, 1.3, -.3], "#23312A"), placa("CARDÁPIO", [-.9, 2.15, -.24], 1.6, .36, 66, "#23312A", glow=.4), *[i for j, n in enumerate(CORES) for i in (bola(.09, [-1.6, 1.78 - j * .27, -.22], CORES[n]), bloco([.95, .05, .02], [-.85, 1.78 - j * .27, -.24], "#D9D4C6"))], host("explorador", [1.25, .02, .2], (0, "parado"), (23.0, "apontando"), scale=.8, lit=.14, flip=True)], dict(radius=2.4, color="#242A33"), dict(ambient=.42, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.3)
c.globo("italia", 30.7, gc((25.5, -40, 0, 2.2, .05), (31, 12.5, 41.9, .6, .15)), (-20, 10), clouds=lv((0, .35)), exposure=1.1, countries=["Italy"])
c.foto("roma", 35.0, "roma", (.35, .5, 1.06), (.55, .42, 1.2))
c.globo("latina", 40.9, gc((34.7, -80, 12, 1.7, .05), (41.2, -66, -14, 1.5, .08)), (-70, 0), clouds=lv((0, .35)), exposure=1.1)
c.foto("quadros", 44.5, "terreiro", (.12, .42, 1.6), (.35, .45, 1.45))
def pano(x, cor, a, z=0): return [cil(.42, .9, .5, [x, .47, z], "#2B333E"), *ate([cil(.44, .06, .44, [x, .95, z], cor), cil(.05, 1.0, .34, [x, 1.46, z], cor), lz(0, x, 2.0, .8, 5, 2.6, cor)], a)]
ORI = [*pano(-2.1, "#E5B53A", 44.8), *pano(-.7, "#3FA35B", 51.2), *pano(.7, "#C5352C", 55.7), *pano(2.1, "#8FC1EC", 59.4), bola(.17, [-2.1, 2.1, 0], "#F6D98A", glow=.5, fromMs=k(44.8)), modelo("lp.tree_oak", [-.7, 1.9, 0], .65, fromMs=k(51.2))]
PL = [placa(t, [x, .5, .52], 1.15, .46, 50, "#0D1117", fromMs=k(a)) for t, x, a in (("OXUM", -2.1, 45.2), ("OXÓSSI", -.7, 53.0), ("IANSÃ", .7, 57.0))]
c.maq("tem_dono", 55.4, [-3.0, 1.8, 6.4], [-.9, 1.7, 5.8], [-1.5, 1.2, 0], [*ORI, *PL], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.12, focus=[0, 1, 0], angle=.8, level=lv((44, .6))), u=[-1.0, 1.2, 0], fov=32, blur=1.1)
c.maq("iansa", 59.1, [1.6, 1.7, 6.4], [1.0, 1.8, 6.9], [.35, 1.2, 0], [*ORI, *PL], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.12, focus=[0, 1, 0], angle=.8, level=lv((55, .6))), fov=32, blur=1.1)
c.foto("iemanja", 62.9, "oferenda", (.5, .6, 1.08), (.5, .32, 1.45))
c.maq("conta", 68.6, [-1.6, 1.6, 6.8], [.3, 1.6, 5.8], [.3, 1.2, 0], [*calcinha(-1.9, 1.75, 0, CORES["amarelo"], .95), placa("= ?", [-.65, 1.5, 0], .9, .6, 90, "#0D1117"), cil(.05, 1.0, .34, [.3, 1.5, 0], "#E5B53A"), bola(.17, [.3, 2.12, 0], "#F6D98A", glow=.4), host("detetive", [1.75, .02, .3], (0, "parado"), (63.4, "apontando"), scale=.8, lit=.12, flip=True)], dict(radius=2.7, color="#242A33"), dict(ambient=.4, beam=.2, focus=[0, 1.2, 0]), fov=31, blur=1.2)
c.foto("encontro", 75.2, "altar", (.4, .5, 1.12), (.62, .5, 1.3))
c.cartela(4, "O segundo significado", 78.0, "camada4")
c.globo("asia", 82.8, gc((77.7, 80, 20, 1.9, .05), (83.1, 108, 28, 1.3, .1)), (100, 10), clouds=lv((0, .4)), exposure=1.0)
c.foto("luto", 87.5, "afonja", (.55, .5, 1.1), (.6, .45, 1.35), look="escuro")
c.maq("dois", 93.6, [-1.6, 1.4, 6.0], [.6, 1.4, 5.2], [0, .9, 0], [*pessoa(0, 0, "#FFFFFF", 0, 2.1, turb=True), lz(0, -2.0, 1.5, .8, 9, 4.5, "#FFC98A", fromMs=k(87.6)), lz(0, 2.0, 1.5, .8, 9, 4.5, "#6F92E0", fromMs=k(91.8))], dict(radius=2.4, color="#242A33"), dict(ambient=.25, beam=.2, focus=[0, .9, 0], level=lv((87, .15), (90.6, .3), (92.4, .45))), fov=30, blur=1.6)
MOST = [bloco([.09, .95, .05], [0, 2.17, -.22], BR), bloco([.13, .62, .05], [0, 2.0, -.2], "#B3261E")]
MARCAS = [bloco([.07, .16 if i % 3 else .26, .04], [1.12 * math.sin(math.pi * i / 6), 1.72 + 1.12 * math.cos(math.pi * i / 6), -.25], "#D9D4C6") for i in range(12)]
c.maq("virada", 101.9, [-1.6, 1.7, 7.8], [.8, 1.7, 7.0], [0, 1.45, 0], [bloco([2.7, 2.7, .1], [0, 1.72, -.36], "#1A2430"), *MARCAS, *MOST, bola(.09, [0, 1.72, -.18], "#D9B45A"), placa("2026", [-2.2, 1.5, .1], 1.3, .7, 100, "#F2EFE8", "#1A212B", untilMs=k(97.6)), placa("2026", [-2.2, 1.5, .1], 1.3, .7, 100, "#1A212B", "#4A5461", fromMs=k(97.6), glow=0), placa("2027", [2.2, 1.5, .1], 1.3, .7, 100, "#F2EFE8", "#B3261E", fromMs=k(98.7), glow=.9)], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.2, focus=[0, 1.4, 0], angle=.75, level=lv((93, .8), (97.2, .8), (97.6, .25), (98.6, .25), (98.8, 1.3))), fov=32, blur=1.1)
c.foto("combina", 105.5, "guia", (.5, .52, 1.06), (.45, .44, 1.25))
c.foto("escolha", 113.4, "ia_roupa_separada", (.72, .7, 1.55), (.34, .45, 1.2))
c.foto("e_oxala", 114.95, "oxala", (.46, .3, 1.04), (.46, .28, 1.1))
c.foto("e_iemanja", 119.2, "presente", (.55, .56, 1.05), (.55, .5, 1.15))
c.foto("fim", 121.9, "copa", (.55, .68, 1.2), (.5, .5, 1.05))
c.foto("e_voce", 126.3, "ia_familia_fogos", (.45, .6, 1.2), (.5, .5, 1.03))
QT = [("Dinheiro", 10.75, 12.65), ("Paixão", 12.8, 14.55), ("Amor e carinho", 14.7, 16.75), ("Saúde e esperança", 16.9, 19.25), ("Tranquilidade", 19.4, 21.5)]
c.tx = [T(4.4, 6.6, "O branco, por fora", size=42), *[T(a, b, t, size=44, position="free", x=x, y=530) for (t, a, b), x in zip(QT, (60, 325, 460, 660, 900))], T(28.4, 30.5, "Itália", size=52), T(32.3, 34.8, "Roupa de baixo vermelha", eyebrow="Ano-novo na Itália", size=38), T(37.0, 40.7, "Outros países, mesma cor", eyebrow="América Latina", size=38), T(41.4, 44.2, "As cores têm dono", eyebrow="No terreiro", size=44), T(99.0, 101.4, "Fim e começo", size=40), T(119.4, 121.6, "31 de dezembro", size=42), T(60.4, 62.7, "Iemanjá", eyebrow="Azul e branco", size=50),
        T(65.2, 68.4, "Sem prova", stamp=True, position="free", x=90, y=70, size=44, color="accent"), T(70.9, 73.0, "Um pedido", eyebrow="Para uns", size=48), T(73.2, 75.0, "Alguém", eyebrow="Para outros", color="primary", size=52), T(79.6, 82.6, "Luto", eyebrow="Em muitas culturas da Ásia", size=56), T(82.9, 87.2, "Também é luto", eyebrow="No candomblé", size=48),
        T(90.4, 91.7, "Nascimento", position="free", x=140, y=330, size=42, color="primary"), T(91.9, 93.4, "Morte", position="free", x=900, y=330, size=42, color="secondary")]
c.so = [S("toque", -1.7), S("impacto", 2.8, volume=.6), S("clique", 8.6), *[S("toque", a) for _, a in QD], S("passagem", 25.8), S("impacto", 30.8, volume=.5), S("impacto", 45.0, volume=.6), S("impacto", 51.3, volume=.5), S("impacto", 55.8, volume=.5), S("vento", 59.2, durationMs=3500, volume=.6), S("carimbo", 65.3), S("impacto", 68.8, volume=.7), S("subida", 73.6, durationMs=1700), S("impacto", 75.4, volume=1.1), S("vento", 82.8, durationMs=5000, volume=.5), S("impacto", 90.6, volume=.6), S("impacto", 91.9, volume=.9), *[S("clique", 93.9 + i * .9, volume=.7) for i in range(4)], S("impacto", 98.7), S("passagem", 113.3, volume=.6), S("vento", 119.2, durationMs=6500, volume=.7), S("impacto", 120.2, volume=.6), S("impacto", 122.2, volume=.5)]
c.salva()
