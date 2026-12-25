#!/usr/bin/env python3
"""Monta os storyboards de db-cooper-c01..c10 (python3 episodes/db-cooper/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
PDX, SEA, REN, MEX, TENA, ARI, WASH, HEL = [-122.6, 45.59], [-122.31, 47.45], [-119.77, 39.5], [-99.1, 19.4], [-122.76, 45.72], [-122.57, 45.95], [-122.2, 45.62], [-122.18, 46.19]
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.48, e=1.15, **z): return P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def seq(c, *itens):
    """fotos em sequência: (id, fim, imagem, de, até)"""
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
CARP, MATO, PISTA = "#7A3A34", "#2E3B2C", "#3A3F48"
B, BM, BP = bx(6.8, 4.2, CARP), bx(7.4, 4.4, MATO), bx(7.4, 4.4, PISTA)
CEUN = dict(shape="none")
def mov(o, a, b, dx=0, dy=0, dz=0): return anda(o, (a, 0, 0, 0), (b, dx, dy, dz))

# 1 ================================================================ gancho
c = Cap(1, 36.4, dict(lightAt=[18500, 21800, 24500, 29100]))
c.maq("salto", 5.6, [1.6, 1.0, 6.4], [-1.0, 1.2, 5.0], [-.5, 1.35, 0], [*jato(.5, 1.75, -.3, 1.05), *nuvens(8, .1, 1.0, 8, -1.6)], CEUN, dict(MADRUGA, background="#0A1322"), u=[-1.0, 1.4, 0], **R, **F31)
c.maq("cintura", 9.4, [1.5, 1.6, 4.8], [-.1, 1.35, 3.4], [0, .95, 0], [*cabine(), *poltrona(-2.0, -.5), *poltrona(1.9, -.6), *cooper(0, .3, 2.2), *saco(-.42, .95, .55, 1.0), cil(.36, .05, .36, [0, .84, .3], "#D9CDB0")], B, CABINE, **R, **F31)
c.maq("pula", 10.6, [1.4, 2.6, 5.6], [-.6, 1.2, 4.8], [-.2, 1.9, 0], [*mov(paraquedas(0, 2.3, 0, 1.2), 9.4, 13.5, -.6, -2.0), *nuvens(9, .0, .7, 8, -1.8), *mov(jato(1.4, 3.0, -1.6, .6), 9.4, 13.4, 2.4, .1)], CEUN, MADRUGA, u=[-.3, 1.1, 0], **R, **F31)
seq(c, ("ano", 13.4, "pdxnoite2", *A1))
seq(c, ("quem", 16.3, "retrato", (.27, .4, 1.5), (.27, .45, 1.15)), ("chao", 18.5, "nevoa", *A1), ("q_aviao", 21.8, "escada", (.5, .5, 1.05), (.68, .55, 1.5)))
c.motion("q_lugar", 24.5, P("Mapa", tema="satelite", inclina=20, camera=[dict(atMs=0, lon=-121.6, lat=45.6, graus=14), dict(atMs=2900, lon=-122.3, lat=45.8, graus=6)], pinos=[dict(em=ARI, texto="AQUI?", emMs=300), dict(em=WASH, texto="OU AQUI?", emMs=1300)]))
c.maq("q_menino", 27.2, [1.6, 2.0, 5.0], [-.2, 1.5, 3.6], [0, .4, .2], [bloco([7.0, .06, 1.6], [0, .05, -1.4], "#2E6A8E"), *civil(-.1, -.1, "#D3342B", 1.25, 1), *monte(1.5, -.3, .4, "#D9BE8A"), *monte(-1.8, .2, .34, "#D9BE8A"), *maco(.5, .1, .75, 1.0, True), *maco(.85, .08, .6, .9, True), CARTAZ("?", .7, .85, .5, .4, .4, 170, "#2E7E8E", fromMs=k(25.6))], bx(7.0, 4.2, "#D2B27A"), CEU2, **R, **F31)
seq(c, ("areia", 29.1, "barco", (.5, .7, 1.0), (.5, .75, 1.4)))
c.maq("gravata", 36.4, [1.7, 1.6, 4.6], [-.15, 1.25, 2.9], [0, .8, -.1], [*cabine(), *poltrona(0, 0, 1.4), *poltrona(-1.9, -.2, 1.3), *poltrona(1.9, -.2, 1.3), *gravata(0, 1.12, .0, 1.25), lz(0, 0, 2.2, 1.2, 6, 3.4, "#FFD9A0", fromMs=k(32.8))], B, CABINE, **R, **F31)
c.tx = [T(.4, 3.2, "O voo 305", size=54), T(6.6, 9.2, "US$ 200 mil", size=56), T(10.8, 13.1, "1971", size=60), T(14.2, 16.1, "Quem era?", size=54, color="secondary"), T(19.0, 21.6, "Como ele sabia?", size=54), T(30.3, 32.6, "Quase sem pistas", size=52), T(33.2, 36.0, "Esqueceu a gravata", size=52, color="secondary")]
c.so += [S("vento", .1, durationMs=5200), S("passagem", 5.5), S("impacto", 9.4), S("vento", 9.6, durationMs=3400), S("toque", 18.6), S("toque", 21.9), S("toque", 24.6), S("impacto", 33.0)]
c.salva()

# 2 ================================================================ o passageiro
c = Cap(2, 50.2, dict(already=4))
c.motion("data", 4.4, P("CartaoData", .5, .5, 1.25, semana="quarta-feira", dia="24", mes="novembro de 1971", abreMs=700))
seq(c, ("pdx", 7.2, "pdx", *A1))
c.maq("compra", 14.4, [-2.0, 1.8, 5.6], [.4, 1.5, 4.3], [0, .85, 0], [bloco([6.8, 2.9, .1], [0, 1.45, -1.6], "#C9D2D6"), bloco([3.4, .9, .7], [.3, .47, -.5], "#C22A24"), bloco([3.6, .06, .8], [.3, .95, -.5], "#F2EFE8"), *comissaria(.8, -1.1, 1.75), *cooper(-.6, .5, 1.75), bloco([.5, .34, .16], [-1.15, .4, .55], "#1A1B20"), CARTAZ("NORTHWEST", .4, 1.86, -1.5, 2.6, .44, 160), bloco([.34, .02, .16], [.0, 1.0, -.35], "#A9C79A", fromMs=k(10.0))], bx(6.8, 4.2, "#9A9488"), DIA, **R, **F31)
c.motion("bilhete", 20.7, FI(c, "bilhete", 1000, 540, "Passagem real, arquivo do FBI", x=.5, y=.47, e=1.0, zoom=1.1))
seq(c, ("aviao", 25.2, "aviao", (.4, .5, 1.35), (.6, .5, 1.6)))
c.maq("sem_revista", 28.9, [1.9, 1.8, 5.4], [-.3, 1.5, 4.6], [0, .85, 0], [bloco([6.8, 2.9, .1], [0, 1.45, -1.6], "#B9C6CC"), *mov(cooper(-1.9, .5, 1.7), 25.2, 28.9, 2.6), *mov([bloco([.46, .32, .16], [-1.45, .4, .7], "#1A1B20")], 25.2, 28.9, 2.6), host("padrao", [1.75, .02, -.3], (0, "parado"), (27.0, "apontando"), scale=1.0, lit=.5, flip=True), CARTAZ("REVISTA: NENHUMA", -.4, 1.8, -1.5, 3.0, .44, 150, "#2E7E8E")], bx(6.8, 4.2, "#9A9488"), DIA, **R, **F31)
c.maq("fila18", 33.6, [2.2, 1.7, 5.0], [-.2, 1.4, 3.6], [0, .85, 0], [*cabine(noite=False), *poltrona(-1.7, .0, 1.3), *poltrona(0, .0, 1.3), *poltrona(1.7, .0, 1.3), *cooper(0, .12, 1.7, .3), bloco([.5, .34, .16], [.62, .3, .5], "#1A1B20"), cil(.07, .16, .06, [.42, .84, .3], "#D9962E", glow=.5, fromMs=k(31.2))], B, CABINE, **R, **F31)
c.maq("bilhetinho", 43.3, [-1.9, 1.7, 5.0], [.3, 1.4, 3.7], [.3, .9, 0], [*cabine(noite=False), *poltrona(-.6, 0, 1.3), *poltrona(-2.2, 0, 1.3), *cooper(-.6, .12, 1.7, .3), *comissaria(.9, .3, 1.75), *mov([bloco([.3, .02, .2], [-.15, 1.02, .5], "#FFFFFF", glow=.4)], 34.5, 37.0, .75, -.05), bloco([.34, .28, .16], [1.3, .55, .6], "#7A2E2A"), CARTAZ("555-0199?", 1.35, 1.72, .1, 1.1, .36, 150, "#D9962E", fromMs=k(40.0))], B, CABINE, **R, **F31)
c.motion("bomba", 50.2, P("Baloes", .5, .46, 1.25, corpo=38, largura=760, itens=[dict(texto="Moça, é melhor olhar esse bilhete.", lado="e", emMs=c.r(44.9)), dict(texto="Eu tenho uma bomba.", lado="e", emMs=c.r(47.7))]))
c.tx = [T(5.0, 7.0, "Portland, EUA", size=54), T(10.2, 11.7, "Em dinheiro", size=52), T(12.6, 14.2, "Dan Cooper", size=54), T(21.0, 22.7, "Voo de 30 minutos", size=52), T(29.2, 31.0, "Última fila", size=54), T(35.8, 37.3, "Florence Schaffner", size=48), T(38.0, 39.7, "Guardou sem ler", size=52)]
c.so += [S("carimbo", 1.6), S("toque", 10.1), S("carimbo", 14.6), S("motor", 20.8, durationMs=4200, volume=.6), S("toque", 27.0), S("clique", 31.3), S("toque", 34.0), S("toque", 40.0), S("toque", 44.9), S("impacto", 47.8)]
c.salva()

# 3 ================================================================ o resgate
c = Cap(3, 67.2, dict(already=4))
c.maq("maleta", 5.7, [-1.4, 2.2, 4.0], [.3, 1.7, 2.9], [0, .8, 0], [*cabine(noite=False), *mesa(0, .1, 2.0, 1.1, .5, "#6B4830"), *maleta(0, .62, .1, 1.25), *cooper(-1.7, -.6, 1.9)], B, CABINE, **R, **F31)
seq(c, ("dinam", 11.5, "dinamite", (.5, .5, 1.0), (.55, .75, 1.35)))
c.maq("notas20", 18.7, [2.0, 2.3, 5.2], [-.3, 1.7, 4.0], [0, .5, 0], [*pilha(0, -.2, 5, 4, 5, 1.0), bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#39495E"), CARTAZ("US$ 200 MIL", 0, 1.82, -1.5, 2.8, .48, 170, "#2E7A4A"), host("padrao", [2.3, .02, .1], (0, "parado"), (16.0, "em_panico"), scale=.95, lit=.5, flip=True)], bx(6.8, 4.2, "#4A5468"), DIA, **R, **F31)
c.maq("quatro", 23.8, [-1.9, 1.7, 5.4], [.3, 1.4, 4.2], [0, .6, 0], [*cabine(), *[p for i in range(4) for p in ate(mochila(-1.8 + i * 1.2, .02, .2, 1.35, ("#6E7A4A", "#6E7A4A", "#B5862E", "#B5862E")[i]), 19.0 + i * .5)]], B, CABINE, **R, **F31)
c.maq("defeito", 27.7, [1.4, 1.5, 4.6], [-.2, 1.3, 3.4], [0, .8, 0], [*cabine(), *cooper(-.8, .1, 1.8), *mochila(.8, .02, .3, 1.7), *risco(.8, .62, .72, .9, fromMs=k(25.6)), CARTAZ("COM DEFEITO", .8, 1.55, .2, 1.7, .4, 150, fromMs=k(25.6))], B, CABINE, **R, **F31)
c.maq("refem", 34.2, [-1.8, 1.7, 5.2], [.3, 1.5, 4.2], [0, .85, 0], [*cabine(), *cooper(-1.1, .3, 1.8), *mochila(-1.75, .02, .5, 1.1), *comissaria(.2, .1, 1.75), *mochila(.75, .02, .5, 1.1), CARTAZ("E SE ELE LEVAR ELA?", .4, 1.85, -1.38, 3.2, .42, 150), host("jornalista", [2.1, .02, -.3], (0, "em_panico"), scale=.95, lit=.5, flip=True)], B, CABINE, **R, **F31)
c.motion("voltas", 36.0, P("Mapa", tema="satelite", inclina=22, camera=[dict(atMs=0, lon=-122.4, lat=46.6, graus=9), dict(atMs=2600, lon=-122.35, lat=47.4, graus=3.4)], rotas=[dict(de=PDX, ate=SEA, curva=.1, emMs=200, durMs=1500, icone="aviao")], pinos=[dict(em=PDX, texto="Portland", emMs=100), dict(em=SEA, texto="Seattle", emMs=1500)]))
seq(c, ("seattle71", 38.5, "seattle", (.5, .6, 1.0), (.5, .4, 1.15)), ("seattle", 41.4, "seattle2", *A1))
c.maq("revista", 46.8, [2.0, 1.8, 5.4], [-.3, 1.5, 4.2], [0, .85, 0], [*cabine(), *poltrona(-1.2, 0, 1.3), *poltrona(-2.6, 0, 1.3), *cooper(-1.2, .12, 1.7, .3), bloco([.5, .34, .16], [-.6, .3, .6], "#D3342B", glow=.5), *mov(civil(2.4, .3, "#C9A24B", 1.7, 1), 41.4, 43.6, -1.6), *[bloco([.32, .42, .03], [.55 + i * .42, 1.35, -1.38], ("#4C8FD6", "#F2C230", "#3FA35B")[i]) for i in range(3)], CARTAZ("BOMBA", -.6, .8, .7, .7, .26, 130, fromMs=k(44.7))], B, CABINE, **R, **F31)
c.motion("dezmil", 50.5, P("Contador", .5, .48, 1.35, valor=10000, rotulo="notas de 20 dólares", durMs=2300))
seq(c, ("hoover", 53.1, "hoover", (.5, .25, 1.0), (.5, .22, 1.1)))
c.maq("foto", 56.9, [-1.6, 2.1, 4.8], [.3, 1.7, 3.6], [0, .6, 0], [bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#4A4036"), *mesa(0, .1, 2.6, 1.1, .5), *[p for i in range(3) for p in maco(-.9 + i * .3, .58 + i * .11, .1, 1.0)], bloco([.7, .02, .32], [.35, .55, .15], "#A9C79A"), cil(.03, .9, .03, [.35, 1.35, -.4], "#26282E"), bloco([.34, .26, .3], [.35, 1.55, .0], "#26282E"), cil(.09, .14, .09, [.35, 1.36, .05], "#0E0F13"), *[lz(0, .35, 1.2, .5, 16, 3, "#FFFFFF", fromMs=k(53.3 + i * .75), untilMs=k(53.3 + i * .75 + .13)) for i in range(5)], host("jornalista", [1.95, .02, -.4], (0, "apontando"), scale=1.0, lit=.5, flip=True)], B, SALA, **R, **F31)
seq(c, ("pousou", 58.7, "nwo251", (.5, .6, 1.3), (.6, .6, 1.05)))
c.maq("troca", 61.9, [2.2, 1.9, 6.0], [-.4, 1.7, 5.2], [0, .9, 0], [*jato(-.6, 1.25, -.8, .95, False), *mov(saco(1.9, .3, .9, 1.3), 58.7, 60.4, -1.3, .5, -.6), *[p for i in range(4) for p in mov(civil(.6 + i * .1, .4 + i * .15, ("#4C7FB0", "#5E8E5A", "#C9A24B", "#8A5A9E")[i], 1.0, i), 59.6, 62.0, .9 + i * .45)]], BP, MADRUGA, **R, **F31)
c.maq("gorjeta", 67.2, [-1.6, 1.6, 4.8], [.2, 1.4, 3.7], [0, .9, 0], [*cabine(), *cooper(-.7, .2, 1.8), *comissaria(.7, .1, 1.75), *comissaria(1.6, -.2, 1.7, "#5A3A28"), *mov(maco(-.3, 1.0, .6, .8), 62.0, 64.6, .5), *risco(.3, 1.05, .8, .5, fromMs=k(64.8))], B, CABINE, **R, **F31)
c.tx = [T(3.7, 5.6, "8 cilindros vermelhos", size=48), T(6.8, 9.3, "Só sinalizadores?", size=52), T(16.2, 18.5, "Hoje: US$ 1,6 milhão", size=48), T(20.7, 23.4, "4 paraquedas", size=56), T(50.8, 52.8, "J. Edgar Hoover, FBI", size=48), T(39.3, 41.2, "“Pequeno defeito”", size=52), T(62.2, 64.6, "Ofereceu gorjeta", size=52)]
c.so += [S("clique", .3), S("toque", 3.7), S("impacto", 12.8), *[S("clique", 19.0 + i * .5) for i in range(4)], S("carimbo", 25.6), S("motor", 34.4, durationMs=3400, volume=.6), S("toque", 43.6), S("toque", 44.7), *[S("clique", 53.3 + i * .75) for i in range(5)], S("motor", 56.9, durationMs=2200, volume=.5), S("toque", 64.8)]
c.salva()

# 4 ================================================================ a escada (paga 1)
c = Cap(4, 61.4, dict(already=4))
c.motion("ordens", 13.2, P("Etapas", .5, .5, 1.15, titulo="ORDENS DE VOO", passos=[dict(rotulo=x, conteudo=txt(y, 40), emMs=c.r(a)) for x, y, a in (("Rumo", "MÉXICO", 4.3), ("Altura", "3 mil m", 6.0), ("Ritmo", "LENTO", 8.5), ("Asas", "15°", 11.6))]))
seq(c, ("b727", 17.5, "nwo251", (.45, .55, 1.0), (.4, .55, 1.4)), ("cauda", 21.0, "escada", (.5, .5, 1.05), (.7, .6, 1.7)))
c.motion("perfil", 26.3, FI(c, "sduct", 1080, 372, "Desenho do 727, de lado", x=.5, y=.44, e=1.0), P("Rabisco", .79, .44, 1.0, tipo="circulo", largura=260, altura=230, cor="#D3342B", durMs=700, ini=900))
c.maq("perigo", 30.2, [2.2, 1.6, 6.0], [-.6, 1.4, 5.0], [-.4, 1.0, 0], [*jato(.6, 1.3, -.4, 1.05), host("jornalista", [2.4, .02, 1.2], (0, "em_panico"), scale=.8, lit=.5, flip=True), CARTAZ("PERIGOSO!", 1.9, 1.75, -.9, 1.7, .4, 150, fromMs=k(27.4))], BP, MADRUGA, **R, **F31)
c.foto("faca", 33.9, "retrato", (.77, .42, 1.3), (.77, .4, 1.7), **V)
c.maq("botao", 39.6, [-1.5, 1.6, 4.4], [.2, 1.4, 3.2], [0, 1.0, 0], [*cabine(), bloco([.7, .9, .08], [.5, 1.2, -1.2], "#8A939C"), bloco([.18, .34, .1], [.5, 1.15, -1.1], "#D3342B", glow=.8), bloco([.56, .16, .03], [.5, 1.52, -1.14], "#F2C230"), *cooper(-.4, .0, 1.8), CARTAZ("SÓ ABRE DAQUI", .9, 1.95, -1.38, 2.2, .36, 150, "#2E7E8E")], B, CABINE, **R, **F31)
seq(c, ("cabine", 44.7, "cabine", (.5, .5, 1.0), (.5, .5, 1.35)))
c.motion("resposta", 48.5, P("Investigacao", .5, .5, 1.0, pistas=[dict(x=260, y=130, giro=-4, emMs=0, conteudo=c.fig("escada", .6, .5)), dict(x=700, y=150, giro=3, emMs=700, conteudo=c.fig("retrato", .27, .45, 1.6))], fios=[dict(de=0, ate=1, emMs=1300)]))
c.motion("vietna", 51.5, P("Mapa", tema="satelite", inclina=24, camera=[dict(atMs=0, lon=104, lat=16, graus=46), dict(atMs=3200, lon=104, lat=17, graus=24)], territorios=[dict(paises=["Vietnam", "Laos"], emMs=300, durMs=900, cor=RED, origem=[104, 18])], pinos=[dict(em=[106, 16.5], texto="Vietnã", emMs=500)]))
c.maq("cia", 56.7, [2.0, 1.4, 6.0], [-.6, 1.6, 5.2], [0, 1.4, 0], [*jato(.7, 2.0, -.6, .9, True, "#9AA4AE", "#6E7A86"), *[p for i in range(3) for p in ate(mov(paraquedas(-1.3 - i * .75, 1.4 - i * .1, -.2 + i * .3, .6, ("#E9E4D4", "#4E5E3A")), 51.6 + i * .7, 57, -.3, -.9), 51.6 + i * .7)], *[modelo("lp.tree_palm", [x, .02, -1.2], 1.0) for x in (-3.0, -1.8, 1.9, 3.0)]], bx(7.4, 4.4, "#2F4A30"), dict(DIA, background="#24405A"), **R, **F31)
c.motion("ja_viu", 61.4, P("Suspeitos", qtd=5, alvo=2, alvoMs=1500, texto="ALGUÉM QUE JÁ VIU?"))
c.tx = [T(15.2, 17.2, "Boeing 727", size=56), T(17.8, 20.6, "Escada na cauda", size=52), T(31.0, 33.6, "“Dá para fazer. Faça.”", size=48), T(40.3, 42.2, "Nem eles sabiam", size=52), T(52.0, 56.2, "A CIA já fazia isso", size=50)]
c.so += [S("toque", 4.3), S("toque", 6.0), S("toque", 8.5), S("toque", 11.6), S("impacto", 17.6), S("carimbo", 27.4), S("carimbo", 31.0), S("clique", 36.0), S("impacto", 45.0), S("motor", 51.6, durationMs=4600, volume=.6)]
pay(c, (1, 46.0)); c.salva()

# 5 ================================================================ o salto
c = Cap(5, 66.8, dict(already=4, alreadyPaid=[1]))
c.maq("decola", 2.2, [2.4, 1.0, 6.2], [-.4, 1.4, 5.4], [0, 1.1, 0], [*mov(jato(-1.0, .7, -.5, .9, False), 0, 2.4, 1.0, .5), *[bola(.05, [-3.4 + i * .75, .08, .7], "#FFC46B", glow=3) for i in range(10)], *pinhal(-1.9, 7, 7.2, .8)], BP, MADRUGA, **R, **F31)
seq(c, ("tripula", 5.3, "trip2", (.5, .4, 1.05), (.55, .35, 1.3)))
seq(c, ("tina", 9.0, "trip", (.55, .35, 1.2), (.72, .35, 1.7)))
c.maq("implora", 14.9, [-1.7, 1.6, 4.8], [.3, 1.4, 3.7], [0, .9, 0], [*cabine(), *cooper(-.8, .1, 1.8), *comissaria(.8, .3, 1.7), bloco([.55, .4, .18], [-.25, .5, .7], "#1A1B20"), CARTAZ("LEVE A BOMBA", 1.0, 1.8, -.4, 1.8, .38, 150, fromMs=k(9.9))], B, CABINE, **R, **F31)
c.maq("cortina", 22.8, [.2, 1.6, 6.0], [0, 1.4, 3.4], [0, 1.0, -.4], [*cabine(), *poltrona(-1.5, -.4, 1.2), *poltrona(1.5, -.4, 1.2), *cooper(0, -.2, 1.9), *saco(-.36, .85, .1, .9, fromMs=k(20.0)), cil(.31, .05, .31, [0, .74, -.2], "#D9CDB0", fromMs=k(20.6)), *[bloco([.22, 2.5, .1], [s * (1.5 + i * .24), 1.27, 1.3], "#5A2A3A" if i % 2 else "#6E3446") for s in (-1, 1) for i in range(5)]], B, dict(CABINE, ambient=.55), **R, **F31)
seq(c, ("luz", 27.8, "engenheiro", (.5, .5, 1.05), (.45, .4, 1.7)))
c.motion("interfone", 33.7, P("Baloes", .5, .46, 1.25, corpo=38, largura=760, itens=[dict(texto="Precisa de ajuda aí atrás?", lado="d", emMs=c.r(28.9)), dict(texto="Não.", lado="e", emMs=c.r(32.0))]))
c.maq("tranco", 40.2, [2.0, 1.3, 6.4], [-1.0, 1.1, 4.8], [-.4, 1.3, 0], [*mov(jato(.6, 1.6, -.3, 1.05), 35.2, 35.7, 0, .3), *ate(mov(cooper(-1.55, .75, -.2, .8), 35.6, 38.6, -1.4, -1.6), 35.6), *nuvens(7, .0, .6, 8, -1.7)], CEUN, MADRUGA, u=[-.9, 1.2, 0], **R, **F31)
c.maq("frio", 45.0, [-1.6, 1.8, 5.2], [.4, 1.5, 4.0], [0, 1.4, 0], [*mov(cooper(0, .8, 0, 1.9), 40.2, 48.2, .15, -.25), *[bloco([.5, .015, .015], [round(-3 + (i * 1.37) % 6, 2), round(.3 + (i * .53) % 2.2, 2), .4 - (i % 3) * .5], "#9CC4E8", glow=.6) for i in range(16)], CARTAZ("-9 °C", -1.35, 1.8, -.2, 1.1, .44, 170, "#2E7E8E", fromMs=k(41.0)), CARTAZ("277 km/h", 1.45, 1.8, -.2, 1.5, .44, 170, "#2E7E8E", fromMs=k(42.8)), *nuvens(6, .0, .6, 8, -1.8)], CEUN, dict(MADRUGA, ambient=1.1), **R, **F31)
seq(c, ("sapato", 48.1, "mocassim", (.6, .55, 1.0), (.75, .6, 1.4)))
seq(c, ("cacas", 51.2, "f106", *A1))
c.motion("radar", 54.9, P("Radar", .5, .5, 1.25, tamanho=480, cor="#58D68D", voltaMs=1900, alvos=[dict(ang=20, dist=.35, rotulo="voo 305")]))
seq(c, ("reno", 58.1, "reno2", *A3))
c.maq("cerco", 60.2, [2.4, 1.8, 6.2], [1.0, 1.6, 5.6], [0, .9, 0], [*jato(0, 1.15, -.7, .95), *carro(-2.2, .9, 1.0, "#22334E"), *carro(1.9, 1.1, 1.0, "#22334E"), *giro(58.0, 60.4, 1.9, 1.1, 1.3)], BP, MADRUGA, **R, **F31)
c.maq("sobrou", 62.7, [-1.7, 1.7, 4.4], [.1, 1.4, 3.4], [-.3, .55, 0], [*cabine(), *poltrona(1.5, -.3, 1.3), *mochila(-.9, .02, .3, 1.5), *mochila(.2, .02, .5, 1.5, "#B5862E"), CARTAZ("SOBROU ISTO", -.3, 1.85, -1.38, 2.2, .4, 150, "#2E7E8E")], B, CABINE, **R, **F31)
seq(c, ("bitucas", 64.2, "bitucas", (.5, .5, 1.0), (.55, .5, 1.3)))
c.maq("deixou", 66.8, [.9, 1.5, 3.6], [-.1, 1.25, 2.8], [0, .9, -.1], [*cabine(), *poltrona(0, 0, 1.4), *poltrona(-1.9, -.2, 1.3), *gravata(0, 1.12, .0, 1.25), lz(0, 0, 2.2, 1.2, 6, 3.4, "#FFD9A0")], B, CABINE, **R, **F31)
c.tx = [T(5.6, 8.7, "Tina Mucklow", size=54), T(18.6, 21.4, "A última vez", size=52), T(23.0, 25.8, "20h00: a escada desce", size=46), T(33.9, 36.2, "20h13", size=56, color="secondary"), T(45.3, 47.8, "De terno e sapato", size=50), T(49.5, 51.0, "2 caças", size=56), T(55.1, 57.8, "Reno: 23h02", size=52)]
c.so += [S("motor", .1, durationMs=4800), S("toque", 9.9), S("toque", 20.1), S("clique", 23.9), S("subida", 26.0, durationMs=1700, volume=.6), S("toque", 28.9), S("toque", 32.0), S("impacto", 35.2), S("vento", 35.6, durationMs=9000), S("motor", 48.2, durationMs=2800), S("toque", 51.4), S("impacto", 60.6, volume=.6), S("impacto", 64.3)]
c.salva()

# 6 ================================================================ a caçada (paga 2)
c = Cap(6, 75.2, dict(already=4, alreadyPaid=[1]))
c.motion("jornal", 8.1, P("Jornal", manchete="POLÍCIA PROCURA D. B. COOPER", nome="O DIÁRIO", data="Novembro de 1971", linhaFina="Sequestrador pulou do avião com 200 mil dólares", marcaMs=c.r(4.2), circulaMs=c.r(5.2), camera=[dict(atMs=0, x=450, y=420, zoom=1.0), dict(atMs=c.r(4.0), x=450, y=330, zoom=1.35), dict(atMs=8000, x=450, y=330, zoom=1.5)]), **R)
c.motion("nome", 12.6, P("ListaRiscada", .5, .48, 1.35, largura=640, itens=[dict(texto="D. B. Cooper", emMs=200, riscaMs=2200), dict(texto="Dan Cooper", emMs=1200)]))
c.motion("retrato", 17.8, FI(c, "compb73", 420, 560, "Retrato falado do FBI, 1973", x=.33, y=.48, e=1.0, zoom=1.05), FI(c, "retrato", 560, 400, "O primeiro, de 1971", x=.7, y=.48, e=1.0))
c.maq("helis", 21.3, [-2.2, 1.7, 6.2], [.4, 1.5, 5.4], [0, 1.0, 0], [*pinhal(-1.6, 9, 7.0, 1.5), *pinhal(.4, 5, 7.0, 1.0, 8), *helico(-1.6, 2.1, -.2, .9, (17.6, 0, 0, 0), (21.4, 2.4, -.1, 0)), *helico(1.4, 1.75, .3, .7, (17.6, 0, 0, 0), (21.4, -1.6, .15, 0))], BM, FRIO, **R, **F31)
c.maq("soldados", 25.6, [2.0, 1.7, 5.6], [-.3, 1.4, 4.6], [0, .7, 0], [*pinhal(-1.6, 9, 7.0, 1.7), *[p for i in range(6) for p in mov(civil(-2.4 + i * .85, .3 + (i % 2) * .55, "#55613A", 1.35, i), 21.3, 25.7, .7)], CARTAZ("36 DIAS", 1.7, 1.72, -.9, 1.5, .42, 160, "#2E7E8E", fromMs=k(23.1))], BM, FRIO, **R, **F31)
seq(c, ("lago", 28.5, "merwin", (.5, .4, 1.1), (.5, .6, 1.35)), ("sr71", 33.4, "sr71", (.5, .5, 1.0), (.5, .5, 1.15)))
c.maq("botao", 36.7, [0, 3.4, 5.6], [0, 2.4, 4.0], [0, .1, .1], [cil(2.9, .06, 2.9, [0, .05, 0], "#2E6A3A"), bloco([.04, .02, 3.0], [0, .1, 0], "#E9E4D4"), cil(.5, .02, .5, [0, .09, 0], "#2E6A3A"), *[bloco([.1, .7, 3.4], [s * 2.6, .4, 0], "#4A5468") for s in (-1, 1)], *[bloco([5.2, .7, .1], [0, .4, -1.8], "#4A5468")], cil(.08, .03, .08, [.9, .12, .5], "#D3342B", glow=.9), host("explorador", [-1.0, .06, .4], (0, "segurando"), scale=.7, lit=.5), lz(0, -.6, 1.2, 1.2, 5, 2.6, "#FFE3A0")], bx(6.4, 4.4, "#1E2430"), dict(FRIO, ambient=.45), **R, **F31)
seq(c, ("nada", 40.6, "lewis", *A1))
c.motion("vento", 48.3, P("Mapa", tema="satelite", inclina=18, camera=[dict(atMs=0, lon=-122.4, lat=46.2, graus=5), dict(atMs=7600, lon=-122.4, lat=45.8, graus=2.6)], rotas=[dict(de=SEA, ate=[-122.62, 45.3], curva=.03, emMs=200, durMs=2600, icone="aviao")], pinos=[dict(em=ARI, texto="Busca", sub="1ª conta", emMs=c.r(43.4), lado="esquerda")]))
seq(c, ("comandante", 52.3, "trip2", (.45, .4, 1.15), (.35, .35, 1.6)))
c.motion("refez", 57.6, P("Mapa", tema="satelite", inclina=18, camera=[dict(atMs=0, lon=-122.4, lat=45.8, graus=2.6), dict(atMs=5200, lon=-122.35, lat=45.78, graus=1.7)], pinos=[dict(em=ARI, texto="Procuraram", emMs=0, lado="esquerda"), dict(em=WASH, texto="Era aqui", emMs=c.r(54.6))], rotas=[dict(de=ARI, ate=WASH, curva=.2, emMs=c.r(53.4), durMs=1100)]))
seq(c, ("washougal", 60.6, "washougal", *A2), ("vulcao", 64.4, "helens2", (.5, .7, 1.0), (.5, .4, 1.3)), ("cinza", 66.7, "toutle", *A1), ("morreu", 70.5, "compb", (.26, .4, 1.3), (.26, .4, 1.6)), ("outros", 75.2, "gorge", *A3))
c.tx = [T(13.4, 16.8, "O rosto do caso", size=50), T(25.9, 28.2, "Um submarino, aqui", size=50), T(28.9, 32.9, "SR-71: 5 voos", size=54), T(37.0, 40.2, "Nem um fio", size=56), T(41.0, 42.9, "Pergunta 2", size=54, color="secondary"), T(48.8, 52.0, "“Era mais a leste”", size=50), T(59.4, 60.5, "Nada", size=58), T(61.3, 64.2, "Santa Helena, 1980", size=50), T(67.6, 71.6, "Morreu na queda?", size=52)]
c.so += [S("clique", 4.2), S("toque", 6.4), S("impacto", 10.4, volume=.7), S("motor", 17.8, durationMs=3400), S("toque", 23.1), S("motor", 28.6, durationMs=3600, volume=.6), S("toque", 33.4), S("vento", 36.8, durationMs=3400), S("impacto", 42.0), S("toque", 46.5), S("carimbo", 54.7), S("impacto", 62.9), S("vento", 63.0, durationMs=3400), S("subida", 72.0, durationMs=2000, volume=.6)]
pay(c, (2, 54.9)); c.salva()

# 7 ================================================================ os imitadores
c = Cap(7, 75.8, dict(already=4, alreadyPaid=[1, 2]))
c.motion("quinze", 8.8, P("Gente", .5, .48, 1.3, total=15, acesos=5, colunas=5, acendeMs=c.r(6.6), durMs=1500, cor="#FF5A50"))
c.maq("vivos", 11.4, [1.8, 1.5, 6.0], [-.3, 1.3, 5.0], [0, 1.0, 0], [*[p for i in range(5) for p in mov(paraquedas(-2.4 + i * 1.2, .9 + (i % 2) * .3, -.4 + (i % 3) * .3, .72, ("#E9E4D4", ("#D3342B", "#F2C230", "#3FA35B", "#4C8FD6", "#D9962E")[i])), 8.8, 11.4, 0, -.8)], *pinhal(-1.9, 7, 7.2, .8)], bx(7.4, 4.4, "#6E7A4A"), dict(DIA, background="#2A4A68"), **R, **F31)
c.motion("mcnally", 17.3, FI(c, "mcnally", 900, 520, "McNally: o retrato falado e ele", x=.5, y=.46, e=1.0))
c.maq("veste", 20.9, [-1.7, 1.6, 4.8], [.2, 1.4, 3.8], [0, .9, 0], [*cabine(), *civil(-.5, .3, "#4C7FB0", 1.8, 1), *mochila(-.5, .55, .75, .9, "#B5862E"), host("jornalista", [1.4, .02, .0], (0, "apontando"), scale=1.05, lit=.5, flip=True), CARTAZ("ESSA ALÇA VAI ONDE?", -.2, 1.88, -1.38, 3.2, .4, 150, "#2E7E8E")], B, CABINE, **R, **F31)
c.maq("perdeu", 24.8, [1.6, 1.8, 5.4], [-.3, 1.4, 4.6], [0, 1.1, 0], [*mov(paraquedas(-.6, 1.0, 0, 1.0), 20.9, 24.8, 0, -.8), *mov(saco(.6, 2.2, .2, 1.1), 20.9, 24.0, .8, -1.9), *[bloco([.22, .01, .1], [round(.5 + (i * .37) % 2.0, 2), round(.4 + (i * .29) % 1.9, 2), .3], "#A9C79A", tilt=[dict(atMs=0, value=.4 * (i % 5))]) for i in range(12)]], bx(7.4, 4.4, "#6E7A4A"), MADRUGA, **R, **F31)
seq(c, ("agente", 28.2, "compb2", (.26, .4, 1.3), (.72, .4, 1.5)))
c.motion("chance", 32.8, P("AnelBrilho", .5, .48, 1.35, ate=50, durMs=2200, sufixo="%", rotulo="chance de ter sobrevivido"))
c.motion("mccoy", 41.0, FI(c, "mccoy", 440, 560, "Richard McCoy", x=.3, y=.47, e=1.0), FI(c, "retrato", 480, 480, "Cooper", x=.7, y=.47, e=1.0, zoom=2.0))
c.motion("idade", 46.9, P("Dossie", .5, .49, 1.15, codigo="COMPARAÇÃO", linhas=[dict(rotulo="McCoy", valor="29 anos"), dict(rotulo="Cooper", valor="uns 45 anos")], carimbo="DESCARTADO", carimboMs=c.r(44.6)), **R)
c.maq("presos", 52.7, [-2.0, 1.7, 5.8], [.3, 1.5, 4.8], [0, .9, 0], [bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#4A5468"), *[p for i in range(5) for p in civil(-2.3 + i * .75, -.2, "#D9962E", 1.55, i)], *[cil(.03, 2.2, .03, [-2.75 + i * .3, 1.1, .35], "#1C1E22") for i in range(13)], bloco([3.8, .06, .06], [-.9, 2.2, .35], "#1C1E22"), cil(.5, .03, .5, [2.0, .04, .2], "#F2C230", glow=.4, fromMs=k(50.8)), CARTAZ("?", 2.0, .9, .2, .8, .8, 260, fromMs=k(50.8))], bx(6.8, 4.2, "#3A3F48"), FRIO, **R, **F31)
c.maq("detector", 56.0, [1.9, 1.7, 5.4], [-.3, 1.5, 4.4], [0, .9, 0], [bloco([6.8, 2.9, .1], [0, 1.45, -1.6], "#B9C6CC"), *[bloco([.16, 2.0, .5], [s * .6, 1.02, .1], "#8A939C") for s in (-1, 1)], bloco([1.36, .2, .5], [0, 2.02, .1], "#5A6270"), bola(.06, [0, 2.02, .38], "#FF3B30", glow=3), *mov(civil(-1.8, .1, "#4C7FB0", 1.6, 1), 52.9, 55.6, 1.8), *civil(-2.6, .2, "#C9A24B", 1.6, 3), host("padrao", [1.9, .02, -.2], (0, "apontando"), scale=1.0, lit=.5, flip=True), CARTAZ("1973: TODO MUNDO", -1.6, 1.85, -1.5, 2.6, .4, 150)], bx(6.8, 4.2, "#9A9488"), DIA, **R, **F31)
seq(c, ("revista", 59.2, "seaseg", (.4, .6, 1.0), (.5, .7, 1.35)))
seq(c, ("aleta", 67.1, "vane", (.5, .5, 1.0), (.55, .5, 1.7)))
c.motion("oito", 72.3, P("LinhaDoTempo", .5, .5, 1.1, paradas=[dict(ano=1971, titulo="O salto", emMs=300), dict(ano=1976, titulo="Nada", emMs=2000), dict(ano=1980, titulo="A fogueira", emMs=4300)]))
c.maq("fogueira", 75.8, [1.2, 1.4, 5.0], [-.2, 1.2, 4.0], [0, .5, 0], [bloco([7.0, .06, 1.4], [0, .05, -1.5], "#1E4A6A"), modelo("lp.log", [-.2, .02, .3], .22, .5), modelo("lp.log", [.2, .02, .35], .22, -.6), *civil(-1.3, .0, "#4C7FB0", 1.7, 1), *civil(1.4, -.1, "#8A5A9E", 1.65, 3), *civil(.75, .7, "#D3342B", 1.1, 1)], bx(7.0, 4.2, "#B8996A"), CEU2, **R, **F31)
c.tx = [T(.4, 4.0, "1972", size=60), T(9.0, 11.2, "Todos vivos", size=56), T(12.3, 14.2, "Martin McNally", size=50), T(21.2, 22.8, "Perdeu o dinheiro", size=50), T(35.0, 37.9, "US$ 500 mil", size=54), T(38.4, 40.8, "Era ele?", size=54, color="secondary"), T(56.4, 58.9, "Seattle, hoje", size=50), T(65.3, 67.0, "Aleta de Cooper", size=52)]
c.so += [S("toque", 2.0), S("impacto", 6.7), S("vento", 8.8, durationMs=2600), S("toque", 12.3), S("vento", 20.9, durationMs=3600), S("toque", 29.5), S("carimbo", 44.6), S("impacto", 48.9), S("impacto", 51.0), S("clique", 56.0), S("clique", 59.3), S("toque", 69.2), S("subida", 72.3, durationMs=1800, volume=.6)]
c.salva()

# 8 ================================================================ o menino (paga 3)
c = Cap(8, 66.8, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("rio", 7.8, "gorge", *A1))
c.maq("alisa", 13.3, [1.7, 2.0, 4.8], [-.1, 1.4, 3.2], [.1, .4, .3], [bloco([7.0, .06, 1.4], [0, .05, -1.5], "#2E6A8E"), *mov(civil(-.4, .1, "#D3342B", 1.35, 1), 7.8, 10.8, .35), *monte(-1.8, .0, .36, "#D9BE8A"), *monte(2.0, -.4, .4, "#D9BE8A"), *[p for i in range(3) for p in ate(maco(.65 + (i % 2) * .3, .09 + i * .06, .75 - (i // 2) * .1, .9, True), 11.0)], modelo("lp.log", [-1.7, .02, .9], .2, .4), modelo("lp.log", [-2.0, .02, 1.0], .2, -.3)], bx(7.0, 4.2, "#D2B27A"), CEU2, **R, **F31)
seq(c, ("notas", 19.2, "notas", (.5, .5, 1.0), (.6, .45, 1.45)))
c.motion("quanto", 24.3, P("Contador", .5, .48, 1.35, valor=5800, rotulo="dólares", durMs=1700))
seq(c, ("ordem", 28.1, "notas", (.3, .3, 1.6), (.7, .35, 1.8)))
c.motion("distancia", 34.0, P("Mapa", tema="satelite", inclina=18, camera=[dict(atMs=0, lon=-122.6, lat=45.85, graus=2.4), dict(atMs=5800, lon=-122.62, lat=45.83, graus=1.4)], pinos=[dict(em=ARI, texto="Buscas", emMs=0), dict(em=TENA, texto="O dinheiro", emMs=900, lado="esquerda")], rotas=[dict(de=ARI, ate=TENA, curva=.15, emMs=1700, durMs=1200)]))
seq(c, ("algas", 38.6, "diat", *A1), ("primavera", 40.5, "diat2", (.5, .5, 1.0), (.5, .5, 1.3)))
c.motion("meses", 44.8, P("Calendario", .5, .5, 1.25, folhas=["NOV", "DEZ", "JAN", "FEV", "MAR", "ABR"], durMs=3200, faixa="1971 → 1972"))
c.maq("naonoite", 51.0, [-1.8, 1.8, 5.4], [.3, 1.5, 4.4], [0, .7, 0], [*mar("#143E5E"), *mov([*maco(-.8, .9, .3, 1.1), *maco(.0, 1.1, .1, 1.1), *maco(.8, .95, .4, 1.1)], 44.8, 48.6, 0, -.7), *risco(0, 1.0, .9, 1.2, fromMs=k(46.6), untilMs=k(48.3)), CARTAZ("NAQUELA NOITE: NÃO", 0, 1.86, -1.4, 3.0, .4, 150, fromMs=k(46.6), untilMs=k(48.3)), CARTAZ("MESES DEPOIS: SIM", 0, 1.86, -1.4, 3.0, .4, 150, "#2E7A4A", fromMs=k(48.4))], bx(7.0, 4.2, "#143E5E"), MADRUGA, **R, **F31)
c.maq("camadas", 55.3, [1.8, 1.5, 5.0], [-.2, 1.3, 4.0], [0, .6, 0], [bloco([4.6, .3, 1.8], [0, .17, 0], "#6E5A44"), bloco([4.6, .22, 1.8], [0, .43, 0], "#8A8478"), bloco([4.6, .3, 1.8], [0, .69, 0], "#C9A86E"), bloco([4.6, .2, 1.8], [0, .94, 0], "#E0C48E"), *maco(-.3, .86, .92, 1.1, True), CARTAZ("1974", 1.6, .43, .95, .8, .24, 120, "#2E7E8E"), host("cientista", [1.7, 1.04, -.4], (0, "apontando"), scale=.72, lit=.5, flip=True)], bx(6.4, 4.2, "#2E3B44"), DIA, **R, **F31)
c.motion("onde", 57.7, P("Ampulheta", .5, .48, 1.3, durMs=2300))
seq(c, ("praia", 60.7, "barco", (.5, .5, 1.0), (.5, .7, 1.4)))
c.maq("gaveta", 66.8, [1.5, 1.7, 4.6], [-.1, 1.4, 3.0], [0, .85, 0], [bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#39495E"), *[bloco([1.5, .62, .9], [x, .35 + j * .66, -.8], "#7A8694") for x in (-1.7, 0, 1.7) for j in range(3)], *[bloco([.4, .06, .06], [x, .4 + j * .66, -.32], "#C9CCD2") for x in (-1.7, 1.7) for j in range(3)], *mov([bloco([1.36, .5, .8], [0, 1.0, -.7], "#8A96A4"), bloco([1.2, .02, .7], [0, 1.24, -.7], "#26282E"), bloco([.12, .03, .5], [0, 1.27, -.68], "#0B0C10"), bloco([.2, .035, .03], [0, 1.28, -.62], OURO, glow=.8)], 61.0, 63.4, 0, 0, .75), lz(0, 0, 2.1, .8, 6, 3, "#FFE3A0", fromMs=k(62.6)), CARTAZ("FBI", -1.7, 1.72, -.3, .8, .3, 150, "#22334E")], bx(6.8, 4.2, "#4A4F58"), FRIO, **R, **F31)
c.tx = [T(.4, 2.7, "Fevereiro de 1980", size=50), T(4.0, 7.4, "Brian Ingram, 8 anos", size=48), T(15.7, 18.9, "Eram as notas dele", size=50), T(25.7, 27.9, "Na mesma ordem", size=52), T(36.4, 38.4, "Algas nas notas", size=52), T(38.8, 40.4, "Só na primavera", size=52), T(55.6, 58.8, "Onde ficou?", size=54, color="secondary")]
c.so += [S("vento", .2, durationMs=3600, volume=.5), S("impacto", 11.2), S("toque", 15.7), S("carimbo", 22.6), S("toque", 30.0), S("clique", 36.4), S("clique", 38.7), S("impacto", 43.0), S("carimbo", 46.6), S("carimbo", 48.4), S("toque", 53.4), S("impacto", 62.6)]
pay(c, (3, 48.6)); c.salva()

# 9 ================================================================ a gravata (clímax)
c = Cap(9, 69.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.maq("fosforos", 8.5, [-1.7, 1.7, 4.8], [.3, 1.4, 3.6], [0, .9, 0], [*cabine(), *cooper(-.7, .1, 1.8), *comissaria(.9, .2, 1.7), *ate(mov([bloco([.34, .02, .22], [.55, 1.05, .6], "#FFFFFF", glow=.4)], 2.4, 4.4, -.8), 0, 5.2), *ate(mov([bloco([.2, .05, .14], [.55, 1.05, .6], "#F2C230", glow=.5)], 5.4, 7.2, -.8), 5.3)], B, CABINE, **R, **F31)
c.maq("poltrona", 11.6, [1.2, 1.5, 4.2], [-.1, 1.2, 2.7], [0, .85, -.1], [*cabine(), *poltrona(0, 0, 1.4), *gravata(0, 1.12, .0, 1.25), lz(0, 0, 2.2, 1.2, 7, 3.4, "#FFD9A0")], B, dict(CABINE, ambient=.5), **R, **F31)
seq(c, ("clipe", 17.2, "clipon", (.5, .5, 1.0), (.75, .75, 1.6)))
c.maq("poeira", 20.9, [-1.4, 1.6, 4.4], [.2, 1.3, 3.2], [0, .95, 0], [bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#2A3038"), *gravata(0, 1.75, 0, 2.4), *[bola(.02 + .012 * (i % 3), [round(-.9 + (i * .317) % 1.8, 2), round(.4 + (i * .223) % 1.5, 2), round(.15 + (i % 4) * .12, 2)], ("#C9CCD2", "#D9962E", "#9CC4E8")[i % 3], glow=.8, fromMs=k(17.4 + (i % 12) * .2)) for i in range(40)]], bx(6.8, 4.2, "#1E2228"), FRIO, **R, **F31)
seq(c, ("micro", 26.8, "sem", (.5, .45, 1.0), (.8, .45, 1.6)), ("titanio", 31.5, "titanio", (.5, .5, 1.0), (.5, .5, 1.4)), ("fabrica", 34.2, "producao", (.5, .4, 1.0), (.5, .55, 1.2)), ("sst", 38.2, "sst", *A1))
c.maq("engenheiro", 44.6, [-2.0, 1.8, 5.4], [.3, 1.5, 4.2], [0, .85, 0], [bloco([6.8, 2.9, .1], [0, 1.45, -1.6], "#C9B48E"), modelo("furn.desk", [-.2, .02, .1], .75), *civil(-.2, -.7, "#F2EFE8", 1.85, 1), *gravata(-.2, 1.0, -.38, .62), bloco([1.9, 1.0, .04], [1.7, 1.55, -1.5], "#22497A"), *[bloco([w, .03, .05], [1.7 + dx, y, -1.47], "#E9F2FF") for w, dx, y in ((1.3, 0, 1.6), (.5, -.3, 1.45), (.3, -.55, 1.78))], *jato(2.2, .55, .7, .34, False), modelo("furn.lampRoundTable", [.4, .77, .1], .4)], bx(6.8, 4.2, "#6B4830"), SALA, **R, **F31)
seq(c, ("renton", 47.9, "renton", *A2))
c.motion("mesa", 50.7, P("Suspeitos", qtd=5, alvo=3, alvoMs=900, texto="O DA MESA AO LADO?"))
c.motion("naoprova", 55.4, P("ListaRiscada", .5, .48, 1.3, largura=700, itens=[dict(texto="Prova", emMs=100, riscaMs=900), dict(texto="Pista", emMs=1500)]))
seq(c, ("lab", 57.4, "fbi2", (.5, .4, 1.0), (.5, .4, 1.25)))
c.maq("perdido", 60.1, [1.6, 1.8, 4.6], [-.2, 1.5, 3.5], [0, .75, 0], [bloco([6.8, 2.8, .1], [0, 1.4, -1.6], "#39495E"), *mesa(0, .1, 2.6, 1.0, .6), bloco([.7, .03, .26], [-.5, .66, .2], "#CFE4F4", glow=.3), CARTAZ("CABELO", -.5, .98, .1, .9, .28, 140, "#22334E"), CARTAZ("PERDIDO", -.5, 1.4, .15, 1.2, .34, 150, fromMs=k(58.6)), host("jornalista", [1.4, .02, -.4], (0, "parado"), (58.6, "em_panico"), scale=1.05, lit=.5, flip=True)], bx(6.8, 4.2, "#4A4F58"), FRIO, **R, **F31)
seq(c, ("dna", 62.9, "dna", *A1), ("cigarros", 64.9, "cinzeiro", (.5, .5, 1.05), (.52, .45, 1.6)))
c.maq("fim", 69.4, [1.0, 1.4, 3.8], [-.1, 1.2, 2.5], [0, .85, -.1], [*cabine(), *poltrona(0, 0, 1.4), *gravata(0, 1.12, .0, 1.25), lz(0, 0, 2.2, 1.2, 8, 3.4, "#FFD9A0")], B, dict(CABINE, ambient=.4), **R, **F31)
c.tx = [T(2.4, 4.9, "Recolheu tudo", size=52), T(11.8, 14.5, "Gravata de clipe", size=50), T(17.5, 20.5, "Quase ninguém lava", size=48), T(26.9, 28.9, "Titânio puro", size=58, color="secondary"), T(31.8, 34.0, "Fábricas de avião", size=50), T(42.9, 47.6, "Um engenheiro?", size=54), T(63.0, 64.7, "Destruídas", size=48), T(65.3, 69.0, "A melhor pista", size=54, color="secondary")]
c.so += [S("toque", 3.0), S("toque", 5.5), S("impacto", 9.3), S("clique", 13.1), S("toque", 22.7), S("impacto", 26.9), S("motor", 31.6, durationMs=2400, volume=.5), S("toque", 41.1), S("impacto", 48.8, volume=.6), S("clique", 51.6), S("carimbo", 58.6), S("impacto", 65.0)]
c.salva()

# 10 ================================================================ fechamento
c = Cap(10, 58.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("jure", 7.8, P("Balanca", .5, .5, 1.15, esquerda=txt("MORTO", 44), direita=txt("VIVO", 44), pesos=[dict(atMs=0, peso=0), dict(atMs=1600, peso=-.7), dict(atMs=5600, peso=-.8)]))
seq(c, ("notas", 10.9, "notas", *A2))
c.motion("jurenao", 18.3, P("Balanca", .5, .5, 1.15, esquerda=txt("MORTO", 44), direita=txt("VIVO", 44), pesos=[dict(atMs=0, peso=-.7), dict(atMs=1500, peso=0), dict(atMs=4600, peso=.6), dict(atMs=7000, peso=0)]))
seq(c, ("fbi", 21.7, "fbi", *A1))
c.motion("anos", 26.1, P("LinhaDoTempo", .5, .5, 1.1, paradas=[dict(ano=1971, titulo="O sequestro", emMs=200), dict(ano=2016, titulo="Caso suspenso", emMs=2300)], pxPorAno=26, passo=10))
seq(c, ("unico", 31.2, "cartaz", (.5, .2, 1.0), (.5, .3, 1.12)))
c.maq("raiva", 35.3, [-1.6, 1.6, 4.8], [.2, 1.35, 3.4], [0, .95, 0], [*cabine(), *poltrona(-.6, 0, 1.3), *poltrona(1.2, 0, 1.3), *cooper(-.6, .12, 1.7, .3), *comissaria(1.2, .12, 1.65, "#E3C27A", .3), bola(.02, [-.32, 1.0, .5], "#FF6A2A", glow=3), cil(.012, .14, .012, [-.36, .97, .46], "#F2EFE8")], B, dict(CABINE, ambient=.55), **R, **F31)
seq(c, ("riu", 39.5, "compb2", (.26, .42, 1.3), (.26, .4, 1.8)))
c.foto("eu", 42.7, "retrato", (.77, .42, 1.3), (.77, .42, 1.6), **V)
c.maq("escada", 50.0, [1.8, 1.2, 6.2], [-.2, 1.4, 6.8], [0, 1.4, 0], [*mov(jato(.8, 1.9, -.6, .95), 42.7, 58, 1.4, .25), *mov(paraquedas(-1.6, 1.3, .1, .6), 43.4, 58, -.7, -1.0), *nuvens(9, .0, .7, 8, -1.8)], CEUN, MADRUGA, **R, **F31)
seq(c, ("fimrio", 58.4, "nevoa", (.5, .5, 1.0), (.5, .45, 1.2)))
c.tx = [T(8.0, 10.7, "Nunca apareceram", size=52), T(18.5, 21.4, "Mais de 1.000 suspeitos", size=46), T(26.3, 30.9, "Nunca resolvido", size=54), T(39.6, 42.4, "“Eu só tenho raiva”", size=50, color="secondary")]
c.so += [S("toque", 2.3), S("toque", 11.0), S("impacto", 18.6), S("carimbo", 24.8), S("toque", 35.4), S("impacto", 39.6), S("vento", 42.7, durationMs=9000)]
c.salva()
