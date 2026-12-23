#!/usr/bin/env python3
"""Shorts do longo ano-sem-verao (prévia e Short do dia). Tempos em SEGUNDOS da narração de cada um.
Uso: python3 episodes/ano-sem-verao/build_shorts.py"""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "scripts")]
from kit import *
import kit
from doc_kit import Short as _Short

LONGO = "ano-sem-verao"
class Short(_Short):  # aceita segundos, como o kit do longo
    def add(s, i, b, tipo, **x): super().add(i, k(b), tipo, **x)
    def maq(s, i, b, p, q, t, o, base, mood, **x): s.add(i, b, "maquette", camera=[dict(atMs=max(0, s.ini() - 300), position=p, target=t), dict(atMs=k(b) + 300, position=q, target=t)], objects=o, base=base, mood=claro(mood), **{"fov": 38, "blur": .8, **x})
    def globo(s, i, b, camera, sol, **x): s.add(i, b, "globe", camera=camera, sun=[dict(atMs=0, lon=sol[0], lat=sol[1])], **x)
topo = lambda a, b, t, **x: T(a, b, t, position="top", **x)
MATA = [modelo("lp.tree_palm", [x, .02, z], h) for x, z, h in ((-1.8, -1.5, 2.3), (-.6, -2.0, 2.6), (.7, -1.8, 2.4), (1.8, -1.4, 2.2))]
TROPA = lambda *ch: soldados(3, -.85, 1.0, .8, "#C2362C", *ch) + soldados(3, -.45, .1, .8, "#A8322B", *ch)
CHAO, DIA2 = bx(4.6, 4.6, "#3C4A32"), dict(QUENTE, ambient=.75, focus=[0, .9, 0])
TAMB, JAVA = [118.0, -8.25], [110.4, -7.6]

