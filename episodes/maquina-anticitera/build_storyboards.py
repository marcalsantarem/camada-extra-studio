#!/usr/bin/env python3
"""Monta os storyboards de maquina-anticitera-c01..c08 (python3 episodes/maquina-anticitera/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
ANT, ATE, ROM, DOD = [23.31, 35.89], [23.73, 37.98], [12.5, 41.9], [20.79, 39.55]
AS, PISO, SALAO = "#4A464E", "#8A7A66", "#6E5A4C"
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.48, e=1.15, **z): return P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def seq(c, *itens):
    """fotos em sequência: (id, fim, imagem, de, até)"""
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
def trem(*rodas, x=0, y=0, passo=13):
    """rodas = (dentes, ângulo a partir da que puxa, índice da que puxa, ms): calcula onde cada uma encosta"""
    o = []
    for d, a, p, ms, *cor in rodas:
        if p is None: o.append(dict(x=x, y=y, dentes=d, emMs=ms))
        else: m = o[p]; q = (m["dentes"] + d) * passo / (2 * math.pi); o.append(dict(x=round(m["x"] + q * math.sin(a * math.pi / 180), 1), y=round(m["y"] - q * math.cos(a * math.pi / 180), 1), dentes=d, puxa=p, emMs=ms))
        if cor: o[-1]["cor"] = cor[0]
    return o
PRATA, ESC = "#B9A27A", "#A5702C"
GEAR = lambda *ms: trem((84, 0, None, ms[0]), (32, 62, 0, ms[1], ESC), (48, 115, 1, ms[2]), (40, 285, 0, ms[3], PRATA), (26, 200, 3, ms[4], ESC), (30, 20, 2, ms[5], PRATA), x=520, y=330)

# 1 ================================================================ gancho
c = Cap(1, 41.7, dict(lightAt=[21700, 24600, 26800, 30000]))
seq(c, ("frag", 3.4, "a6", (.5, .45, 1.0), (.5, .42, 1.25)))
c.maq("homem", 7.5, [-1.8, 1.6, 5.6], [.1, 1.35, 4.2], [0, 1.0, 0], [parede("#6E7486"), *mesa(.35, .3, 1.6, .8, .62, "#8A5A38"), *pedra(.35, .64, .35, .95), *civil(-1.2, .2, "#3E4A66", 2.0, 3), modelo("lp.column", [-2.7, .02, -.9], 2.5), modelo("lp.column", [2.7, .02, -.9], 2.5), *anfora(1.75, -.7, 1.8), lz(0, .5, 1.9, 1.3, 7, 4, "#FFE2A8")], bx(6.8, 4, SALAO), SALA, **R, **F31)
seq(c, ("roda", 10.4, "a11", (.55, .5, 1.05), (.55, .48, 1.75)))
c.motion("dentes", 14.2, P("Engrenagens", rodas=GEAR(0, 150, 300, 200, 400, 500), voltaMs=8000))
c.maq("naufragio", 18.2, [-1.6, 1.7, 6.6], [.4, 1.4, 5.4], [0, 1.0, 0], [*onda_mar(), *anda(navio(0, .2, .05, 1.0), (14.2, -1.2, 0, 0), (16.0, 0, 0, 0), (18.4, .5, -1.5, 0)), *[bloco([.03, .5, .03], [round(-3 + i * .43, 2), round(1.2 + (i * .7) % 1.6, 2), .9], "#9FD0E8", tilt=[dict(atMs=0, value=-.3)]) for i in range(15)]], bx(7.4, 4.4, "#123F5C"), dict(NOITE, ambient=.8, background="#0A1420"), **R, **F31)
seq(c, ("relogio", 21.6, "praga2", (.5, .5, 1.45), (.5, .5, 1.02)), ("q_acreditou", 24.5, "rehm", (.45, .45, 1.1), (.55, .45, 1.45)))
c.motion("q_fazia", 26.7, P("MostradorCeu", dias=valor((0, 0), (2300, 260)), tamanho=610))
seq(c, ("q_jogos", 29.9, "corr", (.45, .22, 1.25), (.6, .2, 1.4)), ("promessa", 32.6, "naufr4", (.5, .6, 1.1), (.48, .72, 1.6)))
c.maq("errado", 34.9, [1.8, 1.5, 6.2], [.2, 1.1, 5.0], [0, .9, 0], [*fundo_mar(), *anda(navio(0, -.2, .1, .9, vela=False), (32.6, -.2, 2.2, 0), (34.9, 0, .1, 0))], bx(7.4, 5, AREIA), MAR, **R, **F31)
seq(c, ("computador", 39.1, "a14", (.35, .5, 1.05), (.6, .5, 1.25)), ("metade", 41.7, "a9", (.62, .4, 1.0), (.75, .3, 1.35)))
c.tx = [T(.5, 3.1, "Atenas, 1902", size=50), T(8.9, 10.3, "Uma engrenagem", size=52), T(14.6, 17.9, "2 mil anos no mar", size=50), T(18.6, 21.4, "Mais de mil anos antes", size=46), T(21.9, 24.3, "Quem acreditou?", size=52), T(27.0, 29.7, "Jogos Olímpicos?", size=52), T(33.2, 34.8, "Deu tudo errado", size=52, color="secondary"), T(35.7, 38.9, "O computador mais antigo", size=46), T(39.4, 41.4, "Falta metade", size=54, color="secondary")]
c.so += [S("impacto", 8.8), S("clique", 10.6), S("clique", 11.6), S("vento", 14.2, durationMs=3800), S("impacto", 16.4, volume=.8), S("toque", 21.7), S("toque", 24.6), S("toque", 26.8), S("subida", 30.0, durationMs=2500), S("impacto", 33.3), S("impacto", 39.3, volume=.7)]
c.salva()

# 2 ================================================================ gente morta
c = Cap(2, 65.9, dict(already=4))
seq(c, ("barco", 3.4, "traje", (.5, .5, 1.02), (.5, .45, 1.3)), ("esponjas", 6.0, "esp2", *A1))
c.globo("ilha", 13.7, gc((5.9, 25, 38, .8, 0), (9.3, 23.6, 36.2, .32, 0), (13.9, 23.3, 35.9, .28, 0)), (20, 15), pins=[pin(ANT, "Anticítera", 9.3), pin([24.8, 35.2], "Creta", 7.6)])
seq(c, ("vento", 16.6, "ilha3", *A3))
c.maq("desce", 19.1, [-1.5, 2.1, 6.0], [.1, 1.6, 5.0], [0, 1.2, 0], [*fundo_mar(), *anda(mergulhador(0, .2, 1.15), (16.6, 0, 2.4, 0), (19.2, 0, .5, 0))], bx(7.4, 5, AREIA), MAR, **R, **F31)
seq(c, ("traje", 22.9, "esp1", (.5, .3, 1.25), (.5, .2, 1.0)))
c.maq("volta", 26.1, [1.6, 1.4, 5.8], [-.2, 1.7, 5.4], [0, 1.2, 0], [*fundo_mar(), *anda(mergulhador(0, .2, 1.15), (22.9, 0, 0, 0), (24.0, 0, .1, 0), (26.1, 0, 2.6, 0)), *[bola(.05, [round(-.3 + (i * .17) % .7, 2), .6, .5], "#DFF6FC", glow=.8, moves=mv((24.0 + i * .12, round(-.3 + (i * .17) % .7, 2), .6, .5), (25.6 + i * .12, round(-.4 + (i * .23) % .9, 2), 3.2, .5))) for i in range(8)]], bx(7.4, 5, AREIA), MAR, **R, **F31)
VULTO = dict(MAR, key="#3F7E96", ambient=.3, beam=.05, background="#031018")
c.maq("mortos", 32.9, [-1.7, 1.5, 6.4], [.4, 1.15, 5.2], [0, .6, 0], [*fundo_mar(), *costelas(0, -1.1), *estatua(-1.7, .4, 1.1, "#6E8A8E", deita=1.25), *estatua(-.4, .1, 1.1, "#5E7A80", deita=.55), *estatua(1.0, .7, 1.05, "#6E8A8E", deita=-1.3), *cavalo(1.7, -.5, 1.0, "#5E7A80"), *estatua(.4, -.7, 1.15, "#5E7A80", deita=-.35)], bx(7.4, 5, "#4E6266"), VULTO, **R, **F31)
seq(c, ("estatua", 35.6, "efe", (.5, .4, 1.35), (.5, .38, 1.0)), ("cavalo", 38.1, "est4", (.5, .5, 1.0), (.5, .3, 1.08)))
c.maq("restos", 42.3, [2.2, 1.9, 6.2], [-.3, 1.5, 4.9], [0, .6, 0], [*fundo_mar(), *costelas(0, -1.0), *estatua(-1.7, .5, 1.1, deita=1.25), *estatua(-.5, .2, 1.1, "#A8804E", deita=.5), *estatua(1.1, .8, 1.0, deita=-1.3), *cavalo(1.6, -.4, 1.0), *anfora(.3, .9, 1.4, deita=1.2), *anfora(-1.0, 1.3, 1.3, deita=-1.3), *anfora(2.4, .6, 1.4), lz(0, 0, 2.2, 1.6, 7, 6, "#BFEFFA")], bx(7.4, 5, AREIA), MAR, **R, **F31)
c.globo("roma", 44.6, gc((42.3, 24, 37, .5, 0), (44.7, 17, 39.5, .62, 0)), (20, 15), pins=[pin(ANT, "Anticítera", 42.4), pin(ROM, "Roma", 43.2)], routes=[rota(42.5, 44.2, [27.2, 37.0], ANT, [16.5, 37.2], ROM)])
seq(c, ("resgate", 49.4, "naufr1", (.5, .5, 1.02), (.55, .4, 1.35)))
c.motion("fundura", 52.9, P("Profundidade", paradas=[dict(metros=0, rotulo="barco", emMs=100), dict(metros=45, rotulo="naufrágio", emMs=c.r(51.0))], meio="agua"))
seq(c, ("mortes", 57.1, "naufr4", (.5, .7, 1.5), (.5, .55, 1.05)), ("tesouro1", 58.8, "braco", *A1), ("tesouro2", 60.6, "sala", *A2))
c.maq("largada", 65.9, [1.5, 1.5, 5.0], [-.2, 1.2, 3.7], [0, .95, 0], [parede("#4F4A5E"), *mesa(0, .2, 3.6, .9, .62, "#7A5236"), *pedra(-.7, .64, .25, 1.0), bloco([.72, .2, .52], [.75, .76, .3], "#8E2F2A"), bloco([.68, .15, .5], [.77, .76, .33], "#EFE6D0"), CARTAZ("DICIONÁRIO", .75, 1.12, .3, .95, .34, 130, "#8E2F2A"), estatua(2.6, -.6, 1.5)[0], *estatua(2.6, -.6, 1.5)[1:], *estatua(-2.6, -.6, 1.5, "#A8804E")], bx(6.8, 4, SALAO), SALA, **R, **F31)
c.tx = [T(.4, 2.6, "Primavera de 1900", size=48), T(17.6, 18.9, "Elias Stadiatis", size=48), T(19.4, 22.7, "Capacete de cobre", size=48), T(28.0, 30.8, "Gente morta?", size=54, color="secondary"), T(33.2, 35.4, "Eram estátuas", size=54), T(44.9, 47.2, "Quase 10 meses", size=50), T(53.4, 56.7, "1 morto, 2 paralisados", size=46, color="secondary"), T(63.8, 65.7, "Ninguém ligou", size=52)]
c.so += [S("toque", 9.5), S("vento", 11.0, durationMs=3500), S("subida", 16.8, durationMs=2000), S("impacto", 28.1), S("impacto", 33.0, volume=.7), S("impacto", 53.0, volume=.8), S("toque", 57.3), S("toque", 58.8)]
c.salva()

# 3 ================================================================ bom demais
c = Cap(3, 60.6, dict(already=4))
seq(c, ("museu", 3.2, "museu2", *A4))
c.maq("racha", 8.0, [-1.4, 1.5, 4.6], [.1, 1.3, 3.5], [0, 1.0, 0], [parede("#5A5F6E"), *mesa(0, .2, 2.4, .9, .62, "#7A5236"), *[p for d in (-1, 1) for p in anda([bloco([.5, .85, .4], [d * .24, 1.08, .25], ("#4E8E78", "#3F7565")[d > 0], tilt=[dict(atMs=0, value=d * .07)]), bola(.22, [d * .42, .86, .3], "#6E8A62")], (6.7, 0, 0, 0), (7.3, d * .22, 0, 0))], *[dict(p, fromMs=k(6.9)) for p in roda3(.3, [0, 1.08, .22], "#C9A24B", 8)], lz(0, 0, 1.5, 1.6, 6, 4, "#FFE2A8"), modelo("lp.column", [-2.5, .02, -.9], 2.5), modelo("lp.column", [2.5, .02, -.9], 2.5)], bx(6.8, 4, SALAO), SALA, **R, **F31)
seq(c, ("gear", 11.2, "a1", (.55, .5, 1.0), (.62, .5, 1.8)))
c.maq("stais", 15.6, [1.8, 1.6, 5.4], [-.2, 1.4, 4.2], [0, 1.0, 0], [parede("#5E4A3E"), *mesa(.2, .5, 2.2, .8, .58, "#8A5A38"), *pedra(.5, .6, .55, .8), *civil(-.2, -.2, "#2E3A52", 2.05, 3), bloco([1.5, 1.4, .3], [-2.3, .8, -1.1], "#6B4830"), *[bloco([.16, .5, .22], [-2.8 + i * .2, 1.0, -.95], ("#8E2F2A", "#2E5E48", "#C9A24B", "#3E4A66")[i % 4]) for i in range(6)], *anfora(2.2, -.6, 2.0), lz(0, .3, 1.8, 1.4, 7, 4, "#FFD9A0")], bx(6.8, 4, SALAO), SALA, **R, **F31)
c.motion("astro", 18.2, FI(c, "zod", 520, 520, None, x=.7, e=1.12))
c.maq("sabios", 23.8, [-1.9, 1.7, 6.0], [.3, 1.5, 4.9], [0, 1.05, 0], [parede("#4A5262"), *[p for i, x in enumerate((-2.1, -.75, .75, 2.1)) for p in civil(x, -.3 + .25 * (i % 2), ("#3E4A66", "#5E3A34", "#3F5A48", "#4A4460")[i], 1.9, i)], CARTAZ("COMPLICADO DEMAIS", 0, 1.86, -1.35, 3.6, .5, 190, fromMs=k(21.4)), *mesa(0, .9, 1.3, .6, .4, "#8A5A38"), *pedra(0, .42, .95, .55)], bx(6.8, 4, "#5E5648"), FRIO, **R, **F31)
c.maq("caiu", 29.7, [-1.4, 1.9, 6.6], [.2, 1.5, 5.6], [0, 1.2, 0], [*fundo_mar(), *costelas(0, -.7, 6, .9), *estatua(-1.4, .5, .9, deita=1.2), bloco([7.4, .05, 2.4], [0, 2.22, -.4], "#7FC4E0"), *anda([*navio(0, -.3, 2.1, .42, vela=False)], (23.9, -2.6, 0, 0), (26.2, 0, 0, 0), (29.7, 1.2, 0, 0)), *anda([bloco([.34, .46, .22], [0, 2.35, .3], "#F2C230"), disco(.12, .05, [0, 2.38, .43], "#F4F0E4")], (0, 0, .1, 0), (26.4, 0, .1, 0), (28.6, .1, -2.1, .3)), lz(0, 0, 2.2, 1.6, 5, 5, "#BFEFFA")], bx(7.4, 5, AREIA), MAR, **R, **F31)
SARC = [bloco([2.6, .55, 1.0], [-.2, .3, .2], "#C9973C"), bloco([2.4, .1, .82], [-.2, .58, .2], "#3A2A18"), cil(.22, 1.5, .2, [-.1, .72, .2], "#E9DFC6", tilt=[dict(atMs=0, value=P2)]), bola(.23, [-1.05, .76, .2], "#E9DFC6"), *[bloco([.04, .46, .46], [-.7 + i * .27, .73, .2], "#C9BC9A") for i in range(6)]]
c.maq("mumia", 34.8, [-1.5, 1.8, 5.2], [.2, 1.5, 4.0], [0, .95, 0], [*SARC, bloco([.3, .5, .05], [.15, 1.12, .3], "#17181C", fromMs=k(31.0)), bloco([.25, .42, .06], [.15, 1.12, .302], "#7FE3F2", glow=1.6, fromMs=k(31.0)), host("explorador", [1.75, .02, .2], (0, "parado"), (31.2, "em_panico"), scale=1.1, lit=.5, rotationY=-.5), parede("#8A6A3E"), *[bloco([.3, .4, .03], [-2.6 + i * .6, 2.1, -1.42], ("#C9583C", "#2E6E8E", "#F2C777")[i % 3]) for i in range(9)], modelo("lp.column", [-2.7, .02, -.8], 2.4)], bx(6.8, 4, "#9A7A4A"), SALA, **R, **F31)
seq(c, ("absurdo", 38.9, "a4", (.5, .45, 1.45), (.5, .5, 1.0)), ("resposta", 42.5, "a12", (.5, .5, 1.02), (.5, .52, 1.4)), ("errada", 47.0, "dondi", (.5, .5, 1.7), (.5, .5, 1.05)), ("decadas", 49.4, "a13", (.5, .3, 1.05), (.5, .28, 1.3)), ("price", 54.8, "price", (.5, .3, 1.0), (.5, .2, 1.3)))
c.maq("bomba", 60.6, [-2.4, 1.6, 6.6], [.2, 1.2, 4.6], [0, 1.0, 0], [*[bloco([4.0 - i * .52, .36, 2.2 - i * .28], [0, .2 + i * .36, -.7], ("#D9B26A", "#CDA45C")[i % 2]) for i in range(7)], bloco([.9, 1.0, .1], [0, .52, .43], "#2A1C10"), *[dict(p, fromMs=k(58.2)) for p in [cil(.2, .62, .2, [0, .48, .72], "#3F5A3E"), bola(.2, [0, .8, .72], "#3F5A3E"), bloco([.5, .2, .04], [0, .24, .72], "#2E4430"), bloco([.26, .26, .03], [0, .5, .93], "#F2C230"), lz(0, 0, .9, 1.4, 9, 3, "#FF6A3A")]], modelo("lp.tree_palm", [-2.7, .02, .3], 1.8), modelo("lp.tree_palm", [2.8, .02, -.1], 1.6)], bx(8, 5, "#D2AC68"), DIA, **R, **F31)
c.tx = [T(3.6, 5.2, "Ficou de lado", size=52), T(8.5, 11.0, "Tinha dentes", size=54), T(11.6, 13.0, "Valerios Stais", size=48), T(16.0, 18.0, "Relógio astronômico?", size=38), T(35.2, 38.6, "Absurdo...", size=54), T(43.0, 46.6, "Relógios assim: século 14", size=44), T(50.4, 53.0, "Derek de Solla Price", size=46)]
c.so += [S("impacto", 6.8), S("impacto", 9.4, volume=.8), S("carimbo", 21.4), S("motor", 24.0, durationMs=2200), S("impacto", 28.6, volume=.7), S("toque", 31.1), S("impacto", 42.6, volume=.7), S("impacto", 58.3)]
c.layers["pay"] = [dict(layer=1, atMs=k(39.4))]
c.salva()

# 4 ================================================================ olhar sem quebrar
c = Cap(4, 63.4, dict(already=4, alreadyPaid=[1]))
seq(c, ("pedra", 3.0, "a5", (.5, .5, 1.02), (.5, .5, 1.3)))
PO = random.Random(5)
c.maq("po", 6.8, [-1.4, 1.5, 4.8], [.1, 1.3, 3.8], [0, 1.0, 0], [parede("#4A5262"), *mesa(0, .2, 2.4, .9, .62, "#8A929E"), *pedra(0, .64, .25, 1.05, untilMs=k(5.5)), *[bola(round(PO.uniform(.03, .08), 3), [0, 1.0, .3], ("#4E8E78", "#6E8A62", "#3F7565")[i % 3], fromMs=k(5.4), moves=mv((5.4, round(PO.uniform(-.3, .3), 2), round(PO.uniform(.75, 1.3), 2), .3), (6.3, round(PO.uniform(-.9, .9), 2), .68, round(.3 + PO.uniform(-.3, .3), 2)))) for i in range(60)], host("cientista", [1.7, .02, -.1], (0, "parado"), (5.5, "em_panico"), scale=1.05, lit=.5, rotationY=-.5)], bx(6.8, 4, "#5A6270"), LAB, **R, **F31)
c.motion("raiox", 13.2, FI(c, "price", 360, 500, "Derek de Solla Price", x=.27, e=1.0, y=.47), P("ListaRiscada", .72, .48, 1.05, itens=[dict(texto="abrir", emMs=300, riscaMs=1500), dict(texto="raios X", emMs=c.r(10.6))]))
seq(c, ("esquema", 16.4, "a7", (.5, .3, 1.0), (.5, .4, 1.5)), ("esmagadas", 19.6, "r16", (.5, .4, 1.1), (.5, .5, 1.6)))
SCAN = [bloco([1.5, 2.2, 1.4], [-2.0, 1.12, -.2], "#C9D0D8"), bloco([1.3, 2.4, 1.4], [2.0, 1.22, -.2], "#AEB8C4"), bloco([5.2, .3, 1.5], [0, 2.35, -.3], "#8E9AA6"), bloco([.5, .3, .4], [-1.1, 1.15, .1], "#D3342B"), cil(.45, .5, .5, [0, .27, .1], "#5E6A78"), *[bloco([.5, .1, .03], [2.0, 1.9 - i * .3, .52], ("#6FE3A0", "#FFD27A")[i % 2], glow=1.4) for i in range(4)]]
c.maq("tomografo", 27.3, [-2.2, 1.8, 6.2], [.4, 1.4, 4.7], [0, 1.1, 0], [parede("#3E4654", 7.4), *SCAN, *pedra(0, .55, .1, .95), *[bloco([1.9, .02, .5], [.4, .75 + i * .16, .1], "#7FE3F2", glow=1.6, fromMs=k(23.0 + i * .55), untilMs=k(23.55 + i * .55)) for i in range(7)], CARTAZ("8 TONELADAS", 0, 1.86, .5, 2.2, .44, 170, "#26332E", fromMs=k(24.6)), *civil(-2.9, 1.2, "#F1F1EA", 1.5, 2)], bx(7.6, 4.4, "#5A6270"), LAB, **R, **F31)
c.motion("fatias", 32.2, P("VistaExplodida", .5, .53, 1.15, camadas=[dict(rotulo="fatia " + str(i + 1), cor=x, conteudo=c.fig(f, zoom=z)) for i, (x, f, z) in enumerate((("#3F7565", "a11", 1.1), ("#8FA3BD", "fd", 1.2), ("#4E8E78", "r15", 1.2)))], abreMs=300))
c.motion("trinta", 36.6, P("Engrenagens", rodas=GEAR(0, 200, 400, 300, 600, 800), voltaMs=9000))
seq(c, ("dentes", 38.3, "fd", (.8, .3, 1.8), (.72, .25, 2.3)), ("caixa1", 42.6, "r4", (.5, .4, 1.0), (.5, .4, 1.35)), ("letras1", 47.0, "r15", (.3, .4, 1.3), (.6, .5, 2.0)), ("letras2", 50.3, "r9", (.5, .4, 1.2), (.5, .42, 1.9)), ("doismil", 53.0, "a15", *A3))
PORTA = [bloco([1.0, 1.62, .06], [-.62, .92, .8], "#8A5A32", rotationY=1.1), *[bloco([.62 - .08 * (i % 3), .045, .03], [-.58, 1.5 - i * .12, .86], "#F2C777", glow=.7, rotationY=1.1, fromMs=k(54.0 + i * .12)) for i in range(10)]]
c.maq("porta", 57.8, [1.9, 1.7, 5.6], [.6, 1.5, 5.0], [.35, 1.1, 0], [parede("#5E4A3E"), *caixa(.45, 0, 1.0, tras=True, frente=False), *PORTA, host("padrao", [1.95, .02, .1], (0, "apontando"), scale=.95, lit=.5, flip=True), CARTAZ("MANUAL", -.62, 1.92, .8, 1.1, .36, 150, fromMs=k(56.6))], bx(6.8, 4, SALAO), SALA, **R, **F31)
seq(c, ("bolinhas", 63.4, "amrp", (.4, .5, 1.05), (.62, .5, 1.75)))
c.tx = [T(3.9, 5.2, "Vira pó", size=54), T(13.6, 16.1, "Mais engrenagens", size=50), T(19.9, 22.5, "2005", size=60), T(32.6, 34.6, "30 engrenagens", size=54), T(35.0, 37.8, "Pouco mais de 1 mm", size=48), T(38.9, 42.2, "Tamanho: relógio de mesa", size=44), T(44.7, 46.6, "Letras gregas", size=54), T(50.7, 52.8, "2 mil anos sem leitor", size=46), T(59.0, 62.6, "O que cada bolinha é", size=46)]
c.so += [S("impacto", 5.4, volume=.8), S("clique", 7.4), S("toque", 12.2), S("impacto", 13.4, volume=.7), S("motor", 22.9, durationMs=4200), S("impacto", 24.6, volume=.7), S("clique", 28.0), S("clique", 32.4), S("clique", 33.0), S("toque", 44.7), S("impacto", 50.4, volume=.7), S("passagem", 53.2), S("toque", 56.6)]
c.salva()

# 5 ================================================================ a manivela do tempo
c = Cap(5, 87.3, dict(already=4, alreadyPaid=[1]))
c.maq("liga", 6.6, [-1.9, 1.6, 5.4], [.3, 1.3, 4.0], [.1, 1.0, 0], [parede("#5E4A3E"), *mesa(0, 0, 2.6, 1.2, .3, "#8A5A38"), *caixa(0, 0, 1.0, .33, [(0, 0), (5.0, 0), (6.8, 5)]), host("jornalista", [1.8, .02, .1], (0, "parado"), (3.4, "segurando"), scale=1.1, lit=.5, rotationY=-.4), lz(0, 0, 1.9, 1.8, 6, 4, "#FFE2A8")], bx(6.8, 4, SALAO), SALA, **R, **F31)
c.motion("giram", 9.6, P("Engrenagens", rodas=GEAR(0, 60, 120, 60, 160, 200), voltaMs=6000))
c.motion("sol", 15.5, P("MostradorCeu", .5, .5, 1.0, dias=valor((0, 20), (6000, 140)), tamanho=640, solMs=c.r(11.0), luaMs=99999))
seq(c, ("modelo", 17.4, "r10", (.5, .5, 1.3), (.5, .45, 1.7)))
c.motion("lua", 24.4, P("MostradorCeu", .5, .74, 1.75, dias=valor((0, 0), (7000, 30)), tamanho=640, solMs=0, luaMs=0, faseMs=c.r(18.4)))
GIRA = [(24.4, 0), (28.2, 6.3)]
c.maq("volta", 28.1, [2.4, 1.5, 4.6], [1.6, 1.4, 3.3], [.4, 1.1, 0], [parede("#5E4A3E"), *mesa(0, 0, 2.6, 1.2, .3, "#8A5A38"), *caixa(0, 0, 1.0, .33, GIRA), CARTAZ("+78 DIAS", 1.45, 1.6, .1, 1.1, .36, 150, fromMs=k(26.6)), lz(0, 0, 1.9, 1.8, 6, 4, "#FFE2A8")], bx(6.8, 4, SALAO), SALA, **R, **F31)
seq(c, ("data", 33.0, "r2", (.5, .45, 1.05), (.5, .42, 1.6)))
c.motion("conta", 39.2, P("Fluxo", .5, .5, 1.25, nos=[dict(id="a", x=140, y=200, texto="data", emMs=c.r(34.8), cor="#7FC8E8"), dict(id="b", x=440, y=200, texto="engrenagens", emMs=c.r(35.8), cor=OURO), dict(id="c", x=760, y=200, texto="céu", emMs=c.r(37.6), cor="#7FC8E8")], ligacoes=[["a", "b"], ["b", "c"]], largura=900, altura=400))
seq(c, ("luareal", 43.7, "lua1", (.5, .5, 1.0), (.5, .5, 1.25)), ("luameia", 46.9, "lua2", (.5, .5, 1.2), (.5, .5, 1.0)))
c.motion("pino", 57.8, P("PinoLua", .5, .54, 1.0, voltaMs=5200, tamanho=600))
seq(c, ("tras", 60.1, "r3", (.5, .45, 1.05), (.5, .42, 1.55)))
MARCAS = [2, 8, 14, 20, 26, 37, 43, 49, 61, 67, 73, 79, 90, 96, 102, 108, 114, 120, 126, 131, 137, 143, 149, 155, 161, 172, 178, 184, 190, 196, 202, 208, 214, 219]
c.motion("espiral", 68.9, P("EspiralMeses", .5, .52, 1.0, ate=valor((900, 0), (8600, 222)), marcas=MARCAS, tamanho=600, todasMs=c.r(67.2)))
seq(c, ("eclipse", 70.9, "ecl1", (.5, .5, 1.6), (.5, .5, 1.2)), ("lunar", 76.6, "ecl2", (.5, .5, 1.02), (.5, .5, 1.3)), ("caixa2", 79.8, "r8", (.5, .5, 1.5), (.5, .45, 1.05)))
c.maq("futuro", 87.3, [-2.0, 1.4, 6.0], [.2, 1.3, 4.9], [0, 1.25, 0], [*caixa(0, .3, .95, .02, [(79.8, 0), (87.3, 14)]), host("explorador", [1.7, .02, .4], (0, "segurando"), scale=1.1, lit=.5, rotationY=-.4), *[bola(.02 + .02 * (i % 3), [round(-3.4 + (i * .61) % 6.8, 2), round(1.0 + (i * .37) % 1.9, 2), -1.9], "#F4F0E4", glow=1.6) for i in range(34)], bola(.42, [-1.9, 2.3, -1.2], "#FFD27A", glow=2.2, moves=mv((79.8, -3.2, 1.2, -1.2), (87.3, -.9, 2.75, -1.2))), bola(.26, [1.6, 2.5, -1.2], "#E6ECF4", glow=.7, moves=mv((79.8, -.6, 2.9, -1.1), (87.3, 2.5, 1.7, -1.1)))], bx(7.6, 4.8, "#2A3550"), dict(NOITE, ambient=.9), **R, **F31)
c.tx = [T(3.7, 5.0, "A manivela", size=54), T(10.4, 13.2, "Zodíaco", size=50), T(15.8, 17.2, "A Lua", size=54), T(28.6, 32.6, "Passado ou futuro", size=50), T(41.2, 43.4, "Nem sempre igual", size=50), T(43.9, 46.6, "Acelera e atrasa", size=50, color="secondary"), T(48.9, 52.6, "O truque do pino", size=48, position="top"), T(54.1, 57.2, "Corre... e freia", size=48, color="secondary", position="top"), T(58.1, 59.9, "Atrás da caixa", size=50), T(69.1, 70.7, "Com hora marcada", size=50), T(74.3, 76.4, "18 anos", size=60, color="secondary"), T(82.2, 84.9, "Para ver o futuro", size=50)]
c.so += [S("clique", 5.2), S("motor", 5.4, durationMs=3800), S("toque", 13.9), S("toque", 15.7), S("toque", 18.4), S("clique", 24.6), S("impacto", 26.6, volume=.6), S("toque", 34.8), S("clique", 35.8), S("toque", 37.6), S("impacto", 47.1, volume=.6), S("passagem", 57.9), S("subida", 61.0, durationMs=5000), S("impacto", 67.2), S("toque", 74.3), S("impacto", 82.1, volume=.8)]
c.layers["pay"] = [dict(layer=2, atMs=k(83.8))]
c.salva()

# 6 ================================================================ a Olimpíada
c = Cap(6, 61.1, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("painel", 5.0, "a16", (.5, .3, 1.0), (.6, .25, 1.6)))
c.motion("jogos", 17.4, P("MostradorSetores", .5, .53, 1.0, tamanho=560, setores=[dict(texto="Olímpia", emMs=c.r(16.1), apagado=True), dict(texto="Nemeia", emMs=c.r(8.4)), dict(texto="Pítia", emMs=c.r(12.8)), dict(texto="Ístmia", emMs=c.r(10.7))]))
seq(c, ("estrelas", 19.3, "dend", (.5, .5, 1.3), (.5, .5, 1.0)), ("campeonato", 23.5, "corr", (.6, .2, 1.4), (.4, .22, 1.2)), ("estadio", 26.2, "moli", *A1), ("olimpia", 28.6, "palae", *A4))
c.maq("nasa", 33.0, [-1.7, 1.6, 5.4], [.2, 1.4, 4.2], [0, 1.1, 0], [parede("#26405E"), *mesa(-.3, .1, 3.0, .9, .6, "#8E9AA6"), bloco([2.3, 1.4, .14], [-.4, 1.42, -.1], "#1A2230"), bloco([2.1, 1.2, .04], [-.4, 1.42, 0], "#0E3A22", glow=.3), CARTAZ("BRASILEIRÃO", -.4, 1.84, .05, 1.7, .34, 150, "#2E8E4E"), *[p for i in range(4) for p in (bloco([.26, .15, .03], [-1.2, 1.52 - i * .2, .04], ("#D3342B", "#F4F0E4", "#2E8E4E", "#2B5DB8")[i], glow=.3), bloco([1.1 - i * .17, .11, .03], [-.42 - i * .085, 1.52 - i * .2, .04], "#F2C230", glow=.4))], host("cientista", [1.75, .02, .3], (0, "parado"), (30.6, "em_panico"), scale=1.1, lit=.5, rotationY=-.5), bloco([.1, 1.6, .1], [-2.8, .8, -.8], "#F4F0E4"), cil(.02, .3, .16, [-2.8, 1.75, -.8], "#D3342B")], bx(6.8, 4, "#4A5262"), FRIO, **R, **F31)
seq(c, ("grego", 36.6, "museu", *A3))
CID = [(-2.1, "MARÇO", "#D3342B"), (0, "AGOSTO", "#2E6E8E"), (2.1, "MAIO", "#3FA35B")]
c.maq("cidades", 43.3, [-1.6, 1.8, 7.6], [.2, 1.6, 6.7], [0, .95, 0], [*[p for x, m, cor in CID for p in [bloco([1.5, .12, .9], [x, .08, -.3], "#E6E0D2"), *[cil(.07, .95, .07, [x + d, .6, .0], "#F1EBDD") for d in (-.55, -.18, .18, .55)], bloco([1.0, .8, .4], [x, .5, -.5], "#D8CDB6"), bloco([1.5, .14, .95], [x, 1.14, -.3], "#E6E0D2"), bloco([.85, .16, .8], [x, 1.28, -.3], "#C9583C"), CARTAZ(m, x, 1.72, .1, 1.3, .4, 150, cor, fromMs=k(36.9 + CID.index((x, m, cor)) * .5)), *civil(x + .1, .75, cor, .95, CID.index((x, m, cor)))]]], bx(7.6, 4.6, "#A8B07A"), DIA, **R, **F31)
seq(c, ("relogio", 45.2, "oli3", *A1), ("pequeno", 48.7, "r7", (.55, .3, 1.1), (.6, .28, 1.9)))
c.globo("dodona", 51.9, gc((48.7, 22, 38.5, .5, 0), (52, 20.8, 39.4, .32, 0)), (20, 15), pins=[pin(DOD, "Dodona", 49.0)])
seq(c, ("teatro", 55.9, "dod1", *A3))
c.maq("dono", 58.4, [-1.3, 1.6, 5.4], [.2, 1.45, 4.8], [0, 1.08, 0], [parede("#4A3A30"), *mesa(.2, .4, 1.8, .8, .56, "#8A5A38"), *caixa(.5, .35, .5, .58), *civil(-.5, -.1, "#26222A", 2.0, 2), CARTAZ("?", -.5, 1.86, -.1, .5, .5, 260), lz(0, .8, 1.5, 1.5, 6, 3, "#FFC98A"), *anfora(2.1, -.5, 1.9)], bx(6.4, 4, SALAO), dict(SALA, ambient=.35), **R, **F31)
seq(c, ("nome", 61.1, "r15", (.5, .5, 1.9), (.5, .5, 1.05)))
c.tx = [T(.7, 3.6, "2008", size=60), T(19.6, 21.1, "Campeonatos", size=54), T(21.5, 23.3, "4 anos", size=58), T(26.4, 28.4, "Jogos Olímpicos", size=54, color="secondary"), T(33.9, 36.3, "Fazia sentido", size=52), T(45.4, 47.0, "Um deles era pequeno", size=46), T(52.2, 55.4, "A festa do interior", size=48), T(58.8, 60.9, "Quase um nome", size=50)]
c.so += [S("toque", 8.4), S("toque", 10.7), S("toque", 12.8), S("impacto", 16.1), S("impacto", 26.4, volume=.8), S("toque", 30.6), S("clique", 36.9), S("clique", 37.4), S("clique", 37.9), S("toque", 49.0), S("impacto", 56.8, volume=.7)]
c.layers["pay"] = [dict(layer=3, atMs=k(26.5))]
c.salva()

# 7 ================================================================ e se travasse
c = Cap(7, 52.5, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("quem", 3.3, "a3", *A1), ("cicero", 5.6, "cic", (.5, .4, 1.0), (.5, .36, 1.06)), ("arquimedes", 7.7, "arq", (.5, .4, 1.0), (.5, .35, 1.25)))
c.globo("roma", 11.3, gc((7.7, 18, 39.5, .6, 0), (11.4, 14.5, 41, .42, 0)), (20, 15), pins=[pin(ROM, "Roma", 8.2), pin(ANT, "Anticítera", 9.8)])
seq(c, ("incomoda", 16.9, "r19", (.5, .45, 1.05), (.5, .42, 1.55)))
c.maq("engenheiros", 22.5, [-1.7, 1.7, 5.6], [.3, 1.5, 4.5], [0, .95, 0], [parede("#3E5A72"), *pc(-1.2, .3, 0, 1.15, 17.0, "#F2C777"), *pc(1.2, .3, 0, 1.15, 17.3, "#F2C777"), *civil(-1.2, -.5, "#75AADB", 1.75, 1), *civil(1.2, -.5, "#F4F0E4", 1.75, 3), *[p for x in (-1.2, 1.2) for p in roda3(.13, [x, .92, .53], BRZ, 6, [(17.0, 0), (22.6, 9)])], bloco([1.2, .24, .04], [0, 2.2, -1.42], "#75AADB"), bloco([1.2, .24, .05], [0, 1.96, -1.42], "#F4F0E4"), bola(.07, [0, 1.96, -1.38], "#F2C230"), bloco([1.2, .24, .04], [0, 1.72, -1.42], "#75AADB")], bx(6.8, 4, "#5A6270"), FRIO, **R, **F31)
c.motion("trava", 26.7, P("Engrenagens", rodas=GEAR(0, 40, 80, 40, 100, 120), voltaMs=5000, travaMs=c.r(23.9)))
c.maq("impressora", 30.7, [-1.4, 1.6, 4.9], [.2, 1.35, 3.8], [0, 1.0, 0], [parede("#5A5F6E"), *mesa(-.2, .1, 2.2, .9, .58, "#8A929E"), bloco([1.4, .55, .8], [-.2, .9, .1], "#E6E2D8"), bloco([1.2, .1, .7], [-.2, 1.22, .05], "#8E9AA6"), bloco([.9, .06, .2], [-.2, .84, .52], "#26282E"), *[bloco([.75, .03, .2 + .05 * i], [-.2 + .05 * (i % 2), .82 + i * .05, .58], "#FFFFFF", tilt=[dict(atMs=0, value=(-.2, .16, -.1)[i])]) for i in range(3)], bola(.05, [.38, 1.05, .52], "#FF3B30", glow=3), host("padrao", [1.7, .02, .2], (0, "em_panico"), scale=1.1, lit=.5, rotationY=-.4), CARTAZ("EMPERROU", -.2, 1.62, .1, 1.5, .4, 160)], bx(6.4, 4, "#4A5262"), FRIO, **R, **F31)
seq(c, ("aviso", 33.6, "r20", (.5, .45, 1.6), (.5, .5, 1.05)), ("podre", 36.9, "a1", (.3, .6, 1.2), (.5, .5, 1.7)))
c.maq("agua", 40.5, [1.7, 1.2, 4.6], [-.1, 1.0, 3.5], [0, .7, 0], [*fundo_mar(), *pedra(0, .02, .3, 1.5), *anfora(-1.3, .5, 1.3, deita=1.2), *anfora(1.4, .1, 1.4, deita=-1.1)], bx(7.4, 5, AREIA), MAR, **R, **F31)
seq(c, ("certa", 44.1, "r1", (.5, .5, 1.02), (.5, .45, 1.45)), ("ceu", 48.4, "r14", (.5, .3, 1.7), (.5, .5, 1.05)), ("mao", 52.5, "r21", (.3, .55, 1.6), (.35, .5, 1.1)))
c.tx = [T(1.8, 3.1, "Sem assinatura", size=50), T(3.7, 5.4, "Cícero", size=52), T(5.9, 7.5, "Arquimedes", size=52), T(12.2, 14.6, "2025", size=60), T(15.1, 16.7, "Funcionava?", size=54, color="secondary"), T(24.1, 26.5, "Travou em 4 meses", size=50, color="secondary", position="top"), T(33.9, 36.6, "2 mil anos de sal", size=48), T(42.4, 44.0, "A ideia: certa", size=52), T(48.8, 51.6, "Mão humana", size=52)]
c.so += [S("toque", 3.6), S("impacto", 15.1, volume=.7), S("clique", 17.0), S("clique", 17.3), S("motor", 22.8, durationMs=1100), S("impacto", 23.9), S("carimbo", 26.9), S("toque", 42.3), S("impacto", 48.5, volume=.6)]
c.salva()

# 8 ================================================================ a sorte do naufrágio
c = Cap(8, 64.8, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("sozinha", 5.9, "a2", (.5, .5, 1.02), (.5, .45, 1.45)))
c.maq("outras", 12.7, [-2.2, 1.6, 6.4], [.3, 1.4, 5.2], [0, 1.0, 0], [parede("#5E4A3E", 7.4), *[p for i, x in enumerate((-2.5, -1.25, 0, 1.25, 2.5)) for p in caixa(x, 0, .8, .02, **({} if i == 2 else dict(untilMs=k(9.4 + (0, .5, 0, 1.0, 1.5)[i]))))]], bx(7.6, 4, SALAO), SALA, **R, **F31)
seq(c, ("metal", 15.9, "metal", (.5, .5, 1.3), (.5, .55, 1.0)))
VIRA = [(18.3, 19.2, cil(.3, .08, .3, [1.7, 1.0, .5], "#F2C230", tilt=[dict(atMs=0, value=P2)], rotationY=P2)), (19.3, 20.1, cil(.36, .4, .26, [1.7, .95, .5], BRZ)), (20.2, 24.7, bloco([.14, 1.2, .05], [1.7, 1.25, .5], "#D9C08A"))]
c.maq("forno", 24.7, [-1.8, 1.7, 5.8], [.2, 1.45, 4.6], [.1, 1.0, 0], [parede("#3A2A22"), *forno(-.7, -.4, 1.05), *[dict(p, untilMs=k(18.0)) for p in anda(caixa(-.7, 1.2, .55, .25), (15.9, 0, 0, .3), (16.6, 0, 0, .3), (18.0, 0, 0, -1.0))], *[dict(p, fromMs=k(21.7 + i * .8), untilMs=k(22.5 + i * .8)) for i in range(3) for p in anda(caixa(-.7, 1.2, .5, .25), (21.7 + i * .8, 0, 0, .3), (22.4 + i * .8, 0, 0, -1.0))], *[dict(p, fromMs=k(a), untilMs=k(b)) for a, b, p in [*VIRA, (20.2, 24.7, bloco([.5, .09, .1], [1.7, .72, .5], BRZ2))]], *mesa(1.7, .5, 1.0, .7, .56, "#5A3A28"), *civil(2.7, .1, "#8E3A24", 1.7, 1)], bx(6.8, 4, "#4A3A30"), FOGO, **R, **F31)
seq(c, ("estatuas", 28.3, "zeus", (.45, .14, 1.35), (.5, .14, 1.5)), ("riace", 33.3, "riace", (.5, .5, 1.02), (.45, .55, 1.4)))
c.maq("afunda", 42.4, [-1.8, 1.7, 6.8], [.3, 1.4, 5.4], [0, 1.0, 0], [*onda_mar(), *anda([*navio(0, .2, .05, 1.0), *caixa(.75, .45, .3, .62)], (33.3, -1.4, 0, 0), (36.4, -.2, 0, 0), (38.0, 0, -.25, 0), (42.4, .4, -2.4, 0)), *[bloco([.03, .5, .03], [round(-3 + i * .43, 2), round(1.2 + (i * .7) % 1.6, 2), .9], "#9FD0E8", tilt=[dict(atMs=0, value=-.3)]) for i in range(15)]], bx(7.4, 4.4, "#123F5C"), dict(NOITE, ambient=.8, background="#0A1420"), **R, **F31)
c.maq("escondeu", 46.8, [1.8, 1.7, 5.8], [-.1, 1.2, 4.3], [0, .85, 0], [*fundo_mar(), *costelas(0, -1.0), *caixa(0, .4, .75, .02), *anfora(-1.2, .8, 1.3, deita=1.2), *estatua(1.6, .3, 1.0, deita=-1.2), lz(0, 0, 1.8, 1.8, 7, 4, "#BFEFFA")], bx(7.4, 5, AREIA), MAR, **R, **F31)
seq(c, ("voltam", 50.2, "esp5", (.5, .5, 1.3), (.5, .4, 1.0)), ("falta", 55.9, "a9", (.35, .5, 1.05), (.6, .5, 1.3)))
c.maq("la", 64.8, [2.2, 1.7, 6.2], [-.2, .9, 3.6], [0, .45, 0], [*fundo_mar(), *costelas(0, -1.3), modelo("lp.rock_small", [-.9, .02, .5], .5), modelo("lp.rock_small", [1.0, .02, .3], .45, 1.0), *pedra(0, .0, .4, .8, roda=False), *anfora(1.8, .9, 1.2, deita=1.2), lz(0, .2, 1.4, 1.6, 6, 3, "#DFF6FC", fromMs=k(61.4))], bx(7.4, 5, AREIA), MAR, **R, **F31)
c.tx = [T(2.8, 5.6, "Não foi a primeira", size=50), T(11.3, 12.5, "Cadê?", size=58, color="secondary"), T(13.1, 15.6, "Bronze valia dinheiro", size=48), T(28.6, 30.9, "Salvo pelo mar", size=52), T(36.4, 37.8, "Foi esse dia", size=52, color="secondary"), T(43.9, 46.6, "Escondida do fogo", size=50), T(50.5, 52.5, "Falta metade", size=52)]
c.so += [S("clique", 9.4), S("clique", 9.9), S("clique", 10.4), S("clique", 10.9), S("impacto", 17.8), S("toque", 18.4), S("toque", 19.3), S("impacto", 20.2, volume=.7), S("vento", 33.4, durationMs=5000), S("impacto", 38.1), S("impacto", 43.9, volume=.7), S("toque", 61.6)]
c.salva()
print("ok")
