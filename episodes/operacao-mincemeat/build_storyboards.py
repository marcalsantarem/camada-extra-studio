#!/usr/bin/env python3
"""Monta os storyboards de operacao-mincemeat-c01..c11 (python3 episodes/operacao-mincemeat/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
HUE, SIC, SAR, ATE, BER, MAD_, TUN = [-6.95, 37.2], [14.2, 37.5], [9.0, 40.1], [22.4, 38.2], [13.4, 52.5], [-3.7, 40.4], [10.2, 36.8]
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.46, e=1.0, em=None, **z):
    o = P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})); return dict(o, fromMs=em) if em else o
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
RT = [(.5, .22, 1.0), (.5, .19, 1.12)]; RT2 = [(.5, .2, 1.12), (.5, .23, 1.0)]
SEA = bx(8.2, 4.8, "#123A58"); MD, MD2 = bx(6.8, 4.2, "#4A3A34"), bx(6.8, 4.2, "#3E434C"); PR = bx(7.4, 4.4, "#C9A96E")
def cena(c, i, b, p, q, t, o, base, mood, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def praia(): return [bloco([8, .06, 2.0], [0, .04, 1.3], "#D9BE86"), bloco([8, .1, 2.8], [0, .05, -1.0], "#2A7FA0"), *[bloco([r, .03, .05], [x, .115, z], "#CFEAF4") for r, x, z in ((1.6, -2.0, .25), (1.8, .6, .3), (1.2, 2.7, .22), (.8, -1.0, -.6), (.7, 1.8, -.9))]]
def escritorio(cor="#5E4A3A"): return [parede(cor), *mesa(0, .2, 2.8, 1.1, .6, "#6B4830")]

# 1 ================================================================ gancho
c = Cap(1, 44.9, dict(lightAt=[29900, 32300, 35100, 38000]))
cena(c, "sobe", 5.0, [2.4, 1.5, 6.2], [-.4, 1.2, 5.0], [0, .5, 0], [*mar("#123A58"), *mov(submarino(0, -.35, 0, 1.15), .1, 3.0, 0, .75), bola(.3, [2.6, 2.9, -1.9], "#F4F0D8", glow=1.6)], SEA, MADRUGA)
seq(c, ("espanha", 6.7, "sat", (.5, .5, 1.0), (.35, .6, 1.5)))
cena(c, "tubo", 10.9, [-1.8, 1.8, 5.2], [.4, 1.5, 4.0], [0, .7, 0], [*mar("#123A58"), bloco([6.4, .3, 1.5], [0, .3, -.2], "#4A545E"), bloco([1.2, 1.5, .7], [-2.3, 1.1, -.5], "#3A434C"), *tubo(.2, .78, .1, 1.05, True), *militar(-1.0, -.35, 1.35, "#26324E", 3, .45), *militar(1.75, -.3, 1.35, "#26324E", 1, .45), lz(0, .8, 1.7, 1.0, 6, 3, "#FFD9A0")], SEA, MADRUGA)
seq(c, ("uniforme", 14.2, "major", (.3, .5, 1.05), (.45, .5, 1.3)))
cena(c, "bolso", 18.0, [-1.0, 2.2, 3.8], [.3, 1.8, 2.9], [0, .55, .1], [*escritorio("#2E4A5E"), *carta(-.7, .64, -.1, .8, 1.0, 5), CARTAZ("BANCO", -.7, 1.48, -.05, .6, .2, 110), bloco([.62, .78, .03], [.35, 1.03, -.1], "#F2EFE8"), *moca(.35, -.06, .62, 3, "#B0443A", .72), *coracao(.95, 1.25, .1, .9), lz(0, 0, 1.8, .8, 6, 3, "#FFD9A0")], MD, SALA)
cena(c, "pasta", 21.7, [1.3, 1.5, 4.2], [-.2, 1.2, 3.1], [0, .7, 0], [*escritorio("#3A2A2E"), *pasta(0, .63, .2, 1.0), *corrente(.24, 1.6, 1.5, 1.5, .25), CARTAZ("SECRETO", 0, .88, .38, .8, .24, 130, fromMs=k(19.4)), lz(0, 0, 2.0, 1.0, 7, 3, "#FFC98A")], MD, SALA)
c.foto("rosto", 26.3, "major", (.5, .5, 1.0), (.78, .45, 2.1), **V)
c.foto("tropas", 29.8, "muss", *RT, **V)
c.foto("q_major", 32.2, "dupla", (.5, .5, 1.05), (.6, .5, 1.5), **V)
cena(c, "q_carta", 35.0, [-1.2, 1.4, 3.8], [.2, 1.2, 2.9], [0, .75, 0], [*envelope(0, .25, 0, 1.2), *gotas_(0, .3, 32.3, 35.0), bloco([2.4, .06, 1.2], [0, .06, .1], "#4FA8E0", glow=.4)], MD2, FRIO)
c.foto("q_cilio", 37.5, "cilio", (.5, .5, 1.05), (.6, .4, 1.8), **V)
cena(c, "homem", 44.9, [2.0, 1.9, 5.4], [-.3, 1.5, 4.0], [0, .3, 0], [*mar("#174A6E"), *boia(0, .2, .2, 1.15, *balanca_mar(37.5, 45.2)), lz(0, 0, 2.2, 1.0, 9, 4, "#BFD8F4")], SEA, MADRUGA)
c.tx = [T(.5, 2.8, "Abril de 1943", size=54), T(5.3, 6.6, "Costa da Espanha", size=50), T(15.2, 17.7, "Noiva e dívida", size=52), T(24.0, 26.2, "Nunca existiu", size=56, color="secondary"), T(27.0, 29.6, "Hitler acreditou", size=52), T(30.0, 32.1, "Por que um major?", size=52), T(32.5, 34.8, "Molhada até Hitler", size=50), T(35.2, 37.3, "Um cílio?", size=56), T(41.4, 44.4, "50 anos sem nome", size=52)]
c.so += [S("vento", .1, durationMs=5000), S("motor", .3, durationMs=4200, volume=.5), S("clique", 7.0), S("impacto", 9.4), S("passagem", 14.2), S("carimbo", 19.4), S("impacto", 23.8), S("toque", 30.0), S("toque", 32.4), S("toque", 35.2), S("impacto", 38.1)]
c.salva()

# 2 ================================================================ a ilha óbvia
c = Cap(2, 55.0, dict(already=4))
seq(c, ("africa", 3.0, "husky5", *A1))
c.globo("ilha", 12.6, gc((3.0, 5, 28, .75, .2), (7.5, 9, 35, .42, .3), (12.4, 14.2, 37.5, .2, .3)), (15, 30), clouds=lv((0, .2)), exposure=1.25)
seq(c, ("planeja", 16.2, "casab", *A3), ("churchill", 20.8, "churchill", (.5, .3, 1.02), (.5, .24, 1.25)))
cena(c, "poquer", 24.7, [-1.6, 2.1, 5.0], [.3, 1.8, 4.0], [0, .85, 0], [parede("#2E4A3E"), *mesa(0, .3, 2.6, 1.2, .62, "#2E7A4A"), *militar(-1.7, -.1, 1.65, "#8A7A52"), *civil(1.7, -.1, "#5A5F6E", 1.65, 3), *[CARTAZ(t, x, 1.0, .5, .82, .5, 90, "#F2EFE8" if 0 else VM) for t, x in (("SICÍLIA", -.5), ("SICÍLIA", .45))], lz(0, 0, 2.2, .8, 8, 3, "#FFE3B0")], MD, SALA)
c.foto("medo", 26.9, "hitler", (.5, .3, 1.05), (.5, .26, 1.25), **V)
c.motion("balcas", 32.7, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=17, lat=42, graus=44), dict(atMs=5200, lon=20, lat=41, graus=30)], pinos=[dict(em=[20.5, 44.0], texto="Cobre", emMs=c.r(29.8)), dict(em=[18.0, 43.2], texto="Alumínio", emMs=c.r(30.8), lado="e"), dict(em=[25.6, 45.0], texto="Petróleo", emMs=c.r(31.5))]))
c.foto("usar", 38.0, "hitler2", (.5, .4, 1.0), (.5, .35, 1.3), **V)
cena(c, "falso", 44.1, [2.0, 2.0, 5.6], [-.4, 1.6, 4.4], [0, .7, 0], [*[p for j in range(3) for i in range(6) for p in (bloco([.42, .95, .03], [-1.75 + i * .7 + .18 * (j % 2), .52, -.9 + j * .7], ("#C9B07A", "#B79C66")[j % 2]), cil(.13, .03, .13, [-1.75 + i * .7 + .18 * (j % 2), 1.1, -.9 + j * .7], "#E2CFA0", tilt=[dict(atMs=0, value=P2)], rotationY=P2))], CARTAZ("12 DIVISÕES DE PAPEL", 0, 1.75, -1.3, 2.9, .4, 140, AZUL, fromMs=k(42.2))], PR, dict(DIA, background="#6FA3CC"))
seq(c, ("tanque", 46.0, "fake2", *A1), ("mapas", 48.5, "fake1", (.5, .6, 1.0), (.5, .65, 1.3)), ("prova", 50.5, "corredor", *A4), ("segredo", 55.0, "reuniao", *A1))
c.tx = [T(.4, 2.8, "Começo de 1943", size=52), T(11.3, 12.5, "Sicília", size=56), T(14.5, 16.1, "Óbvio demais", size=54), T(25.1, 26.8, "Um medo", size=56), T(33.0, 35.6, "Não invente um medo", size=48), T(36.0, 37.8, "Use o que existe", size=50, color="secondary"), T(44.4, 45.8, "Tanque de borracha", size=48), T(46.2, 48.3, "Mapas da Grécia", size=50), T(48.8, 50.3, "Faltava a prova", size=52)]
c.so += [S("passagem", 3.0), S("toque", 11.2), S("impacto", 14.4), S("clique", 21.4), S("clique", 22.2), S("impacto", 24.9), S("toque", 29.8), S("toque", 30.8), S("toque", 31.5), S("carimbo", 42.2), S("subida", 48.7), S("impacto", 52.8)]
c.salva()

# 3 ================================================================ a ideia 28
c = Cap(3, 78.6, dict(already=4))
cena(c, "gaveta", 4.1, [-1.4, 1.9, 4.6], [.3, 1.7, 3.6], [0, 1.15, 0], gaveta(.3, None, "1939", "TRUQUES"), MD, SALA)
seq(c, ("marinha", 6.8, "almir", (.5, .4, 1.0), (.5, .3, 1.2)))
cena(c, "truta", 10.2, [1.4, 1.5, 4.8], [-.2, 1.2, 3.8], [0, 1.0, 0], [bloco([9, 4, .1], [0, 1.9, -1.6], "#0E4A66"), modelo("lp.fish", [1.4, 1.0, .1], .55, -1.57, moves=[dict(atMs=k(6.8), position=[2.2, 1.0, .1]), dict(atMs=k(9.6), position=[.62, 1.05, .1])]), bloco([.015, 2.0, .015], [-.3, 2.25, .1], "#E9E4D4"), *carta(-.3, .85, .1, .4, .5, 3), *[bola(.04, [1.0 + i * .2, 1.4 + i * .25, 0], "#BFEFFA", glow=.6) for i in range(4)]], bx(7, 4, "#7F8E7A"), MAR)
c.motion("aviso", 15.1, P("Trecho", antes="Número 28.", frase="Uma sugestão (não muito simpática)", depois="Um corpo. Papéis nos bolsos.", marcaMs=c.r(12.4), corpo=54, largura=940), **R)
cena(c, "corpo", 20.0, [-1.8, 1.7, 5.0], [.3, 1.4, 3.9], [0, .4, 0], [*praia(), *boia(0, .2, -.3, 1.1, (15.2, 1.4, 0, -.6), (19.4, 0, 0, .25)), *[p for p in carta(1.9, .08, 1.0, .01, .01, 1)]], bx(8, 4.6, "#D9BE86"), AURORA)
c.foto("godfrey", 23.0, "godfrey", (.5, .3, 1.05), (.5, .26, 1.3), **V)
seq(c, ("assistente", 26.9, "sala", *A1)); c.foto("fleming", 33.1, "fleming", *RT, **V)
seq(c, ("dupla", 38.9, "dupla", (.6, .45, 1.2), (.52, .42, 1.9)))
c.motion("nao", 41.3, P("Carimbo", .5, .48, 1.4, texto="IMPRATICÁVEL", corpo=84, giro=-7))
c.foto("montagu", 46.1, "montagu", *RT, **V); seq(c, ("perguntas", 49.7, "wo", *A4), ("resposta", 54.8, "major", (.7, .5, 1.6), (.5, .5, 1.05)))
cena(c, "espiao", 59.8, [1.7, 1.9, 5.2], [-.3, 1.6, 4.2], [0, .9, 0], [parede("#3A3E48"), *mesa(0, .5, 1.5, .7, .6), host("jornalista", [0, .02, -.4], (0, "parado"), (56.6, "em_panico"), scale=.95, lit=.55), *militar(-1.75, .2, 1.65, "#5A5F56"), *militar(1.75, .2, 1.65, "#5A5F56", 1), lz(0, 0, 2.3, .6, 12, 2.6, "#FFF2D0"), CARTAZ("FALA!", 1.1, 1.62, -.2, .9, .34, 140, fromMs=k(55.4))], MD2, SALA)
cena(c, "afogado", 62.4, [-1.7, 1.6, 4.8], [.2, 1.3, 3.8], [0, .35, 0], [*praia(), *boia(0, .16, .35, 1.15)], bx(8, 4.6, "#D9BE86"), AURORA)
seq(c, ("neutra", 67.0, "desfile", *A3))
c.motion("queda", 72.8, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=-5, lat=40, graus=26), dict(atMs=3600, lon=-6.4, lat=36.9, graus=12)], pinos=[dict(em=[-6.7, 36.3], texto="Avião caiu aqui", emMs=c.r(69.0)), dict(em=HUE, texto="Huelva", emMs=c.r(71.2), lado="e")]))
c.foto("canaris", 75.5, "canaris", *RT, **V); seq(c, ("lido", 78.6, "ria", *A1))
c.tx = [T(4.4, 6.6, "Setembro de 1939", size=52), T(20.6, 22.8, "Almirante Godfrey", size=50), T(27.2, 29.0, "Ian Fleming", size=54), T(30.4, 32.9, "Criador do 007", size=54, color="secondary"), T(35.6, 38.6, "Charles Cholmondeley", size=46), T(43.0, 45.8, "Ewen Montagu", size=54), T(52.6, 54.6, "Por que um major?", size=50), T(60.2, 62.2, "Ninguém duvida", size=52), T(63.0, 66.8, "Espanha neutra?", size=52), T(73.2, 75.3, "Lidos por alemães", size=48), T(76.5, 78.4, "Perdido = lido", size=52)]
c.so += [S("clique", .5), S("passagem", 4.1), S("toque", 9.4), S("carimbo", 12.4), S("vento", 15.2, durationMs=4600, volume=.6), S("impacto", 27.0), S("carimbo", 39.3), S("toque", 43.0), S("impacto", 55.2), S("vento", 59.8, durationMs=2500, volume=.5), S("motor", 67.2, durationMs=2200, volume=.5), S("impacto", 69.1), S("toque", 76.4)]
pay(c, (1, 60.2)); c.salva()

# 4 ================================================================ o corpo
c = Cap(4, 75.3, dict(already=4, alreadyPaid=[1]))
seq(c, ("londres", 4.5, "blitz1", *A1))
cena(c, "legista", 10.3, [-1.6, 1.7, 5.0], [.3, 1.5, 4.0], [0, .95, 0], [parede("#5E7480"), *[p for i in range(4) for j in range(2) for p in (bloco([.82, .72, .06], [-1.4 + i * .93, .62 + j * .82, -1.4], "#AEBAC2"), bloco([.26, .05, .05], [-1.4 + i * .93, .62 + j * .82, -1.34], "#5A646C"))], *medico(-.4, .2, 1.7), bloco([.5, .66, .04], [.35, .95, .35], "#8A5A34"), *carta(.35, .66, .38, .42, .54, 5), *mesa(.8, -.1, 1.2, .6, .6, "#6A727C")], MD2, LAB)
seq(c, ("explicar", 13.1, "blitz2", *A3), ("ninguem", 16.0, "blitz3", *A1), ("nomar", 18.5, "praia2", (.5, .5, 1.05), (.5, .6, 1.4)))
c.foto("spils", 22.6, "spils", (.5, .3, 1.02), (.5, .26, 1.25), **V)
seq(c, ("aviao", 27.8, "husky2", (.45, .5, 1.0), (.7, .5, 1.5)))
cena(c, "medico", 31.4, [1.5, 1.7, 4.8], [-.2, 1.5, 3.8], [0, .95, 0], [parede("#6E8E9A"), host("cientista", [-.9, .02, .2], (0, "parado"), (29.8, "apontando"), scale=1.0, lit=.5), CARTAZ("ESPERA: AFOGADO", .9, 1.75, -1.0, 2.0, .34, 120, AZUL), CARTAZ("VÊ: AFOGADO", .9, 1.2, -1.0, 2.0, .34, 120, "#2E7A4A", fromMs=k(29.8))], MD2, LAB)
cena(c, "telefone", 35.9, [-1.0, 1.5, 3.8], [.3, 1.3, 2.9], [0, .95, 0], [*escritorio("#3E5A4A"), *telefone(0, .63, .2, 1.1), *[bloco([.03, .26, .03], [d * (.42 + .1 * j), 1.35 + .08 * j, .2], "#FFD76A", glow=1.4, fromMs=k(32.6), tilt=[dict(atMs=0, value=-d * .5)]) for d in (-1, 1) for j in range(3)], *papel(-.8, .64, .3, .5, .4), *caneca(.85, .63, .2, .9), lz(0, 0, 1.9, .8, 7, 3, "#FFD9A0")], MD, SALA)
c.foto("magro", 39.2, "montagu", *RT2, **V)
cena(c, "escritorio", 45.9, [1.6, 1.8, 5.2], [-.3, 1.5, 4.2], [0, .95, 0], [parede("#5E6E54"), *militar(-1.6, .2, 2.0, "#5E6B45"), bloco([.8, .3, .4], [-1.6, 1.05, .2], "#5E6B45"), *risco(-1.6, 1.0, .75, 1.4, fromMs=k(41.6)), *mesa(.9, .4, 1.7, .8, .6), *militar(.9, -.25, 1.6, "#26324E"), *papel(.5, .64, .45, .4, .3), *[bloco([.36, .05, .28], [1.4, .65 + i * .05, .4], ("#D9C08A", "#F2EFE8")[i % 2]) for i in range(7)], CARTAZ("SÓ ESCRITÓRIO", .9, 1.85, -.9, 1.9, .32, 120, "#2E7A4A", fromMs=k(43.8))], MD2, DIA)
c.motion("oculto", 50.9, P("Dossie", codigo="IDENTIDADE", linhas=[dict(rotulo="NOME:", valor="Xxxxxxx Xxxxxxx", tarja=True), dict(rotulo="PROFISSÃO:", valor="nenhuma"), dict(rotulo="FAMÍLIA:", valor="ninguém procurou")], carimbo="SIGILO", carimboMs=c.r(48.0)), **R)
cena(c, "frio", 58.0, [-1.5, 1.7, 4.8], [.2, 1.4, 3.7], [0, 1.0, 0], [parede("#4E6270"), bloco([1.7, 2.1, .9], [0, 1.07, -.6], "#DDE6EE"), bloco([1.5, 1.9, .06], [0, 1.07, -.13], "#C4D2DC"), bloco([.08, .5, .08], [.6, 1.1, -.06], "#6A727C"), CARTAZ("4 °C", 0, 1.45, -.07, .8, .36, 160, AZUL), CARTAZ("PRAZO: 3 MESES", 0, .7, -.07, 1.25, .26, 100, fromMs=k(54.2)), *[bola(.05, [round(-1.6 + i * .4, 2), round(.3 + (i * 37 % 9) * .2, 2), .2], "#EAF6FF", glow=.8) for i in range(9)]], MD2, FRIO)
c.foto("sinal", 61.1, "spils", (.5, .26, 1.3), (.5, .3, 1.05), **V)
c.motion("prazo", 66.4, P("Calendario", .5, .5, 1.15, folhas=["JAN", "FEV", "MAR", "ABR"], durMs=3600, faixa="1943"))
seq(c, ("codigo", 70.7, "arquivo", *A1), ("torta", 75.3, "torta", *A4))
c.tx = [T(.4, 4.2, "Londres em guerra", size=50), T(10.8, 12.9, "Cada um explicado", size=48), T(13.4, 15.8, "Sem ninguém", size=54), T(19.0, 22.2, "Bernard Spilsbury", size=50), T(24.9, 27.5, "Choque, não água", size=50), T(36.2, 39.0, "Magro demais", size=54), T(58.3, 60.9, "Quase sem sinal", size=50), T(71.0, 73.0, "Mincemeat", size=56), T(73.9, 75.1, "Carne moída", size=56, color="secondary")]
c.so += [S("vento", 0, durationMs=4300, volume=.5), S("impacto", 10.6), S("toque", 24.9), S("toque", 29.8), S("clique", 32.6), S("clique", 33.3), S("carimbo", 41.6), S("carimbo", 48.0), S("vento", 51.0, durationMs=4000, volume=.5), S("impacto", 54.4), S("clique", 62.3), S("clique", 63.4), S("toque", 71.0), S("impacto", 73.9)]
c.salva()

# 5 ================================================================ inventar uma pessoa
c = Cap(5, 79.0, dict(already=4, alreadyPaid=[1]))
c.motion("ficha", 4.5, P("Dossie", codigo="FUZILEIROS NAVAIS", linhas=[dict(rotulo="NOME:", valor="William Martin"), dict(rotulo="POSTO:", valor="major"), dict(rotulo="EXISTE:", valor="não")], carimbo="INVENTADO", carimboMs=c.r(3.2)), **R)
cena(c, "meio", 10.8, [-1.7, 1.9, 5.4], [.3, 1.6, 4.4], [0, .95, 0], [parede("#3E5A74"), *militar(-1.6, 0, 1.4, "#6B7568", 1), *militar(0, .3, 1.75, "#26324E"), bloco([1.0, .5, .7], [1.6, .27, -.1], "#8A5A34"), *militar(1.6, -.1, 1.6, "#5A2E2A", 3, .52), *[bola(.04, [1.44 + i * .09, 1.3, .12], OURO, glow=.6) for i in range(4)], CARTAZ("SOLDADO", -1.6, 1.55, .1, 1.1, .28, 120, "#4A545E"), CARTAZ("MAJOR", 0, 1.85, .1, 1.0, .3, 130, "#2E7A4A", fromMs=k(4.8)), CARTAZ("GENERAL", 1.6, .3, .3, 1.0, .26, 110)], MD2, DIA)
seq(c, ("identidade", 13.4, "major", (.5, .5, 1.0), (.75, .45, 1.6)))
cena(c, "camera", 18.6, [1.5, 1.6, 4.8], [-.2, 1.4, 3.7], [0, .95, 0], [parede("#4A4452"), *[cil(.03, 1.1, .03, [x, .55, z], PRETO, tilt=[dict(atMs=0, value=v)]) for x, z, v in ((-.2, .2, .2), (.2, .2, -.2), (0, -.05, 0))], bloco([.62, .44, .4], [0, 1.28, .1], "#2A2D34"), deitado(.01, .01, [0, 1.2, .3], PRETO), disco(.17, .24, [0, 1.28, .36], "#5A5F6E"), disco(.12, .27, [0, 1.28, .38], "#9CCBEA"), bola(.2, [.55, 1.62, .1], "#FFFDF0", glow=3, fromMs=k(13.9), untilMs=k(14.3)), bola(.13, [.55, 1.62, .1], "#C9CCD2"), bola(.2, [.55, 1.62, .1], "#FFFDF0", glow=3, fromMs=k(15.4), untilMs=k(15.8)), CARTAZ("NÃO DEU", 0, .62, .75, 1.3, .36, 140, fromMs=k(17.4))], MD2, SALA)
c.foto("reed", 22.7, "reed", (.5, .3, 1.02), (.5, .27, 1.16), **V)
c.motion("sosia", 25.2, FI(c, "major", 380, 430, "A identidade falsa", x=.33, zoom=2.2, **{}) if 0 else P("FotoImpressa", .32, .46, 1.0, largura=400, altura=440, presa="fita", legenda="O documento", children=c.fig("major", .8, .42, 2.3)), P("FotoImpressa", .68, .46, 1.0, largura=400, altura=440, presa="fita", legenda="Ronnie Reed, vivo", children=c.fig("reed", .5, .3, 1.1)))
cena(c, "esfrega", 31.5, [-1.2, 1.5, 4.0], [.3, 1.2, 3.0], [0, .75, 0], [parede("#6E5A4A"), deitado(.42, 2.6, [0, .5, 0], "#3E4A64"), bloco([.05, .5, .9], [1.2, .5, 0], "#2E3850"), *anda([bloco([.75, .5, .04], [0, .86, .42], "#EFE6D0"), bloco([.2, .24, .05], [.2, .88, .43], "#3A3A3E"), *[bloco([.3, .025, .05], [-.14, .98 - i * .08, .43], "#5E5244") for i in range(4)], bola(.17, [.42, .72, .5], PELE[3])], *[(25.2 + i * .42, .34 * (-1) ** i, 0, 0) for i in range(16)]), CARTAZ("SEMANAS DISSO", 0, 1.65, -.6, 1.9, .32, 120, AZUL, fromMs=k(28.6))], MD, SALA)
seq(c, ("gasta", 35.1, "dupla", (.52, .42, 1.9), (.6, .45, 1.2)))
cena(c, "pam", 42.5, [1.4, 1.7, 4.6], [-.2, 1.4, 3.4], [0, 1.0, 0], [parede("#7A4E5A"), bloco([1.5, 1.8, .06], [0, 1.15, -.5], OURO), bloco([1.3, 1.6, .07], [0, 1.15, -.48], "#BFD8E4"), *moca(0, -.3, 1.6, 3, "#D9A441", .4, "#6B3F22"), *coracao(-1.2, 1.4, 0, 1.3, fromMs=k(40.7)), *coracao(1.2, 1.75, -.1, 1.0, fromMs=k(41.4)), CARTAZ("PAM", 0, .22, .1, .8, .3, 150, "#C22A54", fromMs=k(40.6))], MD, DIA)
cena(c, "cartas", 45.3, [-1.1, 1.8, 3.8], [.2, 1.5, 3.0], [0, .85, 0], [*escritorio("#5A3A4A"), *carta(-.5, .64, 0, .75, .95, 6, "#F9E6EA"), *carta(.5, .64, .1, .75, .95, 6, "#F9E6EA", fromMs=k(43.6)), *coracao(-.5, .84, .1, .8), *coracao(.5, .84, .2, .8, fromMs=k(43.6)), lz(0, 0, 1.8, .9, 6, 3, "#FFC9D4")], MD, SALA)
seq(c, ("anel", 50.0, "anel", *A4))
c.motion("banco", 54.5, P("Trecho", antes="Prezado major,", frase="sua conta está 79 libras no vermelho.", depois="Pague, por favor.", marcaMs=c.r(52.4), corpo=54, largura=940), **R)
cena(c, "bolsos", 61.9, [1.2, 2.2, 4.2], [-.2, 1.8, 3.2], [0, .65, .1], [*escritorio("#3E5A6E"), *carta(-1.0, .64, -.1, .6, .8, 6), CARTAZ("PAPAI", -1.0, 1.25, -.05, .6, .22, 100, "#4A545E"), *ate([bloco([.5, .26, .03], [-.15, .8, .1], "#E8B32E"), CARTAZ("TEATRO", -.15, .81, .13, .44, .14, 70, "#8A3A2E"), bloco([.5, .26, .03], [-.05, .98, 0], "#E8B32E")], 56.7), *ate([disco(.12, .04, [.55, .95, .1], "#C9CCD2"), disco(.07, .05, [.55, .95, .1], "#3E5A6E"), bloco([.05, .3, .04], [.55, .75, .1], "#C9CCD2"), bloco([.12, .05, .04], [.6, .66, .1], "#C9CCD2")], 58.6), *ate([bloco([.34, .07, .07], [1.05, .68, .3], "#D9A441"), cil(.0, .1, .04, [1.26, .68, .3], "#E9D8B0", tilt=[dict(atMs=0, value=-P2)])], 60.0), lz(0, 0, 1.9, .9, 7, 3, "#FFE3B0")], MD, SALA)
cena(c, "cueca", 71.6, [-1.6, 1.7, 5.0], [.3, 1.5, 3.8], [0, 1.05, 0], [parede("#6E9AB4"), bloco([5.4, .02, .02], [0, 1.95, 0], "#F2EFE8"), *[cil(.05, 2.0, .05, [d * 2.6, 1.0, 0], "#7A5236") for d in (-1, 1)], bloco([1.0, .34, .08], [0, 1.72, 0], "#F4F0E4"), *[bloco([.42, .5, .08], [d * .28, 1.36, 0], "#F4F0E4", tilt=[dict(atMs=0, value=d * .08)]) for d in (-1, 1)], bloco([1.02, .07, .1], [0, 1.86, 0], "#C9BFA8"), *[bloco([.05, .16, .06], [d * .4, 1.95, 0], "#C98A4A") for d in (-1, 1)], CARTAZ("RARIDADE", 0, .6, .5, 1.5, .34, 140, fromMs=k(65.3)), host("padrao", [1.75, .02, .1], (0, "parado"), (65.3, "apontando"), scale=.95, lit=.5, flip=True)], bx(6.8, 4.2, "#7E9A6A"), dict(DIA, background="#6FA3CC"))
cena(c, "perfeito", 76.1, [1.6, 1.8, 5.2], [-.3, 1.5, 4.1], [0, .95, 0], [parede("#3A4456"), host("jornalista", [-1.0, .02, .2], (0, "parado"), scale=1.0, lit=.55), *[p for i, t in enumerate(("CASA OK", "CONTAS OK", "FAMÍLIA OK")) for p in [CARTAZ(t, .85, 1.85 - i * .42, -.6, 1.6, .32, 120, "#2E7A4A")]], CARTAZ("ESPIÃO!", -1.0, 1.95, .2, 1.1, .3, 130, fromMs=k(74.0))], MD2, SALA)
c.motion("divida", 79.0, P("Carimbo", .5, .48, 1.4, texto="DEVENDO", corpo=96, giro=-6))
c.tx = [T(11.0, 13.2, "Falta o rosto", size=52), T(20.6, 22.5, "Ronnie Reed", size=54), T(31.8, 34.8, "Uniforme gasto", size=52), T(37.2, 40.3, "Uma noiva inventada", size=48), T(46.0, 49.8, "53 libras", size=56), T(55.0, 56.5, "Carta chata", size=50), T(68.2, 71.2, "De um diretor morto", size=48)]
c.so += [S("carimbo", 3.2), S("toque", 4.8), S("clique", 13.9), S("clique", 15.4), S("impacto", 17.4), S("passagem", 22.8), S("vento", 25.3, durationMs=2600, volume=.4), S("toque", 40.7), S("toque", 43.6), S("clique", 45.6), S("carimbo", 52.4), S("toque", 56.7), S("clique", 58.6), S("toque", 60.0), S("impacto", 65.3), S("impacto", 74.0), S("carimbo", 76.6)]
c.salva()

# 6 ================================================================ a isca
c = Cap(6, 84.3, dict(already=4, alreadyPaid=[1]))
cena(c, "isca", 4.4, [-1.1, 1.6, 4.0], [.2, 1.3, 3.1], [0, .95, 0], [*escritorio("#2E4456"), *envelope(0, .63, .2, 1.0), bloco([.015, 1.6, .015], [.62, 2.2, .2], "#E9E4D4"), *[bola(.035, [.62 - .13 * math.sin(a), 1.32 - .13 * math.cos(a) * 1.0, .24], "#C9CCD2") for a in (-.6, -.2, .2, .6, 1.0, 1.4, 1.8, 2.2)], lz(0, 0, 1.9, .9, 7, 3, "#FFD9A0")], MD, SALA)
cena(c, "rascunhos", 8.9, [1.5, 1.8, 4.8], [-.2, 1.5, 3.8], [0, .8, 0], [*escritorio("#4A4456"), *militar(0, -.5, 1.65, "#26324E"), *papel(0, .64, .3, .6, .42), *[bola(.13 + .02 * (i % 3), [round(-2.0 + (i * 53 % 40) / 10, 2), .14 + .2 * (i % 2 if i > 8 else 0), round(.7 + (i * 29 % 9) / 10, 2)], "#F2EBD9", fromMs=k(4.5 + i * .18)) for i in range(16)], CARTAZ("FALSO!", 1.3, 1.6, -.6, 1.1, .34, 140, fromMs=k(5.8))], MD, SALA)
c.foto("nye", 13.4, "nye", (.5, .25, 1.0), (.5, .22, 1.14), **V); c.foto("alex", 16.5, "alex", (.5, .22, 1.14), (.5, .25, 1.0), **V)
c.motion("grecia", 20.7, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=19, lat=38, graus=22), dict(atMs=3800, lon=21.8, lat=37.7, graus=9)], pinos=[dict(em=[21.4, 38.17], texto="Cabo Araxos", emMs=c.r(18.6), lado="e"), dict(em=[22.1, 37.04], texto="Kalamata", emMs=c.r(19.2))]))
c.foto("mount", 24.5, "mount", (.5, .25, 1.0), (.5, .22, 1.14), **V)
cena(c, "sardinha", 27.2, [-1.0, 1.9, 3.8], [.2, 1.6, 3.0], [0, .75, .1], [*escritorio("#7A5A3A"), bloco([1.7, .2, .95], [0, .73, .2], "#C9CCD2"), bloco([1.55, .05, .8], [0, .82, .2], "#B98A3A"), *[modelo("lp.fish", [-.48 + i * .24, .9, .2], .34, 0) for i in range(5)], CARTAZ("SARDENHA?", 0, 1.55, -.5, 1.6, .34, 140, AZUL, fromMs=k(25.0)), lz(0, 0, 1.9, .9, 7, 3, "#FFE3B0")], MD, SALA)
c.foto("cilio", 30.5, "cilio", (.6, .4, 1.4), (.55, .35, 2.2), **V)
cena(c, "dentro", 34.9, [1.0, 1.5, 3.4], [-.2, 1.2, 2.7], [0, .95, 0], [*escritorio("#3A3A4A"), *envelope(0, .5, 0, 1.25, False), *mov(cilio(0, 1.5, .1, .7), 33.3, 34.6, .25, -.82, .3), lz(0, 0, 1.9, .9, 8, 3, "#FFF0D0")], MD, SALA)
cena(c, "corrente", 38.8, [-1.4, 1.7, 4.4], [.2, 1.4, 3.3], [0, .85, 0], [parede("#5E6E54"), *militar(-.9, 0, 1.75, KAKI), *pasta(.7, .1, .3, .95), *corrente(-.75, .85, .65, 1.1, .35, 11), CARTAZ("IMPOSSÍVEL NÃO VER", .4, 1.85, -.8, 2.3, .32, 120, AZUL, fromMs=k(36.9))], MD2, DIA)
c.foto("winston", 41.0, "churchill", (.5, .28, 1.1), (.5, .24, 1.3), **V); seq(c, ("quarto", 44.5, "cama", *A1))
cena(c, "mergulho", 52.8, [1.7, 2.0, 5.2], [-.2, 1.6, 4.0], [0, .75, 0], [parede("#6E3A3A"), *cama(-.3, 0, 1.5), bloco([1.5, .16, .98], [.05, .86, 0], "#4A6E9A"), *[p for p in dict_y([bola(.24, [-.95, .55, .05], PELE[3]), bola(.05, [-.7, .5, .2], "#6B3F22"), bola(.03, [-.62, .5, .22], "#FF7A2A", glow=2)], .5)], *civil(1.75, .2, "#3A4C66", 1.6, 3), *ate([bloco([1.9, 1.1, .05], [.2, 1.95, -1.3], "#1E5E86"), *boia(.2, 1.85, -1.1, .8), CARTAZ("MAIS UM MERGULHO", .2, 2.4, -1.2, 1.9, .26, 110)], 49.2), lz(0, -.8, 1.9, 1.0, 7, 3, "#FFD9A0")], MD, SALA)
seq(c, ("madrugada", 56.4, "blitz4", *A3))
cena(c, "botas", 62.4, [-1.3, 1.5, 4.2], [.3, 1.2, 3.2], [0, .65, 0], [parede("#4E5A66"), *[p for d in (-1, 1) for p in (bloco([.26, .7, .3], [-.8 + d * .2, .45, .1], "#2E2018"), bloco([.26, .18, .52], [-.8 + d * .2, .12, .22], "#2E2018"))], bloco([1.1, .8, .16], [.9, .5, -.1], "#6A727C"), *[bloco([.9, .06, .05], [.9, .26 + i * .16, .02], "#FF7A2A", glow=2.4, fromMs=k(59.9)) for i in range(4)], *[bloco([.9, .06, .04], [.9, .26 + i * .16, .01], "#3A3E44") for i in range(4)], lz(0, .7, .8, .9, 9, 2.6, "#FF9A4A", fromMs=k(59.9)), CARTAZ("PÉS CONGELADOS", 0, 1.6, -.7, 2.0, .32, 120, AZUL, fromMs=k(56.6))], MD2, FRIO)
seq(c, ("gelo", 65.2, "gelo2", *A4))
cena(c, "van", 69.8, [-1.8, 1.6, 5.6], [.4, 1.3, 4.6], [0, .7, 0], [bloco([9, .06, 2.0], [0, .04, .1], "#3A3E46"), *[bloco([.5, .02, .07], [-3.4 + i * 1.1, .08, .2], "#F2EFE8") for i in range(7)], *arvores(-1.4), *furgao(-2.4, .3, .95, (65.2, 0, 0, 0), (69.9, 4.6, 0, 0)), CARTAZ("ESCÓCIA", 2.2, 1.3, -.7, 1.1, .32, 130, "#2E7A4A")], bx(7.6, 4.4, "#3E5A3E"), MADRUGA)
seq(c, ("seraph", 72.8, "seraph", *A1), ("tripulacao", 76.7, "s1", *A3), ("oficiais", 79.6, "oficiais", *A1))
cena(c, "vai", 84.3, [2.2, 1.9, 5.8], [-.3, 1.5, 4.4], [0, .4, 0], [*mar("#1E5E86"), *mov(submarino(1.0, .35, -1.3, .8), 80.0, 84.2, 1.6), *boia(-.5, .2, .5, 1.1, (79.6, 0, 0, 0), (81, -.1, .05, .1), (82.5, -.25, 0, .2), (84.2, -.4, .05, .3)), bola(.35, [-2.4, .9, -2.1], "#FFC07A", glow=2)], SEA, AURORA)
c.tx = [T(9.2, 11.0, "Peça ao general", size=50), T(11.3, 13.2, "Archibald Nye", size=52), T(13.7, 16.3, "Fofoca e reclamação", size=48), T(21.0, 24.2, "Segunda carta", size=52), T(28.7, 30.3, "Um cílio", size=56, color="secondary"), T(39.2, 40.8, "Falta Churchill", size=52), T(41.4, 44.2, "Na cama, de roupão", size=48), T(53.2, 56.1, "17 de abril", size=54), T(63.0, 65.0, "Gelo seco", size=54), T(70.6, 72.6, "HMS Seraph", size=54), T(74.0, 76.5, "Meteorologia", size=52), T(77.0, 79.4, "4h15 da manhã", size=54)]
c.so += [S("toque", 2.2), S("impacto", 5.8), S("toque", 18.6), S("toque", 19.2), S("impacto", 25.0), S("subida", 28.6), S("toque", 33.4), S("clique", 35.2), S("carimbo", 36.9), S("impacto", 49.2), S("impacto", 56.6), S("clique", 59.9), S("motor", 65.3, durationMs=4200, volume=.6), S("motor", 69.9, durationMs=2700, volume=.4), S("vento", 77.0, durationMs=6000, volume=.6), S("impacto", 82.1)]
c.salva()

# 7 ================================================================ o almoço
c = Cap(7, 77.0, dict(already=4, alreadyPaid=[1]))
seq(c, ("ria", 3.0, "ria", *A1))
cena(c, "pescador", 8.0, [-2.0, 1.8, 5.4], [.3, 1.5, 4.2], [0, .5, 0], [*mar("#1E6E96"), *barco(-1.1, -.2, 1.2), *civil(-1.1, -.25, "#C9553C", 1.3, 1, .36), *boia(1.2, .2, .4, 1.05, *balanca_mar(2.8, 8.2, .05, -.08)), CARTAZ("?!", -1.1, 1.65, .0, .6, .4, 170, fromMs=k(3.0))], SEA, AURORA)
seq(c, ("certo", 9.5, "praia3", *A1), ("huelva", 12.5, "huelva", *A3))
AUT = lambda: [parede("#C9D3CC"), *mesa(0, -.1, 2.7, .9, .68, "#8A98A0"), bloco([2.3, .24, .7], [0, .82, -.1], "#F4F0E4"), bola(.2, [-.95, .86, -.1], "#F4F0E4"), bloco([.3, .12, .5], [1.0, .95, -.1], "#F4F0E4"), *medico(-.7, -.75, 1.75, 1), *medico(.45, -.75, 1.75, 3), bloco([1.0, .8, .05], [-1.9, 1.75, -1.43], "#FFE9A0", glow=1.2)]
cena(c, "autopsia", 19.0, [1.7, 1.9, 5.2], [-.2, 1.6, 4.2], [0, .95, 0], [*AUT(), CARTAZ("3 MESES?", 1.6, 1.6, -.6, 1.2, .34, 140, fromMs=k(17.4))], bx(6.8, 4.2, "#A8B4AE"), LAB)
c.foto("haselden", 25.0, "haselden", (.5, .32, 1.02), (.5, .28, 1.25), **V)
cena(c, "calor", 28.5, [-1.6, 1.8, 5.0], [.2, 1.5, 4.0], [0, .95, 0], [*AUT(), *civil(1.75, .1, "#E9DFC4", 1.75, 3), bola(.34, [-1.9, 1.75, -1.3], "#FFB03A", glow=2.4), *[bloco([.04, .3, .03], [-.6 + i * .5, 1.15 + (i % 2) * .15, .1], "#A8C46A", glow=.6, tilt=[dict(atMs=0, value=.3 * (-1) ** i)], fromMs=k(26.7)) for i in range(4)]], bx(6.8, 4.2, "#A8B4AE"), QUENTE)
c.motion("convite", 35.0, P("Baloes", .5, .48, 1.3, itens=[dict(texto="Doutores, que tal encerrar?", lado="e", emMs=c.r(31.8)), dict(texto="E ir almoçar?", lado="e", emMs=c.r(33.7))], largura=720, corpo=40), **R)
cena(c, "almoco", 37.3, [1.4, 1.8, 4.6], [-.2, 1.6, 3.8], [0, .85, 0], [parede("#E2B65A"), *mesa(0, .2, 2.4, 1.0, .62), bloco([2.5, .03, 1.1], [0, .66, .2], "#C9443A"), *[p for x in (-.7, .7) for p in (cil(.26, .03, .22, [x, .7, .4], "#F4F0E4"), bola(.12, [x, .77, .4], "#D98A3A"), cil(.05, .22, .05, [x + .34, .8, .3], "#8A2E3A"))], *medico(-.7, -.6, 1.7, 1), *medico(.7, -.6, 1.7, 3)], MD, DIA)
c.motion("atestado", 39.3, P("Carimbo", .5, .48, 1.4, texto="AFOGAMENTO", corpo=84, giro=-6))
seq(c, ("honras", 42.7, "tumba", *A4), ("espera", 45.4, "muelle", *A1))
cena(c, "agente", 49.0, [-1.7, 1.7, 5.0], [.3, 1.5, 4.0], [0, .95, 0], [*predios(-1.5, 4, 8, .85, (1.0, 1.9), ("#F2E6CC", "#E9D3A8", "#F4EFE2", "#DDB98A")), *civil(1.0, .2, "#2A2D34", 1.8, 3), cil(.24, .03, .24, [1.0, 1.5, .2], PRETO), cil(.14, .18, .15, [1.0, 1.6, .2], PRETO), bloco([.8, .5, .03], [.75, .85, .5], "#F2EFE8"), *pasta(-1.0, .02, .4, .8)], bx(7, 4.2, "#C9A97A"), dict(DIA, background="#5B8FBC"))
seq(c, ("aconteceu", 53.9, "praia4", *A3))
cena(c, "guardada", 57.5, [1.5, 1.8, 4.8], [-.2, 1.5, 3.8], [0, .95, 0], [parede("#3E5A74"), bloco([2.2, 1.8, .9], [0, .92, -.7], "#5A646C"), bloco([1.8, 1.4, .06], [0, .95, -.22], "#23282E"), *pasta(0, .42, -.05, .85), *[cil(.03, 1.4, .03, [-.75 + i * .3, .95, .32], "#C9CCD2", fromMs=k(56.0)) for i in range(6)], CARTAZ("MARINHA DA ESPANHA", 0, 2.02, -.2, 2.3, .28, 110, "#7A2E2A")], MD2, SALA)
cena(c, "insiste", 62.0, [-1.6, 1.8, 5.0], [.3, 1.5, 4.0], [0, .95, 0], [parede("#5A4A3E"), *mesa(0, -.1, 2.6, .7, .9, "#6B4830"), *militar(.2, -.7, 1.85, "#E9E4D4", 1), *civil(-1.3, .6, "#2A2D34", 1.7, 3), *[CARTAZ("NÃO", x, y, .1, .7, .3, 140, fromMs=k(a)) for x, y, a in ((.2, 1.9, 57.9), (1.3, 1.65, 59.4), (1.7, 1.2, 60.8))]], MD, SALA)
cena(c, "roubeme", 67.1, [1.6, 1.7, 5.0], [-.2, 1.4, 3.9], [0, .85, 0], [parede("#23304A"), *pasta(-.5, .02, .2, 1.1), CARTAZ("ROUBE-ME", -.5, 1.62, .1, 1.5, .36, 150, AZUL), bloco([.1, .6, .06], [-.5, 1.42, .1], AZUL, glow=.4), host("padrao", [1.4, .02, .1], (0, "parado"), (64.8, "em_panico"), scale=.95, lit=.55, flip=True), lz(0, -.4, 2.2, 1.2, 10, 3, "#FFE3A0")], MD2, SALA)
c.motion("telegrama", 73.9, P("Trecho", antes="Telegrama. Urgente.", frase="Recuperem essa pasta", depois="o quanto antes.", marcaMs=c.r(71.2), corpo=60, largura=900), **R)
seq(c, ("codigo", 77.0, "colossus", *A1))
c.tx = [T(.4, 2.8, "9h30 da manhã", size=54), T(8.2, 9.3, "Tudo certo", size=52), T(10.6, 12.3, "Quase deu errado", size=50), T(21.5, 23.0, "Francis Haselden", size=50), T(23.3, 24.8, "Sabia de tudo", size=52), T(35.2, 36.5, "Eles foram", size=54), T(39.8, 42.5, "Honras militares", size=50), T(43.5, 45.2, "Esperar o roubo", size=52), T(47.2, 48.8, "O agente alemão", size=50), T(51.0, 53.7, "Ninguém previu", size=52), T(54.2, 57.2, "Não entregou", size=54), T(74.4, 76.8, "Eles liam tudo", size=52)]
c.so += [S("vento", 0, durationMs=4500, volume=.5), S("impacto", 3.1), S("impacto", 17.4), S("vento", 25.2, durationMs=3000, volume=.4), S("toque", 31.8), S("toque", 33.7), S("carimbo", 37.6), S("clique", 56.0), S("carimbo", 57.9), S("carimbo", 59.4), S("carimbo", 60.8), S("impacto", 64.8), S("clique", 69.7), S("carimbo", 71.4), S("toque", 74.4)]
c.salva()

# 8 ================================================================ o cílio
c = Cap(8, 75.5, dict(already=4, alreadyPaid=[1]))
cena(c, "puxa", 5.6, [1.6, 1.8, 5.2], [-.3, 1.5, 4.2], [0, .85, 0], [parede("#3E4A5E"), *anda(pasta(0, .5, .2, .95), *[(i * .7, .25 * (-1) ** i, 0, 0) for i in range(9)]), *militar(-1.6, .1, 1.75, KAKI), *civil(1.6, .1, "#2A2D34", 1.75, 3), bloco([1.0, .1, .1], [-1.05, 1.0, .25], KAKI), bloco([1.0, .1, .1], [1.05, 1.0, .25], "#2A2D34")], MD2, SALA)
c.foto("canaris", 12.6, "canaris", (.5, .24, 1.0), (.5, .19, 1.14), **V)
cena(c, "lacre", 19.3, [-1.1, 1.5, 3.8], [.15, 1.2, 2.7], [0, 1.0, 0], [*escritorio("#5A3A3A"), *envelope(0, .55, .1, 1.2), CARTAZ("LACRE INTACTO", 0, 1.95, -.6, 1.8, .3, 120, fromMs=k(14.4)), lz(0, 0, 1.9, .9, 8, 3, "#FFD9A0")], MD, SALA)
cena(c, "magica", 21.4, [1.2, 1.6, 4.4], [-.2, 1.4, 3.8], [0, .95, 0], [parede("#4A2A5E"), *civil(0, -.1, "#1E1A2A", 1.8, 3), cil(.24, .03, .24, [0, 1.52, -.1], PRETO), cil(.16, .4, .16, [0, 1.72, -.1], PRETO), bloco([.6, .04, .04], [.6, 1.0, .2], PRETO, tilt=[dict(atMs=0, value=.5)]), *[bola(.05, [.95 + .16 * i, 1.35 + .12 * (i % 3), .2], "#FFE07A", glow=2) for i in range(5)], *envelope(-.95, .3, .2, .55)], MD2, SALA)
cena(c, "haste", 26.4, [1.1, 1.6, 3.6], [.1, 1.3, 2.8], [0, .95, 0], [*escritorio("#3E4A44"), *envelope(-.2, .45, .1, 1.15), *mov([cil(.022, 1.5, .022, [1.6, 1.05, .16], "#E9EDF2", tilt=[dict(atMs=0, value=P2)])], 23.8, 25.8, -.9), lz(0, .4, 1.9, .9, 8, 3, "#FFF0D0")], MD, SALA)
cena(c, "enrola", 32.6, [-.6, 1.6, 3.6], [.5, 1.3, 2.9], [.2, .95, 0], [*escritorio("#3E4A44"), *envelope(-.2, .45, .1, 1.15), *mov([cil(.022, 1.7, .022, [.6, 1.05, .2], "#E9EDF2", tilt=[dict(atMs=0, value=P2)]), deitado(.085, .95, [.05, 1.05, .2], "#F4EDDA"), *[deitado(.09, .012, [-.3 + i * .23, 1.05, .2], "#C9B98A") for i in range(4)]], 28.0, 30.4, .95, 0, .15), CARTAZ("LACRE INTEIRO", -.2, 1.75, -.6, 1.7, .28, 110, "#2E7A4A", fromMs=k(30.8)), lz(0, .4, 1.9, .9, 8, 3, "#FFF0D0")], MD, SALA)
c.motion("volta", 40.2, P("Passos", .5, .5, 1.25, itens=[dict(texto="secar", emMs=c.r(32.8)), dict(texto="fotografar", emMs=c.r(33.5)), dict(texto="um dia em água salgada", emMs=c.r(34.6)), dict(texto="colocar de volta", emMs=c.r(36.6))], cor="#7FE3F2"))
c.motion("berlim", 45.4, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=0, lat=43, graus=34), dict(atMs=4300, lon=8, lat=48, graus=34)], rotas=[dict(de=MAD_, ate=BER, curva=-.12, emMs=500, durMs=3200, icone="aviao")], pinos=[dict(em=MAD_, texto="Madri", emMs=100, lado="e"), dict(em=BER, texto="Alemanha", emMs=3300)]))
c.foto("fuhrer", 49.3, "doenitz", (.5, .35, 1.03), (.5, .3, 1.25), **V)
seq(c, ("devolvida", 52.8, "mansao" if 0 else "wo", *A1), ("tecnicos", 54.3, "corredor", *A4))
cena(c, "lupa", 59.7, [-1.3, 1.8, 4.2], [.2, 1.5, 3.2], [0, .9, 0], [*escritorio("#4E6A64"), *carta(0, .64, -.1, 1.1, 1.1, 7), *[bloco([1.1, .02, .03], [0, .95 + i * .3, -.08], "#B3261E", glow=.6, fromMs=k(57.2 + i * .5)) for i in range(2)], *mov([disco(.3, .05, [-.4, 1.2, .4], "#C9A24B"), disco(.25, .06, [-.4, 1.2, .4], "#CFE6EE"), bloco([.07, .5, .07], [-.62, .84, .4], "#6B3F22", tilt=[dict(atMs=0, value=-.5)])], 54.6, 58.8, .75, -.1), *medico(1.35, -.6, 1.6)], MD2, LAB)
cena(c, "canudo", 63.7, [1.1, 1.7, 3.8], [-.1, 1.4, 2.9], [0, .8, .1], [*escritorio("#4E6A64"), *ate([bloco([1.3, .02, .9], [0, .65, .2], "#F4EDDA")], None, 60.6), *ate([bloco([.8, .02, .9], [-.25, .65, .2], "#F4EDDA"), dict(deitado(.12, .9, [.2, .76, .2], "#F4EDDA"), rotationY=P2)], 60.6, 61.6), *ate([dict(deitado(.17, .95, [0, .82, .2], "#F4EDDA"), rotationY=P2), dict(deitado(.12, .97, [0, .82, .2], "#8A7F68"), rotationY=P2)], 61.6), lz(0, 0, 1.9, .9, 8, 3, "#FFF0D0")], MD, LAB)
c.foto("sumiu", 66.0, "cilio", (.55, .35, 2.2), (.5, .45, 1.2), **V)
cena(c, "virgula", 71.1, [-1.0, 1.5, 3.6], [.1, 1.2, 2.6], [0, 1.0, 0], [*escritorio("#3A3A4A"), *envelope(0, .5, 0, 1.25, False), *cilio(0, 1.05, .1, .9, untilMs=k(66.6)), *risco(0, 1.05, .15, .8, fromMs=k(66.7)), CARTAZ("LERAM!", 0, 1.95, -.4, 1.2, .34, 150, "#2E7A4A", fromMs=k(69.2)), lz(0, 0, 1.9, .9, 8, 3, "#FFF0D0")], MD, SALA)
seq(c, ("isca", 75.5, "churchill2", *A1))
c.tx = [T(.3, 1.5, "Funcionou", size=56), T(7.5, 10.6, "Almirante Canaris", size=50), T(11.0, 12.4, "A Espanha cedeu", size=50), T(21.7, 23.5, "Ainda úmido", size=52), T(27.0, 28.8, "Bem apertada", size=52), T(46.6, 49.0, "Chegou a Hitler", size=54, color="secondary"), T(50.0, 52.6, "De volta a Londres", size=48), T(53.0, 54.2, "Quase tudo", size=52), T(64.0, 65.8, "Sem cílio", size=58, color="secondary"), T(73.0, 75.2, "Engoliram a isca", size=52)]
c.so += [S("impacto", .3), S("passagem", 5.6), S("carimbo", 14.4), S("toque", 19.6), S("subida", 23.8), S("clique", 28.2), S("impacto", 30.8), S("toque", 32.8), S("clique", 33.5), S("toque", 34.6), S("toque", 36.6), S("motor", 40.6, durationMs=3800, volume=.5), S("impacto", 46.6), S("toque", 57.2), S("clique", 61.6), S("impacto", 64.0), S("carimbo", 69.2), S("toque", 73.0)]
pay(c, (2, 46.6), (3, 64.0)); c.salva()

# 9 ================================================================ a ilha errada
c = Cap(9, 74.3, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("ler", 3.5, "muss", *RT, **V); c.foto("mussolini", 7.7, "mussolini", (.5, .3, 1.02), (.5, .27, 1.18), **V)
c.motion("errado", 13.6, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=14, lat=39.5, graus=34), dict(atMs=5000, lon=15.5, lat=39.2, graus=27)], pinos=[dict(em=ATE, texto="Grécia", emMs=c.r(11.9)), dict(em=SAR, texto="Sardenha", emMs=c.r(12.6), lado="e"), dict(em=SIC, texto="Sicília", emMs=300)]))
seq(c, ("panzer", 17.6, "panzergr", *A1))
TAB = lambda: [bloco([8, .1, 4.4], [0, .05, 0], "#1E6E96"), *ilha(2.2, -.1, 1.0, .8), *ilha(-2.2, -.4, .62, .7), *ilha(-.1, .6, .72, .5, "#B08A5A"), CARTAZ("GRÉCIA", 2.2, 1.2, -.8, 1.2, .32, 130, "#2E7A4A"), CARTAZ("SARDENHA", -2.1, 1.1, -.9, 1.3, .3, 120, "#2E7A4A"), CARTAZ("SICÍLIA", -.1, 1.0, -.2, 1.1, .3, 130)]
cena(c, "tabuleiro", 25.2, [-1.6, 2.9, 5.8], [.3, 2.4, 4.9], [0, .5, 0], [*TAB(), *[p for i in range(5) for p in tanque(-.5 + (i % 3) * .4, .5 + (i // 3) * .3, .75, (18.0 + i * .7, 0, 0, 0), (19.6 + i * .7, 2.1 + .1 * i, .06, -.7), y=.28)], *[p for i in range(2) for p in tanque(-2.4 + i * .45, -.3, .7, y=.28)], *ate([p for i in range(2) for p in tanque(-2.4 + i * .45, .05, .7, y=.28)], 23.0)], SEA, dict(DIA, background="#27405E"))
seq(c, ("chegaram", 30.1, "husky1", *A3))
c.motion("avioes", 37.1, P("Mapa", tema="satelite", camera=[dict(atMs=0, lon=13.5, lat=38, graus=18), dict(atMs=5500, lon=11.8, lat=38.8, graus=14)], rotas=[dict(de=SIC, ate=SAR, curva=.16, emMs=c.r(33.1), durMs=2800, icone="aviao")], pinos=[dict(em=SIC, texto="Invasão aqui", emMs=200), dict(em=SAR, texto="21 aviões", emMs=c.r(35.4), lado="e")]))
seq(c, ("rommel", 43.2, "rommel", (.4, .45, 1.1), (.4, .4, 1.6)))
c.motion("navios", 48.2, P("Rolagem", .5, .48, 1.4, valores=[300, 12], em=[200, c.r(46.6)], rotulo="navios perdidos"))
c.motion("dias", 52.6, P("Rolagem", .5, .48, 1.4, valores=[90, 38], em=[200, c.r(51.0)], rotulo="dias de luta"))
seq(c, ("tudo", 55.9, "major", (.75, .45, 1.8), (.6, .5, 1.2)), ("obcecado", 60.5, "hitler2", (.5, .4, 1.02), (.5, .36, 1.3)), ("calculo", 64.9, "centuripe", *A1), ("desceram", 68.9, "husky3", *A4), ("casa", 71.2, "uvas", *A1), ("faltava", 74.3, "praia2", (.5, .6, 1.4), (.5, .5, 1.05)))
c.tx = [T(3.8, 6.0, "Mussolini", size=54), T(6.2, 7.5, "Estava certo", size=52), T(13.9, 17.3, "Da França à Grécia", size=50), T(25.4, 28.0, "9 de julho de 1943", size=50), T(28.6, 29.9, "Na Sicília", size=54, color="secondary"), T(38.6, 42.8, "Rommel vai à Grécia", size=48), T(54.9, 55.8, "Não", size=60), T(56.4, 58.0, "Uma obsessão", size=52), T(60.9, 64.5, "Impossível calcular", size=50), T(69.1, 71.0, "Muitos voltaram", size=52), T(72.4, 74.0, "Faltava uma pessoa", size=48)]
c.so += [S("impacto", 7.8), S("toque", 11.9), S("toque", 12.6), S("motor", 13.8, durationMs=3600, volume=.6), S("toque", 23.0), S("impacto", 28.6), S("motor", 33.0, durationMs=3400, volume=.5), S("clique", 46.6), S("clique", 51.0), S("impacto", 54.9), S("vento", 65.0, durationMs=3500, volume=.5), S("subida", 71.3)]
c.salva()

# 10 =============================================================== o nome
c = Cap(10, 72.9, dict(already=4, alreadyPaid=[1, 2, 3]))
cena(c, "livro", 5.7, [-1.2, 1.7, 4.2], [.2, 1.5, 3.2], [0, 1.0, 0], [*escritorio("#5A4632"), bloco([1.1, 1.45, .22], [0, 1.36, .1], "#1E4A6E"), bloco([1.04, 1.4, .18], [.05, 1.36, .08], "#F2EBD9"), CARTAZ("O HOMEM QUE", 0, 1.75, .22, .95, .2, 80, "#1E4A6E"), CARTAZ("NUNCA EXISTIU", 0, 1.5, .22, .95, .2, 80, "#1E4A6E"), CARTAZ("MONTAGU, 1953", 0, .85, .22, .8, .14, 60, "#8A3A2E"), lz(0, 0, 2.2, 1.0, 8, 3, "#FFE3B0")], MD, SALA)
seq(c, ("filme", 7.5, "filme", (.5, .3, 1.0), (.5, .28, 1.15)))
c.foto("disse", 12.8, "montagu", *RT, **V)
c.motion("tarja", 15.8, P("Dossie", codigo="O CORPO", linhas=[dict(rotulo="NOME:", valor="Xxxxxxx Xxxxxxx", tarja=True), dict(rotulo="CAUSA:", valor="pneumonia"), dict(rotulo="PROMESSA:", valor="nunca contar")], carimbo="SEGREDO", carimboMs=c.r(14.0)), **R)
seq(c, ("arquivo", 20.0, "arquivo", *A3))
cena(c, "lendo", 24.2, [1.5, 1.8, 4.8], [-.2, 1.5, 3.8], [0, .95, 0], [parede("#4A3E34"), *mesa(0, .4, 2.4, .9, .6), *civil(0, -.3, "#5E7A6A", 1.7, 3), *[bloco([.44, .08, .34], [d * .85, .67 + i * .08, .4], ("#C9A96A", "#E9DFC4", "#B08A5A")[i % 3]) for d in (-1, 1) for i in range(8)], *papel(0, .64, .5, .6, .44), lz(0, 0, 1.8, .9, 9, 2.6, "#FFE9B0")], MD, SALA)
seq(c, ("papel", 26.6, "wo", *A4))
c.motion("nome", 31.3, P("TituloTrailer", .5, .48, 1, texto="GLYNDWR MICHAEL", sub="1909–1943" if 0 else "o homem dentro do uniforme", corpo=92))
seq(c, ("vila", 34.8, "aber", *A1), ("mina", 39.0, "mina", *A3), ("rua", 44.9, "mina2", *A1))
cena(c, "ninguem", 50.8, [-1.9, 1.8, 5.8], [.3, 1.5, 4.6], [0, .85, 0], [*predios(-1.6, 7, 9, .85, (1.4, 2.6), ("#3A4252", "#4A4456", "#2E3646", "#43485A")), bloco([1.5, .08, .5], [0, .48, .3], "#5A3E28"), bloco([1.5, .5, .07], [0, .8, .08], "#5A3E28"), *[bloco([.08, .46, .4], [d * .6, .24, .3], "#26282E") for d in (-1, 1)], *civil(0, .3, "#6E6656", 1.45, 3, .1), cil(.04, 2.2, .05, [1.7, 1.1, .1], "#26282E"), bola(.14, [1.7, 2.25, .1], "#FFE0A0", glow=2.4), lz(0, 1.4, 2.0, .5, 8, 3.6, "#FFD08A")], bx(7.2, 4.4, "#3A404C"), MADRUGA)
seq(c, ("kings", 57.2, "blitz4", *A1))
cena(c, "pao", 64.5, [1.2, 1.7, 4.2], [-.1, 1.4, 3.3], [0, .75, 0], [parede("#3E3A38"), bloco([1.3, .7, 1.0], [0, .37, .1], "#6B4E32"), bloco([1.36, .05, 1.06], [0, .74, .1], "#7E5E3E"), cil(.36, .03, .3, [0, .79, .15], "#D9D2C2"), *[bloco([.26, .08, .17], [x, .85, z], "#B5803E", tilt=[dict(atMs=0, value=v)]) for x, z, v in ((-.12, .2, .15), (.14, .1, -.2), (.02, .28, .1))], *[bola(.03, [.5 + i * .1, .78, .3 + (i % 2) * .08], "#B5803E") for i in range(4)], lz(0, .3, 2.2, .9, 9, 2.8, "#FFD9A0")], bx(6.8, 4.2, "#4A4642"), SALA)
seq(c, ("hospital", 68.8, "pancras", *A1))
cena(c, "tres", 72.9, [-2.0, 1.9, 5.2], [.2, 1.5, 3.9], [0, .3, 0], [*mar("#1E5E86"), *boia(0, .2, .2, 1.2, *balanca_mar(68.6, 73.2)), bola(.35, [2.4, .9, -2.1], "#FFC07A", glow=2)], SEA, AURORA)
c.tx = [T(5.9, 7.3, "O filme, 1956", size=50), T(10.3, 12.6, "Pneumonia?", size=54), T(16.0, 19.0, "1996", size=60), T(24.5, 26.4, "O nome estava lá", size=50), T(32.0, 34.6, "País de Gales", size=52), T(36.6, 38.8, "Órfão aos 15", size=52) if 0 else T(36.5, 38.8, "O pai, mineiro", size=52), T(41.3, 44.6, "Jardineiro", size=54), T(47.0, 50.5, "Sem ninguém", size=54), T(54.0, 56.9, "Perto de King's Cross", size=46), T(59.8, 62.0, "Talvez só fome", size=52), T(66.9, 68.6, "Ninguém veio", size=54)]
c.so += [S("toque", .4), S("clique", 5.8), S("carimbo", 14.0), S("passagem", 15.9), S("subida", 24.4), S("impacto", 26.9), S("vento", 45.0, durationMs=5600, volume=.6), S("toque", 59.6), S("vento", 68.8, durationMs=4000, volume=.6)]
c.salva()

# 11 =============================================================== a pedra
c = Cap(11, 47.7, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("frase", 6.8, "montagu", (.5, .24, 1.0), (.5, .18, 1.16), **V)
seq(c, ("placa", 12.8, "placa", *A4), ("huelva", 18.8, "huelva", *A1), ("pedra", 22.9, "tumba", *A3), ("linha", 31.7, "lapide", (.5, .5, 1.0), (.5, .62, 1.6)), ("serviu", 34.7, "lapide", (.5, .62, 1.6), (.5, .7, 1.9)))
cena(c, "mentira", 40.8, [1.4, 1.9, 4.4], [-.2, 1.6, 3.6], [0, .85, 0], [*escritorio("#2E4A5E"), *ate([bloco([.62, .78, .03], [-.95, 1.03, 0], "#F2EFE8"), *moca(-.95, .05, .62, 3, "#B0443A", .72)], None, 36.0), *ate([disco(.2, .05, [-.2, .9, .2], OURO), disco(.14, .06, [-.2, .9, .2], "#2E4A5E"), bola(.09, [-.2, 1.14, .2], "#CFF2FF", glow=1)], None, 37.4), *ate(carta(.4, .64, 0, .5, .7, 5), None, 38.2), *ate([*carta(1.05, .64, .1, .5, .7, 5), CARTAZ("BANCO", 1.05, 1.25, .12, .5, .16, 80)], None, 39.2), lz(0, 0, 1.9, .9, 7, 3, "#FFD9A0")], MD, SALA)
seq(c, ("nunca", 43.0, "major", (.78, .45, 2.1), (.5, .5, 1.05)), ("homem", 47.7, "praia2", (.5, .5, 1.05), (.5, .58, 1.35)))
c.tx = [T(7.0, 10.0, "Injusta", size=54), T(13.2, 16.0, "Huelva, Espanha", size=50), T(20.6, 22.7, "Só o nome falso", size=50), T(23.2, 25.0, "1997", size=60)]
c.so += [S("impacto", 7.0), S("toque", 20.4), S("carimbo", 28.2), S("clique", 36.0), S("clique", 37.4), S("clique", 38.2), S("clique", 39.2), S("vento", 43.0, durationMs=4600, volume=.7)]
c.salva()