# ================================================================== prévia
kit.remapa(LONGO + "-previa")
c = Short(LONGO + "-previa", "A tropa que marchou contra um vulcão", longo=LONGO, arco="investigacao", bgm="bgm_mystery", emphasis=[("inimigo", "primary"), ("nada", "primary"), ("cinza", "accent"), ("vulcão", "primary"), ("noite", "accent")])
c.maq("gancho", 4.55, [-1.0, 1.6, 8.6], [.4, 1.5, 7.0], [0, .95, 0], [*MATA, *TROPA((0, -.6, 0, -.8), (4.8, .3, 0, .4))], CHAO, DIA2, fov=43)
c.globo("java", 7.6, gc((4.2, 112, -2, 1.6, .05), (7.9, 111.5, -6.5, .55, .1)), (75, 5), clouds=lv((0, .2)), exposure=1.25, countries=["Indonesia"], pins=[pin(JAVA, "Java", 5.6, size=30)])
c.foto("tiros", 11.0, "java", (.35, .5, 1.05), (.5, .5, 1.25))
c.maq("marcham", 16.0, [1.4, 1.2, 7.4], [-.6, 1.3, 6.4], [0, .9, 0], [*MATA, *TROPA((11, .5, 0, -.9), (16.3, -.3, 0, .5))], CHAO, DIA2, fov=45)
c.maq("procuram", 18.75, [-.4, 3.6, 8.0], [.5, 3.0, 7.0], [0, .75, 0], [*MATA, *TROPA((15, 0, 0, 0), (19, .1, 0, 0))], CHAO, DIA2)
c.maq("navio", 23.6, [1.4, 1.9, 9.6], [-.7, 1.9, 8.6], [0, 1.3, 0], [*AGUA(5, 4.4), *anda(barco(0, 0, 5, 1.25, True), (18.7, -.5, 0, 0), (24, .4, 0, 0))], bx(5, 4.4, "#16303F"), dict(DIA, ambient=.8, focus=[0, 1, 0]))
c.foto("cinza", 28.1, "kelud9", (.45, .5, 1.05), (.55, .5, 1.3))
c.globo("longe", 33.0, gc((27.8, 114, -6.5, .6, .1), (33.3, 114.6, -6.8, .5, .12)), (75, 5), clouds=lv((0, .12)), exposure=1.3, routes=[dict(points=[[117.4, -8.6], [114.2, -9.6], [111, -8.3]], startMs=k(30.4), endMs=k(32.4), color="#FF8A3D")], pins=[pin(JAVA, "Tropa", 28.2, size=28), pin(TAMB, "Tambora", 29.4, size=28, side="left")])
c.maq("vizinho", 37.8, [-.9, 1.5, 8.2], [.4, 1.5, 7.2], [0, 1.15, 0], [*porta(.45, -.8), placa("BRASÍLIA", [.45, 2.02, -.6], 1.15, .3, 64, "#0F4A2C", glow=.5), placa("BARULHO EM SP", [-.55, 2.5, -.3], 1.5, .3, 54, "#B3261E", "#FFFFFF", glow=.5, fromMs=k(33.4)), host("padrao", [-.7, .02, .5], (0, "parado"), (35.9, "apontando"), scale=.75, lit=.2)], dict(radius=2.3, color="#2A313B"), dict(level=lv((0, 1)), ambient=.55, focus=[0, 1.1, 0]))
c.maq("explode", 44.0, [-.9, 1.6, 10.6], [.3, 1.9, 9.0], [0, 1.9, 0], [*vulcao(), *fogo(0, 0, 1.9, 1.5, .2, 40.4), *fumaca(0, 0, 3.2, 1.4, 22, a=41.0), lz(9, 0, 2.6, 1.4, 9, 6, "#FF7A2E", fromMs=k(40.4))], dict(radius=2.5, color="#1F2429"), dict(FOGO, level=lv((37.5, .5), (41, .9)), focus=[0, 1.6, 0]))
c.foto("noite", 46.5, "kelud", (.5, .5, 1.1), (.45, .4, 1.35))
c.maq("fim", 52.0, [.5, 1.5, 7.2], [-.7, 1.6, 8.4], [0, .95, 0], [*MATA, *TROPA((46, .3, 0, .4), (52.4, -.5, 0, -.6)), *flocos(40, 4, 3.4, 3.2, 48.6, 3.8)], CHAO, dict(NOITE, level=lv((46, 1), (52, .6)), ambient=1.5, focus=[0, .9, 0]), fov=44)
c.tx = [topo(.1, 4.4, "Cadê o inimigo?", size=62), topo(5.3, 7.4, "5 de abril de 1815", eyebrow="Ilha de Java", size=56), topo(7.7, 9.9, "Canhões?", size=68), topo(12.1, 15.8, "É um ataque", size=60), topo(17.5, 18.65, "Nada", size=70, color="primary"), topo(21.9, 23.5, "Nenhum pirata", size=62), topo(26.8, 28.0, "Cinza", eyebrow="Vulcão em Java, 1919", size=72), topo(30.3, 32.8, "Mais de 800 km", eyebrow="Distância", size=62), topo(35.6, 37.75, "“Foi você?”", size=66, color="accent"), topo(40.1, 43.8, "A maior já registrada", eyebrow="10 de abril", size=50), topo(44.2, 46.3, "Noite às 8h30", size=62, color="accent"), topo(48.4, 51.9, "O ano sem verão", eyebrow="No canal · quarta, 11h30", size=62)]
c.so = [S("impacto", 0, volume=.6), S("impacto", 2.7), S("impacto", 7.8), S("impacto", 8.6, volume=.6), S("passagem", 11.0), S("impacto", 17.7), S("vento", 18.8, durationMs=4500, volume=.6), S("impacto", 26.95), S("passagem", 30.4), S("toque", 35.9), S("subida", 38.4, durationMs=1900), S("impacto", 40.4), S("impacto", 45.6, volume=.6), S("vento", 47.0, durationMs=4800, volume=.6), S("impacto", 48.9, volume=.6)]
c.salva()

