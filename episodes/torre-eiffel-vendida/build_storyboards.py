#!/usr/bin/env python3
"""Monta os storyboards de torre-eiffel-vendida-c01..c09 (python3 episodes/torre-eiffel-vendida/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
CARTAZ = lambda t, x, y, z, w=1.6, h=.42, px=150, c=VM, **a: placa(t, [x, y, z], w, h, px, c, glow=.6, border=False, **a)
SUC = ("#6B5A3E", "#4C5B78", "#5E3B3B", "#3F5A48", "#6A6F7A", "#7A5236")

# 1 ================================================================ gancho
c = Cap(1, 52.6, dict(lightAt=[13800, 18200, 20900, 24100]))
c.foto("paris", 3.1, "citro", (.5, .3, 1.0), (.5, .45, 1.12), look="vivo")
c.maq("compra", 7.7, [-2.2, 1.7, 6.2], [.3, 1.4, 4.7], [0, .95, -.2], [*salao(), *mesa(0, .35, 1.9, .8, .62), *torre(0, .35, .27, .65), *conde(-1.35, .3, 1.65), *corpo(1.35, .3, "#6B5A3E", 1, 1.6, chapeu="coco", bigode=True), *maco(.62, .7, .4, 3, .8)], bx(6.6, 3.8, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("mao", 10.4, [1.2, 1.5, 3.9], [.1, 1.25, 2.9], [0, .92, .2], [*salao(), *conde(-.75, .2, 1.65), *corpo(.75, .2, "#6B5A3E", 1, 1.6, chapeu="coco", bigode=True), bloco([.62, .13, .13], [-.3, .74, .38], "#23262F"), bloco([.62, .13, .13], [.3, .74, .38], "#6B5A3E"), bola(.11, [0, .74, .4], PELE[3])], bx(6.6, 3.8, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("dono", 13.6, [-2.4, 1.0, 6.8], [.3, 1.4, 5.8], [0, 1.6, 0], [*torre(0, -.4, 1.1), CARTAZ("VENDIDA", 0, 1.55, .5, 2.3, .62, 210), *corpo(1.7, 1.0, "#6B5A3E", 1, 1.0, chapeu="coco", bigode=True), *predios(-2.6, 4)], bx(7.4, 5, "#5C6B4A"), DIA, reconstruction=True, **F31)
c.foto("q_como", 18.0, "sob", (.5, .5, 1.0), (.5, .5, 1.35), look="vivo")
c.maq("q_calou", 20.7, [1.1, 1.3, 3.6], [-.1, 1.2, 2.5], [0, 1.05, 0], [*corpo(0, 0, "#6B5A3E", 1, 1.8, chapeu="coco"), *risco(0, 1.13, .28, .26), *predios(-1.7, 6)], bx(5, 3), FRIO, reconstruction=True, **F31)
c.foto("q_janela", 23.9, "limpa2", (.55, .3, 1.0), (.6, .32, 1.25), look="vivo")
c.foto("maior", 28.2, "raio", (.5, .55, 1.0), (.5, .4, 1.3), look="vivo")
c.maq("voce", 31.2, [-.9, 1.4, 3.9], [.1, 1.25, 2.9], [0, .95, 0], [bloco([5.4, 3, .1], [0, 1.5, -.9], "#2B323C"), host("jornalista", [0, .02, 0], (0, "apontando"), scale=1.08, lit=.5), lz(0, .4, 2.3, 1.4, 7, 4, "#FFD9A0")], bx(5, 3), SALA, **F31)
c.foto("conde", 37.2, "lus1", (.5, .3, 1.0), (.5, .24, 1.2), look="vivo")
c.motion("nomes", 43.4, P("Dossie", .5, .5, 1.1, codigo="LUSTIG", foto=c.fig("lus1", .5, .3, 1.1), linhas=[dict(rotulo="Título", valor="conde (não era)"), dict(rotulo="Nomes falsos", valor="47"), dict(rotulo="Passaportes", valor="dezenas")], carimbo="QUEM É?", carimboMs=c.r(42.0)), reconstruction=True)
c.maq("cidades", 46.0, [-1.6, 1.4, 5.2], [.2, 1.3, 4.3], [0, 1.0, 0], [*predios(-1.6, 9), *conde(-1.4, .1, 1.7), *corpo(-.45, .1, "#5E3B3B", 3, 1.7, chapeu="feltro", bigode=True), *corpo(.5, .1, "#3F5A48", 3, 1.7, chapeu="coco"), *corpo(1.45, .1, "#6A6F7A", 3, 1.7, chapeu="texas", bigode=True)], bx(6.4, 3.6), SALA, reconstruction=True, **F31)
c.motion("confere", 52.6, P("Lupa", children=c.fig("t2", .5, .5, 1.05), onde=caminho([0, [380, 260]], [2600, [860, 420]], [5800, [740, 210]]), zoom=1.8, raio=170))
c.tx = [T(.4, 2.9, "Paris, 1925", size=54), T(5.6, 7.5, "7.000 toneladas de ferro", size=44, color="secondary"), T(12.1, 13.4, "Cadê o recibo?", size=52), T(13.9, 17.8, "Como vender o alheio?", size=46), T(18.3, 20.5, "Por que ficou quieto?", size=46, position="top"), T(21.0, 23.7, "Um limpador de janelas?", size=44), T(24.3, 28.0, "O golpe maior", size=54, color="secondary"), T(28.5, 31.0, "Você já caiu?", size=52), T(33.7, 35.5, "Conde Victor Lustig", size=48), T(35.8, 37.0, "Não era conde", size=50, color="secondary"), T(50.6, 52.4, "A gente confere", size=50)]
c.so += [S("impacto", .1), S("carimbo", 10.5), S("impacto", 12.2, volume=.6), S("toque", 13.8), S("toque", 18.2), S("toque", 20.9), S("subida", 24.1, durationMs=1200), S("impacto", 28.4, volume=.7), S("impacto", 35.7, volume=.6), S("carimbo", 42.0), S("passagem", 46.1)]
c.salva()

# 2 ================================================================ a caixa mágica
c = Cap(2, 61.9, dict(already=4))
c.foto("dinheiro", 6.0, "cem1", (.5, .3, 1.0), (.5, .26, 1.35), look="vivo")
c.foto("mar", 10.7, "liner1", (.5, .5, 1.05), (.5, .5, 1.3), look="vivo")
c.foto("salaonavio", 16.4, "liner3", (.5, .5, 1.02), (.55, .55, 1.3), look="vivo")
c.maq("segredo", 22.6, [-1.8, 1.5, 5.2], [.2, 1.3, 4.0], [.1, .85, 0], [bloco([6, 2.8, .1], [0, 1.4, -1.2], "#7A5638"), *[disco(.3, .06, [x, 1.75, -1.13], OURO) for x in (-1.8, 0, 1.8)], *[disco(.24, .07, [x, 1.75, -1.12], "#2F6FA8", glow=.6) for x in (-1.8, 0, 1.8)], *conde(-.62, .1, 1.7), *corpo(.35, .1, "#6A6F7A", 0, 1.6, chapeu="feltro", bigode=True), *corpo(1.1, -.1, "#A03A5A", 3, 1.5, chapeu="cabelo"), *mesa(-1.6, .3, .9, .7, .5), *caixa(-1.6, .53, .3, .55, aberta=False)], bx(6.2, 3.4, "#5A3B28"), SALA, reconstruction=True, **F31)
c.maq("caixa", 26.4, [1.7, 1.7, 3.8], [-.3, 1.3, 2.9], [0, .95, 0], [*mesa(0, 0, 2.6, 1.5, .56), *caixa(0, .6, 0, 1.05), lz(0, .3, 2.0, 1.4, 5, 4, "#FFD9A0")], bx(5, 3.2, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("duas", 31.3, [-.9, 2.0, 4.3], [.2, 1.8, 3.7], [0, .8, .3], [*mesa(0, .25, 3.2, 2.2, .56), *caixa(0, .6, 0, 1.0, entra=26.5, sai=29.9), lz(0, -.3, 2.0, 1.7, 5, 4, "#FFD9A0")], bx(5, 3.6, "#4A2E22"), SALA, reconstruction=True, **F31)
c.foto("banco", 37.0, "cem2", (.5, .26, 1.0), (.5, .24, 1.5), look="vivo")
c.maq("escondida", 39.7, [1.2, 2.4, 3.7], [.1, 2.1, 2.9], [0, .95, 0], [*mesa(0, 0, 2.6, 1.5, .56), *caixa(0, .6, 0, 1.05, aberta=True), bloco([1.4, .02, .76], [0, 1.42, 0], "#2A1A10"), *nota(0, 1.46, .05, "#7BE08F", 1.5), lz(0, 0, 2.4, .8, 6, 3, "#FFE9C0")], bx(5, 3.2, "#4A2E22"), SALA, reconstruction=True, **F31)
c.motion("preco", 46.0, P("Rolagem", .5, .48, 1.5, valores=["10 MIL", "30 MIL"], em=[c.r(42.3), c.r(45.0)], rotulo="dólares por uma caixa", tamanho=180, cor=OURO))
c.motion("horas", 51.5, P("Relogio", .5, .5, 1.25, de=600, ate=960, durMs=4600, tamanho=420))
c.maq("vazia", 56.6, [1.5, 1.5, 4.8], [-.1, 1.3, 3.8], [0, .9, 0], [*mesa(-.55, 0, 2.0, 1.3, .56), *caixa(-.55, .6, 0, .9), host("cientista", [1.15, .02, .35], (0, "parado"), (54.6, "em_panico"), scale=1.1, lit=.4, rotationY=-.35), *[nota(-.55 + d, .6, .85, CREME, .6)[0] for d in (-.4, 0, .4)], bloco([5.6, 2.8, .1], [0, 1.4, -1.2], "#5E4A5A")], bx(5.6, 3.2, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("maior", 61.9, [-1.6, 1.0, 4.6], [.3, 1.9, 7.0], [0, .9, .2], [*mesa(0, 1.0, 1.4, .9, .4), *caixa(0, .43, 1.0, .6), *anda(torre(0, -1.3, 1.45), (0, 0, 0, 0)), *predios(-3.2, 5, 11)], bx(8.4, 6.4, "#3E4A3A"), dict(DIA, focus=[0, 1.2, 0]), u=[0, 1.9, -.6], reconstruction=True, **F31)
c.tx = [T(1.5, 4.4, "Ele vendia dinheiro", size=50), T(8.9, 10.5, "Navio de luxo", size=52), T(21.0, 22.4, "Uma máquina...", size=52, color="secondary"), T(24.1, 26.2, "Rolos e mostradores", size=46), T(28.8, 30.0, "6 horas", size=56), T(35.1, 36.8, "As duas são reais", size=50), T(37.4, 39.5, "O truque", size=54, color="secondary"), T(48.7, 51.3, "Tempo de sumir", size=52), T(51.9, 54.6, "Nunca travou?", size=50), T(60.6, 61.7, "Maior", size=60, color="secondary")]
c.so += [S("toque", 1.5), S("vento", 6.2, durationMs=3000, volume=.5), S("impacto", 21.0, volume=.6), S("motor", 28.7, durationMs=1400, volume=.6), S("clique", 29.9), S("clique", 30.3), S("impacto", 37.3, volume=.6), S("carimbo", 42.4), S("carimbo", 45.0), S("toque", 54.8), S("impacto", 60.5)]
c.salva()

# 3 ================================================================ prazo de validade
c = Cap(3, 61.5, dict(already=4))
c.foto("absurdo", 6.5, "t1", (.5, .6, 1.0), (.5, .3, 1.35), look="vivo")
c.foto("festa", 11.2, "plakat", (.5, .3, 1.0), (.5, .5, 1.25), look="vivo")
c.foto("protesto", 16.0, "carica", (.5, .35, 1.0), (.5, .42, 1.3), look="vivo")
c.motion("prazo", 23.6, P("LinhaDoTempo", paradas=[dict(ano=1889, emMs=300, titulo="A festa"), dict(ano=1909, emMs=c.r(20.2), titulo="Fim do prazo")]))
c.foto("antena", 27.4, "topo", (.5, .45, 1.0), (.5, .22, 1.5), look="vivo")
c.maq("radio", 32.8, [-2.0, 1.4, 6.6], [.2, 1.9, 5.8], [0, 1.9, 0], [*torre(0, -.3, 1.12), *predios(-2.6, 7, 10), *[bola(.05, [0, 3.62, -.3], "#7FE3F2", glow=3)], *[bola(.032, [round(q * math.cos(v), 2), round(3.55 + q * .45 * math.sin(v), 2), -.3], "#7FE3F2", glow=2.6, fromMs=k(27.5 + j * .5)) for j, q in enumerate((.35, .7, 1.05, 1.4)) for v in (-.6, -.3, 0, .3, .6, math.pi - .6, math.pi - .3, math.pi, math.pi + .3, math.pi + .6)]], bx(7.4, 5, "#3E4A3A"), dict(FRIO, focus=[0, 1.6, 0]), reconstruction=True, **F31)
c.maq("tinta", 38.5, [1.9, 1.5, 5.4], [-.2, 1.5, 4.5], [0, 1.15, 0], [*torre(0, -.5, .95), *[p for i in range(9) for p in lata(round(-2 + i * .5, 2), .95 + (.3 if i % 2 else 0), e=.9)], *[p for i in range(6) for p in lata(round(-1.6 + i * .64, 2), 1.7, e=.9)], host("explorador", [1.45, .02, .35], (0, "segurando"), scale=.9, lit=.35, rotationY=-.5)], bx(6, 4.4, "#5C6B4A"), DIA, reconstruction=True, **F31)
c.foto("citroen", 44.7, "citro", (.5, .2, 1.05), (.5, .35, 1.35), look="vivo")
c.motion("jornal", 54.8, P("Jornal", manchete="A TORRE ESTÁ CAINDO AOS PEDAÇOS", nome="JORNAL DE PARIS", data="1925", linhaFina="Consertar custa caro. Há quem prefira derrubar.", foto=c.fig("t4", .5, .4, 1.05), marcaMs=c.r(51.2), camera=[dict(atMs=0, x=450, y=620, zoom=1.0), dict(atMs=3800, x=450, y=380, zoom=1.5), dict(atMs=9800, x=460, y=420, zoom=1.7)]), reconstruction=True)
c.maq("anuncio", 61.5, [-1.7, 1.4, 5.4], [.2, 1.3, 4.2], [0, .95, 0], [*torre(1.5, -2.0, 1.0), *predios(-2.9, 8, 10), cil(.5, .04, .5, [.55, .56, .5], CREME), cil(.03, .52, .06, [.55, .28, .5], PRETO), cil(.06, .08, .05, [.6, .62, .55], BR), *conde(-.35, .3, 1.7), *jornal(-.35, .75, .66, .8)], bx(6.4, 5, "#7A6A5E"), DIA, reconstruction=True, **F31)
c.tx = [T(3.6, 6.3, "Nem tanto", size=54), T(8.4, 11.0, "Feita para uma festa", size=46), T(12.0, 15.8, "Inútil e monstruosa", eyebrow="O protesto dos artistas", size=48, color="secondary"), T(25.4, 27.2, "Salva pela antena", size=50), T(31.4, 32.6, "Mas cara", size=52), T(35.1, 38.3, "60 toneladas de tinta", size=46, color="secondary"), T(40.8, 44.4, "Virou outdoor", size=54), T(58.9, 61.0, "Procura-se um dono", size=48, color="secondary")]
c.so += [S("impacto", 11.4, volume=.6), S("impacto", 20.4, volume=.7), S("subida", 27.4, durationMs=1800), S("clique", 41.6), S("passagem", 47.0), S("carimbo", 51.2), S("toque", 58.8)]
c.salva()

# 4 ================================================================ reunião secreta
c = Cap(4, 70.7, dict(already=4))
c.maq("timbrado", 3.7, [1.1, 2.1, 3.3], [-.1, 1.9, 2.5], [0, .7, .1], [*mesa(0, 0, 3.0, 1.9, .56), bloco([1.2, .015, 1.5], [0, .6, .1], "#F6F1E2"), bloco([.9, .02, .1], [0, .605, -.45], VM), *[bloco([.9, .018, .025], [0, .605, -.22 + i * .12], "#8A8478") for i in range(6)], *anda([cil(.13, .1, .16, [.85, .75, .45], VM), cil(.05, .3, .05, [.85, .95, .45], "#5A3018")], (0, 0, 0, 0), (1.6, -.55, .35, .1), (2.0, -.55, -.08, .1), (2.8, 0, 0, 0)), cil(.14, .012, .14, [.3, .612, .55], VM, fromMs=k(2.1)), lz(0, -.4, 1.9, .9, 5, 3.5, "#FFD9A0")], bx(4.6, 3, "#4A2E22"), SALA, reconstruction=True, **F31)
c.motion("cargo", 10.6, P("Trecho", .5, .5, 1.05, antes="Ministério dos Correios e Telégrafos. Assina este documento o", frase="vice-diretor-geral", depois="", marcaMs=c.r(7.0)), reconstruction=True)
c.foto("sucata", 13.3, "sucata1", (.5, .55, 1.02), (.5, .5, 1.25), look="vivo")
c.foto("crillon", 17.4, "conc", (.5, .45, 1.02), (.5, .4, 1.3), look="vivo")
def reuniao(cai=None):
    t = torre(0, .1, .42, .62)
    if cai: t = [dict(i, moves=[dict(atMs=k(cai), position=i["position"]), dict(atMs=k(cai + .7), position=[round((i["position"][1] - .62) * .95, 3), round(.72 + i["position"][0] * -.4 + .06, 3), i["position"][2]])], tilt=[dict(atMs=k(cai), value=0), dict(atMs=k(cai + .7), value=-P2)]) for i in t]
    o = [*salao(), *mesa(0, .1, 3.4, .9, .6), *t, *conde(0, -.75, 1.85)]
    for i, x in enumerate((-2.05, 2.05)): o += corpo(x, .1, SUC[i], i, 1.5, chapeu=("coco", "feltro")[i], bigode=True)
    for i, x in enumerate((-1.25, 1.25)): o += corpo(x, -.7, SUC[i + 2], i + 1, 1.45, chapeu=("feltro", "coco")[i])
    return o
c.maq("noticia", 25.3, [-2.3, 1.9, 6.4], [.3, 1.6, 4.9], [0, 1.0, 0], reuniao(20.1), bx(6.6, 4, "#4A2E22"), SALA, reconstruction=True, **F31)
c.foto("silencio", 29.7, "t3", (.5, .5, 1.02), (.5, .7, 1.35), look="vivo")
c.motion("truque", 35.8, P("ListaRiscada", .5, .5, 1.45, itens=[dict(texto="protege o governo", emMs=c.r(31.4), riscaMs=c.r(33.0)), dict(texto="protege o golpe", emMs=c.r(34.1))]))
c.maq("telefone", 39.8, [1.4, 1.4, 3.7], [-.1, 1.2, 2.8], [0, .95, 0], [*mesa(0, 0, 2.2, 1.0, .56), *telefone(0, .6, .1, 1.1), bloco([5, 2.8, .1], [0, 1.4, -1], "#3A4656"), *ate(risco(0, .98, .45, 1.0), 38.1), lz(0, .3, 2.0, 1.2, 5, 4, "#FFD9A0")], bx(4.6, 2.6, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("carros", 44.7, [-2.6, 1.6, 6.6], [.3, 1.5, 5.6], [0, 1.1, 0], [*torre(.9, -1.4, 1.25), *predios(-3.0, 11, 10), bloco([8, .03, 1.5], [0, .04, 1.0], "#3A3F46"), *[bloco([.5, .035, .06], [-3 + i * 1.1, .045, 1.0], CREME) for i in range(6)], *[p for i, q in enumerate((VM, "#1E2A44", "#D9C08A")) for p in carro(-3.4 + i * 1.75 - 1.2, 1.0, 1.0, q, (40.0, 0, 0, 0), (44.7, 2.6, 0, 0))]], bx(8, 5.4, "#5C6B4A"), DIA, reconstruction=True, **F31)
c.maq("corretor", 47.4, [1.4, 1.2, 4.4], [-.1, 1.2, 3.6], [0, 1.0, 0], [*torre(.9, -1.5, 1.0), *conde(-.75, .2, 1.7), CARTAZ("VENDE-SE", .75, 1.15, .35, 1.5, .46, 170), bloco([.06, 1.0, .05], [.75, .5, .32], "#5A3018"), *predios(-2.8, 12, 9)], bx(6, 5, "#5C6B4A"), DIA, reconstruction=True, **F31)
c.foto("vista", 53.7, "concT", (.35, .5, 1.05), (.65, .5, 1.3), look="vivo")
def olhar(luz=None):
    o = [bloco([7, .04, 4.4], [0, .03, 0], "#6A7A54"), *predios(-2.3, 13, 10)]
    for i in range(6):
        x = -2.4 + i * .82; e = 1.5 if i != 4 else 1.18; o += corpo(round(x, 2), .1, SUC[i], i, e, chapeu=("coco", "feltro")[i % 2], bigode=i % 2 == 0)
    o += conde(2.6, .7, 1.75)
    if luz: o += [lz(0, .88, 1.9, .9, 13, 1.7, "#FFE9B0", fromMs=k(luz)), cil(.42, .015, .42, [.88, .06, .1], "#FFE9B0", glow=.9, fromMs=k(luz))]
    return o
c.maq("olhar", 62.4, [-2.2, 1.5, 6.6], [.4, 1.2, 5.2], [.2, .85, 0], olhar(59.8), bx(7, 4.6, "#5C6B4A"), FRIO, reconstruction=True, **F31)
c.maq("poisson", 67.2, [1.3, 1.3, 3.8], [-.1, 1.15, 2.9], [0, .95, 0], [*corpo(0, 0, "#6B5A3E", 1, 1.75, chapeu="coco", gravata="#2F6FA8"), CARTAZ("ANDRÉ POISSON", 0, .3, .55, 1.75, .36, 125, "#5B3E1E", fromMs=k(65.5)), *predios(-1.8, 14, 7)], bx(5, 3.6), SALA, reconstruction=True, **F31)
c.maq("peixe", 70.7, [-1.1, 1.4, 3.6], [.2, 1.3, 2.8], [.05, 1.0, 0], [*peixe_homem(0, 0, 1.75), *predios(-1.8, 14, 7)], bx(5, 3.6), SALA, reconstruction=True, **F31)
c.tx = [T(.9, 3.4, "Papel timbrado", size=50), T(15.6, 17.2, "Hotel de Crillon", size=50), T(20.3, 22.2, "Vai abaixo", size=54, color="secondary", position="top"), T(25.7, 29.4, "Silêncio!", size=58), T(38.2, 39.6, "Ninguém liga", size=52), T(41.0, 44.4, "Visita à mercadoria", size=46), T(49.8, 51.7, "Vista para tudo", size=50), T(52.0, 53.5, "Sem escritura", size=50, color="secondary"), T(57.9, 59.6, "Não o mais rico", size=48), T(59.9, 62.2, "O mais inseguro", size=50, color="secondary"), T(69.3, 70.5, "Peixe", size=60, color="secondary")]
c.so += [S("carimbo", 2.0), S("toque", 7.0), S("impacto", 20.4), S("impacto", 25.6, volume=.6), S("clique", 33.0), S("carimbo", 34.1), S("impacto", 38.1, volume=.6), S("motor", 40.2, durationMs=3200, volume=.6), S("toque", 51.9), S("subida", 58.6, durationMs=1100), S("impacto", 69.2)]
c.salva()

# 5 ================================================================ o peixe e a isca
c = Cap(5, 79.8, dict(already=4)); pay(c, (1, 25.5), (2, 55.8))
c.maq("desconfia", 5.0, [1.2, 1.4, 3.8], [-.1, 1.3, 3.0], [0, 1.0, 0], [*peixe_homem(0, 0, 1.7), *[placa("?", [x, y, .3], .5, .6, 330, "#0F0B0A", glow=.9, border=False, fromMs=k(t)) for x, y, t in ((-.95, 1.3, 1.2), (1.0, 1.35, 2.3), (-1.1, .65, 3.3))]], bx(4.6, 3), SALA, reconstruction=True, **F31)
c.maq("asos", 10.3, [-1.7, 1.5, 5.0], [.2, 1.25, 3.8], [0, .95, 0], [*salao(), *mesa(0, .3, 1.3, .8, .6), *conde(-1.1, .25, 1.7), *peixe_homem(1.05, .25, 1.6), *telefone(0, .63, .3, .45)], bx(6.6, 3.8, "#4A2E22"), SALA, reconstruction=True, **F31)
c.motion("confissao", 17.4, P("Baloes", .5, .5, 1.35, itens=[dict(texto="Funcionário público ganha pouco...", lado="e", emMs=c.r(10.6)), dict(texto="E Paris é tão cara...", lado="e", emMs=c.r(12.6)), dict(texto="Entendi.", lado="d", emMs=c.r(15.6))]), reconstruction=True)
c.maq("propina", 25.3, [1.5, 1.6, 4.4], [-.1, 1.35, 3.4], [0, .8, .1], [*salao(), *mesa(0, .4, 1.9, .9, .6), *conde(-1.2, .3, 1.7), *peixe_homem(1.25, .3, 1.6), *anda([bloco([.5, .03, .28], [.62, .645, .5], "#D9C08A"), bloco([.2, .034, .1], [.62, .648, .5], VM), *nota(.62, .67, .42, e=.7)], (19.6, 0, 0, 0), (21.6, -1.05, 0, 0))], bx(6.6, 3.8, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("fila", 33.2, [-2.4, 1.6, 6.6], [.3, 1.5, 5.4], [.1, 1.1, 0], [*torre(1.75, -.9, 1.05), *[p for i in range(6) for p in corpo(round(-2.9 + i * .56, 2), .35, SUC[i], i, 1.35, chapeu=("coco", "feltro")[i % 2])], *[p for i in range(4) for p in (cil(.03, .6, .05, [round(-3 + i * 1.05, 2), .32, .95], OURO), bola(.06, [round(-3 + i * 1.05, 2), .66, .95], OURO))], *[bloco([.98, .05, .05], [round(-2.48 + i * 1.05, 2), .56, .95], VM) for i in range(3)], *anda(peixe_homem(-2.6, 1.45, 1.4), (28.0, 0, 0, 0), (32.2, 3.6, 0, -.4)), *predios(-2.7, 15, 10)], bx(7.6, 5, "#5C6B4A"), DIA, reconstruction=True, **F31)
c.motion("precos", 45.1, P("Balanca", .5, .5, 1.3, esquerda=txt("70 MIL US$", 32), direita=txt("70 MIL FR", 32), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(36.4), peso=-.5), dict(atMs=c.r(39.2), peso=-.35), dict(atMs=c.r(40.4), peso=-.85)], cor=OURO))
c.globo("austria", 48.2, gc((45.1, 5, 49, .5, .2), (48.4, 11, 48.4, .36, .3)), (14, 30), exposure=1.0, routes=[rota(45.4, 47.6, PAR, VIE)], pins=[pin(PAR, "Paris", 45.3), pin(VIE, "Áustria", 47.0)])
c.maq("espera", 55.6, [1.6, 1.4, 4.6], [-.1, 1.25, 3.6], [0, .95, 0], [bloco([5.6, 2.8, .1], [0, 1.4, -1.1], "#3F5A48"), bloco([1.1, 1.0, .06], [1.6, 1.6, -1.05], "#8FC4F0", glow=.5), *mesa(.95, .35, 1.0, .7, .52), *conde(-.4, 0, 1.75), *anda(jornal(-.4, .8, .45, .9), (48.8, 0, 0, 0)), *[p for i, t in enumerate((49.6, 51.6, 53.0)) for p in [bloco([.62, .05, .5], [.95, .57 + i * .055, .35], ("#EFE8D6", "#D9D0BA", "#EFE8D6")[i], fromMs=k(t), rotationY=.12 * (i - 1)), bloco([.5, .052, .06], [.95, .572 + i * .055, .22], PRETO, fromMs=k(t), rotationY=.12 * (i - 1))]]], bx(5.6, 3, "#5A3B28"), SALA, reconstruction=True, **F31)
c.maq("vergonha", 61.0, [-2.0, 1.6, 5.6], [.2, 1.3, 4.3], [0, .95, 0], [bloco([6, 2.8, .1], [0, 1.4, -1.2], "#39424F"), CARTAZ("DELEGACIA", .1, 1.85, -1.1, 2.0, .44, 150, "#22345C"), bloco([1.9, .85, .6], [-1.0, .45, -.1], "#5A3B28"), bloco([2.0, .06, .7], [-1.0, .9, -.1], "#7A5236"), *corpo(-1.0, -.65, "#22345C", 3, 1.75, chapeu="policia", bigode=True), *anda(peixe_homem(.75, .35, 1.6), (58.6, 0, 0, 0), (60.4, -.25, 0, 0), (61.2, -.2, 0, 0)), *[bola(.035, [round(.95 + i * .13, 2), 1.55 + .08 * (i % 2), .75], "#8FD8F8", glow=1.4, fromMs=k(57.9), untilMs=k(59.6)) for i in range(3)]], bx(6, 3.2, "#4A4F58"), FRIO, reconstruction=True, **F31)
c.foto("comprou", 65.2, "t6", (.5, .5, 1.0), (.5, .35, 1.25), look="vivo")
c.foto("volta", 72.4, "dome", (.35, .5, 1.05), (.6, .55, 1.35), look="vivo")
c.maq("policia", 76.0, [-1.8, 1.4, 5.4], [.2, 1.2, 4.4], [0, .85, 0], [*predios(-1.9, 16, 9), *torre(-1.8, -1.2, .7), *corpo(-1.3, .5, "#22345C", 1, 1.6, chapeu="policia"), *corpo(-.6, .2, "#22345C", 3, 1.6, chapeu="policia", bigode=True), *anda(conde(.9, .4, 1.65), (73.4, 0, 0, 0), (76.0, 1.5, 0, 0)), *giro(72.4, 76.2, -.8, 1.6, 1.0)], bx(6.6, 4, "#3A3F46"), FRIO, reconstruction=True, **F31)
c.foto("foge", 77.6, "liner2", (.45, .5, 1.05), (.6, .5, 1.25), look="vivo")
c.globo("america", 79.8, gc((77.4, -28, 46, 1.2, .1), (80, -52, 44, 1.0, .15)), (-40, 25), exposure=1.0, routes=[rota(77.6, 79.6, PAR, [-40, 50], NYC)], pins=[pin(PAR, "Paris", 77.5), pin(NYC, "Nova York", 79.0)])
c.tx = [T(8.7, 10.1, "Confessa um crime", size=48, color="secondary"), T(17.8, 20.0, "Agora faz sentido", size=48), T(20.8, 25.0, "A prova do cargo", size=44, color="secondary"), T(25.7, 28.0, "Não se vende a torre", size=46, position="top"), T(30.4, 33.0, "Se vende a vez", size=50, color="secondary", position="top"), T(35.0, 38.1, "Quanto custou?", size=48), T(54.4, 55.5, "Nada", size=58), T(55.9, 58.8, "Vergonha", size=56, color="secondary"), T(63.1, 65.0, "E com propina", size=52), T(67.6, 72.2, "Segunda tentativa", size=48), T(76.2, 77.5, "Rumo à América", size=48)]
c.so += [S("toque", 1.2), S("toque", 2.3), S("toque", 3.3), S("impacto", 8.6, volume=.6), S("carimbo", 21.6), S("impacto", 25.5), S("clique", 36.4), S("impacto", 40.4, volume=.6), S("passagem", 45.4), S("clique", 49.6), S("clique", 51.6), S("clique", 53.0), S("impacto", 55.8), S("impacto", 74.2, volume=.7), S("vento", 76.2, durationMs=2600, volume=.5)]
c.salva()

# 6 ================================================================ o golpista honesto
c = Cap(6, 67.5, dict(already=4, alreadyPaid=[1, 2]))
c.maq("denovo", 3.6, [1.6, 1.5, 4.2], [-.1, 1.3, 3.4], [0, .95, 0], [*mesa(0, 0, 2.8, 1.6, .56), *caixa(0, .6, 0, 1.0, sai=1.4), bloco([6, 2.8, .1], [0, 1.4, -1.3], "#A9713C")], bx(5.4, 3.4, "#8E6F45"), SALA, reconstruction=True, **F31)
c.maq("xerife", 10.4, [-1.8, 1.5, 5.2], [.2, 1.3, 4.2], [0, .95, 0], [bloco([6.4, 2.8, .1], [0, 1.4, -1.5], "#C98A4A"), CARTAZ("SHERIFF", .6, 1.95, -1.4, 1.9, .46, 160, "#5B3E1E"), *corpo(-.95, .2, "#8E6F45", 3, 1.75, chapeu="texas", bigode=True), disco(.07, .03, [-1.1, .75, .53], OURO, glow=.9), *mesa(.75, .2, 1.8, 1.0, .5), *caixa(.35, .53, .15, .6), *maco(1.25, .56, .3, 4, .8), *maco(1.25, .56, -.05, 5, .8)], bx(6.4, 3.6, "#A97B45"), SALA, reconstruction=True, **F31)
c.globo("cacada", 14.7, gc((10.4, -97, 33, .6, .2), (14.9, -90.5, 38.5, .5, .25)), (-90, 30), exposure=1.0, routes=[rota(11.0, 13.6, TEX, CHI)], pins=[pin(TEX, "Texas", 10.6), pin(CHI, "Chicago", 13.0)])
c.motion("suporte", 22.2, P("Baloes", .5, .5, 1.35, itens=[dict(texto="ESSA CAIXA NÃO FUNCIONA!", lado="e", emMs=200), dict(texto="O senhor está usando errado.", lado="d", emMs=c.r(17.4)), dict(texto="Tome aqui, pelo incômodo.", lado="d", emMs=c.r(19.6))]), reconstruction=True)
c.foto("falso", 26.2, "nota1", (.5, .5, 1.02), (.5, .4, 1.4), look="vivo")
c.motion("nota10", 31.0, P("Conquista", .5, .5, 1.5, titulo="SUPORTE TÉCNICO", texto="Avaliação: 5 estrelas", pontos="+5"))
c.foto("capone", 37.3, "capo1", (.5, .2, 1.0), (.5, .22, 1.25), look="vivo")
c.maq("cofre", 45.0, [1.8, 1.5, 4.9], [-.1, 1.25, 3.9], [0, .85, 0], [bloco([6, 2.8, .1], [0, 1.4, -1.3], "#4C3A44"), *cofre(.5, -.4, 1.05), *conde(-1.15, .2, 1.7), *ate(maco(-.45, .75, .5, 4, .7), None, 39.8), *[bloco([.5, .5, .03], [-.55, 1.95, -1.23], CREME), bloco([.5, .13, .035], [-.55, 2.15, -1.22], VM)], *[bloco([.06, .06, .04], [-.73 + (i % 7) * .06, 2.05 - (i // 7) * .08, -1.21], VM, fromMs=k(39.9 + i * .085)) for i in range(28)]], bx(6, 3.4, "#3A2A22"), SALA, reconstruction=True, **F31)
c.foto("honesto", 52.3, "capo3", (.72, .4, 1.15), (.72, .4, 1.5), look="vivo")
c.maq("presente", 58.3, [-1.6, 1.4, 4.8], [.2, 1.25, 3.7], [0, .95, 0], [bloco([6, 2.8, .1], [0, 1.4, -1.3], "#4C3A44"), *corpo(-.95, .1, "#D9D0BA", 3, 1.85, chapeu="feltro", gravata=PRETO), *conde(.95, .1, 1.7), *anda(maco(-.4, .85, .55, 3, .75), (52.6, 0, 0, 0), (54.4, .85, 0, 0)), *mesa(0, -.7, 2.0, .7, .7)], bx(6, 3.4, "#3A2A22"), SALA, reconstruction=True, **F31)
c.foto("reparou", 63.7, "lus1", (.5, .28, 1.15), (.48, .26, 1.45), look="vivo")
c.foto("saiu", 67.5, "ts2", (.5, .5, 1.02), (.5, .5, 1.25), look="vivo")
c.tx = [T(4.0, 7.6, "Pago com impostos", size=48), T(7.8, 10.2, "Mais de US$ 100 mil", size=48, color="secondary"), T(24.9, 26.0, "Era falso", size=56, color="secondary"), T(31.4, 33.0, "Al Capone", size=56), T(34.8, 37.1, "US$ 50 mil", size=54, color="secondary"), T(42.0, 44.8, "Devolveu tudo", size=50), T(50.4, 52.1, "Um homem honesto", size=48), T(54.2, 58.0, "US$ 5 mil de presente", size=46, color="secondary"), T(60.5, 63.5, "Boas demais?", size=50), T(65.4, 67.2, "Saiu no jornal", size=50)]
c.so += [S("motor", .6, durationMs=1200, volume=.5), S("clique", 1.4), S("clique", 1.8), S("impacto", 3.8, volume=.5), S("impacto", 13.4, volume=.6), S("toque", 17.4), S("impacto", 24.8, volume=.7), S("subida", 26.4, durationMs=900), S("impacto", 31.4), S("impacto", 39.8, volume=.7), S("carimbo", 43.2), S("toque", 54.4), S("impacto", 65.4)]
c.salva()

# 7 ================================================================ a chave no bolso
c = Cap(7, 74.3, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 62.6))
c.maq("grafica", 3.4, [-1.7, 1.6, 5.0], [.2, 1.35, 3.9], [0, .9, 0], [bloco([6, 2.8, .1], [0, 1.4, -1.2], "#3A4656"), bloco([1.8, .5, 1.0], [-.2, .3, 0], "#2B323C"), bloco([.14, 1.4, 1.0], [-1.05, .9, 0], "#4A5563"), bloco([.14, 1.4, 1.0], [.65, .9, 0], "#4A5563"), deitado(.24, 1.56, [-.2, 1.15, 0], "#8A8F99"), deitado(.2, 1.56, [-.2, .72, 0], "#6B7888"), *[p for i in range(12) for p in [dict(q, fromMs=k(.4 + i * .45), untilMs=k(1.8 + i * .45)) for q in anda(nota(-.2, .92, .5, e=.9), (.4 + i * .45, 0, 0, 0), (1.5 + i * .45, .1 * (i % 3 - 1), -.72, .95))]], *maco(-.2, .1, 1.45, 3, .95), *corpo(1.35, .15, CREME, 3, 1.6, chapeu="cabelo", gravata="#2F6FA8")], bx(6, 3.8, "#3A3F46"), FRIO, reconstruction=True, **F31)
c.foto("impressa", 5.9, "cem2", (.5, .75, 1.05), (.5, .75, 1.3), look="vivo")
c.motion("pormes", 9.5, P("Contador", .5, .5, 1.3, valor=100000, rotulo="dólares por mês", durMs=2400))
c.maq("namorada", 15.7, [1.5, 1.4, 4.4], [-.1, 1.25, 3.4], [0, .95, 0], [bloco([5.6, 2.8, .1], [0, 1.4, -1.1], "#7A4A5A"), *mesa(.65, .25, 1.1, .7, .6), *telefone(.6, .63, .25, .85), *corpo(-.45, .1, "#C2456E", 3, 1.75, chapeu="cabelo", gravata="#F2EFE8"), bola(.1, [-.45, 1.5, -.08], "#3A2A1C"), lz(0, 0, 2.1, 1.3, 5, 4, "#FFD9A0")], bx(5.6, 3, "#4A2E22"), SALA, reconstruction=True, **F31)
c.maq("cerco", 20.9, [-2.4, 1.8, 6.4], [.2, 1.5, 5.0], [0, .9, 0], [*predios(-2.0, 21, 10, alt=(1.6, 3.0)), bloco([7.4, .04, 1.3], [0, .04, 1.2], "#3A3F46"), *carro(-2.4, 1.25, .95, PRETO), *carro(2.4, 1.25, .95, "#26282E"), *conde(0, .2, 1.6), *[p for i, (x0, z0, x1, z1) in enumerate(((-2.4, .3, -.8, .3), (2.4, .3, .8, .3), (-1.7, 1.6, -.5, .85), (1.7, 1.6, .5, .85))) for p in anda(corpo(x0, z0, "#6A5F50", i, 1.55, chapeu="feltro"), (17.7, 0, 0, 0), (19.8, x1 - x0, 0, z1 - z0))]], bx(7.6, 5, "#6A6F7A"), FRIO, reconstruction=True, **F31)
c.maq("mala", 30.2, [1.5, 2.0, 4.2], [-.1, 1.6, 3.1], [0, .75, .1], [*mesa(0, 0, 2.8, 1.4, .5), *mala(-.35, .53, 0, 1.0), *chave(.85, 1.15, .45, 1.0, fromMs=k(26.4)), lz(0, .85, 1.5, 1.0, 4, 2.5, "#FFE2A8", fromMs=k(26.4)), bloco([5.4, 2.8, .1], [0, 1.4, -1.3], "#39424F")], bx(5.2, 3.2, "#4A4F58"), SALA, reconstruction=True, **F31)
c.foto("metro", 33.1, "ts1", (.5, .5, 1.02), (.55, .45, 1.3), look="vivo")
c.maq("armario", 35.7, [-1.6, 1.5, 4.8], [.35, 1.3, 3.4], [.25, 1.2, -.5], [*armarios(), *[p for q in range(3) for p in maco(.36, .98 + q * .16, -.18, 2, .8)], lz(0, .36, 1.4, .8, 6, 2, "#FFE2A8")], bx(5.4, 3, "#6A6F7A"), FRIO, reconstruction=True, **F31)
c.foto("chapas", 37.8, "cem1", (.5, .26, 1.3), (.5, .24, 1.8), look="vivo")
c.foto("agente", 41.5, "dist", (.5, .5, 1.0), (.5, .5, 1.15), look="vivo")
c.foto("resposta", 46.7, "lus1", (.52, .3, 1.15), (.48, .28, 1.5), look="vivo")
def corda(x, y0, y1, z): return [bloco([.05, y0 - y1, .04], [x, (y0 + y1) / 2, z], "#F4EEDD"), *[bola(.05, [x, y0 - .3 - i * .42, z], "#E2D9C2") for i in range(int((y0 - y1) / .42))]]
def fuga(a, b, pano=None, y0=2.95, y1=.45):
    xj = 0; o = [*prisao(0, -.9, 5, 6, vazia=(4, 3)), *corda(.41, 3.05, .2, -.35)]
    o += anda(corpo(.41, -.2, "#4C6E9A", 3, .9, y0 - .35, chapeu="cabelo", gravata="#4C6E9A"), (a, 0, 0, 0), (b, 0, y1 - y0, 0))
    if pano: o += [dict(i, fromMs=k(pano)) for i in [bloco([.16, .16, .03], [.62, y0 - .35, -.12], BR, moves=[dict(atMs=k(pano + j * .3), position=[round(.62 + (.14 if j % 2 else -.05), 2), round(y0 + .1 + (y1 - y0) * min(1, max(0, (pano + j * .3 - a) / (b - a))), 2), -.1]) for j in range(24)])]]
    return o
c.maq("lencol", 54.0, [2.6, 2.4, 6.6], [.4, 2.6, 5.0], [.3, 2.3, -.5], fuga(48.4, 54.0, None, 2.95, 2.3), bx(7, 4.4, "#6A6F7A"), DIA, reconstruction=True, **F31)
c.maq("limpa", 62.3, [-2.6, 1.3, 7.0], [.3, 1.5, 6.0], [.1, 1.55, 0], [*fuga(54.0, 62.0, 56.8, 2.3, .4), *bonecos_rua(1.6, 9)], bx(7.4, 5.2, "#6A6F7A"), DIA, reconstruction=True, **F31)
c.foto("viu", 65.7, "limpa2", (.55, .3, 1.05), (.6, .3, 1.4), look="vivo")
c.foto("pittsburgh", 70.7, "pitt", (.4, .5, 1.02), (.6, .5, 1.25), look="vivo")
c.foto("alcatraz", 74.3, "alc1", (.5, .5, 1.05), (.5, .5, 1.3), look="vivo")
c.tx = [T(.4, 2.9, "1930", size=60), T(3.5, 5.7, "Agora imprime de verdade", size=42, color="secondary"), T(13.7, 15.5, "Ligação anônima", size=50), T(16.0, 19.8, "Maio de 1935", size=52), T(23.6, 25.0, "Só roupa", size=52), T(26.6, 29.9, "E uma chave", size=52, color="secondary"), T(30.6, 32.9, "Times Square", size=52), T(33.9, 37.5, "US$ 51 mil falsos", size=48, color="secondary"), T(42.7, 46.4, "Vocês me enganaram", size=48), T(48.6, 51.2, "Lençóis na janela", size=48), T(56.9, 59.6, "Um pano?", size=54, color="secondary", position="top"), T(62.7, 65.5, "Só um limpador", size=50), T(66.1, 70.4, "Menos de um mês", size=50), T(72.5, 74.0, "Alcatraz", size=58, color="secondary")]
c.so += [S("motor", .4, durationMs=5000, volume=.6), S("subida", 7.0, durationMs=2000), S("clique", 13.6), S("impacto", 17.8, volume=.7), S("impacto", 26.4), S("clique", 30.4), S("impacto", 33.8, volume=.6), S("toque", 42.6), S("vento", 48.4, durationMs=5000, volume=.5), S("toque", 56.8), S("impacto", 62.6), S("impacto", 72.6)]
c.salva()

# 8 ================================================================ a gente confere
c = Cap(8, 89.0, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("lista", 8.3, P("ListaRiscada", .5, .5, 1.45, itens=[dict(texto="A prisão", emMs=c.r(2.4)), dict(texto="A fuga", emMs=c.r(5.0))]))
c.maq("arquivo", 14.4, [-1.7, 1.5, 5.2], [.2, 1.3, 4.4], [.15, 1.0, 0], [bloco([4.2, 2.4, .6], [0, 1.22, -.9], "#5A3B28"), *[bloco([.92, .5, .05], [-1.5 + i * 1.0, .35 + j * .58, -.58], "#8F6343") for i in range(4) for j in range(4) if (i, j) not in ((1, 1), (2, 2))], *[bloco([.3, .1, .03], [-1.5 + i * 1.0, .4 + j * .58, -.55], CREME) for i in range(4) for j in range(4) if (i, j) not in ((1, 1), (2, 2))], *[p for (i, j), t in (((1, 1), 8.8), ((2, 2), 11.8)) for p in [bloco([.92, .5, .02], [-1.5 + i, .35 + j * .58, -.59], "#0D0A08"), *anda([bloco([.92, .5, .05], [-1.5 + i, .35 + j * .58, -.58], "#A9713C"), bloco([.8, .04, .5], [-1.5 + i, .14 + j * .58, -.85], "#3A2618")], (t, 0, 0, 0), (t + .8, 0, 0, .5))]], host("cientista", [1.45, .02, .3], (0, "parado"), (12.6, "em_panico"), scale=1.05, lit=.35, rotationY=-.4)], bx(5.4, 3.2, "#4A2E22"), SALA, **F31)
c.motion("nada", 21.7, P("Dossie", .5, .5, 1.12, codigo="1925", linhas=[dict(rotulo="Processo", valor="nenhum conhecido"), dict(rotulo="Notícia da época", valor="nenhuma conhecida")], carimbo="SEM PROVA", carimboMs=c.r(20.0)), reconstruction=True)
c.maq("some", 26.0, [1.2, 1.4, 3.8], [-.1, 1.25, 3.0], [0, 1.0, 0], [*[dict(i, untilMs=k(23.5)) for i in peixe_homem(0, 0, 1.7)], placa("?", [0, .92, .1], .7, .85, 420, "#0F0B0A", glow=.9, border=False, fromMs=k(23.6))], bx(4.6, 3), FRIO, reconstruction=True, **F31)
c.motion("moeda", 30.9, P("Rolagem", .5, .48, 1.5, valores=["DÓLAR", "FRANCO"], em=[150, c.r(28.2)], rotulo="muda conforme quem conta", tamanho=170, cor=OURO))
c.foto("hotel", 35.5, "cri2", (.35, .5, 1.05), (.6, .5, 1.3), look="vivo")
c.motion("livro", 42.7, P("AnoGigante", ano="1961", frase="O relato mais antigo", foto=c.fig("t2", .5, .5, 1.05)))
c.foto("autor", 48.0, "dist", (.5, .5, 1.15), (.5, .5, 1.0), look="vivo")
c.globo("longe", 51.7, gc((48.0, -38, 42, 1.3, .1), (52, -33, 45, 1.15, .15)), (-35, 25), exposure=1.0, pins=[pin(NYC, "O autor", 48.3), pin(PAR, "A venda?", 49.2)])
c.foto("proprio", 56.7, "lus1", (.48, .28, 1.2), (.47, .26, 1.6), look="vivo")
c.foto("capone", 61.2, "capo2", (.4, .3, 1.05), (.42, .22, 1.5), look="vivo")
c.maq("duplo", 70.1, [-1.5, 1.5, 5.2], [.2, 1.3, 4.5], [0, 1.0, 0], [bloco([5.8, 2.8, .1], [0, 1.4, -1.0], "#39424F"), *peixe_homem(0, .1, 1.75), CARTAZ("VERGONHA", 0, .32, .62, 1.5, .36, 140, "#5B3E1E"), CARTAZ("SEM QUEIXA", -1.2, 1.55, -.1, 1.2, .42, 130, "#22345C", fromMs=k(64.8)), CARTAZ("SEM PROVA", 1.2, 1.55, -.1, 1.2, .42, 130, VM, fromMs=k(68.3))], bx(5.6, 3), FRIO, reconstruction=True, **F31)
c.foto("hotelfoto", 74.4, "cri1", (.5, .5, 1.02), (.45, .5, 1.3), look="vivo")
c.foto("pode", 79.8, "noite", (.5, .5, 1.0), (.5, .35, 1.3), look="vivo")
def banca(): return [bloco([2.0, .75, .7], [1.2, .39, 0], "#5A3018"), bloco([2.1, .06, .8], [1.2, .78, 0], "#7A4526"), *[p for i in range(5) for p in (bloco([.26, .09, .34], [.45 + i * .36, .86, .1], (VM, "#2F6FA8")[i % 2]), bloco([.26, .09, .34], [.45 + i * .36, .95, .1], ("#D9C08A", VM)[i % 2]))], *[bloco([.42, .06, .9], [.36 + i * .42, 2.0, .1], (VM, BR)[i % 2]) for i in range(5)], bloco([.05, 1.95, .05], [.18, 1.0, .5], "#5A3018"), bloco([.05, 1.95, .05], [2.22, 1.0, .5], "#5A3018"), CARTAZ("A HISTÓRIA", 1.2, .42, .37, 1.6, .4, 140), *conde(1.2, -.5, 1.8), lz(0, 1.2, 1.5, .9, 5, 3, "#FFE2B0")]
c.maq("banca", 89.0, [-2.5, 1.6, 6.6], [.2, 1.4, 5.2], [0, 1.0, 0], [*banca(), *predios(-2.6, 24, 10), *torre(-1.6, -1.8, 1.0), *[p for i in range(7) for p in ate(corpo(round(-.25 - i * .5, 2), .35 + .12 * (i % 2), ("#D3342B", "#4C8FD6", "#3FA35B", "#F2C230", "#8E6F45", "#C2456E", "#6A6F7A")[i], i, 1.35, chapeu=("cabelo", "coco", "feltro")[i % 3]), 81.0 + i * .5)]], bx(7.4, 5, "#7A6A5E"), DIA, reconstruction=True, **F31)
c.tx = [T(6.7, 8.2, "E a venda?", size=56, color="secondary"), T(8.7, 11.6, "Boletim de 1925?", size=48), T(12.9, 14.2, "Ninguém mostrou", size=48, color="secondary"), T(24.0, 25.8, "Nem documento dele", size=44), T(40.7, 42.5, "Mais de 30 anos depois", size=42), T(33.2, 35.3, "O hotel", size=52), T(43.2, 47.8, "Um agente americano", size=46), T(49.6, 51.5, "Não viu nada", size=50, color="secondary"), T(55.0, 56.5, "O próprio Lustig?", size=48), T(58.8, 61.0, "Boa demais", size=52), T(72.0, 74.2, "Segredo não se confere", size=44), T(74.6, 77.2, "Pode ter acontecido", size=46), T(77.6, 79.6, "Ninguém provou", size=50), T(80.2, 83.2, "O golpe maior", size=52, color="secondary", position="top"), T(86.8, 88.6, "E o recibo?", size=52)]
c.so += [S("carimbo", 2.4), S("carimbo", 5.0), S("impacto", 6.7, volume=.6), S("clique", 8.8), S("clique", 11.8), S("carimbo", 20.0), S("vento", 23.4, durationMs=2000, volume=.6), S("clique", 28.2), S("impacto", 36.0), S("impacto", 55.0, volume=.7), S("carimbo", 64.8), S("carimbo", 68.3), S("subida", 78.6, durationMs=1300), S("impacto", 80.0), S("impacto", 86.7, volume=.7)]
c.salva()

# 9 ================================================================ fechamento
c = Cap(9, 49.8, dict(already=4, alreadyPaid=[1, 2, 3]))
c.maq("nome", 3.7, [1.4, 1.4, 4.4], [-.1, 1.25, 3.5], [0, 1.0, 0], [bloco([5.4, 2.8, .1], [0, 1.4, -.9], "#39424F"), *conde(0, .1, 1.8), CARTAZ("NOME: ?", 0, .34, .62, 1.6, .42, 160, "#0D1117")], bx(5, 3), FRIO, reconstruction=True, **F31)
c.foto("cidade", 10.5, "hos1", (.5, .5, 1.02), (.55, .5, 1.3), look="vivo")
c.motion("fiapo", 15.0, P("Dossie", .5, .5, 1.12, codigo="NASCIMENTO", linhas=[dict(rotulo="Cidade", valor="Hostinné?"), dict(rotulo="Registro", valor="não achado")], carimbo="SEM PROVA", carimboMs=c.r(13.0)), reconstruction=True)
c.foto("missouri", 22.8, "spri1", (.5, .5, 1.05), (.55, .55, 1.35), look="vivo")
c.foto("atestado", 29.3, "cert", (.5, .3, 1.0), (.28, .29, 1.9), look="vivo")
c.foto("profissao", 35.7, "cert", (.32, .6, 1.9), (.36, .61, 2.5), look="vivo")
c.foto("lugar", 41.9, "noite", (.5, .5, 1.0), (.5, .4, 1.2), look="vivo")
c.maq("fim", 49.8, [-1.9, 1.3, 6.8], [.2, 1.6, 6.0], [.4, 1.55, 0], [*torre(1.2, -.6, 1.1), *predios(-2.8, 31, 11), host("jornalista", [-1.0, .02, .9], (0, "parado"), scale=.85, lit=.4, rotationY=.5), bola(.04, [1.2, 3.55, -.6], "#FFE2A8", glow=3)], bx(7.6, 5, "#3E4A3A"), dict(FRIO, focus=[0, 1.2, 0]), **F31)
c.tx = [T(2.1, 3.5, "O nome verdadeiro", size=48, position="top"), T(4.2, 8.0, "Hostinné", eyebrow="República Tcheca", size=52), T(20.6, 22.6, "1947", size=60), T(25.9, 27.8, "Atestado de óbito", size=46)]
c.so += [S("impacto", 2.1, volume=.6), S("carimbo", 13.0), S("impacto", 17.3, volume=.6), S("toque", 27.9), S("impacto", 32.2, volume=.7), S("impacto", 34.2, volume=.6)]
c.salva()
