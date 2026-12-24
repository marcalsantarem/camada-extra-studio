#!/usr/bin/env python3
"""Monta os storyboards de super-el-nino-c01..c10 (python3 episodes/super-el-nino/build_storyboards.py). Kit em kit.py."""
import kit
from kit import *

AZ, QUENTE, FRIA = "#2F7FB5", "#E8623A", "#2F7FB5"
def imp(c, f, w, h, leg=None, presa="fita", **z): return dict(largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def cartao(c, f, w, h, leg=None, presa="alfinete", **z): return grupo(P("FotoImpressa", 0, 0, **imp(c, f, w, h, leg, presa, **z)))
def mini(c, f, x=.5, y=.5, zoom=1): return grupo(P("FotoImpressa", 132 / 1280, 142 / 720, **imp(c, f, 216, 140, None, "nada", x=x, y=y, zoom=zoom)))
def tomate(x, y, z, r=.16, **o): return [bola(r, [x, y + r * .9, z], "#D8301F", **o), cil(.02, .05, r * .5, [x, y + r * 1.85, z], "#2E7D3A", **o)]
def dado(x, y, z, l=.8, **o):
    f = z + l / 2 + .005; d = l * .27
    return [bloco([l, l, l], [x, y + l / 2, z], "#F4EFE6", **o), *[bola(l * .075, [x + a * d, y + l / 2 + b * d, f], "#15181E", **o) for a in (-1, 1) for b in (-1, 0, 1)]]
def casa(x, z, w=.42): return [bloco([w, w * .8, w], [x, w * .4 + .02, z], "#B9AC94"), cil(.0, w * .55, w * .82, [x, w * 1.07 + .02, z], "#A8492F", rotationY=math.pi / 4)]
def nuvem(x, y, z, e=1, cor="#C9D2DE", **o): return [bola(r * e, [x + dx * e, y + dy * e, z], cor, **o) for dx, dy, r in ((-.42, 0, .27), (-.1, .13, .36), (.28, .05, .31), (.55, -.05, .2))]
def pingos(x, y, z, n=6, **o): return [cil(.018, .2, .018, [x + (i - n / 2 + .5) * .17, y - .12 * (i % 3), z + .1 * (i % 2)], "#7FD0F2", glow=1.0, **o) for i in range(n)]
def banheira(quente, *mais):
    return [bloco([5.2, .16, 1.9], [0, .1, 0], "#E9E4DA"), bloco([5.2, .85, .1], [0, .45, -.95], "#F4EFE6"), bloco([5.2, .3, .1], [0, .18, .95], "#F4EFE6"), bloco([.1, .85, 1.9], [-2.6, .45, 0], "#F4EFE6"), bloco([.1, .85, 1.9], [2.6, .45, 0], "#F4EFE6"),
            bloco([5.05, .36, 1.8], [0, .34, 0], FRIA, glow=.15), bloco([2.1, .16, 1.78], [-1.45, .58, 0], QUENTE, glow=.6, **({"moves": quente} if quente else {})), *mais]

# 1 ================================================================ gancho
c = Cap(1, 55.1, dict(lightAt=[27500, 30400, 33000, 35900]))
c.foto("igreja", 3.0, "eldo_igreja", (.5, .5, 1.05), (.5, .5, 1.22))
c.foto("rio", 9.3, "eldo_agua", (.5, .4, 1.05), (.5, .6, 1.3))
c.foto("familias", 12.8, "eldo_gente", (.45, .5, 1.05), (.55, .6, 1.25))
c.motion("quatro", 22.6, P("Mapa", tema="satelite", inclina=26, camera=[dict(atMs=0, lon=-49, lat=-24, graus=24), dict(atMs=9500, lon=-51, lat=-27, graus=27)],
         pinos=[dict(em=[-48.1, -24.5], texto="São Paulo", emMs=150), dict(em=[-52.9, -25.2], texto="Paraná", emMs=c.r(14.7)), dict(em=[-50.4, -27.2], texto="Santa Catarina", emMs=c.r(16.3)), dict(em=[-53.2, -29.7], texto="Rio Grande do Sul", emMs=c.r(18.2))]), entra="chicote")
c.globo("pacifico", 27.4, gc((22.4, -52, -24, .9, .1), (24.5, -90, -14, 1.8, .05), (27.6, -140, -2, 2.2, 0)), (-110, -15), clouds=lv((0, .35)))
c.foto("q1", 30.3, "abc_bote", (.5, .3, 1.05), (.55, .25, 1.3))
c.foto("q2", 32.9, "underway", (.5, .5, 1.0), (.5, .5, 1.15), look="vivo")
c.maq("q3", 35.7, [-1.2, 1.3, 4.6], [.6, 1.3, 3.9], [0, .75, 0], [bloco([2.0, .5, 1.0], [0, .27, 0], MAD), *[t for x, z, y in ((-.6, .2, .52), (-.25, .3, .52), (.12, .22, .52), (.48, .3, .52), (-.42, -.1, .52), (-.05, -.08, .52), (.32, -.1, .52), (-.2, .1, .8), (.14, .1, .8)) for t in tomate(x, y, z)]],
      rd(1.9, "#2E3A2E"), dict(ambient=.4, focus=[0, .7, 0]), fov=30, blur=1.6)
c.maq("promessa", 40.9, [1.6, 1.5, 7.4], [.5, 1.7, 6.2], [.8, 1.1, 0],
      [placa("AUGE", [-.75, 1.0, 0], 1.3, .7, 110, "#8E2B2B", glow=.3, post=True), host("detetive", [.55, .02, .4], (0, "parado"), (37.2, "apontando"), scale=.86, lit=.1, flip=True)],
      rd(2.2, "#242A33"), dict(level=lv((35.6, .02), (36.0, 1)), ambient=.24, beam=.22, focus=[-.2, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.motion("titulo", 46.4, P("TituloTrailer", texto="SUPER EL NIÑO", sub="2026", corpo=120), P("Chuva", qtd=70))
c.globo("viagem", 52.3, gc((46.3, -50, -24, 1.0, .1), (49, -64, -16, 1.5, .1), (52.5, -79, -6, .55, .3)), (-60, -10), clouds=lv((0, .25)), pins=[pin([-46.6, -23.5], "Sudeste", 46.6, untilMs=k(49)), pin([-80, -5.5], "Peru", 50.4, side="left")])
c.foto("deserto", 55.1, "olmos2", (.5, .55, 1.05), (.5, .6, 1.25), entra="chicote")
c.tx = [T(.25, 2.9, "14 dez 2026", eyebrow="Eldorado (SP) · foto: 2011", size=56), T(3.2, 9.0, "O rio subiu 9 metros", eyebrow="Vale do Ribeira · foto de 2011", size=46), T(9.6, 12.6, "54 famílias", eyebrow="Foto: 2011", size=52), T(20.2, 22.4, "Quatro estados", position="top", size=44), T(24.4, 27.1, "Oceano Pacífico", size=48),
        T(27.5, 30.2, "Como um mar alaga a sua rua?", position="top", size=36), T(30.4, 32.8, "O mais forte da história?", position="top", size=36), T(33.0, 35.5, "E o tomate?", position="top", size=40),
        T(37.0, 40.7, "Não é o pior dia?", eyebrow="Guarde essa", eyebrowColor="accent", position="free", x=760, y=230, size=40), T(52.6, 54.9, "Quase nunca chove", eyebrow="Norte do Peru", size=46)]
c.so = [S("impacto", 0), S("vento", .2, durationMs=8000, volume=.7), S("impacto", 6.3, volume=.7), *[S("clique", a) for a in (13.0, 14.7, 16.3, 18.2)], S("impacto", 20.2, volume=.7), S("toque", 27.5), S("toque", 30.4), S("toque", 33.0), S("subida", 34.2, durationMs=1600), S("impacto", 35.9), S("impacto", 41.2), S("passagem", 49)]
c.salva()

# 2 ================================================================ o elevador de peixe
c = Cap(2, 47.6, dict(already=4))
c.foto("deserto", 3.7, "olmos", (.5, .5, 1.05), (.4, .55, 1.2))
c.foto("barcos", 7.3, "pesca1", (.5, .5, 1.05), (.45, .6, 1.25))
c.foto("costa", 10.7, "iss074e0315662", (.5, .6, 1.05), (.5, .75, 1.3))
PEIXES = [modelo("lp.fish", [x, y, z], h, r, moves=mv((17.4, x, .35, z), (19.8, x, y, z), (30.4, x, y, z), (32.6, x, .1, z)), fromMs=k(17.4), untilMs=k(33.4)) for x, y, z, h, r in ((-.9, 1.5, .5, .32, .6), (-.35, 1.25, .75, .28, .2), (.2, 1.6, .6, .3, -.4), (.55, 1.2, .8, .26, .3))]
def tanque(*mais): return [bloco([1.5, 2.6, 2.0], [-1.9, 1.32, -.3], "#B08B5A"), bloco([3.8, 1.5, 1.8], [.75, .77, -.3], "#1D4E73"), bloco([3.8, .22, 1.84], [.75, 1.63, -.3], "#3E9CCB", glow=.25), *mais]
c.maq("elevador", 23.0, [-1.8, 2.0, 7.6], [1.3, 1.9, 6.6], [.1, 1.3, 0],
      tanque(*PEIXES, dict(type="fan", position=[-1.9, 2.62, -.2], scale=.7, rotationY=math.pi / 2, power=lv((0, 1))), *[bola(.07, [-.7 + i * .35, .2, .75], "#9BE2FF", glow=1.4, moves=mv((14.4 + i * .25, -.7 + i * .35, .15, .75), (17.2 + i * .25, -.7 + i * .35, 1.7, .75)), fromMs=k(14.4)) for i in range(6)], placa("ÁGUA FRIA", [.9, .42, .72], 1.5, .34, 54, "#123A57", glow=.5)),
      rd(3.0, "#242A33"), dict(ambient=.45, focus=[0, 1.1, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.foto("pescador", 25.6, "rede", (.5, .4, 1.05), (.4, .4, 1.25))
c.motion("natal", 30.4, P("CartaoData", y=.5, s=1.8, semana="Natal", dia="25", mes="Dez", abreMs=900), fundo="papel", entra="cobre:liquido")
c.maq("parou", 34.0, [1.6, 1.8, 7.4], [-.8, 1.7, 6.4], [.1, 1.25, 0],
      [bloco([1.5, 2.6, 2.0], [-1.9, 1.32, -.3], "#B08B5A"), bloco([3.8, 1.5, 1.8], [.75, .77, -.3], "#7A3B2A"), bloco([3.8, .22, 1.84], [.75, 1.63, -.3], QUENTE, glow=.5), dict(type="fan", position=[-1.9, 2.62, -.2], scale=.7, rotationY=math.pi / 2, power=lv((28, .5), (30.6, 0))), placa("ELEVADOR PARADO", [.9, .8, .72], 2.2, .4, 54, "#8E2B2B", glow=.5, fromMs=k(30.6)), host("explorador", [.9, 1.74, .1], (0, "parado"), (32.4, "em_panico"), scale=.62, lit=.16)],
      rd(3.0, "#33261C"), dict(ambient=.42, key="#FFD0A0", focus=[0, 1.1, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.foto("nome", 38.3, "chapeu", (.5, .4, 1.05), (.45, .35, 1.3))
c.motion("menino", 42.4, P("Rolagem", y=.5, s=1.1, valores=["MENINO", "EL NIÑO"], em=[0, c.r(40.3)], rotulo="o nome da água quente", tamanho=340, cor=QUENTE), entra="cobre:circulos")
c.globo("ponta", 47.6, gc((42.2, -82, -7, .5, .3), (47.7, -130, -2, 2.4, 0)), (-130, 0), clouds=lv((0, .3)))
c.tx = [T(.4, 3.5, "Costa do Peru", size=52), T(4.0, 7.1, "Um dos mares mais cheios", eyebrow="Ancón, Peru", size=42), T(7.8, 10.5, "Água gelada", eyebrow="O deserto e o mar, do espaço", color="secondary", size=50), T(11.2, 14.2, "O vento empurra", position="top", size=40), T(15.0, 19.6, "Água fria sobe", position="top", size=40), T(20.0, 22.8, "Elevador de comida", position="top", size=40), T(23.3, 25.4, "Atrás do peixe", size=46), T(32.3, 33.9, "O peixe some", size=40), T(34.6, 38.0, "O menino do Natal", size=46), T(43.0, 47.3, "Um oceano inteiro", size=48)]
c.so += [S("vento", .2, durationMs=5000, volume=.7), S("vento", 10.9, durationMs=4000), S("clique", 14.5), S("clique", 17.4), S("impacto", 28.8, volume=.6), S("impacto", 30.7), S("impacto", 40.3), S("subida", 44.6, durationMs=2000)]
c.salva()

# 3 ================================================================ banheira + ventilador
c = Cap(3, 59.2, dict(already=4))
VENT = lambda *p: dict(type="fan", position=[3.25, .02, 0], scale=1.05, rotationY=-math.pi / 2, power=lv(*p))
c.maq("banheira", 10.4, [-1.6, 2.6, 8.6], [1.2, 2.4, 7.8], [.2, .7, 0], banheira(mv((4.6, .8, .58, 0), (8.6, -1.45, .58, 0)), VENT((0, 1)), placa("ÁSIA", [-2.6, 1.35, -.95], 1.0, .4, 64), placa("AMÉRICA", [2.3, 1.35, -.95], 1.4, .4, 64)),
      bx(7.4, 3.4), dict(ambient=.45, focus=[0, .6, 0], angle=.66), fov=33, blur=1.1, reconstruction=True)
c.motion("chuva", 16.0, P("Fluxo", y=.5, s=1.3, largura=930, altura=300, nos=[dict(id="a", x=110, y=150, texto="Água quente", emMs=200, cor=QUENTE), dict(id="b", x=345, y=150, texto="O ar sobe", emMs=c.r(12.6)), dict(id="c", x=580, y=150, texto="Nuvem", emMs=c.r(13.8)), dict(id="d", x=815, y=150, texto="Chuva", emMs=c.r(15.0), cor=AZ)], ligacoes=[["a", "b"], ["b", "c"], ["c", "d"]]))
c.foto("indonesia", 18.0, "iss063e027862", (.5, .6, 1.05), (.5, .7, 1.25))
c.foto("peru", 20.4, "olmos2", (.5, .55, 1.05), (.55, .6, 1.2))
c.motion("anos", 22.6, P("CartoesNumero", y=.5, s=1.15, largura=250, itens=["2\nANOS", "a", "7\nANOS"], em=[150, c.r(21.3), c.r(21.7)], rotulo="de tempos em tempos"))
c.maq("volta", 29.0, [1.6, 2.6, 8.4], [-.6, 2.3, 7.4], [.2, .7, 0], banheira(mv((24.4, -1.45, .58, 0), (28.6, 1.45, .58, 0)), VENT((22.6, 1), (24.4, .12)), placa("ÁSIA", [-2.6, 1.35, -.95], 1.0, .4, 64), placa("AMÉRICA", [2.3, 1.35, -.95], 1.4, .4, 64)),
      bx(7.4, 3.4), dict(ambient=.45, focus=[0, .6, 0], angle=.66), fov=33, blur=1.1, reconstruction=True)
c.foto("traicoeira", 31.6, "iss074e0573450", (.5, .5, 1.05), (.55, .55, 1.2))
c.motion("ciclo", 42.4, P("Fluxo", y=.5, s=1.35, largura=860, altura=420, nos=[dict(id="a", x=430, y=60, texto="Mar quente", emMs=c.r(31.7), cor=QUENTE), dict(id="b", x=730, y=340, texto="Vento fraco", emMs=c.r(33.6)), dict(id="c", x=130, y=340, texto="Mais água quente", emMs=c.r(37.2), cor=QUENTE)], ligacoes=[["a", "b"], ["b", "c"], ["c", "a"]]))
c.maq("familia", 47.8, [-1.7, 1.6, 6.6], [1.2, 1.6, 5.8], [0, 1.0, 0],
      [modelo("furn.table", [0, .02, 0], .72), modelo("lp.cake", [0, .75, 0], .3), host("padrao", [-1.05, .02, .1], (0, "apontando"), (44.4, "em_panico"), scale=.8, lit=.18), host("explorador", [1.05, .02, .1], (0, "em_panico"), (44.4, "apontando"), scale=.8, lit=.18, flip=True), placa("MAR", [-1.05, 1.95, -.3], .9, .36, 60, "#8E3A1E", glow=.4), placa("VENTO", [1.05, 1.95, -.3], 1.1, .36, 60, "#1D4E73", glow=.4), luz([0, 1.8, .8], i=5)],
      rd(2.4, "#4A3A2A"), dict(ambient=.45, focus=[0, .9, 0], angle=.6), fov=31, blur=1.4)
c.foto("ceu_mar", 53.7, "iss072e617674", (.5, .5, 1.05), (.6, .6, 1.3))
c.globo("lado", 59.2, gc((53.5, 160, 0, 2.2, 0), (59.3, 250, -3, 2.0, 0)), (-150, 0), clouds=lv((53.5, .2), (59, .7)))
c.tx = [T(.4, 4.3, "O Pacífico", eyebrow="Imagine uma banheira", position="top", size=46), T(5.0, 10.0, "Ano normal", position="top", color="secondary", size=42), T(16.3, 17.9, "Indonésia", size=50), T(18.2, 20.2, "Peru", size=50), T(23.0, 28.8, "El Niño", position="top", color="primary", size=46), T(29.4, 31.4, "A parte traiçoeira", position="bottom", size=42), T(48.2, 50.4, "Não é só água quente", size=44), T(50.7, 53.5, "Oceano + céu", size=52), T(57.0, 59.0, "A chuva muda junto", size=46)]
c.so += [S("vento", .2, durationMs=9000), S("clique", 10.7), S("clique", 12.6), S("clique", 13.8), S("impacto", 15.0, volume=.7), S("clique", 20.6), S("clique", 21.7), S("impacto", 23.4, volume=.8), S("vento", 24.4, durationMs=4500, volume=.6), S("clique", 31.7), S("clique", 33.6), S("clique", 37.2), S("clique", 44.4), S("subida", 54.6, durationMs=2000), S("impacto", 57)]
c.salva()

# 4 ================================================================ gangorra
c = Cap(4, 62.0, dict(already=4))
TILT = lv((0, 0), (2.2, 0), (4.4, .2), (7.6, .2))
c.maq("gangorra", 7.7, [-1.4, 1.9, 7.8], [1.1, 1.8, 6.8], [0, 1.15, 0],
      [cil(.05, .75, .5, [0, .4, 0], PEDRA), bloco([4.6, .12, .8], [0, .82, 0], MAD, tilt=TILT), *[dict(o, moves=[dict(atMs=k(2.2), position=o["position"]), dict(atMs=k(4.4), position=[o["position"][0], o["position"][1] + .42, o["position"][2]])]) for o in nuvem(1.75, 1.55, 0, .9, "#8FA6C4") + pingos(1.85, 1.2, .1)], dict(bola(.32, [-1.8, 1.25, 0], "#FFB03A", glow=1.6), moves=mv((2.2, -1.8, 1.25, 0), (4.4, -1.8, .82, 0))), placa("ÁSIA", [-1.9, .35, .75], .9, .34, 58), placa("AMÉRICA", [1.9, .35, .75], 1.3, .34, 58)],
      rd(2.9), dict(ambient=.45, focus=[0, 1, 0], angle=.62), fov=31, blur=1.2)
c.foto("equador", 14.2, "equ", (.5, .5, 1.05), (.45, .55, 1.25))
c.globo("fiji", 20.2, gc((14.0, 200, -12, 1.8, 0), (20.4, 178.5, -17.7, .5, .3)), (178, -15), clouds=lv((0, .25)), pins=[pin([178.0, -17.8], "Fiji", 15.2, size=24)])
c.foto("mesmo_mar", 22.7, "iss074e0315662", (.5, .5, 1.05), (.45, .55, 1.2))
c.foto("nuvens", 25.3, "iss074e0573450", (.5, .5, 1.05), (.5, .5, 1.25))
c.motion("walker", 36.9, P("Fluxo", y=.5, s=1.35, largura=860, altura=420, nos=[dict(id="a", x=150, y=350, texto="Pacífico quente", emMs=300, cor=QUENTE), dict(id="b", x=150, y=70, texto="O ar sobe", emMs=600), dict(id="c", x=710, y=70, texto="Atravessa os Andes", emMs=c.r(29.0)), dict(id="d", x=710, y=350, texto="Desce e seca", emMs=c.r(32.4), cor="#B08B3A")], ligacoes=[["a", "b"], ["b", "c"], ["c", "d"]]))
c.foto("seca", 42.3, "seca1", (.5, .55, 1.05), (.55, .6, 1.25))
c.foto("fogo", 47.3, "fogo", (.5, .5, 1.05), (.45, .5, 1.25), look="vivo")
c.motion("barragens", 50.9, P("Contador", y=.5, s=1.75, largura=620, valor=30, rotulo="barragens em colapso (PE)", durMs=2200))
c.motion("misterio", 56.7, P("Mapa", tema="satelite", inclina=18, camera=[dict(atMs=0, lon=-52, lat=-12, graus=58), dict(atMs=5500, lon=-51, lat=-16, graus=54)], pinos=[dict(em=[-44, -8], texto="Seca", emMs=c.r(53.3)), dict(em=[-53, -28], texto="Água", emMs=c.r(55.1))]))
c.foto("sobra", 62.0, "pel1", (.5, .5, 1.05), (.45, .55, 1.25))
c.tx = [T(2.4, 4.8, "Aqui, chuva", position="top", color="secondary", size=42), T(5.3, 7.5, "Lá, seca", position="top", color="primary", size=42), T(8.0, 11.0, "Peru e Equador", eyebrow="Foto: Equador, 1998", size=48), T(11.4, 14.0, "Emergência em 2026", eyebrow="Foto: Equador, 1998", size=42), T(16.7, 20.0, "55 mil pessoas sem água", size=44), T(20.5, 22.5, "O mesmo mar", size=48), T(38.9, 42.1, "Norte e Nordeste", eyebrow="Ceará · menos chuva", size=48), T(42.7, 47.1, "+30 áreas de conservação", eyebrow="Queimada · foto de 2024", size=42), T(51.2, 53.0, "O mistério", position="top", size=42), T(57.0, 59.8, "2 mil km ao sul", size=48), T(60.4, 61.8, "Sobra água", color="secondary", size=50)]
c.so += [S("clique", 2.4), S("impacto", 4.4, volume=.6), S("impacto", 8, volume=.6), S("impacto", 15.2, volume=.6), S("clique", 25.4), S("clique", 29.0), S("impacto", 32.4, volume=.7), S("vento", 37, durationMs=5000, volume=.7), S("impacto", 42.6, volume=.6), S("impacto", 49.6, volume=.7), S("clique", 53.3), S("clique", 55.1), S("subida", 58.6, durationMs=1700), S("impacto", 60.5)]
c.salva()

# 5 ================================================================ o trânsito do céu
c = Cap(5, 83.9, {}); c.layers = dict(already=4, pay=[dict(layer=1, atMs=k(56.3))])
c.motion("altura", 7.9, P("Barras3D", y=.56, altura=300, dados=[dict(v=.9, rotulo="Everest", texto="9 km", cor="#6F7E92"), dict(v=1.2, rotulo="o rio de vento", texto="12 km", cor=CY)]))
c.globo("jato", 17.7, gc((7.8, -75, -25, 1.3, .1), (18, -52, -27, .8, .25)), (-60, -20), clouds=lv((0, .3)), pins=[pin([-52, -31], "Sul do Brasil", 9.0)],
        routes=[rota(8.2, 11.2, [-100, -22], [-80, -28], [-60, -27], [-40, -30], cor=CY), rota(12.2, 14.6, [-100, -24], [-80, -30], [-60, -29], [-40, -32], cor=CY), rota(15.2, 17.2, [-100, -20], [-80, -26], [-60, -25], [-40, -28], cor=CY)])
c.foto("tempestade", 23.4, "raio_rg", (.5, .4, 1.05), (.45, .4, 1.3))
CARROS = [modelo(m, [x, .06, z], .42, math.pi / 2) for m, x, z in (("lp.sedan", -2.5, .55), ("lp.van", -1.55, .55), ("lp.suv", -.6, .55), ("lp.taxi", -2.2, -.35), ("lp.hatchback_sports", -1.2, -.35))]
c.maq("transito", 32.7, [-2.4, 2.1, 7.8], [1.0, 1.9, 6.6], [0, .9, 0],
      [bloco([6.6, .06, 1.9], [0, .03, .1], "#1B2028"), *[bloco([.4, .02, .06], [-2.8 + i * .8, .07, .1], "#E8D48A") for i in range(8)], *[dict(o, moves=[dict(atMs=k(23.4), position=[o["position"][0] - 2.4, *o["position"][1:]]), dict(atMs=k(25.8 + .25 * i), position=o["position"])]) for i, o in enumerate(CARROS)],
       bloco([.12, .9, 1.7], [.55, .5, .1], "#E0322B", glow=.5), placa("JATO", [.95, .8, -.6], 1.2, .5, 90, "#1D4E73", glow=.5, post=True), host("aviador", [1.6, .02, .7], (0, "parado"), (23.8, "apontando"), scale=.78, lit=.18, flip=True), *nuvem(-1.7, 1.55, .1, 1.1, "#8FA6C4"), *nuvem(-.5, 1.7, 0, .9, "#7F93B0"), *pingos(-1.6, 1.15, .2, 7, fromMs=k(28)), *pingos(-.5, 1.3, .2, 6, fromMs=k(28))],
      bx(7.0, 3.2, "#2E3A2E"), dict(ambient=.45, focus=[0, .8, 0], angle=.66), fov=32, blur=1.1)
c.globo("amazonia", 39.4, gc((32.5, -62, -5, 1.0, .15), (39.6, -63, -12, .85, .2)), (-60, -10), clouds=lv((0, .35)), brazilDetail=True, pins=[pin([-62, -4], "Amazônia", 36.8, side="left")], routes=[rota(37.0, 39.2, [-60, -4], [-65, -11], [-63, -18], cor="#7FE3A2")])
c.foto("andes", 42.0, "iss058e006004", (.5, .6, 1.05), (.5, .7, 1.25))
c.globo("mangueira", 49.4, gc((41.8, -61, -16, .95, .2), (49.6, -56, -24, .7, .3)), (-60, -10), clouds=lv((0, .35)), brazilDetail=True, pins=[pin([-54, -28], "Sul", 43.2)],
        routes=[rota(42.0, 44.6, [-60, -4], [-65, -11], [-63, -18], [-58, -24], [-53, -28], cor="#7FE3A2"), rota(45.0, 48.2, [-58, -4], [-63, -11], [-61, -18], [-56, -24], [-51, -28], cor="#7FE3A2")])
c.motion("etapas", 56.0, P("Etapas", y=.5, s=1.05, titulo="A RECEITA", passos=[dict(rotulo="vento em cima", emMs=c.r(49.7), conteudo=mini(c, "iss074e0573450", .5, .5)), dict(rotulo="água embaixo", emMs=c.r(51.6), conteudo=mini(c, "iss058e006004", .6, .7)), dict(rotulo="frente parada", emMs=c.r(54.0), conteudo=mini(c, "rajada", .5, .4))]))
c.foto("rua", 60.0, "abc_resgate", (.45, .5, 1.05), (.35, .5, 1.25))
c.foto("trava", 64.2, "transito", (.5, .5, 1.1), (.5, .7, 1.4))
c.foto("lama", 66.2, "abc_lama", (.5, .5, 1.05), (.5, .55, 1.2))
c.motion("conta", 69.7, P("ListaRiscada", y=.5, s=1.3, largura=640, itens=[dict(texto="Um pouco mais, todo dia", emMs=c.r(66.4), riscaMs=c.r(68.6))]), fundo="papel")
TORN = [cil(.09, 1.6, .09, [-.9, .82, 0], "#AEB6C2"), bloco([1.2, .16, .16], [-.4, 1.6, 0], "#AEB6C2"), cil(.07, .3, .07, [.12, 1.47, 0], "#AEB6C2"), bloco([.5, .08, .08], [-.4, 1.78, 0], "#D8301F")]
c.maq("torneira", 78.2, [-1.9, 1.7, 6.4], [1.1, 1.5, 5.4], [0, .95, 0],
      [*TORN, *[bola(.05, [.12, 1.2, 0], "#7FD0F2", glow=1.2, moves=mv((73.2 + i, .12, 1.3, 0), (73.7 + i, .12, .1, 0)), fromMs=k(73.2 + i), untilMs=k(73.75 + i)) for i in range(3)], cil(.13, 1.3, .24, [.12, .68, 0], "#7FD0F2", glow=.6, fromMs=k(76.7)), cil(1.3, .06, 1.3, [.3, .06, .2], AZ, glow=.4, fromMs=k(76.9)),
       modelo("lp.building_a", [.95, .02, .55], .5), modelo("lp.building_c", [1.35, .02, .1], .6), host("cientista", [-1.65, .02, .5], (0, "apontando"), (76.7, "em_panico"), scale=.76, lit=.18)],
      rd(2.3), dict(ambient=.42, focus=[0, .8, 0]), fov=31, blur=1.3)
c.foto("gigante", 83.9, "underway", (.5, .5, 1.0), (.55, .52, 1.6), look="vivo")
c.tx = [T(.4, 4.8, "Lá em cima", position="top", size=42), T(6.2, 7.8, "Jato subtropical", position="top", color="secondary", size=40), T(12.0, 17.4, "O calor engorda o jato", size=44), T(19.9, 23.2, "Alimenta a tempestade", eyebrow="Rio Grande (RS)", size=44), T(24.0, 27.6, "Segura a frente fria", size=42), T(28.2, 32.4, "Chove no mesmo lugar", size=42), T(33.2, 36.2, "Falta a água", size=46), T(37.0, 39.2, "Outro corredor de vento", size=42), T(43.2, 46.0, "Uma mangueira", color="secondary", size=48), T(46.4, 49.2, "E ela ganha força", size=46), T(56.4, 59.8, "Assim ele alaga a sua rua", eyebrow="ABC paulista · foto de 2019", color="secondary", size=42), T(60.4, 64.0, "O trânsito do céu", eyebrow="São Paulo · foto de 2025", size=46),
        T(70.1, 74.8, "Paulo Nobre", eyebrow="Climatologista, Inpe", position="top", size=42), T(76.6, 78.0, "Abriu a torneira", position="top", size=42), T(80.6, 83.6, "Gigante quanto?", eyebrow="Mapa da Nasa, 2026", size=50)]
c.so += [S("impacto", 3, volume=.7), S("vento", 8.0, durationMs=9500), S("impacto", 19.9, volume=.8), S("clique", 25.8), S("impacto", 28.0, volume=.7), S("vento", 37, durationMs=11000, volume=.6), S("clique", 49.7), S("clique", 51.6), S("clique", 54), S("subida", 54.6, durationMs=1600), S("impacto", 56.3), S("impacto", 62.1, volume=.7), S("clique", 68.6), S("clique", 73.7), S("clique", 74.7), S("impacto", 76.7), S("impacto", 80.9)]
c.efeito("car_horn", 26.6, .16) if (ROOT / "assets/sfx/car_horn.mp3").exists() else None
c.salva()

# 6 ================================================================ régua e banquinho
c = Cap(6, 76.2, {}); kit.D += 216  # fala regravada: tudo depois de "novembro" anda 0,2 s
c.layers = dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=k(61.2))])
c.globo("caixa", 5.3, gc((-.3, -110, 0, 2.0, 0), (5.5, -145, 0, 1.3, 0)), (-140, 0), clouds=lv((0, .15)), pins=[pin([-145, 0], "Aqui", 3.6, size=24)], routes=[rota(1.6, 4.6, [-170, 5], [-120, 5], [-120, -5], [-170, -5], [-170, 5], cor=AMB)])
c.foto("mar", 8.8, "iss072e617674", (.5, .5, 1.05), (.55, .55, 1.25))
c.motion("escala", 19.1, P("Barras3D", y=.53, altura=360, dados=[dict(v=.5, rotulo="existe", texto="0,5", cor="#6F7E92"), dict(v=2.0, rotulo="muito forte", texto="2,0", cor=OCRE), dict(v=3.0, rotulo="2015", texto="3,0", cor="#B5573A"), dict(v=3.4, rotulo="2026", texto="3,4", cor=RED)]))
c.foto("sem_duvida", 22.3, "iss073e0332020", (.5, .5, 1.05), (.5, .55, 1.25))
c.motion("omm", 27.5, P("LinhaDoTempo", paradas=[dict(ano=1950, emMs=c.r(22.6), titulo="Começam os registros"), dict(ano=2026, emMs=c.r(25.4), titulo="O mais intenso", texto="segundo a OMM")], pxPorAno=14, passo=10, cor=QUENTE))
c.foto("quase", 32.8, "boia", (.5, .72, 1.05), (.5, .7, 1.25), look="escuro")
c.foto("aqueceu", 38.4, "underway", (.5, .5, 1.0), (.5, .5, 1.2), look="vivo")
REGUA = [bloco([.3, 2.7, .08], [1.15, 1.37, -.3], "#E8C766"), *[bloco([.14, .025, .02], [1.07, .3 + i * .3, -.25], "#15181E") for i in range(9)]]
BANCO = [bloco([.9, .1, .7], [0, .55, 0], MAD), *[bloco([.08, .5, .08], [x, .27, z], MAD) for x in (-.36, .36) for z in (-.26, .26)]]
c.maq("banquinho", 51.3, [-1.7, 1.7, 6.6], [1.0, 1.6, 5.6], [.2, 1.25, 0],
      [*REGUA, *ate(BANCO, b=47.0), host("astronauta", [0, .62, .02], (0, "parado"), (43.5, "pulando"), (46.9, "caindo"), (48.2, "parado"), scale=.78, lit=.18, moves=mv((46.6, 0, .62, .02), (47.4, 0, .02, .02))), host("cientista", [-1.35, .02, .4], (0, "apontando"), scale=.74, lit=.16), placa("3,4", [1.85, 2.15, -.3], .7, .42, 96, "#8E2B2B", glow=.5, untilMs=k(47)), placa("2,3", [1.85, 1.45, -.3], .7, .42, 96, "#1D4E73", glow=.5, fromMs=k(49.2))],
      rd(2.5), dict(ambient=.42, focus=[0, 1.1, 0], angle=.6), fov=31, blur=1.2)
c.motion("quatro", 58.3, P("Gente", y=.47, s=2.5, total=4, acesos=1, colunas=4, acendeMs=c.r(55.8), cor=QUENTE), P("Pilula", .5, .84, ini=c.r(56.2), icone=txt("1", 34, "#15181E"), texto="em 4"))
c.motion("veredito", 65.7, P("AntesDepois", camadas=[dict(conteudo=grupo(P("Ondas", .5, .5), P("Rolagem", .5, .5, valores=["3,4"], em=[0], rotulo="com o banquinho", tamanho=340, cor=RED)), rotulo="SIM"), dict(conteudo=grupo(P("Ondas", .5, .5), P("Rolagem", .5, .5, valores=["2,3"], em=[0], rotulo="sem o banquinho", tamanho=340, cor=CY)), rotulo="TALVEZ NÃO")], cortes=[caminho((0, 1), (c.r(63.0), 1), (c.r(63.5), .0))]))
c.foto("enchente", 72.1, "ca3", (.5, .55, 1.05), (.4, .55, 1.25))
c.foto("sul", 76.2, "rm1", (.5, .5, 1.05), (.55, .5, 1.25), look="escuro")
c.tx = [T(.4, 3.3, "Um retângulo de mar", size=46), T(5.7, 8.6, "Meio grau acima da média", size=42), T(9.2, 13.4, "Graus acima da média", position="free", x=70, y=120, size=40), T(13.9, 18.9, "+3,4 °C", position="free", x=70, y=120, color="primary", size=52), T(19.6, 22.0, "Sem dúvida", eyebrow="Organização Meteorológica Mundial", size=46), T(28.0, 32.6, "A segunda régua", eyebrow="Caso encerrado? Quase", size=46), T(33.2, 38.2, "O planeta inteiro esquentou", eyebrow="Mapa da Nasa, 2026", position="bottom", size=42), T(41.8, 46.6, "A régua que desconta", position="free", x=60, y=90, size=40), T(47.2, 51.1, "O gigante encolhe", position="free", x=60, y=90, size=42), T(53.8, 58.0, "Chance de recorde", position="top", size=42), T(67.0, 71.9, "A enchente não desconta", eyebrow="Canoas (RS), 2024", size=44), T(72.6, 76.0, "Ele não esperou o verão", eyebrow="Rio Grande do Sul, 2024", size=42)]
c.so += [S("clique", 1.6), S("impacto", 3.6, volume=.6), S("clique", 6), S("clique", 9), S("impacto", 14), S("impacto", 22.6, volume=.6), S("impacto", 25.4, volume=.8), S("passagem", 30.6), S("impacto", 47.3), S("clique", 49.3), S("clique", 55.8), S("subida", 59.6, durationMs=1500), S("impacto", 61.2), S("impacto", 63.5, volume=.7), S("impacto", 67.2, volume=.8)]
c.salva()

# 7 ================================================================ o rio que subiu 16 vezes
c = Cap(7, 81.6, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.motion("julho", 2.6, P("CartaoData", y=.5, s=1.8, semana="Mês", dia="7", mes="Jul", abreMs=500), fundo="papel")
c.foto("taquari", 7.8, "am2", (.5, .5, 1.05), (.45, .4, 1.25))
c.motion("regua", 13.3, P("Contador", y=.5, s=1.75, largura=620, valor=20, rotulo="metros · rio Taquari", durMs=c.r(12.4)), entra="chicote")
c.globo("caxias", 22.4, gc((13.2, -52, -26, .9, .15), (17, -51.2, -29.2, .3, .4), (22.6, -51.0, -29.1, .24, .5)), (-130, -20), clouds=lv((0, .3)), exposure=1.2, brazilDetail=True, pins=[pin([-51.18, -29.17], "Caxias do Sul", 15.2, size=22)])
c.foto("riodosul", 29.5, "riodosul", (.5, .5, 1.05), (.45, .55, 1.25))
CASAS = [(x, z) for z in (-1.0, -.2, .6) for x in (-1.9, -1.25, -.6, .05, .7, 1.35)]
c.maq("tupa", 40.8, [-2.2, 2.5, 7.4], [1.3, 2.1, 6.4], [-.2, .5, 0],
      [o for i, (x, z) in enumerate(CASAS) for o in ([casa(x, z)[0], *ate(casa(x, z)[1:], b=33.0 + i * .22)] if i != 9 else casa(x, z))] + [bloco([.5, .05, .4], [x + .28, .06, z + .3], "#9A4B32", rotationY=i, fromMs=k(33.2 + i * .22)) for i, (x, z) in enumerate(CASAS) if i != 9] + nuvem(-.8, 1.75, -.6, 1.3, "#5B6A80") + nuvem(.8, 1.85, -.7, 1.2, "#4E5C70") + [luz([0, 1.9, .3], "#A9C8FF", 7, 5, fromMs=k(31), untilMs=k(31.25)), luz([.8, 1.9, .3], "#A9C8FF", 7, 5, fromMs=k(33.6), untilMs=k(33.8))],
      rd(2.8, "#33402E"), dict(ambient=.4, key="#B9C8E8", background="#0A0F1A", focus=[0, .4, 0], angle=.64), fov=32, blur=1.1, reconstruction=True)
c.foto("prefeito", 44.5, "am1", (.5, .5, 1.05), (.5, .5, 1.3), look="escuro")
c.foto("cheia", 46.6, "ca6", (.5, .5, 1.05), (.5, .55, 1.2))
c.motion("dezesseis", 51.8, P("Rolagem", y=.5, s=1.15, valores=["1ª", "5ª", "11ª", "16ª"], em=[0, c.r(46.9), c.r(47.9), c.r(48.9)], rotulo="vez que o rio Uruguai transborda", tamanho=320, cor=AZ), entra="cobre:liquido")
c.foto("porque", 56.2, "laj_placa", (.5, .5, 1.05), (.45, .6, 1.25))
c.maq("esponja", 64.0, [-1.6, 1.6, 6.4], [1.0, 1.5, 5.6], [0, .95, 0],
      [bloco([1.7, .55, 1.1], [0, .5, 0], "#E0B83C"), *[bola(rr, [x, y, .55], "#8F6C14") for x, y, rr in ((-.72, .62, .05), (-.55, .38, .08), (-.38, .66, .04), (-.22, .45, .06), (-.02, .33, .04), (.05, .62, .08), (.27, .42, .05), (.42, .66, .05), (.55, .35, .04), (.7, .52, .08), (-.75, .3, .035), (.3, .27, .035))], cil(1.35, .05, 1.35, [0, .06, 0], AZ, glow=.4, fromMs=k(62.4)), *nuvem(0, 1.85, -.2, 1.0, "#8FA6C4", fromMs=k(59.8)), *[bola(.05, [0, 1.4, 0], "#7FD0F2", glow=1.2, fromMs=k(60.2 + i * .28), untilMs=k(61.7 + i * .28), moves=mv((60.2 + i * .28, -.6 + i % 6 * .24, 1.55, .3), (60.9 + i * .28, -.6 + i % 6 * .24, .82, .3), (61.7 + i * .28, (-1.5 if i % 2 else 1.5), .1, .6))) for i in range(12)], placa("CHEIA", [0, .5, -.65], 1.1, .4, 74, "#8E2B2B", glow=.4, post=True, untilMs=k(59.8))],
      rd(2.0, "#33402E"), dict(ambient=.45, focus=[0, .6, 0]), fov=30, blur=1.4)
c.foto("culpa", 68.9, "nuvem_rio", (.5, .5, 1.05), (.55, .45, 1.25))
c.maq("dado", 77.2, [-1.7, 1.6, 6.2], [1.0, 1.5, 5.2], [.1, .9, 0],
      [cil(1.3, .08, 1.3, [.3, .08, 0], "#0F4A2C"), *dado(.5, .12, .1, .85), *dado(-.45, .12, .45, .6, fromMs=k(75.3)), host("detetive", [-1.45, .02, .1], (0, "parado"), (71.4, "apontando"), scale=.82, lit=.16), luz([.3, 1.7, .8], i=4)],
      rd(2.3, "#4A3A2A"), dict(ambient=.4, focus=[0, .8, 0]), fov=30, blur=1.3)
c.globo("norte", 81.6, gc((77.0, -52, -29, .5, .3), (81.8, -46.8, -22.5, .55, .3)), (-130, -20), clouds=lv((0, .3)), exposure=1.2, brazilDetail=True, pins=[pin(SPC, "Sudeste", 79.6, size=24)])
c.tx = [T(2.9, 5.7, "Vale do Taquari", eyebrow="Arroio do Meio (RS), 2024", size=46), T(6.0, 7.7, "De novo", size=52), T(8.0, 13.0, "+80 cm por hora", position="top", size=42), T(13.7, 17.2, "Setembro", size=48), T(17.6, 20.0, "159 mm num só dia", size=46), T(20.3, 22.2, "4 mortes no estado", color="primary", size=44), T(22.8, 25.8, "Novembro", eyebrow="Rio do Sul (SC) · foto de 2021", size=48), T(26.1, 29.3, "580 casas atingidas", eyebrow="Rio do Sul (SC) · foto de 2021", size=46), T(31.6, 35.6, "Tupanciretã, 3h da manhã", size=38), T(36.1, 40.6, "8 mil de 8,6 mil casas", color="primary", size=42), T(42.2, 44.3, "“A cidade acabou”", eyebrow="Foto: Arroio do Meio, 2024", size=48), T(52.0, 56.0, "Uma enchente prepara a outra", eyebrow="Lajeado (RS), 2024", size=40), T(60.4, 63.8, "Não entra. Escorre.", size=42), T(64.4, 67.6, "Culpa do El Niño?", size=46), T(67.8, 68.8, "Não", color="primary", size=56), T(71.4, 74.8, "Ele vicia o dado", position="top", size=44)]
c.so += [S("impacto", .4, volume=.7), S("passagem", 6), S("subida", 9.6, durationMs=2200), S("impacto", 12.4), S("clique", 15.2), S("impacto", 20.3, volume=.6), S("impacto", 22.8, volume=.6), S("impacto", 31.0, volume=.9), S("vento", 30.8, durationMs=8000), *[S("clique", 33.0 + i * .44, volume=.5) for i in range(9)], S("impacto", 43, volume=.8), S("clique", 46.9), S("clique", 47.9), S("impacto", 48.9), S("impacto", 62.5, volume=.6), S("impacto", 67.9), S("clique", 71.4), S("clique", 75.3)]
c.salva()

# 8 ================================================================ no meio da gangorra
c = Cap(8, 88.7, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.foto("sudeste", 2.9, "iss073e0982063", (.5, .5, 1.05), (.5, .5, 1.35))
c.maq("meio", 14.6, [-1.5, 1.9, 7.6], [1.1, 1.8, 6.6], [0, 1.2, 0],
      [cil(.05, .75, .5, [0, .4, 0], PEDRA), bloco([4.6, .12, .8], [0, .82, 0], MAD, tilt=lv((0, 0), (5.4, .1), (8.2, -.12), (11, .1), (13.4, -.1))), host("padrao", [0, .9, 0], (0, "parado"), (11.0, "em_panico"), scale=.72, lit=.18), bola(.3, [-1.85, 1.7, 0], "#FFB03A", glow=1.6), *nuvem(1.8, 1.8, 0, .85, "#8FA6C4"), *pingos(1.85, 1.45, .1), placa("NORTE", [-1.9, .35, .75], 1.1, .34, 58), placa("SUL", [1.9, .35, .75], .8, .34, 58), placa("SUDESTE", [0, 2.35, -.3], 1.5, .36, 58, "#8E5A1C", glow=.4)],
      rd(2.9), dict(ambient=.45, focus=[0, 1, 0], angle=.62), fov=31, blur=1.2)
c.maq("calor", 22.0, [-1.5, 1.5, 6.2], [1.0, 1.6, 5.4], [0, 1.0, 0],
      [modelo("lp.skyscraper_a", [-1.6, .02, -.8], 2.1), modelo("lp.building_c", [1.5, .02, -.7], 1.5), modelo("lp.skyscraper_b", [.75, .02, -1.2], 2.3), host("padrao", [-.2, .02, .4], (0, "parado"), (19.0, "em_panico"), scale=.82, lit=.2), placa("CALOR", [1.3, .75, .4], 1.1, .42, 84, "#8E2B2B", glow=.7, post=True), bola(.34, [-.9, 2.4, -.9], "#FFB03A", glow=2.6), luz([-.6, 2.2, .3], "#FF8A3C", 8, 6)],
      rd(2.5, "#5A3A24"), dict(ambient=.5, key="#FFB877", focus=[0, .9, 0], angle=.62), fov=31, blur=1.3)
c.foto("alaga", 27.8, "alag_taboao", (.5, .5, 1.05), (.5, .55, 1.25))
MAPASP = lambda f0, f1, ini: P("Mapa", tema="satelite", inclina=20, camera=[dict(atMs=0, lon=-49.5, lat=-25, graus=26), dict(atMs=5500, lon=-49, lat=-25.5, graus=23)], pinos=[dict(em=SPC, texto="São Paulo", emMs=150), dict(em=f0, texto="Frente parada", emMs=ini)], ataques=[dict(de=[-55, -37], ate=f1, emMs=200, cor=AZ, curva=.12)])
c.foto("frente", 30.2, "rajada", (.5, .45, 1.05), (.5, .35, 1.25))
c.motion("para_sul", 35.5, MAPASP([-52, -29], [-52, -30], c.r(30.8)))
c.motion("para_sp", 43.1, MAPASP([-47.6, -24.9], [-47.8, -25.6], c.r(37.6)), entra="chicote")
c.motion("vinte", 49.0, P("CartaoData", .5, .5, s=1.8, semana="Dia", dia="16", mes="Dez", abreMs=600), fundo="papel")
c.foto("marginal", 51.3, "abc_bote", (.5, .3, 1.2), (.45, .25, 1.45), look="escuro")
c.motion("fila", 59.2, P("Mapa", tema="satelite", inclina=22, camera=[dict(atMs=0, lon=-46.8, lat=-21.0, graus=22), dict(atMs=7000, lon=-47.2, lat=-19.9, graus=25)], rotas=[dict(de=SPC, ate=[-47.9, -15.8], curva=.06, emMs=c.r(54.8), durMs=2400)], pinos=[dict(em=SPC, texto="São Paulo", emMs=150), dict(em=[-47.9, -15.8], texto="Brasília", sub="~1.000 km", emMs=c.r(56.6))]))
c.foto("pocos", 64.6, "pocos", (.5, .4, 1.05), (.5, .35, 1.25))
c.motion("minas", 71.8, P("Barras3D", y=.53, altura=350, dados=[dict(v=.06, rotulo="RJ", texto="0,06", cor="#6F7E92"), dict(v=.35, rotulo="ES", texto="0,35", cor="#6F7E92"), dict(v=.62, rotulo="SP", texto="0,62", cor=OCRE), dict(v=3.7, rotulo="MG", texto="3,7", cor=RED)]))
c.foto("verao", 82.3, "nuvem_sp", (.5, .4, 1.05), (.5, .3, 1.3))
c.foto("enche", 88.7, "itaipu", (.5, .5, 1.05), (.55, .5, 1.25))
c.tx = [T(.5, 2.8, "Sudeste", eyebrow="São Paulo, do espaço", size=54), T(11.4, 14.4, "A linha muda de lugar", size=42), T(15.1, 18.2, "São Paulo, 2023", size=44), T(18.6, 21.8, "Ondas de calor", color="primary", size=42), T(22.5, 25.4, "2026", eyebrow="Grande São Paulo · foto de 2013", size=56), T(25.7, 27.6, "O que mudou?", size=46), T(31.8, 35.3, "São Paulo: calor", position="top", color="primary", size=42), T(38.4, 42.9, "São Paulo: enchente", position="top", color="secondary", size=42), T(49.2, 51.1, "O Tietê transborda", eyebrow="Foto: ABC, 2019", size=44), T(51.8, 54.6, "1.200 km de fila", position="top", size=44), T(59.6, 64.4, "120 mm em 2 horas", eyebrow="Poços de Caldas (MG) · foto de 2012", size=46), T(65.2, 71.6, "Prejuízo, em R$ bilhões", eyebrow="Julho a novembro · CNM", position="free", x=70, y=120, size=38), T(72.5, 77.9, "Verão mais quente", eyebrow="Previsão do Inmet", size=46), T(78.4, 82.1, "Calor + umidade = temporal", size=42), T(83.0, 85.2, "Também enche", eyebrow="Usina de Itaipu", size=46), T(85.6, 88.4, "Duas colunas", size=48)]
c.so += [S("impacto", .5, volume=.7), S("clique", 5.4), S("clique", 8.2), S("impacto", 17.8, volume=.6), S("impacto", 24.4, volume=.7), S("clique", 30.8), S("clique", 37.6), S("impacto", 43.7, volume=.7), S("vento", 49.2, durationMs=2200, volume=.7), S("impacto", 51.8, volume=.7), S("clique", 56.6), S("impacto", 60.6, volume=.6), S("impacto", 69.2, volume=.7), S("vento", 72.2, durationMs=9500, volume=.6), S("impacto", 82.6, volume=.6)]
c.salva()

# 9 ================================================================ duas colunas
c = Cap(9, 70.9, {}); c.layers = dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=k(34.3))])
c.foto("levou", 7.5, "am1", (.5, .5, 1.05), (.45, .45, 1.25))
c.motion("mortos", 12.8, P("Rolagem", y=.57, s=1.1, valores=["46", "164 mil"], em=[0, c.r(9.8)], rotulo="julho a novembro de 2026", tamanho=340, cor=RED))
c.motion("dinheiro", 18.5, P("AnelBrilho", .5, .52, ate=44, durMs=c.r(17.2), sufixo="%", rotulo="na agricultura", tamanho=380))
def feira(preco): return [bloco([2.4, .5, 1.1], [0, .27, 0], MAD), *[t for i in range(12) for t in tomate(-.8 + (i % 6) * .32, .52, -.1 + (i // 6) * .32)], *[t for i in range(4) for t in tomate(-.45 + i * .3, .8, .05, .15)]]
c.maq("tomate", 26.0, [-1.6, 1.6, 6.0], [1.0, 1.5, 5.0], [0, .85, 0],
      [*feira(0), host("padrao", [-1.55, .02, .3], (0, "parado"), (21.2, "segurando"), (24.0, "em_panico"), scale=.78, lit=.18), *nuvem(.3, 2.0, -.3, 1.0, "#8FA6C4", fromMs=k(23.4)), *pingos(.35, 1.55, 0, 8, fromMs=k(23.6)), luz([0, 1.6, 1], i=4)],
      rd(2.3, "#2E3A2E"), dict(ambient=.45, focus=[0, .7, 0]), fov=30, blur=1.4)
c.motion("alta", 32.6, P("Barras3D", y=.53, altura=350, dados=[dict(v=.43, rotulo="novembro", texto="+43%", cor=OCRE), dict(v=1.72, rotulo="no ano", texto="+172%", cor=RED)]))
c.maq("salada", 36.2, [1.4, 1.6, 5.4], [-.6, 1.6, 4.6], [0, .85, 0],
      [modelo("furn.tableRound", [0, .02, 0], .7), cil(.6, .22, .36, [0, .83, 0], "#F2EFE8"), *[t for a in range(5) for t in tomate(.28 * math.cos(a * 1.26), .9, .28 * math.sin(a * 1.26), .13)], *[bola(.12, [.2 * math.cos(a * 1.05 + .5), .97, .2 * math.sin(a * 1.05 + .5)], "#3E9B4A") for a in range(6)], placa("EL NIÑO", [0, .62, -.3], 1.2, .4, 72, "#8E2B2B", glow=.5, post=True), host("detetive", [1.35, .02, -.2], (0, "apontando"), scale=.8, lit=.16, flip=True)],
      rd(2.1, "#3A2A1E"), dict(ambient=.42, focus=[0, .9, 0]), fov=30, blur=1.4)
c.foto("trouxe", 38.9, "itaipu2", (.5, .5, 1.05), (.5, .55, 1.25))
c.maq("represa", 51.2, [-2.0, 1.9, 7.2], [1.2, 1.8, 6.2], [0, .85, 0],
      [bloco([.5, 1.7, 2.6], [.5, .87, 0], PEDRA), bloco([2.4, 1.0, 2.5], [-1.0, .54, 0], AZ, glow=.2), bloco([2.4, .4, 2.5], [-1.0, 1.05, 0], "#3E9CCB", glow=.35, moves=mv((40.0, -1.0, .75, 0), (45.5, -1.0, 1.2, 0))), bloco([.06, 1.1, .5], [.79, .6, 0], "#9BE2FF", glow=.8), bloco([1.6, .1, 2.4], [1.6, .07, 0], AZ, glow=.3), *nuvem(-1.2, 2.3, -.3, 1.1, "#8FA6C4"), *pingos(-1.1, 1.9, 0, 8), modelo("lp.generator", [1.7, .1, .8], .5), placa("2026: 55%", [-1.0, .5, 1.35], 1.5, .36, 58, "#123A57", glow=.6, fromMs=k(46.6))],
      bx(5.4, 3.4), dict(ambient=.45, focus=[0, .8, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.motion("bandeira", 54.2, P("Chave", y=.5, s=1.5, trocas=[c.r(52.8)], largura=300, cor="#1E8A4C"), entra="cobre:diagonal")
c.motion("balanca", 64.5, P("Balanca", y=.52, s=1.05, largura=760, cor=OURO, pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(56.6), peso=-.7), dict(atMs=c.r(58.0), peso=0), dict(atMs=c.r(61.2), peso=-.85)], esquerda=grupo(P("FotoImpressa", 0, 0, **imp(c, "am2", 190, 170, None, "nada"))), direita=grupo(P("FotoImpressa", 0, 0, **imp(c, "itaipu", 190, 170, None, "nada")))))
c.foto("linha", 68.5, "poa_loja", (.5, .5, 1.05), (.5, .55, 1.25), look="escuro")
c.foto("guardar", 70.9, "underway", (.5, .5, 1.1), (.5, .5, 1.5), look="escuro")
c.tx = [T(.3, 2.5, "O que ele levou", eyebrow="Coluna um", eyebrowColor="primary", size=50), T(2.9, 7.3, "Só até novembro", eyebrow="Balanço da CNM · Foto: RS, 2024", size=44), T(7.8, 9.4, "Mortos", position="top", color="primary", size=46), T(9.8, 12.6, "Fora de casa", position="top", size=46), T(13.1, 18.3, "R$ 19 bilhões", eyebrow="Prejuízo no país", position="top", size=46), T(18.9, 21.4, "Na sua cozinha", size=42), T(21.7, 23.4, "Atrasou no pé", size=40), T(23.7, 25.8, "Estragou o maduro", size=40), T(26.4, 32.4, "Preço do tomate", eyebrow="IBGE", position="free", x=70, y=120, size=40), T(32.9, 36.0, "Tem El Niño na salada", color="secondary", size=40), T(36.5, 38.7, "O que ele trouxe", eyebrow="Coluna dois · Itaipu", eyebrowColor="secondary", size=48), T(39.4, 45.8, "Mais água desde 2009", eyebrow="Usinas do Sudeste e Centro-Oeste", size=40), T(46.7, 51.0, "Quase não baixou", size=42), T(51.6, 54.0, "Bandeira verde", position="top", color="secondary", size=46), T(61.6, 64.3, "Não se paga em megawatt", position="top", size=38), T(65.0, 68.3, "Falta a pior linha?", eyebrow="Porto Alegre, 2024", size=46), T(68.8, 70.7, "O auge", color="primary", size=52)]
c.so += [S("impacto", .4), S("impacto", 7.7, volume=.7), S("clique", 9.8), S("subida", 13.2, durationMs=1700), S("impacto", 17.3, volume=.7), S("clique", 21.2), S("impacto", 26.8, volume=.6), S("impacto", 30.2, volume=.8), S("impacto", 34.3), S("impacto", 36.4), S("vento", 39.2, durationMs=8000, volume=.6), S("clique", 52.8), S("clique", 56.6), S("clique", 58.0), S("impacto", 61.2, volume=.7), S("subida", 67.2, durationMs=1500), S("impacto", 68.8)]
c.salva()

# 10 =============================================================== a pedra no lago
c = Cap(10, 125.6, {}, delay=2.1); c.layers = dict(already=4, alreadyPaid=[1, 2, 3])
c.foto("auge", 5.8, "underway", (.5, .5, 1.15), (.5, .5, 1.4), look="vivo")
c.foto("esfria", 10.4, "iss072e617674", (.55, .5, 1.05), (.45, .5, 1.25))
c.foto("maio", 13.6, "rm1", (.5, .5, 1.05), (.45, .5, 1.2), entra="chicote")
c.foto("poa", 19.0, "ca5", (.5, .5, 1.05), (.45, .55, 1.3))
c.foto("aviao", 21.4, "rm2", (.5, .5, 1.1), (.5, .5, 1.3), look="escuro")
c.motion("linha", 27.8, P("Fluxo", y=.5, s=1.5, largura=780, altura=200, nos=[dict(id="a", x=140, y=100, texto="Auge: dez 2023", emMs=c.r(21.8), cor=QUENTE), dict(id="b", x=640, y=100, texto="Enchente: maio 2024", emMs=c.r(25.4), cor=AZ)], ligacoes=[["a", "b"]]))
c.globo("jato", 38.1, gc((27.6, -110, -8, 1.7, 0), (33, -80, -20, 1.2, .1), (38.3, -54, -28, .6, .3)), (-80, -15), clouds=lv((0, .35)), pins=[pin([-53, -30], "Sul", 35.8, size=24)], routes=[rota(31.4, 35.2, [-110, -18], [-85, -26], [-62, -27], [-42, -30], cor=CY), rota(33.4, 37.4, [-110, -21], [-85, -29], [-62, -30], [-42, -33], cor=CY)])
c.foto("epocas", 43.2, "centro_poa", (.5, .5, 1.05), (.5, .55, 1.2))
c.motion("padrao", 48.7, P("Fluxo", y=.5, s=1.4, largura=860, altura=200, nos=[dict(id="a", x=120, y=100, texto="2º semestre", emMs=c.r(43.9), cor=RED), dict(id="b", x=430, y=100, texto="Auge", emMs=c.r(45.4), cor="#6F7E92"), dict(id="c", x=740, y=100, texto="Outono seguinte", emMs=c.r(46.7), cor=RED)], ligacoes=[["a", "b"], ["b", "c"]]))
c.foto("pedra", 57.5, "gota", (.5, .5, 1.05), (.5, .55, 1.35))
LAGO = [cil(2.6, .08, 2.6, [0, .06, 0], AZ, glow=.2), *[casa(1.75, .5, .4)[i] for i in (0, 1)], *casa(1.4, 1.2, .4), modelo("lp.tree_pine", [2.0, .02, -.3], .9)]
c.maq("ondas", 68.5, [-1.8, 2.6, 6.8], [1.0, 2.1, 5.8], [.2, .5, 0],
      [*LAGO, bola(.17, [-1.3, .3, 0], "#8A8F98", moves=mv((60.6, -1.3, 2.2, 0), (61.3, -1.3, .08, 0))), *[bloco([.08, .09, 1.1 + .35 * i], [-1.0, .12, 0], "#BFEAFF", glow=.9, moves=mv((61.4 + i * .8, -1.15, .12, 0), (66.6 + i * .5, 1.15, .12, .2)), fromMs=k(61.4 + i * .8)) for i in range(4)], placa("AUGE", [-1.3, .55, -1.3], 1.0, .4, 74, "#8E2B2B", glow=.4, post=True, fromMs=k(61.2)), placa("OUTONO 2027", [1.2, .6, -1.4], 1.9, .4, 62, "#1D4E73", glow=.4, post=True, fromMs=k(65.4)), host("cientista", [-2.0, .1, .9], (0, "apontando"), scale=.62, lit=.16)],
      rd(2.9, "#33402E"), dict(ambient=.48, focus=[0, .4, 0], angle=.66), fov=32, blur=1.0)
c.motion("nao_quer", 75.2, P("ListaRiscada", y=.5, s=1.25, largura=760, itens=[dict(texto="2024 vai se repetir", emMs=200, riscaMs=c.r(71.0)), dict(texto="O risco continua", emMs=c.r(73.6))]), fundo="papel")
c.foto("sabia", 82.1, "boia", (.5, .72, 1.05), (.5, .68, 1.25))
c.foto("defesa", 84.4, "defesa", (.5, .5, 1.05), (.45, .5, 1.2))
c.motion("planos", 90.9, P("Gente", y=.5, s=1.05, total=100, acesos=5, colunas=20, acendeMs=c.r(84.6), durMs=1500, cor=OURO))
c.foto("minuto", 93.8, "iss073e0982063", (.5, .5, 1.1), (.5, .5, 1.3))
c.motion("sms", 105.0, P("Celular", .5, .56, altura=640, durMs=14000, children=grupo(P("Baloes", .14, .5, largura=320, corpo=26, itens=[dict(texto="Para: 40199", lado="e", emMs=c.r(97.4)), dict(texto="00000-000", lado="d", emMs=c.r(94.6)), dict(texto="Cadastro feito. Defesa Civil", lado="e", emMs=c.r(101.6))]))), entra="cobre:circulos")
c.foto("pescadores", 109.6, "totoras", (.5, .5, 1.05), (.5, .55, 1.25))
c.foto("rede", 112.1, "reed", (.5, .5, 1.05), (.5, .5, 1.2))
c.foto("onda", 118.3, "gota", (.5, .6, 1.3), (.5, .55, 1.05), look="escuro")
c.foto("final", 125.6, "iss074e0573450", (.5, .5, 1.25), (.5, .5, 1.05))
c.tx = [T(.3, 5.6, "O auge", eyebrow="Dezembro e janeiro", color="primary", size=54), T(6.2, 10.2, "Hora de respirar?", size=46), T(10.9, 13.4, "Maio de 2024", size=52), T(14.0, 18.8, "A maior enchente do estado", eyebrow="Porto Alegre", size=42), T(19.3, 21.2, "+180 mortos", color="primary", size=50), T(22.0, 25.0, "Já estava acabando", position="top", size=42), T(29.2, 33.2, "O mar demora a esfriar", size=44), T(41.2, 48.5, "Quando vêm as enchentes", eyebrow="Rio Grande do Sul · laudo da MetSul", position="top", size=38), T(49.1, 55.0, "Celeste Saulo", eyebrow="Organização Meteorológica Mundial", size=46), T(55.4, 57.3, "O respingo passa", size=42), T(58.0, 60.6, "As ondas chegam depois", position="top", size=40), T(64.0, 68.2, "Ondas até o outono", size=40), T(75.6, 78.8, "Dava para saber", eyebrow="Boia de medição da NOAA", size=46), T(79.2, 81.9, "Desde março", eyebrow="Previsão do Inpe", size=50), T(82.6, 88.0, "284 cidades com plano", position="top", size=42), T(88.4, 90.7, "De mais de 5.500", position="top", color="primary", size=42), T(91.2, 93.6, "Um minuto", eyebrow="Faça a sua parte", size=48), T(95.6, 99.6, "CEP para 40199", position="free", x=850, y=240, size=42), T(105.4, 109.4, "A rede vazia avisava", eyebrow="Peru", size=44), T(110.0, 112.0, "Nós, meses antes", size=44), T(101.2, 104.8, "Alerta grátis", position="free", x=850, y=240, size=42), T(115.2, 118.1, "Entre o respingo e a onda", position="top", size=40)]
c.so += [S("impacto", .4), S("passagem", 5.9), S("impacto", 11.0), S("impacto", 19.3, volume=.6), S("clique", 21.8), S("clique", 25.4), S("vento", 31.2, durationMs=7000, volume=.7), S("clique", 43.9), S("clique", 45.4), S("impacto", 46.7, volume=.7), S("impacto", 55.4, volume=.6), S("subida", 59.4, durationMs=1700), S("impacto", 61.3), S("impacto", 65.4, volume=.7), S("clique", 71.0), S("impacto", 73.6), S("clique", 84.6), S("impacto", 88.4, volume=.6), S("clique", 94.6), S("clique", 97.4), S("clique", 101.6), S("impacto", 112.4, volume=.6), S("vento", 112.4, durationMs=12500, volume=.5)]
c.salva()