# ================================================================== o Sol com data para apagar
kit.remapa(LONGO + "-sol")
c = Short(LONGO + "-sol", "O dia marcado para o Sol se apagar", longo=LONGO, arco="investigacao", bgm="bgm_quirky", emphasis=[("apagar", "primary"), ("dezoito", "accent"), ("manchas", "primary"), ("Apocalipse", "primary"), ("nasce", "accent"), ("vulcão", "primary")])
CAL = [bloco([1.7, 1.45, .12], [0, .9, 0], "#F2EFE8"), bloco([1.7, .38, .14], [0, 1.47, 0], "#B3261E"), placa("JULHO", [0, 1.32, .1], 1.4, .3, 54, "#B3261E", "#FFFFFF", glow=.4, border=False), placa("18", [0, .32, .09], 1.3, .92, 220, "#F2EFE8", "#1A212B", glow=.4, border=False)]
VERM = dict(FOGO, ambient=.45, focus=[0, 1.6, 0])
c.maq("gancho", 4.95, [-.6, 1.9, 9.6], [.3, 1.9, 8.2], [0, 1.75, 0], [*ate(sol(0, 3.05, -.4, .66, "#FF7A3D", 1.2, False), 0, 3.4), *ate(sol(0, 3.05, -.4, .66, "#7A3A26", .35, False), 3.4), bloco([1.1, .5, .5], [0, .27, 0], "#2A211C"), *[dict(i, position=[0, i["position"][1] + .42, i["position"][2]]) for i in CAL]], dict(radius=2.2, color="#1C1512"), dict(VERM, key="#FFD9B0", level=lv((0, .9), (3.2, .9), (3.5, .45))))
c.globo("italia", 9.2, gc((4.7, 10, 38, 1.0, .05), (9.5, 11.5, 42.5, .5, .1)), (11, 30), clouds=lv((0, .2)), exposure=1.1, countries=["Italy"], pins=[pin([12.5, 42.5], "A previsão", 5.4, size=30, side="left")])
c.maq("fraco", 14.4, [-.7, 1.9, 9.0], [.4, 1.9, 7.8], [0, 1.75, 0], [*sol(0, 1.9, -.2, 1.0, "#FF6A3D", .8, False), *[bola(.03 + .02 * R(i, 5), [R(i, 37, -1.7, 1.7), .7 + 2.4 * R(i, 11), R(i, 23, .8, 1.5)], "#E8B98C", glow=.5) for i in range(110)]], dict(radius=2.2, color="#2B1E18"), VERM, reconstruction=True)
c.foto("manchas", 17.85, "sol_branco", (.5, .5, 1.0), (.55, .45, 1.7), look="vivo")
RUA = [*casa(-1.5, -1.3, 1.3, "#8A6A58"), *casa(.1, -1.45, 1.4, "#9B7B62"), *casa(1.6, -1.3, 1.3, "#7F6A5E")]
TROMPA = [y for i in range(3) for y in (cil(.1, .06, .1, [-.75 + i * .72 + .27, .82, .86], "#E2B84A", tilt=[dict(atMs=0, value=P2)]), deitado(.018, .32, [-.73 + i * .72 + .1, .8, .84], "#E2B84A"))]
TEMPESTADE = lambda a, r: dict(NOITE, level=lv((a, .9), (r, .9), (r + .1, 1.8), (r + .4, .8)), ambient=1.5, focus=[0, .8, 0])
c.maq("cornetas", 23.1, [-1.0, 1.4, 7.4], [.3, 1.4, 6.4], [0, .95, 0], [*RUA, *soldados(3, -.75, .6, .72, "#2F3F6B"), *TROMPA, *chuva(50, 4.4, 3.4, 3.4, 17.6, 6)], bx(4.8, 4.4, "#343A42"), TEMPESTADE(17.8, 20.8), reconstruction=True)
JO = lambda x, z, cor, p: [cil(.1, .34, .2, [x, .34, z], cor), bola(.11, [x, .6, z + .05], PELE[p]), bloco([.24, .14, .4], [x, .1, z - .08], "#2A2E35"), *[bloco([.06, .3, .06], [x + d, .6, z + .18], cor) for d in (-.1, .1)]]
c.maq("joelhos", 28.0, [.9, 1.3, 6.8], [-.3, 1.2, 5.8], [0, .8, .2], [*RUA, *[y for i, x in enumerate((-.85, -.3, .28, .85)) for y in JO(x, .5 + .4 * (i % 2), ["#7E3B32", "#C9B48A", "#3F5A6B", "#6B5A7E"][i], i)], *chuva(50, 4.4, 3.4, 3.4, 22.8, 6)], bx(4.8, 4.4, "#343A42"), TEMPESTADE(23, 25.4), reconstruction=True)
c.maq("corneteiro", 30.3, [-.4, 1.3, 4.8], [.2, 1.25, 4.0], [0, .85, .4], [*RUA, *soldados(1, 0, .6, .72, "#2F3F6B"), cil(.1, .06, .1, [.27, .82, .86], "#E2B84A", tilt=[dict(atMs=0, value=P2)]), deitado(.018, .32, [.1, .8, .84], "#E2B84A"), placa("OPS", [0, 1.35, .6], .7, .34, 80, "#B3261E", "#FFFFFF", glow=.6), *chuva(40, 4.4, 3.4, 3.4, 27.8, 3)], bx(4.8, 4.4, "#343A42"), TEMPESTADE(28, 28.2), reconstruction=True)
NASCE = lambda o: [dict(i, moves=[dict(atMs=k(30.4), position=[i["position"][0], i["position"][1] - 2.6, i["position"][2]]), dict(atMs=k(32.6), position=[i["position"][0], i["position"][1] - 2.3, i["position"][2]]), dict(atMs=k(33.6), position=i["position"])]) for i in o]
c.maq("nasce", 36.7, [-.5, 1.7, 9.2], [.3, 1.8, 8.4], [0, 1.6, 0], [*NASCE(sol(0, 2.3, -1.2, .95, "#FFB03D", 1.4, False)), *NASCE([bola(.07, [d, 2.42, -.28], "#2A0D06") for d in (-.28, .28)] + [bloco([.34, .05, .03], [d, 2.6, -.27], "#2A0D06", tilt=[dict(atMs=0, value=d * 1.1)]) for d in (-.28, .28)] + [bloco([.36, .05, .03], [0, 2.08, -.27], "#2A0D06")]), bloco([4.6, .9, .5], [0, .47, .1], "#3E5A34"), *casa(-1.2, .7, .7), *casa(1.2, .7, .65, "#EADBC0")], bx(4.8, 4.0, "#33402E"), dict(DIA, key="#FFE0A8", level=lv((30, .25), (32.8, .3), (33.6, 1.2)), focus=[0, 1.2, 0]))
c.foto("inocentes", 40.1, "sol_branco", (.55, .45, 1.7), (.5, .5, 1.1), look="vivo")
c.foto("sujo", 44.0, "limbo", (.42, .28, 1.05), (.42, .28, 1.35))
c.maq("vulcao", 49.1, [-.9, 1.7, 10.6], [.3, 1.9, 9.2], [0, 1.9, 0], [*vulcao(), *fogo(0, 0, 1.9, 1.5, .2, 44.2), *fumaca(0, 0, 3.2, 1.4, 22, a=44.6), lz(9, 0, 2.6, 1.4, 9, 6, "#FF7A2E", fromMs=k(44.2))], dict(radius=2.5, color="#1F2429"), dict(FOGO, level=lv((43.8, .5), (45, .9)), focus=[0, 1.6, 0]))
c.tx = [topo(.1, 4.8, "Ele vai se apagar", eyebrow="1816", size=62), topo(7.2, 9.0, "Pânico na Europa", size=60), topo(12.1, 14.2, "Fraco e vermelho", size=58), topo(15.9, 17.7, "Manchas a olho nu", eyebrow="Foto atual", size=54), topo(18.0, 22.9, "Cornetas na chuva", eyebrow="Gante, na atual Bélgica", size=54), topo(25.2, 27.9, "O Apocalipse?", size=62), topo(30.5, 32.6, "18 de julho", size=66), topo(33.0, 34.2, "Nasceu", size=72, color="accent"), topo(34.4, 36.5, "Mal-humorado", size=58), topo(38.2, 40.0, "Coisa normal do Sol", size=52), topo(42.1, 43.9, "Sujo estava o céu", size=54), topo(45.4, 48.9, "O ano sem verão", eyebrow="Vídeo completo no canal", size=62)]
c.so = [S("impacto", 0, volume=.7), S("impacto", 3.4), S("passagem", 5.0), S("toque", 7.3), S("impacto", 15.9, volume=.7), S("vento", 18.0, durationMs=12000, volume=.6), S("impacto", 20.8), S("impacto", 25.4), S("toque", 28.6), S("subida", 31.0, durationMs=2100), S("impacto", 33.1), S("clique", 38.3), S("passagem", 40.2), S("impacto", 44.2)]
c.salva()
