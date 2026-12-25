#!/usr/bin/env python3
"""Monta os storyboards de cofre-sementes-c01..c08 (python3 episodes/cofre-sementes/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
SVA, OSLO, ALE, TER, MAR, BSB, LEN = [15.5, 78.24], [10.7, 59.9], [36.9, 36.0], [35.98, 33.8], [-6.8, 34.0], [-47.9, -15.8], [30.3, 59.9]
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.48, e=1.15, **z): return P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def seq(c, *itens):
    """fotos em sequência: (id, fim, imagem, de, até)"""
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
BN, BC, BT = bx(7.4, 4.4, NEVE), bx(6.8, 4.2, "#6A727C"), bx(7.2, 4.4, "#6B4E3A")
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))
AZUL = "#2E7E8E"

# 1 ================================================================ gancho
c = Cap(1, 41.2, dict(lightAt=[23800, 27100, 31100, 35300]))
seq(c, ("porta", 3.6, "entrada", (.5, .5, 1.0), (.72, .45, 1.35)), ("urso", 6.5, "urso", (.5, .5, 1.05), (.35, .45, 1.5)), ("tunel", 9.8, "tunel", (.5, .5, 1.0), (.45, .5, 1.5)), ("tesouro", 14.3, "dentro", *A1))
c.maq("ouro", 17.2, [-1.6, 1.9, 4.8], [.3, 1.5, 3.6], [0, .7, 0], [*estante(-1.1), *mesa(0, .4, 2.2, .9, .5, "#6A727C"), *[bloco([.36, .14, .2], [-.6 + (i % 3) * .4, .6 + (i // 3) * .15, .4], OURO, glow=.4, untilMs=k(15.8)) for i in range(5)], *[p for i in range(4) for p in pacote(-.75 + i * .5, .53, .4, .9, fromMs=k(15.8))]], BC, CAMARA, **R, **F31)
seq(c, ("nome", 19.7, "vault3", (.7, .7, 1.05), (.85, .75, 1.5)))
c.motion("quantas", 23.7, P("Contador", .5, .48, 1.35, valor=1400000, rotulo="amostras de sementes", durMs=2600))
seq(c, ("q_polo", 27.0, "cidade2", *A1), ("q_fome", 31.0, "agua", *A3), ("q_quem", 34.3, "dentro2", (.5, .35, 1.0), (.5, .3, 1.4)))
c.maq("susto", 41.2, [2.2, 1.7, 6.2], [-.5, 1.4, 4.9], [.3, 1.05, 0], [*montanha(), *cofre(-.3, 0, 1.0), *neve(), *[bloco([.5 + i * .16, .03, .12], [-1.0 - i * .3, .06, .3 + i * .14], "#4FA8E0", glow=.4, fromMs=k(38.2 + i * .3)) for i in range(5)]], BN, POLAR, **R, **F31)
c.tx = [T(.5, 3.2, "Svalbard, Ártico", size=52), T(7.4, 9.6, "130 metros de rocha", size=50), T(16.1, 17.1, "Comida", size=56), T(24.2, 26.8, "Por que aqui?", size=54), T(27.6, 30.8, "Cercados de arroz", size=52), T(31.4, 34.1, "Quem mandou abrir?", size=52), T(38.2, 40.9, "8 anos depois...", size=54)]
c.so += [S("vento", .1, durationMs=6200), S("passagem", 6.6), S("subida", 9.9), S("carimbo", 15.9), S("impacto", 17.3), S("toque", 23.9), S("toque", 27.2), S("toque", 31.2), S("impacto", 35.4)]
c.salva()

# 2 ================================================================ Svalbard
c = Cap(2, 48.2, dict(already=4))
c.globo("desce", 7.0, gc((-1.9, 10, 45, 1.9, .05), (7.2, 16, 77, .55, .2)), (15, 30), clouds=lv((0, .3)), exposure=1.25)
seq(c, ("cidade", 9.7, "cidade", *A1), ("gente", 12.5, "cidade4", *A3), ("escuro", 15.4, "crianca", (.5, .5, 1.0), (.4, .55, 1.3)), ("placa", 18.1, "placaurso", (.5, .5, 1.0), (.75, .3, 1.7)))
c.maq("urso", 23.4, [-1.7, 1.6, 5.4], [.4, 1.4, 4.3], [0, .75, 0], [*montanha(), *neve(), *urso(1.6, .1, 1.3, .02, (18.0, 1.2, 0, 0), (21.0, -.5, 0, 0)), host("explorador", [-1.35, .02, .3], (0, "parado"), (19.4, "em_panico"), scale=1.0, lit=.55)], BN, CLARO, **R, **F31)
seq(c, ("perfeito", 25.5, "topo", *A4), ("chao", 28.0, "sastrugi", *A1))
c.motion("altura", 35.3, P("CompararTamanho", .5, .5, 1, itens=[dict(nome="Cristo com pedestal", metros=38, forma="cristo", emMs=c.r(28.4), cor="#F2EFE8"), dict(nome="A entrada do cofre", metros=130, forma="bloco", emMs=c.r(29.6), cor="#7FE3F2")]))
seq(c, ("mina", 39.4, "carvao", *A3), ("caixa84", 44.5, "caixa84", (.5, .5, 1.0), (.55, .5, 1.4)))
c.maq("garagem", 48.2, [1.6, 1.6, 5.0], [-.2, 1.4, 4.0], [0, .8, 0], [parede("#5A4A3C"), *[bloco([.16, 2.3, .16], [x, 1.15, -.9], "#7A5236") for x in (-1.6, 1.6)], bloco([3.5, .18, .18], [0, 2.25, -.9], "#7A5236"), *monte(-1.9, -.2, .5, "#2A2A2E"), *monte(1.9, .0, .42, "#2A2A2E"), *caixa(-.4, .02, .3, 1.3, "#A8763E"), *caixa(.4, .02, .1, 1.3, "#B5844A"), *cientista(1.1, -.2, 1.55), lz(0, 0, 1.9, .3, 7, 3.4, "#FFC070"), CARTAZ("COFRE 1.0", 0, 1.45, -1.4, 1.7, .4, 150, AZUL)], bx(6.8, 4.2, "#3E342C"), QUENTE, **R, **F31)
c.tx = [T(2.8, 5.2, "Noruega", size=54), T(7.4, 9.4, "Longyearbyen", size=52), T(10.2, 12.3, "2.500 pessoas", size=52), T(13.4, 15.2, "Meses sem sol", size=52), T(23.8, 25.3, "Perfeito", size=56, color="secondary"), T(26.0, 27.8, "Sempre congelado", size=52), T(37.0, 39.2, "1984", size=56), T(40.2, 42.6, "Tubos de vidro", size=50)]
c.so += [S("vento", 0, durationMs=6800, volume=.6), S("passagem", 7.0), S("vento", 12.7, durationMs=2600), S("toque", 15.7), S("impacto", 19.4), S("toque", 29.6), S("clique", 39.5), S("toque", 44.7)]
pay(c, (1, 23.6)); c.salva()

# 3 ================================================================ por dentro
c = Cap(3, 67.5, dict(already=4, alreadyPaid=[1]))
seq(c, ("abre", 3.1, "gelo", *A1), ("entra", 6.0, "vault9", (.5, .5, 1.1), (.68, .6, 1.8)), ("desce", 10.1, "tunel2", (.5, .5, 1.0), (.42, .42, 1.8)), ("caixas", 14.3, "caixas", (.5, .4, 1.0), (.5, .45, 1.3)), ("sacos", 17.5, "sacos", (.5, .45, 1.0), (.5, .45, 1.4)))
c.maq("grao", 20.8, [-1.4, 1.7, 4.2], [.3, 1.35, 3.1], [0, .7, 0], [*estante(-1.2), *mesa(0, .4, 2.4, .9, .5, "#6A727C"), *pacote(-.5, .53, .4, 1.4), *[bola(.04, [round(.15 + (i % 8) * .1, 2), .55 + (i // 24) * .05, round(.18 + (i // 8 % 3) * .14, 2)], ("#D9A05A", "#E2C27A", "#B5763A")[i % 3], fromMs=k(18.6 + i * .04)) for i in range(48)], CARTAZ("500", .55, 1.0, -.3, 1.0, .42, 170, AZUL, fromMs=k(18.8))], BC, CAMARA, **R, **F31)
c.motion("frio", 26.5, P("Chave", .5, .5, 1.6, trocas=[c.r(23.6)], ligada=False, cor="#7FE3F2"))
c.maq("semluz", 33.5, [1.9, 1.9, 5.4], [-.3, 1.5, 4.2], [0, .95, 0], [*estante(-.9), *[bloco([1.2, .06, .3], [x, 2.55, -.2], "#F4FAFF", glow=2.4, untilMs=k(27.6)) for x in (-1.6, 1.6)], lz(0, 0, 2.3, .8, 7, 5, "#DDEEFF", untilMs=k(27.6)), host("padrao", [1.25, .02, .3], (0, "parado"), (27.6, "em_panico"), (30.4, "apontando"), scale=.95, lit=.5, flip=True), CARTAZ("ROCHA: -3 °C", -.7, 1.5, .2, 1.9, .4, 150, AZUL, fromMs=k(30.5))], BC, CAMARA, **R, **F31)
c.motion("duzentos", 39.7, P("LinhaDoTempo", .5, .5, 1, paradas=[dict(ano=2026, titulo="Acaba a luz", emMs=c.r(33.9)), dict(ano=2226, titulo="Chega a zero", emMs=c.r(37.2))], pxPorAno=9, passo=50, cor="#7FE3F2"))
seq(c, ("estranho", 42.3, "tunel", (.45, .5, 1.5), (.5, .5, 1.05)))
c.maq("cadeira", 48.6, [-1.7, 1.6, 5.0], [.3, 1.3, 3.8], [0, .75, 0], [*estante(-1.1), bloco([.7, .08, .7], [0, .5, .3], "#8A5A34"), bloco([.7, .8, .08], [0, .9, -.02], "#8A5A34"), *[cil(.04, .5, .04, [a, .25, .3 + b], "#5F3D22") for a in (-.28, .28) for b in (-.28, .28)], CARTAZ("GUARDA DO APOCALIPSE", 0, 1.55, .05, 2.6, .36, 140), *risco(0, .85, .5, 1.1, fromMs=k(46.8)), lz(0, 0, 2.2, 1.2, 7, 3.4, "#FFE3B0")], BC, CAMARA, **R, **F31)
seq(c, ("equipe", 51.1, "guarda", *A1), ("guardam", 54.5, "dentro", (.7, .5, 1.5), (.3, .5, 1.15)), ("trancada", 58.2, "vault12", *A4), ("vazio", 60.5, "tunel2", (.42, .42, 1.7), (.5, .5, 1.05)))
c.maq("loja", 67.5, [1.9, 1.7, 5.4], [-.3, 1.4, 4.3], [0, .85, 0], [parede("#E2B65A"), bloco([3.2, .8, .7], [-.3, .42, -.4], "#4E9A62"), bloco([3.4, .06, .8], [-.3, .85, -.4], "#F2EFE8"), *[p for i in range(6) for p in pacote(-1.6 + i * .5, .88, -.4, .72)], *civil(-.3, -1.0, "#D3342B", 1.75, 1), host("padrao", [1.45, .02, .1], (0, "parado"), (64.8, "apontando"), scale=1.0, lit=.55, flip=True), CARTAZ("SEMENTES: R$ 3,99", -.4, 1.62, -1.4, 2.7, .42, 150)], bx(6.8, 4.2, "#8E9A84"), DIA, **R, **F31)
c.tx = [T(.4, 2.6, "2008", size=56), T(8.4, 9.9, "3 câmaras", size=54), T(10.8, 14.0, "Caixas comuns", size=52), T(21.2, 23.4, "18 °C negativos", size=54), T(24.2, 26.3, "Igual ao seu freezer", size=52, color="secondary"), T(34.0, 36.0, "Sem energia nenhuma", size=48), T(42.6, 44.0, "Ninguém mora lá", size=52), T(48.9, 50.9, "3 vezes por ano", size=52), T(58.4, 60.2, "Vazio", size=56)]
c.so += [S("passagem", 3.1), S("clique", 3.4), S("subida", 6.1), S("toque", 11.5), S("toque", 18.8), S("clique", 23.6), S("impacto", 27.6), S("toque", 30.5), S("toque", 37.2), S("carimbo", 46.8), S("clique", 51.2), S("impacto", 55.9), S("toque", 64.9)]
c.salva()

# 4 ================================================================ a batata
c = Cap(4, 58.7, dict(already=4, alreadyPaid=[1]))
c.foto("irlanda", 4.6, "familia", (.5, .5, 1.0), (.55, .5, 1.35), **V)
c.maq("prato", 11.1, [-1.5, 2.0, 4.6], [.3, 1.6, 3.4], [0, .6, 0], [parede("#5E6E54"), *mesa(0, .2, 2.6, 1.1, .56), *[p for x in (-.7, .7) for p in (cil(.36, .04, .3, [x, .6, .25], "#F2EFE8"), *[bola(.12, [x + a, .7, .25 + b], "#C9A25A") for a, b in ((-.12, 0), (.12, .02), (0, .14))])], CARTAZ("ALMOÇO", -.7, 1.2, .1, 1.0, .32, 140, "#2E7A4A"), CARTAZ("JANTAR", .7, 1.2, .1, 1.0, .32, 140, "#2E7A4A", fromMs=k(6.6))], bx(6.8, 4.2, "#4A3A2C"), QUENTE, **R, **F31)
seq(c, ("doenca", 13.1, "folha", (.5, .5, 1.0), (.55, .5, 1.5)), ("podre", 16.3, "batata", (.5, .5, 1.0), (.45, .5, 1.45)))
c.maq("iguais", 20.7, [1.7, 2.3, 5.2], [-.3, 1.9, 4.2], [0, .4, 0], [*horta(3, 7, e=1.0), *[bola(.16, [-2.1 + i * .7, .62, -.7 + j * .6], "#2A1E1A", fromMs=k(18.3 + i * .28 + j * .1)) for j in range(3) for i in range(7)]], BT, CLARO, **R, **F31)
c.motion("senha", 23.7, P("Terminal", .5, .48, 1.25, titulo="cidade", largura=700, altura=300, corpo=30, linhas=[dict(texto="$ casa 1: 1234", emMs=200), dict(texto="$ casa 2: 1234", emMs=900), dict(texto="$ casa 3: 1234", emMs=1500), dict(texto="✕ todas abertas", emMs=2100)]))
c.motion("milhao", 26.5, FI(c, "bridget", 380, 480, "Bridget O'Donnell e os filhos, 1849", x=.33, y=.46, e=1.0), FI(c, "skib", 380, 480, "Skibbereen, 1847", x=.67, y=.46, e=1.0))
seq(c, ("embora", 29.1, "emigra", (.5, .35, 1.0), (.5, .3, 1.3)), ("hoje", 33.0, "colheita", *A1), ("parente", 37.4, "milharal", (.5, .5, 1.3), (.5, .55, 1.0)), ("fungo", 39.8, "fungo", *A4), ("varia", 42.0, "milhos", *A1), ("feios", 45.9, "feijoes", *A3))
c.maq("resiste", 49.7, [-1.7, 2.2, 5.2], [.3, 1.6, 3.8], [0, .5, 0], [*[p for j in range(3) for i in range(7) if (i, j) != (3, 1) for p in planta(-2.1 + i * .7, -.7 + j * .6, cor="#5A4A3A")], *planta(0, -.1, None, 1.5, "#4FC86A", "#F2C230"), lz(0, 0, 1.8, .6, 8, 2.4, "#FFE9A0", fromMs=k(46.1))], BT, dict(CLARO, background="#3E5A70"), **R, **F31)
seq(c, ("diferenca", 53.8, "gem", *A4), ("homem", 58.7, "vavilov", (.5, .2, 1.0), (.5, .18, 1.12)))
c.tx = [T(.4, 3.2, "Irlanda, 1845", size=54), T(8.8, 10.8, "Todas iguais", size=52), T(13.6, 16.0, "Podre por dentro", size=52), T(24.0, 26.2, "1 milhão de mortos", size=48), T(26.8, 28.9, "1 milhão partiu", size=50), T(31.6, 32.9, "EUA, 1970", size=54), T(33.4, 35.4, "Quase todo parente", size=50), T(46.4, 48.0, "Um resiste", size=54), T(50.0, 53.4, "O tesouro é a diferença", size=48, color="secondary")]
c.so += [S("toque", 4.8), S("toque", 6.7), S("impacto", 11.2), S("passagem", 13.1), S("clique", 21.2), S("clique", 22.0), S("impacto", 22.9), S("vento", 26.7, durationMs=2400), S("impacto", 37.6), S("subida", 44.5), S("toque", 46.1), S("impacto", 57.0)]
c.salva()

# 5 ================================================================ Vavilov
c = Cap(5, 74.4, dict(already=4, alreadyPaid=[1]))
c.motion("nome", 4.6, FI(c, "vavilov", 420, 560, "Nikolai Vavilov", x=.34, y=.46, e=1.0), FI(c, "selo", 340, 480, "Selo soviético de 1987", x=.67, y=.46, e=1.0, presa="alfinete"))
seq(c, ("roda", 7.7, "viagens", *A1), ("fome0", 9.8, "caderno", *A3), ("maior", 14.3, "milhovav", *A4))
c.maq("rival", 20.6, [1.7, 1.8, 5.2], [-.3, 1.5, 4.2], [0, .9, 0], [parede("#6E2A26"), *mesa(0, -.2, 2.2, .8, .7, "#5A3A24"), *civil(0, -.9, "#6B7050", 1.85, 3), *cientista(-1.5, .3, 1.7), *civil(1.3, .3, "#3E4A5E", 1.7, 3), CARTAZ("GENÉTICA", -1.4, 1.5, .1, 1.3, .34, 140, AZUL), CARTAZ("GENÉTICA? NÃO", 1.2, 1.5, .1, 1.6, .34, 140), *risco(-1.5, .75, .75, 1.2, fromMs=k(19.0))], bx(6.8, 4.2, "#4A3A34"), SALA, **R, **F31)
c.foto("prisao", 26.2, "prisao", (.5, .45, 1.0), (.68, .42, 1.35))
seq(c, ("cerco", 31.0, "antiaerea", *A1), ("dias", 34.8, "agua", *A4), ("faltou", 36.4, "fome", *A1), ("predio", 40.3, "isaac", (.5, .5, 1.0), (.4, .45, 1.4)))
c.motion("comida", 45.1, P("ListaRiscada", .5, .5, 1.35, itens=[dict(texto="Arroz", emMs=100), dict(texto="Milho", emMs=c.r(41.1)), dict(texto="Feijão", emMs=c.r(41.7)), dict(texto="Batata", emMs=c.r(42.3))], largura=520))
c.maq("dentro", 50.9, [-1.8, 1.8, 5.2], [.3, 1.5, 4.0], [0, .85, 0], [*estante(-1.1, cores=("#A8763E", "#B5844A", "#8E6234")), *cientista(-.9, .3, 1.7), *cientista(.1, .5, 1.65, 2), *cientista(1.0, .2, 1.7), lz(0, 0, 1.6, 1.2, 6, 3, "#FFB65A")], bx(6.8, 4.2, "#4A3A2C"), dict(QUENTE, ambient=.7), **R, **F31)
c.maq("ratos", 53.6, [1.5, 1.2, 4.4], [-.2, 1.0, 3.4], [0, .5, 0], [*estante(-1.1, cores=("#A8763E", "#B5844A", "#8E6234")), *[p for i in range(4) for p in mov([bola(.13, [2.2 + i * .5, .16, .3 + i * .16], "#4A4642"), bola(.08, [2.05 + i * .5, .17, .3 + i * .16], "#5A5650"), bola(.03, [2.03 + i * .5, .26, .36 + i * .16], "#C98A8A"), bloco([.26, .02, .02], [2.42 + i * .5, .12, .3 + i * .16], "#C98A8A")], 50.6, 53.2, -2.4 + i * .1)], *cientista(-1.1, .2, 1.65), cil(.025, 1.3, .025, [-.75, .75, .4], "#8A5A34")], bx(6.8, 4.2, "#4A3A2C"), dict(QUENTE, ambient=.7), **R, **F31)
seq(c, ("propria", 57.2, "bombas", *A3))
c.maq("arroz", 62.8, [-1.4, 1.6, 4.4], [.2, 1.3, 3.0], [0, .75, 0], [parede("#3A4450"), *mesa(0, .3, 2.6, 1.0, .56), *cientista(0, -.35, 1.75), *[bloco([.24, .14, .16], [round(-1.0 + (i % 9) * .25, 2), round(.66 + (i // 9) * .15, 2), .3], ("#E8DFC4", "#D9CDA8")[i % 2]) for i in range(27) if (i % 9) not in (4,) or i < 9], lz(0, .9, 1.5, .8, 6, 2.6, "#FFB65A"), CARTAZ("ARROZ", -.95, 1.2, .2, .9, .3, 140, AZUL)], bx(6.8, 4.2, "#3A302A"), dict(FRIO, ambient=.8), **R, **F31)
seq(c, ("sobrevive", 66.8, "sala", *A1))
c.foto("fim", 74.4, "prisao", (.68, .42, 1.3), (.7, .4, 1.7))
c.tx = [T(10.2, 13.8, "A maior do planeta", size=52), T(21.0, 23.8, "Preso em 1940", size=54), T(27.6, 30.6, "Leningrado, 1941", size=50), T(31.3, 33.1, "Quase 900 dias", size=52), T(36.8, 40.0, "Um prédio cheio", size=52), T(47.9, 49.3, "Não para comer", size=52), T(53.8, 55.2, "E da própria fome", size=50), T(61.3, 62.7, "Nem um pacote", size=52, color="secondary"), T(56.0, 57.1, "Vários morreram", size=48), T(63.1, 64.9, "A coleção sobreviveu", size=48), T(67.6, 71.6, "Morreu em 1943", size=52)]
c.so += [S("passagem", 4.6), S("toque", 11.8), S("carimbo", 19.0), S("impacto", 20.8), S("vento", 26.4, durationMs=4400), S("vento", 33.2, durationMs=3000), S("toque", 41.1), S("toque", 41.7), S("toque", 42.3), S("clique", 45.3), S("impacto", 61.3), S("impacto", 65.9)]
pay(c, (2, 61.3)); c.salva()

# 6 ================================================================ quem abriu
c = Cap(6, 86.5, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("serve", 3.3, "vault5", (.4, .5, 1.05), (.3, .45, 1.35)))
c.maq("meteoro", 9.3, [2.1, 1.7, 6.2], [-.4, 1.5, 5.0], [.2, 1.2, 0], [*montanha(), *cofre(-.3, 0, 1.0), *neve(), *meteoro(4.6, 9.2), host("jornalista", [-1.75, .02, .9], (0, "parado"), (5.2, "em_panico"), scale=.9, lit=.5)], BN, POLAR, **R, **F31)
c.motion("pedacos", 14.1, P("Balanca", .5, .5, 1.1, esquerda=txt("DE UMA VEZ", 26), direita=txt("AOS PEDAÇOS", 26), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(12.0), peso=.1), dict(atMs=c.r(12.8), peso=.75)]))
c.motion("perdidos", 22.2, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=115, lat=14, graus=60), dict(atMs=c.r(18.9), lon=112, lat=14, graus=62), dict(atMs=c.r(20.4), lon=56, lat=32, graus=52)], pinos=[dict(em=[121, 14.2], texto="Filipinas", emMs=c.r(14.4)), dict(em=[44.4, 33.3], texto="Iraque", emMs=c.r(19.4), lado="e"), dict(em=[69.2, 34.5], texto="Afeganistão", emMs=c.r(20.2))]))
seq(c, ("bancos", 25.7, "seedbank", *A1), ("copia", 28.6, "embrapa", (.5, .5, 1.0), (.5, .5, 1.5)))
c.maq("backup", 30.1, [-1.6, 1.8, 4.8], [.2, 1.5, 3.9], [0, .85, 0], [*estante(-1.1), *caixa(-.9, .02, .5, 1.6, "#3A4C66"), *mov(caixa(-.9, .02, .5, 1.6, "#3A4C66"), 28.7, 29.8, 1.8), CARTAZ("ORIGINAL", -.9, .95, .5, 1.1, .3, 130, AZUL), CARTAZ("CÓPIA", .9, .95, .5, 1.1, .3, 130, "#2E7A4A", fromMs=k(29.4))], BC, CAMARA, **R, **F31)
seq(c, ("dono", 34.9, "vault10", *A1))
c.maq("vizinho", 39.9, [1.8, 1.7, 5.2], [-.3, 1.4, 4.0], [0, .8, 0], [*estante(-1.1), *caixa(-1.1, .02, .4, 1.5, "#2E7A4A"), *caixa(0, .02, .4, 1.5, "#3A4C66"), *caixa(1.1, .02, .4, 1.5, "#7A2E2A"), CARTAZ("BRASIL", -1.1, .85, .4, .9, .28, 130, "#2E7A4A"), CARTAZ("SUÍÇA", 0, .85, .4, .9, .28, 130, "#C22A24"), CARTAZ("PERU", 1.1, .85, .4, .9, .28, 130, "#7A2E2A"), *risco(0, .3, .85, .7, fromMs=k(38.2)), host("padrao", [1.95, .02, -.3], (0, "parado"), (38.2, "em_panico"), scale=.9, lit=.5, flip=True)], BC, CAMARA, **R, **F31)
c.motion("pedido", 43.9, P("Carimbo", .5, .48, 1.5, texto="ABRIR", corpo=96, giro=-7))
seq(c, ("siria", 47.5, "aleppo3", *A1), ("aleppo", 51.3, "cidadela", *A3), ("trigo", 56.2, "trigofoto", *A4), ("guerra", 59.6, "aleppo4", *A1), ("antes", 63.5, "icarda5", (.45, .5, 1.05), (.35, .5, 1.5)))
c.maq("saem", 68.0, [-2.0, 1.6, 6.0], [.4, 1.4, 4.9], [-.1, .95, 0], [*montanha(), *cofre(.2, -.3, .95), *neve(), *[p for i in range(4) for p in mov(caixa(.1, .02, .6, 1.0, ("#2E3540", "#3A4C66")[i % 2]), 63.6 + i * .8, 66.4 + i * .8, -2.6 + i * .62)]], BN, POLAR, **R, **F31)
c.motion("rota", 70.9, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=16, lat=54, graus=95), dict(atMs=2600, lon=16, lat=48, graus=84)], rotas=[dict(de=SVA, ate=TER, curva=.15, emMs=300, durMs=1500, icone="aviao"), dict(de=SVA, ate=MAR, curva=-.12, emMs=600, durMs=1500, icone="aviao")], pinos=[dict(em=TER, texto="Líbano", emMs=1400), dict(em=MAR, texto="Marrocos", emMs=1800, lado="e")]))
seq(c, ("cresceram", 74.4, "terbol", *A1), ("voltaram", 76.9, "icarda", *A3), ("refaz", 81.0, "icarda2", (.5, .5, 1.0), (.4, .4, 1.3)), ("plano", 86.5, "entrada", (.65, .45, 1.4), (.5, .5, 1.0)))
c.tx = [T(.9, 3.1, "Para que serve?", size=54), T(7.9, 9.1, "Essa é a fama", size=52), T(15.4, 17.0, "Enchente", size=52), T(17.3, 18.9, "Incêndio", size=52), T(20.7, 22.0, "Guerra", size=52), T(22.6, 25.5, "1.700 bancos", size=54), T(33.0, 34.7, "Prédio da Noruega", size=50), T(41.2, 43.6, "Primeiro pedido, 2015", size=48), T(45.7, 47.3, "Guerra da Síria", size=54, color="secondary"), T(57.3, 59.4, "Sem acesso", size=54), T(60.4, 63.2, "Mas havia cópias", size=52), T(66.1, 67.9, "38 mil amostras", size=52), T(72.6, 74.2, "Sementes novas", size=52), T(81.4, 83.8, "Funcionou", size=56, color="secondary")]
c.so += [S("subida", 4.6), S("impacto", 9.0), S("toque", 14.5), S("impacto", 17.3), S("impacto", 20.8), S("clique", 28.8), S("carimbo", 38.2), S("carimbo", 40.2), S("impacto", 45.7), S("vento", 56.4, durationMs=3000), S("clique", 63.7), S("motor", 68.1, durationMs=2600, volume=.6), S("toque", 71.1), S("subida", 79.5), S("impacto", 81.4)]
pay(c, (3, 45.7)); c.salva()

# 7 ================================================================ a água
c = Cap(7, 63.9, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("outubro", 6.5, "vault7", *A1), ("choveu", 8.9, "noite", (.5, .5, 1.0), (.5, .55, 1.25)))
c.maq("derrete", 16.8, [2.3, 1.7, 6.2], [-.7, 1.2, 4.6], [-.1, .9, 0], [*montanha(cor="#A8B4A8"), *cofre(.1, -.2, 1.0), *neve(9, 4), *bolas_caindo(9.0, 16.6, 30, 6.6, cor=("#9CCBEA", "#7FC4E0", "#B9DDF0"), r0=.03, r1=.055), *[bloco([1.0, .03, .3], [-2.6 + i * .5, .07 + i * .004, .3 - i * .06], "#4FA8E0", glow=.5, fromMs=k(11.8 + i * .8)) for i in range(6)]], bx(7.4, 4.4, "#6B7A78"), dict(POLAR, ambient=.85), **R, **F31)
c.maq("tunel", 22.9, [-1.6, 2.1, 6.4], [.3, 1.7, 5.7], [0, .85, 0], [*[bloco([.16, 2.4, .2], [-3.0 + i * 1.5, 1.2, -1.35], "#39404A") for i in range(5)], *[bloco([.5, .07, .12], [-2.25 + i * 1.5, 2.1, -1.3], "#F4FAFF", glow=1.8) for i in range(4)], parede("#5A6068"), bloco([6.6, .06, 1.6], [0, .05, .1], "#3E454E"), *mov([bloco([2.4, .06, 1.4], [-4.0, .1, .1], "#4FA8E0", glow=.4, untilMs=k(19.2))], 16.9, 19.0, 2.0), bloco([2.4, .1, 1.4], [-2.0, .11, .1], "#DDF1F8", glow=.3, fromMs=k(19.2)), *caixa(2.0, .08, .2, 1.2), *caixa(2.0, .47, .2, 1.2, "#3A4C66"), CARTAZ("15 m", -1.7, 1.2, .5, .9, .36, 150, AZUL, fromMs=k(17.9)), CARTAZ("SECAS", 2.0, 1.3, .4, 1.0, .34, 140, "#2E7A4A", fromMs=k(21.0))], bx(7.2, 4.2, "#3A4048"), CAMARA, **R, **F31)
seq(c, ("nenhuma", 24.9, "florestais", *A1), ("recado", 27.0, "vault1", *A4))
c.motion("esquenta", 31.1, FI(c, "sastrugi", 520, 400, "Eternamente gelado?", x=.31, y=.46, e=1.0), dict(FI(c, "vault7", 520, 400, "Entrada do cofre, sem neve", x=.69, y=.46, e=1.0), fromMs=c.r(29.4)))
c.motion("obra", 38.9, P("Passos", .5, .5, 1.25, itens=[dict(texto="paredes à prova d'água", emMs=c.r(33.4)), dict(texto="valas do lado de fora", emMs=c.r(34.8)), dict(texto="máquinas longe do túnel", emMs=c.r(36.3))], cor="#7FE3F2"))
seq(c, ("segurou", 41.1, "entrada20", *A1), ("limite", 44.7, "vault4", (.5, .5, 1.0), (.5, .45, 1.4)), ("cacau", 48.1, "cacaufruta", *A3), ("manga", 50.1, "manga", *A4))
c.maq("morrem", 55.3, [1.6, 1.7, 4.8], [-.2, 1.4, 3.6], [0, .75, 0], [parede("#5A7E9A"), bloco([3.0, 2.2, .8], [0, 1.1, -.8], "#DDE6EE"), bloco([2.6, 1.8, .06], [0, 1.1, -.38], "#1B2C3A"), bloco([2.6, .05, .5], [0, .9, -.3], "#AFC4D6"), *[dict(bola(.24, [-.7 + i * .7, 1.16, -.15], cor), untilMs=k(51.5)) for i, cor in enumerate(("#A8522E", "#E8A32E", "#4E7A3A"))], *[bola(.24, [-.7 + i * .7, 1.16, -.15], "#5E6A72", fromMs=k(51.5)) for i in range(3)], *risco(0, 1.15, .2, 1.3, fromMs=k(51.6)), host("cientista", [1.6, .02, .3], (0, "parado"), (51.5, "em_panico"), scale=.95, lit=.5, flip=True)], bx(6.8, 4.2, "#8A98A4"), DIA, **R, **F31)
seq(c, ("viva", 57.7, "cacauplant", (.5, .4, 1.0), (.5, .35, 1.3)), ("pomar", 60.2, "cacau", *A1), ("chocolate", 63.9, "chocolate", *A4))
c.tx = [T(1.6, 3.7, "Outubro de 2016", size=52), T(7.8, 8.8, "Choveu", size=56), T(13.6, 16.5, "Água no cofre", size=54), T(23.3, 24.8, "Nenhuma molhou", size=52), T(27.4, 29.2, "Gelado para sempre", size=48), T(29.6, 31.0, "Estava esquentando", size=48, color="secondary"), T(39.2, 40.9, "Por enquanto", size=54), T(41.6, 44.5, "O outro limite", size=52), T(48.3, 49.9, "Manga e abacate", size=50), T(45.0, 47.3, "Não aguentam gelar", size=50), T(55.6, 57.6, "Pomares vivos", size=52), T(61.2, 63.5, "Chocolate: fora", size=52)]
c.so += [S("vento", 4.0, durationMs=4600), S("impacto", 13.6), S("passagem", 16.9), S("clique", 19.2), S("toque", 21.0), S("impacto", 29.5), S("toque", 33.4), S("toque", 34.8), S("toque", 36.3), S("carimbo", 51.6), S("impacto", 61.1)]
c.salva()

# 8 ================================================================ o dia seguinte
c = Cap(8, 59.6, dict(already=4, alreadyPaid=[1, 2, 3]))
c.globo("brasil", 3.8, gc((-1.9, -30, 5, 1.8, .05), (4, -50, -14, .9, .1)), (-50, 0), clouds=lv((0, .3)), exposure=1.3, countries=["Brazil"])
seq(c, ("embrapa", 7.0, "embrapa", (.5, .5, 1.4), (.5, .5, 1.02)), ("feijao", 8.3, "feijao", *A1), ("prato", 10.5, "prato", (.5, .5, 1.0), (.5, .55, 1.4)))
c.maq("heroi", 19.2, [-1.9, 1.7, 6.0], [.4, 1.4, 4.8], [0, .85, 0], [*montanha(), *neve(), *cofre(1.5, -.8, .8), *caixa(-.62, .55, .75, .8, "#A8763E"), host("explorador", [-.9, .02, .3], (0, "segurando"), (16.6, "parado"), scale=1.1, lit=.55), *risco(-.7, .9, 1.0, 1.4, fromMs=k(16.8)), CARTAZ("UMA CAIXA?", .55, 1.4, .3, 1.5, .36, 140, fromMs=k(17.2))], BN, CLARO, **R, **F31)
c.maq("planta", 25.8, [1.7, 2.3, 5.4], [-.3, 1.8, 4.3], [0, .5, 0], [*horta(1, 5, 19.5, .3), *horta(3, 7, 22.6, .12, cor="#4E9A62", grao="#F2C230"), *cientista(2.3, -1.2, 1.5), *pacote(-2.5, .02, .9, 1.3)], BT, CLARO, **R, **F31)
seq(c, ("comida", 28.0, "trigograo", *A4), ("recomeca", 30.3, "icarda3", *A1), ("ucrania", 34.3, "seedbank", (.6, .6, 1.5), (.4, .4, 1.15)), ("caixas", 37.2, "caixas", (.5, .55, 1.3), (.5, .4, 1.0)))
c.motion("mapa", 41.0, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=30, lat=50, graus=34), dict(atMs=3600, lon=26, lat=62, graus=66)], territorios=[dict(paises=["Ukraine"], emMs=200, durMs=900, cor="#F2C230", origem=[31, 49])], pinos=[dict(em=[36.2, 50], texto="Ucrânia", emMs=500), dict(em=SVA, texto="Cofre", emMs=2400)], rotas=[dict(de=[36.2, 50], ate=SVA, curva=.12, emMs=1200, durMs=1700, icone="aviao")]))
seq(c, ("combate", 47.0, "trigo", *A3), ("leningrado", 50.1, "agua", *A1), ("irpara", 51.8, "dentro", *A3), ("porta", 59.6, "topo", (.45, .55, 1.25), (.5, .5, 1.0)))
c.tx = [T(.4, 2.6, "E o Brasil?", size=54), T(4.2, 6.2, "Milho e arroz, 2012", size=50), T(7.1, 8.2, "E feijão", size=54), T(22.1, 23.4, "Plantar, esperar", size=50), T(24.2, 25.6, "E de novo", size=52), T(28.4, 30.1, "Recomeçar", size=56, color="secondary"), T(30.8, 33.6, "Outubro de 2026", size=50), T(34.6, 37.0, "773 amostras", size=54), T(14.0, 16.4, "Não vai ter herói", size=52), T(52.4, 55.0, "Não para o fim", size=52), T(43.5, 46.6, "Perto dos combates", size=48)]
c.so += [S("passagem", 3.8), S("toque", 4.4), S("toque", 7.2), S("vento", 10.8, durationMs=6000), S("carimbo", 16.8), S("subida", 22.0), S("toque", 28.4), S("motor", 38.4, durationMs=2400, volume=.6), S("impacto", 52.0), S("vento", 52.2, durationMs=6500, volume=.6)]
c.salva()
