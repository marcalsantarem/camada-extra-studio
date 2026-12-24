#!/usr/bin/env python3
"""Monta os storyboards de ano-de-branco-c01..c09 (python3 episodes/ano-de-branco/build_storyboards.py). Kit em kit.py."""
import kit
from kit import *

MIX = ["#C2473B", "#3F6FA8", "#D9A441", "#4E8A5A", "#8A5AA0"]
DARK = rd(2.4, "#242A33")
def imp(c, f, w, h, leg=None, presa="fita", **z): return dict(largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def mini(c, f, x=.5, y=.5, zoom=1): return grupo(P("FotoImpressa", 132 / 1280, 142 / 720, **imp(c, f, 216, 140, None, "nada", x=x, y=y, zoom=zoom)))
def BATIDA(a, b): return [*casa(-1.2, -.3, 1.35), modelo("lp.police_car", [1.7, .02, .5], .85, -1.2), *tambor(-.1, .9, .55), *giro(a, b, 1.7, 1.3, .6), modelo("lp.tree_palm", [-2.6, .02, -.9], 2.3)]
def mar(): return [onda(-.85), onda(-1.3, .3), onda(-1.7, -.2)]
def VARAL(): return [cil(.05, 2.5, .05, [-2.7, 1.25, 0], "#6B5038"), cil(.05, 2.5, .05, [2.7, 1.25, 0], "#6B5038"), bloco([5.4, .02, .02], [0, 2.3, 0], "#D8D2C4")]
def cueca(x, y, z, cor, e=1.0, **a): return [dict(i, **a) for i in (bloco([1.0 * e, .34 * e, .06], [x, y - .1 * e, z], cor), bloco([1.02 * e, .09 * e, .07], [x, y + .04 * e, z], "#F2EFE8"), bloco([.44 * e, .3 * e, .06], [x - .28 * e, y - .4 * e, z], cor), bloco([.44 * e, .3 * e, .06], [x + .28 * e, y - .4 * e, z], cor))]
def predio(x, z, w, h, cor="#39424E", n=6, aceso="#FFC46B"): return [bloco([w, h, .7], [x, .02 + h / 2, z], cor), *[bloco([w * .16, .09, .02], [x + (j - 1) * w * .28, .3 + i * (h - .4) / n, z + .36], aceso, glow=.7) for i in range(n) for j in range(3) if (i * 3 + j * 5) % 4]]
def cai(x, y0, z, a, b, n=9, w=1.2, cor="#FFE2A0"):
    """cascata de fogos: pontos de luz que descem da altura y0 ao chão, de a até b"""
    o = []
    for i in range(n):
        t = a + i * .22
        while t < b - .3:
            px = x - w / 2 + (i * 7 % n) / (n - 1) * w; o.append(bola(.045, [px, y0, z], cor, glow=3, fromMs=k(t), untilMs=k(min(b, t + 1.5)), moves=mv((t, px, y0, z), (t + 1.5, px, .15, z + .12)))); t += 1.7
    return o
def estouro(x, y, z, a, cor, r=.75, n=12): return [bola(.045, [x, y, z], cor, glow=3, fromMs=k(a), untilMs=k(a + 1.3), moves=mv((a, x, y, z), (a + .7, x + r * math.cos(i * math.tau / n), y + r * math.sin(i * math.tau / n), z), (a + 1.3, x + 1.12 * r * math.cos(i * math.tau / n), y - .25 + 1.12 * r * math.sin(i * math.tau / n), z))) for i in range(n)]
def sobe(o, dy): return [dict(i, position=[i["position"][0], i["position"][1] + dy, i["position"][2]]) for i in o]
TEM_TATA = "tata" in CRED
def tata(c, i, b, *a, texto=None):
    """retrato de Tata Tancredo; sem a foto, o sambista de branco com os tambores"""
    if TEM_TATA: return c.pag(i, b, "tata", *a)
    c.maq(i, b, [-1.5, 1.5, 5.6], [.7, 1.4, 4.4], [0, .95, 0], [*pessoa(0, 0, BR, 0, 2.0), *tambor(-1.1, .35, .8, "#B3261E"), *tambor(1.1, .35, .65, "#F2EFE8"), *vela(-.5, .8), *vela(.5, .8), lz(0, 0, 1.6, 1.2, 4, 4)], rd(2.3, "#2A2620"), dict(QUENTE, beam=.25), fov=30, blur=1.5, reconstruction=True)
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]

# 1 ================================================================ gancho
c = Cap(1, 55.2, dict(lightAt=[14100, 16700, 21000, 24100]))
c.foto("fogos", 5.9, "copa8", (.5, .6, 1.05), (.5, .45, 1.2))
c.maq("branco", 14.0, [-2.6, 2.3, 7.2], [1.2, 1.9, 6.0], [0, .6, .5], [*praia(3.0), *ate(povo(5, 15, .44, -.2, .5, MIX), None, 12.5), *ate(povo(5, 15, .44, -.2, .5), 12.5), *mar()], PB,
      dict(NOITE, level=lv((5, .8), (12.3, .8), (12.5, 1.9), (13.4, 1.15)), focus=[0, .4, .8]), fov=33, blur=1.3)
c.foto("q_branco", 16.5, "guia", (.45, .45, 1.06), (.5, .5, 1.16))
c.maq("q_policia", 20.8, [3.2, 1.7, 7.0], [1.6, 1.5, 6.2], [.1, .7, 0], BATIDA(16.3, 21.2), bx(7, 4, "#2A2620"), dict(NOITE, level=lv((16, .5), (21, .6)), focus=[0, .4, 0]), fov=32, blur=1.3, reconstruction=True)
c.maq("q_calcinha", 23.7, [-1.4, 1.6, 6.4], [.4, 1.7, 4.8], [0, 1.6, 0], [*VARAL(), *camisa(-1.6, 2.28, 0, BR, .8), *calcinha(0, 2.2, 0, CORES["amarelo"], 1.05), *camisa(1.6, 2.28, 0, BR, .8)], bx(6.4, 3, "#33402E"), dict(QUENTE, ambient=.7), fov=31, blur=1.4)
c.maq("promessa", 29.6, [1.8, 1.5, 7.8], [.6, 1.6, 6.8], [.9, 1.2, 0], [placa("PAZ", [-1.2, 1.9, -.4], 1.7, .72, 96, "#F2EFE8", color="#1A212B"), placa("+  ?", [-1.2, 1.08, -.4], 1.7, .72, 96, "#B3261E", fromMs=k(26.2), glow=.6), host("detetive", [.5, .02, .4], (0, "parado"), (25.8, "apontando"), scale=.86, lit=.1, flip=True)],
      rd(2.3, "#242A33"), dict(level=lv((23.6, .02), (24.4, 1)), ambient=.26, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.3, focusAt=[0, 1.2, 0])
c.motion("resposta", 34.9, P("Baloes", .5, .45, 1.5, largura=640, corpo=44, itens=[dict(texto="Por que você está de branco?", lado="e", emMs=c.r(29.9)), dict(texto="Ué... é paz!", lado="d", emMs=c.r(32.4))]), fundo="losangos")
c.motion("camadas", 38.9, P("VistaExplodida", .5, .54, 1.25, tamanho=300, abreMs=c.r(36.2), camadas=[dict(rotulo="?", cor="#B3261E"), dict(rotulo="?", cor="#8E5A1C"), dict(rotulo="?", cor="#2B4A6B"), dict(rotulo="PAZ", cor="#F2EFE8")]))
c.foto("tambor", 40.3, "axe", (.62, .55, 1.25), (.3, .5, 1.45))
c.foto("flor", 41.9, "flores", (.4, .3, 1.03), (.36, .3, 1.16))
c.maq("batida", 43.8, [-2.8, 1.3, 6.2], [-1.8, 1.3, 5.6], [.2, .7, 0], BATIDA(41.6, 44.2), bx(7, 4, "#2A2620"), dict(NOITE, level=lv((41, .6)), focus=[0, .4, 0]), fov=32, blur=1.3, reconstruction=True)
tata(c, "sambista", 46.8, [.35, -.3, 2.3], [.1, .3, 1.85], [0, .1, 0], [0, .45, 0])
c.motion("volta", 52.2, P("Calendario", .5, .5, 1.35, folhas=["2026", "2000", "1980", "1950", "1900", "1850", "1800", "1750", "1700", "1650"], durMs=c.r(51.4), faixa="ANO"))
c.foto("praia_vazia", 55.2, "mar_lua", (.4, .5, 1.15), (.5, .6, 1.35))
c.tx = [T(.3, 2.4, "Copacabana", eyebrow="Virada do ano, Rio", size=48), T(14.1, 16.3, "Por que branco?", position="top", size=40), T(16.7, 20.6, "Da batida policial à festa?", position="top", size=38), T(21.0, 23.5, "E a calcinha amarela?", position="top", size=40),
        T(26.3, 29.4, "Um segundo sentido", eyebrow="O branco tem", eyebrowColor="accent", position="free", x=790, y=210, size=38), T(39.1, 40.1, "Tambor", size=48), T(40.5, 41.7, "Flor no mar", size=48), T(42.1, 43.6, "Batida policial", color="primary", size=46), T(44.0, 46.6, "Um sambista", size=46)]
c.so += [S("impacto", 0), S("vento", .3, durationMs=5500, volume=.8), S("impacto", 1.4, volume=.6), S("subida", 10.8, durationMs=1700), S("impacto", 12.5), S("toque", 14.1), S("toque", 16.7), S("toque", 21.0), S("subida", 22.3, durationMs=1700), S("impacto", 24.1), S("clique", 30.1), S("clique", 32.4), S("passagem", 36.2), S("impacto", 39.1, volume=.6), S("impacto", 42.1, volume=.8), S("vento", 52.2, durationMs=2900, volume=.7)]
c.salva()

# 2 ================================================================ a festa francesa
c = Cap(2, 48.7, dict(already=4))
c.motion("palavra", 4.7, P("TituloTrailer", texto="RÉVEILLON", sub="vem do francês", corpo=150), fundo="escuro")
c.motion("acordar", 6.7, P("Olho", .5, .44, 1.5, pisca=[c.r(4.8) + 100, c.r(5.6)], tamanho=300), P("Pilula", .5, .84, 1.2, ini=c.r(5.5), icone=txt("!", 34, "#15181E"), texto="acordar"))
c.foto("rei", 8.2, "luis14", (.5, .34, 1.15), (.5, .3, 1.35))
c.foto("salao", 11.4, "salao14", (.5, .5, 1.05), (.5, .5, 1.3))
c.foto("versalhes", 13.6, "versalhes", (.4, .62, 1.6), (.6, .62, 1.35))
c.motion("calendario", 17.3, P("Calendario", .5, .5, 1.35, folhas=["28", "29", "30", "31"], durMs=c.r(16.0), faixa="DEZEMBRO"), fundo="papel")
c.motion("navio", 21.7, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=-16, lat=20, graus=112), dict(atMs=4300, lon=-22, lat=7, graus=146)], rotas=[dict(de=[2.35, 48.85], ate=COPA, curva=.24, emMs=500, durMs=3000, icone="navio")], pinos=[dict(em=[2.35, 48.85], texto="Paris", emMs=150), dict(em=COPA, texto="Rio de Janeiro", emMs=c.r(20.4))]))
c.foto("mesa", 24.6, "baile1909", (.45, .5, 1.05), (.7, .7, 1.55))
c.foto("baile", 27.7, "ceia_baile", (.5, .5, 1.05), (.5, .45, 1.25))
c.motion("falta", 35.4, P("ListaRiscada", y=.5, s=1.3, largura=560, itens=[dict(texto="Areia", emMs=c.r(28.6), riscaMs=c.r(31.0)), dict(texto="Onda", emMs=c.r(28.9), riscaMs=c.r(32.6)), dict(texto="Flor na água", emMs=c.r(29.2), riscaMs=c.r(34.4))]), fundo="papel")
c.foto("colorido", 38.9, "boemia", (.25, .6, 1.5), (.75, .6, 1.3))
c.motion("dois", 45.5, P("AntesDepois", camadas=[dict(conteudo=c.fig("versalhes", .5, .6, 1.3), rotulo="O NOME"), dict(conteudo=c.fig("copa8", .5, .6, 1.05), rotulo="O COSTUME")], cortes=[caminho((0, .92), (c.r(41.2), .92), (c.r(42.6), .2), (c.r(45.4), .12))]))
c.maq("policia", 48.7, [2.8, 1.5, 6.6], [1.7, 1.4, 5.8], [.1, .7, 0], BATIDA(45.3, 48.8), bx(7, 4, "#2A2620"), dict(NOITE, level=lv((45, .5)), focus=[0, .4, 0]), fov=32, blur=1.3, reconstruction=True)
c.tx = [T(6.9, 8.0, "Século 17", size=50), T(8.5, 11.2, "Festas da nobreza", eyebrow="França", size=46), T(11.6, 13.4, "A noite inteira", eyebrow="Baile em Versalhes, 1745", size=44), T(17.6, 20.1, "Século 19", position="top", size=46), T(22.0, 24.4, "Salão e mesa farta", eyebrow="Pintura de 1909", size=42), T(24.8, 27.5, "França, com calor do Rio", size=42), T(36.0, 38.7, "Ninguém exigia branco", size=44), T(46.0, 48.4, "Sem bater", color="primary", size=48)]
c.so += [S("impacto", 2.4), S("clique", 5.5), S("impacto", 6.9, volume=.6), *[S("clique", a) for a in (14.6, 15.4, 16.0)], S("vento", 17.4, durationMs=3500, volume=.6), S("impacto", 20.4, volume=.6), *[S("clique", a) for a in (31.0, 32.6, 34.4)], S("passagem", 41.2), S("impacto", 45.9)]
c.salva()

# 3 ================================================================ terreiros e polícia
c = Cap(3, 84.6, dict(already=4))
c.foto("terreiro", 5.0, "axe", (.5, .5, 1.03), (.54, .48, 1.3))
c.globo("atlantico", 12.5, gc((4.8, 8, 0, 1.7, .05), (12.6, -34, -9, 1.35, .1)), (-20, 0), clouds=lv((0, .4)), exposure=1.1, routes=[dict(points=p, startMs=k(a), endMs=k(a + 3.2)) for a, p in ((5.4, [[2.4, 6.4], [-15, -2], [-38.5, -12.97]]), (6.0, [[13.2, -8.8], [-12, -17], [-43.2, -22.9]]), (6.6, [[-15.6, 11.9], [-30, 5], [-44.3, -2.5]]))])
c.motion("jeitos", 23.4, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=-39, lat=-9.5, graus=60), dict(atMs=10500, lon=-40, lat=-10.5, graus=60)], pinos=[dict(em=[-38.5, -12.97], texto="Candomblé", sub="Bahia", emMs=c.r(13.4)), dict(em=[-34.9, -8.05], texto="Xangô", sub="Recife", emMs=c.r(15.9)), dict(em=[-44.3, -2.53], texto="Casa de mina", sub="Maranhão", emMs=c.r(18.0), lado="esquerda"), dict(em=COPA, texto="Umbanda", sub="Rio de Janeiro", emMs=c.r(22.4))]))
c.foto("altar", 28.8, "altar", (.75, .45, 1.45), (.3, .42, 1.3))
CASAS = [*casa(-2.3, -.4, .85), *casa(-.8, -.9, .85, "#D9E4E6"), *casa(.8, -.9, .85, "#EADBC0"), *casa(2.3, -.4, .85, "#E4D3D3")]
c.maq("visita", 34.2, [-3.0, 2.8, 7.8], [1.6, 1.9, 6.8], [0, .6, -.1], [*CASAS, *pessoa(-2.3, .5), *pessoa(-.8, .1, pele=1), *pessoa(.8, .1, pele=2), *pessoa(2.3, .5, pele=3), dict(modelo("lp.police_car", [6.5, .02, 1.3], .75, -1.57), moves=mv((30.6, 6.5, .02, 1.3), (33.2, .1, .02, 1.3))), *giro(31, 34.6, .1, 1.1, 1.3)],
      bx(7.4, 4.6, "#2A2620"), dict(NOITE, level=lv((28, .8), (31, .55), (34, .4)), focus=[0, .3, 0]), fov=33, blur=1.3, reconstruction=True)
c.motion("anos", 38.2, P("LinhaDoTempo", paradas=[dict(ano=1890, emMs=c.r(35.6), titulo="Batidas", texto="em terreiros do Rio"), dict(ano=1946, emMs=c.r(37.4), titulo="56 anos depois")], pxPorAno=14, passo=10, cor=OURO))
c.maq("levam", 42.4, [2.8, 2.1, 7.0], [-1.0, 1.7, 6.4], [.1, .6, .2], [*casa(-1.9, -.5, 1.4), modelo("lp.truck", [2.2, .02, .1], 1.15, 1.57), *[x for o, a in ((tambor(-1.1, .7, .5), 38.4), (tambor(-1.1, .7, .65), 39.4), ([modelo("lp.chest", [-1.1, .02, .7], .42)], 40.4)) for x in ate(anda(o, (a, 0, 0, 0), (a + 1.6, 2.5, .1, -.2)), a - .4, a + 1.7)], *pessoa(-2.9, .9), *pessoa(-2.4, 1.3, pele=2), *giro(38, 42.8, 2.2, 1.5, .8)],
      bx(7.4, 4.4, "#2A2620"), dict(NOITE, level=lv((38, .7)), focus=[0, .3, 0]), fov=33, blur=1.3, reconstruction=True)
c.motion("dossie", 47.8, P("Dossie", codigo="COLEÇÃO", linhas=[dict(rotulo="ORIGEM:", valor="terreiros do Rio"), dict(rotulo="SITUAÇÃO:", valor="prova de crime"), dict(rotulo="NOME DADO:", valor="Magia Negra")], carimbo="APREENDIDO", carimboMs=c.r(46.6)), reconstruction=True)
ALTAR = [bloco([1.7, .7, .8], [-.5, .37, -.2], BR), bloco([1.2, .35, .6], [-.5, .9, -.3], BR), *vela(-1.1, .05, .24, .72), *vela(.1, .05, .24, .72), *flor(-.8, -.2, BR, 1.08), *flor(-.65, -.25, "#F0C9D4", 1.08), *flor(-.2, -.2, BR, 1.08), cil(.16, .3, .1, [-.48, 1.23, -.3], "#D9B45A")]
c.maq("prova", 51.2, [-1.8, 1.5, 6.6], [.2, 1.5, 5.6], [.3, .85, 0], [*ALTAR, placa("PROVA Nº 1", [-.5, .45, .26], 1.5, .4, 54, "#B3261E", fromMs=k(49.6), glow=.5), lz(0, -.5, 1.6, .7, 3), host("detetive", [1.25, .02, .2], (0, "parado"), (49.4, "apontando"), scale=.72, lit=.1, flip=True)], rd(2.4, "#2A2620"), dict(ambient=.35, beam=.2, focus=[0, .8, 0]), fov=31, blur=1.4, reconstruction=True)
c.maq("avo", 56.9, [-2.4, 1.2, 5.6], [-.9, 1.1, 4.4], [.1, .75, 0], [*casa(1.7, -1.0, 1.6), *pessoa(-.25, .3, BR, 0, 1.75, turb=True), *pessoa(.45, .5, "#E8C6CF", 1, 1.05), lz(0, .3, 1.7, 1.2, 4)], rd(2.7, "#2A2620"), dict(QUENTE, level=lv((51, .5), (52.6, .9))), fov=30, blur=1.6, reconstruction=True)
c.motion("familia", 62.6, P("Fluxo", y=.5, s=1.5, largura=800, altura=220, nos=[dict(id="a", x=170, y=110, texto="Iyá Davina, a avó", emMs=c.r(57.6)), dict(id="b", x=610, y=110, texto="Mãe Meninazinha", emMs=c.r(60.6), cor=OURO)], ligacoes=[["a", "b"]]))
c.maq("campanha", 69.4, [2.6, 1.6, 6.8], [.2, 1.4, 5.4], [0, .7, 0], [*pessoa(0, .9, BR, 1, 1.7, turb=True), *ate(povo(1, 6, .62, .15, .5, e=1.25), 63.4), *ate(povo(1, 8, .6, -.45, .5, e=1.25), 64.2), *ate(povo(1, 9, .6, -1.05, .5, e=1.25), 65.0)], bx(6.8, 4, "#2A2620"), dict(QUENTE, level=lv((62, .5), (66, 1.1))), fov=31, blur=1.5, reconstruction=True)
VIT = [bloco([1.1, .8, .8], [x, .42, 0], "#39424E") for x in (-2.0, 0, 2.0)] + [modelo("lp.column", [x, .02, -1.2], 2.4) for x in (-3.0, -1.0, 1.0, 3.0)]
c.maq("museu", 78.3, [-3.2, 1.8, 7.4], [1.8, 1.7, 6.6], [0, 1.1, 0], [*VIT, *sobe(tambor(-2.0, 0, .6), .8), *sobe(tambor(2.0, 0, .5, "#5E3A24"), .8), cil(.24, .42, .13, [0, 1.05, 0], "#D9B45A"), *[lz(0, x, 2.1, .5, 3, 2.5) for x in (-2, 0, 2)], placa("MAGIA NEGRA", [0, 2.35, -.9], 2.5, .52, 66, "#241B1B", color="#B9AFA2", untilMs=k(76.7), glow=.1), placa("NOSSO SAGRADO", [0, 2.35, -.9], 2.9, .56, 66, "#F2EFE8", color="#1A212B", fromMs=k(76.9), glow=.12)],
      bx(7.6, 4), dict(QUENTE, level=lv((69, .5), (76.4, .5), (77.0, 1.2)), focus=[0, .8, 0]), fov=33, blur=1.3, reconstruction=True)
c.foto("viatura", 81.4, "axe", (.6, .5, 1.5), (.55, .45, 1.25), look="escuro")
c.foto("cor", 84.6, "guia", (.55, .72, 1.5), (.48, .5, 1.15))
c.tx = [T(3.4, 4.8, "Dos terreiros", size=50), T(5.2, 8.2, "Travessia forçada", size=44), T(9.0, 12.2, "A fé veio junto", size=46), T(24.6, 28.6, "Orixás, caboclos e santos", eyebrow="A umbanda junta", size=40), T(31.4, 33.9, "Mesma visita", position="top", size=40), T(40.0, 42.2, "Objetos sagrados", eyebrow="Levados", size=42),
        T(53.9, 56.7, "“Nas mãos da polícia”", eyebrow="A frase da avó", size=42), T(66.4, 69.2, "2020", eyebrow="Saem da polícia", size=60), T(69.8, 73.4, "{n} peças", eyebrow="Museu da República", size=56, counter=dict(**{"from": 0, "to": 519}, startMs=k(69.8), endMs=k(71.4)))]
c.so += [S("vento", 5.2, durationMs=7000, volume=.7), *[S("clique", a) for a in (13.4, 15.9, 18.0)], S("impacto", 22.4, volume=.6), S("motor", 30.8, durationMs=2600, volume=.6), S("impacto", 33.3), S("clique", 35.6), S("clique", 37.4), S("carimbo", 46.6), S("carimbo", 49.6), S("clique", 57.6), S("clique", 60.6), S("impacto", 66.4, volume=.7), S("subida", 75.1, durationMs=1700), S("impacto", 76.9), S("motor", 78.4, durationMs=2200, volume=.5), S("impacto", 83.4)]
c.salva()

# 4 ================================================================ Oxalá, Iemanjá
c = Cap(4, 68.9, dict(already=4)); pay(c, (1, 4.5))
c.motion("cores", 2.8, P("Tambor", s=1.15, palavras=["VERDE", "AZUL", "ROSA", "AMARELO", "BRANCO"], passoMs=480, corpo=120, cor="#F2EFE8"))
c.foto("oxala", 7.2, "oxala", (.45, .55, 1.04), (.45, .28, 1.1))
B = "#A8653C"
c.maq("barro", 13.8, [-2.2, 1.5, 5.4], [1.4, 1.5, 4.6], [0, .85, 0], [cil(.95, .16, .95, [0, .1, 0], "#5B4636"), cil(.7, .1, .7, [0, .23, 0], "#7A5A40"), *ate([bola(.34, [0, .5, 0], B)], None, 8.2), *ate([cil(.3, .6, .4, [0, .58, 0], B)], 8.2, 9.0), *ate([cil(.16, .95, .4, [0, .75, 0], B)], 9.0), *ate([bola(.23, [0, 1.4, 0], B)], 9.8), *[bola(.12, [x, .1, z], B) for x, z in ((-1.4, .5), (1.3, .7), (1.5, .2))]], rd(2.1, "#2A2620"), dict(QUENTE, beam=.25, level=lv((7, .5), (10, 1.1))), fov=29, blur=1.6, reconstruction=True)
c.foto("cajado", 15.8, "oxala", (.5, .3, 1.5), (.48, .42, 1.2))
c.foto("sexta", 21.7, "afonja", (.4, .52, 1.12), (.58, .52, 1.3))
c.foto("paz", 27.8, "guia", (.4, .42, 1.3), (.52, .5, 1.05))
RODA = [i for j in range(11) for i in pessoa(2.05 * math.cos(math.pi * (.98 + j * .104)), 2.0 * math.sin(math.pi * (.98 + j * .104)) + .5, [BR, "#E6DCC6", "#C9D9E6"][j % 3], j, 1.0)]
c.maq("iniciacao", 39.0, [-1.8, 2.3, 6.8], [1.2, 1.8, 5.6], [0, .6, 0], [*casa(0, -2.2, 1.5), *RODA, *anda(pessoa(0, -.9, "#FFFFFF", 0, 1.35, turb=True), (30.6, 0, 0, -.3), (34.6, 0, 0, 1.2)), lz(0, 0, 2, 1, 4)], rd(3.3, "#4A3828"), dict(QUENTE, beam=.25, level=lv((27, .6), (33, .7), (35.4, 1.3))), fov=32, blur=1.4, reconstruction=True)
c.foto("mar", 43.7, "festa", (.5, .55, 1.03), (.55, .48, 1.2))
c.foto("oferenda", 50.0, "oferenda", (.35, .6, 1.3), (.5, .5, 1.1))
c.foto("flor", 52.2, "flores", (.36, .3, 1.25), (.42, .35, 1.08))
SETE = [onda(1.5 - j * .42, 0, 7.0, .1) for j in range(7)]
PULA = [dict(i, moves=[dict(atMs=k(52.6 + n * .42 / 1.0), position=[i["position"][0], i["position"][1] + (.3 if n % 2 else 0), i["position"][2] - (n // 2) * .42]) for n in range(15)]) for i in pessoa(0, 1.75, BR, 0, 1.25, .09)]
c.maq("ondas", 59.7, [-2.6, 1.9, 6.0], [1.3, 1.7, 5.4], [0, .5, .3], [bloco([7.4, .06, 1.0], [0, .05, 2.1], "#C9AE7C"), bloco([7.4, .05, 3.9], [0, .045, -.35], "#174F73"), *SETE, *PULA, lz(0, 0, 1.6, 1.8, 4, 5)], PB, dict(NOITE, level=lv((52, 1.0))), fov=33, blur=1.3)
c.motion("junta", 63.8, P("Etapas", y=.5, s=1.05, titulo="JÁ EXISTIA", passos=[dict(rotulo="a roupa", emMs=c.r(60.4), conteudo=mini(c, "guia", .5, .45, 1.2)), dict(rotulo="o mar", emMs=c.r(62.3), conteudo=mini(c, "festa", .5, .5, 1.2)), dict(rotulo="as ondas", emMs=c.r(63.0), conteudo=mini(c, "mar_lua", .3, .75, 1.8))]))
c.globo("copa", 68.9, gc((63.5, -44, -20, 1.0, .05), (69, COPA[0], COPA[1], .2, .3)), (110, 10), clouds=lv((0, .3)), exposure=1.35, countries=["Brazil"])
c.tx = [T(4.4, 7.0, "Oxalá", eyebrow="O dono do branco", color="primary", size=56), T(10.9, 13.6, "O orixá da criação", size=42), T(16.3, 18.3, "Sexta-feira", eyebrow="O dia de Oxalá", size=50), T(18.6, 21.5, "O branco das sextas", size=42), T(23.6, 27.4, "Paz", eyebrow="O branco de Oxalá", size=56), T(28.4, 30.4, "Um começo", size=48), T(31.0, 34.0, "Iniciação", eyebrow="Candomblé", size=48),
        T(40.9, 43.5, "Iemanjá", eyebrow="Rainha das águas", size=56), T(44.6, 47.2, "Branco também é dela", eyebrow="Na umbanda", size=42), T(50.2, 52.0, "Flor e perfume", size=44), T(52.6, 56.2, "{n} ondas", size=56, counter=dict(**{"from": 1, "to": 7}, startMs=k(52.8), endMs=k(55.6))), T(57.4, 59.5, "Caminho aberto", size=44), T(65.8, 68.6, "Copacabana", size=54)]
c.so += [S("impacto", 4.5), S("vento", 7.3, durationMs=5000, volume=.4), S("impacto", 9.8, volume=.5), S("clique", 23.0), S("subida", 32.8, durationMs=1700), S("impacto", 34.6, volume=.8), S("vento", 39.1, durationMs=12500, volume=.8), *[S("clique", 53.0 + i * .84 / 1, volume=.5) for i in range(7)], *[S("toque", a) for a in (60.4, 62.3, 63.0)], S("impacto", 65.7)]
c.salva()

# 5 ================================================================ Tata Tancredo
c = Cap(5, 98.2, dict(already=4, alreadyPaid=[1]))
tata(c, "retrato", 3.9, [-.4, -.5, 2.4], [.1, .25, 1.9], [0, -.15, 0], [0, .42, 0])
c.motion("cantagalo", 8.5, P("Mapa", tema="satelite", inclina=24, camera=[dict(atMs=0, lon=-44, lat=-19.5, graus=26), dict(atMs=4400, lon=-42.8, lat=-22.0, graus=9)], pinos=[dict(em=[-42.37, -21.98], texto="Cantagalo", sub="1904", emMs=c.r(4.6)), dict(em=COPA, texto="Rio de Janeiro", emMs=c.r(5.7), lado="esquerda")]))
c.foto("sacerdote", 12.5, "axe", (.6, .5, 1.4), (.5, .5, 1.1))
c.maq("samba", 19.7, [-2.8, 1.8, 7.2], [1.6, 1.7, 6.2], [0, .8, 0], [*tambor(-1.6, .9, .7, "#B3261E"), *tambor(-.95, 1.05, .55, "#F2EFE8"), *tambor(1.0, 1.05, .6, "#B3261E"), *tambor(1.65, .9, .7, "#F2EFE8"), *povo(2, 9, .62, -.5, .55, ["#B3261E", BR], e=1.3), cil(.03, 1.9, .03, [0, .95, -1.2], "#D9B45A"), placa("DEIXA FALAR", [0, 1.95, -1.15], 2.3, .6, 72, "#B3261E", glow=.5)], bx(7, 4), dict(QUENTE, level=lv((12, .8), (15, 1.2))), fov=33, blur=1.3, reconstruction=True)
c.maq("radio", 24.3, [2.0, 1.5, 5.8], [-.6, 1.5, 4.8], [0, 1.0, 0], [bloco([2.6, .75, 1.1], [0, .4, 0], "#5D3E29"), modelo("furn.radio", [0, .78, 0], .95), lz(0, .9, 1.4, 1.4, 4)], rd(2.2, "#242A33"), dict(QUENTE, beam=.25), fov=30, blur=1.4, reconstruction=True)
c.maq("moedas", 32.5, [-2.8, 1.8, 7.0], [.8, 1.7, 6.0], [.1, .8, 0], [modelo("furn.radio", [-2.0, .02, .1], 1.2, .4), *casa(1.6, -.4, 1.6), *[modelo("lp.coin", [-1.3, 1, .5], .3, moves=mv((24.6 + i * .5, -1.5, .9, .6), (25.2 + i * .5, -.1, 1.7, .7), (25.9 + i * .5, .75 + (i % 5) * .38, .05 + .26 * (i // 5), 1.0)), fromMs=k(24.6 + i * .5)) for i in range(13)]], bx(6.8, 4), dict(QUENTE, beam=.2), fov=32, blur=1.3)
c.motion("radar", 38.8, P("Radar", .5, .5, 1.25, tamanho=480, cor="#FF5A50", voltaMs=2200, alvos=[dict(ang=40, dist=.55, rotulo="terreiro"), dict(ang=130, dist=.75, rotulo="terreiro", aPartirMs=700), dict(ang=215, dist=.45, rotulo="terreiro", aPartirMs=1400), dict(ang=310, dist=.7, rotulo="terreiro", aPartirMs=2100)]))
c.maq("esconder", 50.5, [-3.4, 2.2, 7.4], [2.6, 2.0, 6.6], [-1.2, .6, 0], [*casa(-2.4, -.4, 1.1, "#8B857A", False), modelo("lp.police_car", [-1.0, .02, .9], .7, 2.2, untilMs=k(44.6)), modelo("lp.tree_dark", [-3.2, .02, .4], 1.7), modelo("lp.tree_dark", [-1.6, .02, -1.2], 1.8), *ate(povo(5, 8, .42, -1.1, .55, x0=.4), 44.4), *ate([lz(0, 1.8, 2.6, .8, 8, 6)], 44.4), *ate([*vela(.6, 1.7), *vela(1.5, 1.8), *vela(2.4, 1.75)], 44.4)], bx(7.6, 4.4, "#2A2620"), dict(NOITE, level=lv((38, .6), (44.2, .6), (44.5, 1.3)), focus=[.6, .3, 0]), u=[1.2, .6, 0], fov=33, blur=1.3)
c.foto("calcada", 53.9, "hist2", (.5, .35, 1.05), (.55, .55, 1.25))
c.motion("relogio", 56.2, P("Relogio", .5, .5, 1.4, de=1320, ate=1438, durMs=2200, tamanho=420))
c.foto("copa56", 59.2, "hist1", (.5, .4, 1.05), (.5, .6, 1.2))
PRAIA50 = [*praia(3.0), *povo(4, 11, .58, .1, .56, e=1.05), *mar(), *[modelo("lp.tree_palm", [x, .05, 2.2], 1.7) for x in (-3.4, 3.4)]]
VELAS = [i for j in range(9) for i in vela(-2.9 + j * .72, 1.95 if j % 2 else 2.1, .2, .08)]
c.maq("rito", 69.3, [-3.0, 1.7, 7.4], [1.4, 1.4, 6.0], [0, .5, .6], [*PRAIA50, *ate(VELAS, 62.0), *ate([lz(0, x, .7, 1.9, 2.5, 2.4) for x in (-2, 0, 2)], 62.0), *[i for j in range(8) for i in ate(flor(-2.4 + j * .7, -.62, BR if j % 2 else "#F0C9D4", .08), 64.0 + j * .1)]], PB, dict(NOITE, level=lv((59, .7), (62.5, .95))), fov=33, blur=1.4, reconstruction=True)
c.motion("postal", 73.2, P("FotoImpressa", .5, .48, 1.35, **imp(c, "hist2", 560, 330, "Copacabana, 1957", "alfinete", y=.35)), P("Carimbo", .74, .68, 1.1, ini=c.r(71.6), texto="OCUPADA", corpo=60, giro=-10))
c.maq("jornal", 81.7, [1.8, 1.6, 6.8], [.3, 1.6, 5.8], [.5, 1.05, 0], [bloco([1.9, 2.3, .06], [-.9, 1.35, -.3], "#E9E4D6"), placa("EDITORIAL", [-.9, 2.2, -.25], 1.6, .36, 66, "#E9E4D6", color="#1A1A1A", glow=.2), *[bloco([1.6 if i % 4 else 1.2, .045, .02], [-.9, 1.85 - i * .13, -.25], "#8F897B") for i in range(11)], host("jornalista", [1.3, .02, .2], (0, "segurando"), (77.6, "apontando"), scale=.8, lit=.12, flip=True)], DARK, dict(ambient=.4, beam=.2, focus=[0, 1, 0], level=lv((73, .3), (74, 1))), fov=31, blur=1.3, reconstruction=True)
c.maq("incendio", 92.6, [-2.6, 1.9, 7.4], [1.4, 1.8, 6.6], [0, .75, .3], [*praia(3.0), *mar(), *vela(0, 1.0, .3, .08), lz(0, 0, .8, 1.2, 4, 3), dict(modelo("lp.firetruck", [7, .08, .4], 1.1, -1.57), moves=mv((85.0, 7, .08, .4), (87.2, 1.6, .08, .4))), host("jornalista", [-1.4, .08, 1.0], (0, "parado"), (83.4, "em_panico"), (90.0, "parado"), scale=.72, lit=.18)], PB, dict(NOITE, level=lv((81, .95)), focus=[0, .4, .6]), fov=33, blur=1.3)
c.foto("pegou", 98.2, "copa9", (.5, .5, 1.4), (.5, .5, 1.05))
c.tx = [T(2.1, 3.7, "Tancredo da Silva Pinto", size=38), T(9.6, 12.3, "Tata", eyebrow="Grande sacerdote", size=60), T(16.7, 19.5, "A pioneira do Estácio", eyebrow="Escola de samba", size=40), T(20.4, 24.0, "“General da Banda”", eyebrow="Na voz de Blecaute", size=44), T(26.4, 30.6, "Confederação de umbanda", eyebrow="Paga com um samba", size=40), T(33.4, 38.6, "Ainda em perigo", size=38),
        T(41.8, 43.8, "Escondido", size=44), T(44.4, 47.4, "À vista de todos", color="primary", size=46), T(51.0, 53.6, "Anos 1950", eyebrow="Copacabana em 1957", size=52), T(56.6, 59.0, "A vitrine do Rio", eyebrow="Copacabana em 1956", size=44), T(59.6, 61.6, "31 de dezembro", eyebrow="Os umbandistas chegam", size=42), T(75.8, 81.4, "1952", eyebrow="O Globo, editorial", size=58, position="free", x=820, y=110), T(83.2, 86.0, "Risco de incêndio?", size=44), T(95.0, 97.8, "A ideia pegou", color="primary", size=52)]
c.so += [S("impacto", 2.0), S("clique", 4.6), S("impacto", 8.8, volume=.6), S("impacto", 12.8, volume=.6), S("impacto", 13.5, volume=.4), S("impacto", 14.2, volume=.5), S("clique", 20.2), *[S("clique", 25.9 + i * .5, volume=.6) for i in range(13)], *[S("toque", a, volume=.6) for a in (33.2, 34.4, 35.6, 36.8)], S("vento", 39.5, durationMs=4500, volume=.6), S("impacto", 44.4), S("impacto", 51.0, volume=.7), *[S("clique", 54.2 + i * .5, volume=.5) for i in range(4)], S("vento", 59.3, durationMs=10000, volume=.8), S("carimbo", 71.6), S("carimbo", 75.8, volume=.7), S("motor", 85.1, durationMs=2200, volume=.6), S("subida", 93.4, durationMs=1700), S("impacto", 95.1)]
c.salva()

# 6 ================================================================ como se espalhou
c = Cap(6, 98.5, dict(already=4, alreadyPaid=[1])); pay(c, (2, 85.4))
c.foto("pais", 3.3, "copa4", (.6, .4, 1.04), (.45, .6, 1.2))
c.foto("porta", 7.5, "tenda", (.3, .4, 1.5), (.45, .5, 1.05))
c.motion("simas", 11.6, P("Trecho", antes="Ateus, católicas, crentes, budistas...", frase="garantiam ano bom recebendo passes", depois="de caboclos e pretas velhas nas areias.", marcaMs=c.r(9.6), corpo=52, largura=940), reconstruction=True)
GENTE = [("ATEU", 11.7, -2.6, "#C2473B"), ("CATÓLICO", 12.4, -1.75, "#3F6FA8"), ("CRENTE", 13.2, -.9, "#D9A441"), ("BUDISTA", 13.9, -.05, "#4E8A5A")]
c.maq("fila", 20.8, [-2.4, 1.8, 7.2], [1.0, 1.6, 6.0], [0, .85, 0], [*casa(2.4, -.7, 1.3), *pessoa(1.6, .5, BR, 0, 1.5, turb=True), lz(0, 1.5, 1.7, 1.3, 4), *[i for j, (t, a, x, cr) in enumerate(GENTE) for i in ate([*pessoa(x, .5, cr, j, 1.3), placa(t, [x, 1.38, .5], .84, .3, 74, border=False, cor="#F2EFE8", color="#1A212B", glow=.1)], a)], *ate(povo(1, 7, .6, -.4, .5, MIX, e=1.25, x0=-3.1), 15.4)], bx(7.4, 4, "#2A2620"), dict(QUENTE, level=lv((11, .8), (15, 1.1))), fov=33, blur=1.3, reconstruction=True)
c.motion("arrisca", 24.3, P("Baloes", .5, .48, 1.5, largura=640, corpo=44, itens=[dict(texto="Não acredito nisso.", lado="e", emMs=c.r(21.2)), dict(texto="Mas me vê um passe aí.", lado="d", emMs=c.r(22.6))]), fundo="losangos")
c.motion("praias", 36.0, P("Mapa", tema="satelite", inclina=22, camera=[dict(atMs=0, lon=-43.2, lat=-22.6, graus=10), dict(atMs=4400, lon=-44.5, lat=-20.5, graus=26), dict(atMs=6600, lon=-44.2, lat=-20.4, graus=20), dict(atMs=11600, lon=-43.9, lat=-20.4, graus=11)], rotas=[dict(de=COPA, ate=[-43.98, -19.85], curva=.12, emMs=c.r(30.4), durMs=1700), dict(de=COPA, ate=[-46.4, -24.0], curva=-.15, emMs=c.r(28.2), durMs=1300), dict(de=COPA, ate=[-38.5, -13.0], curva=.15, emMs=c.r(28.5), durMs=1500)], pinos=[dict(em=COPA, texto="Copacabana", emMs=150), dict(em=[-43.98, -19.85], texto="Pampulha", sub="Belo Horizonte", emMs=c.r(32.0), lado="esquerda")]))
VE = [i for cr, a, b in (("#C2473B", None, 46.8), (BR, 46.8, None)) for i in ate(anda(pessoa(-3.2, 1.9, cr, 1, 1.25), (39.2, 0, 0, 0), (42.0, 2.4, 0, 0), (45.0, 2.7, 0, -.1)), a, b)]
c.maq("passando", 48.2, [-3.4, 1.6, 6.8], [-.6, 1.5, 5.6], [0, .6, .4], [*praia(3.0), bloco([7.4, .09, .8], [0, .06, 1.95], "#6E6A63"), onda(-.85), onda(-1.3, .3), *povo(2, 9, .6, -.3, .55, e=1.05, x0=-1.6), *[i for j in range(6) for i in flor(-1.2 + j * .6, .55, BR, .08)], *vela(-.6, .75, .2, .08), *vela(.9, .75, .2, .08), lz(0, .2, .8, .9, 3, 3), *VE], PB, dict(NOITE, level=lv((36, .9), (46.6, .9), (47.0, 1.5))), fov=33, blur=1.4, reconstruction=True)
c.maq("teatro", 57.5, [3.0, 2.3, 7.4], [-1.2, 1.9, 6.4], [0, .7, 0], [bloco([7, .5, 1.0], [0, .27, -1.7], "#5D3E29"), bloco([1.3, 2.6, .2], [-2.9, 1.4, -1.9], "#8E1F1F"), bloco([1.3, 2.6, .2], [2.9, 1.4, -1.9], "#8E1F1F"), *[bloco([.42, .5, .1], [-2.4 + i * .6, .3, z + .3], "#7A1F1F") for i in range(9) for z in (-.4, .5)], *[modelo("lp.mini_" + ("fe" if (i + j) % 2 else "") + "male_" + "abcdef"[(i * 2 + j) % 6], [-2.4 + i * .6, .02, z], .85, 3.14, moves=[dict(atMs=k(49.9 + .22 * abs(i - 4) + j * .7 + n * .32), position=[-2.4 + i * .6, .02 + (.12 if n % 2 else 0), z]) for n in range(22)]) for i in range(9) for j, z in enumerate((-.4, .5))], host("padrao", [0, .02, 1.5], (0, "parado"), (49.6, "pulando"), (55.6, "parado"), scale=.62, lit=.2)], bx(7.6, 4.8), dict(QUENTE, level=lv((48, .9)), angle=.8), fov=33, blur=1.2)
c.foto("quando", 62.4, "copa5", (.5, .6, 1.05), (.5, .45, 1.25))
def pl(t, x, cor, *ch, **kw): return dict(placa(t, [x, 1.3, 0], 1.7, .62, 76, cor, **kw), moves=[dict(atMs=k(a), position=[x, y, 0]) for a, y in ch])
c.maq("gangorra", 70.5, [-2.2, 1.7, 7.0], [1.8, 1.8, 6.4], [0, 1.1, 0], [cil(.05, .8, .5, [0, .42, 0], "#39424E"), dict(bloco([5.2, .12, .7], [0, .88, 0], "#8F6343"), tilt=lv((62, 0), (62.9, 0), (63.9, .13), (66.6, .13), (68.2, -.13), (69.8, 0))), pl("ANOS 1950", -1.8, "#F2EFE8", (62.9, 1.3), (63.9, 1.07), (66.6, 1.07), (68.2, 1.53), (69.8, 1.3), color="#1A212B"), pl("ANOS 1970", 1.8, "#B3261E", (62.9, 1.3), (63.9, 1.53), (66.6, 1.53), (68.2, 1.07), (69.8, 1.3))], rd(3.2, "#242A33"), dict(ambient=.45, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.2)
c.maq("semente", 75.0, [-1.4, 1.5, 5.0], [.6, 2.9, 7.6], [0, .5, 0], [*pessoa(0, .6, BR, 0, 1.0), *ate(povo(1, 7, .5, .1, .5), 72.6), *ate(povo(1, 11, .5, -.4, .5), 73.1), *ate(povo(3, 13, .5, -1.9, .5), 73.6), *ate(povo(2, 11, .5, 1.1, .5), 74.0)], bx(7.4, 4.8, "#4A4232"), dict(QUENTE, level=lv((70, .6), (73.8, 1.2))), fov=33, blur=1.3)
tata(c, "tata", 78.5, [-.3, .5, 1.85], [.15, .42, 1.5], [0, .42, 0], [0, .44, 0])
c.foto("forte", 85.0, "revista", (.62, .4, 1.05), (.66, .4, 1.3))
c.foto("vestiu", 88.0, "copa8", (.5, .85, 1.7), (.5, .6, 1.1))
c.motion("convite", 91.4, P("ListaRiscada", y=.5, s=1.35, largura=560, itens=[dict(texto="Por lei", emMs=100, riscaMs=c.r(88.9)), dict(texto="Por convite", emMs=c.r(90.0))]), fundo="papel")
c.maq("ingresso", 98.5, [2.4, 1.6, 6.8], [.4, 1.5, 5.6], [0, 1.05, 0], [bloco([1.9, 1.0, .8], [-.6, .52, 0], "#8E1F1F"), bloco([.08, 1.2, .08], [-1.5, 1.6, 0], "#D9B45A"), bloco([.08, 1.2, .08], [.3, 1.6, 0], "#D9B45A"), bloco([2.2, .14, 1.0], [-.6, 2.25, 0], "#D9B45A"), placa("FESTA", [-.6, 1.62, .1], 1.3, .42, 66, "#F2EFE8", color="#1A212B", untilMs=k(96.0)), placa("INGRESSOS", [-.6, 1.62, .1], 1.7, .46, 66, "#B3261E", fromMs=k(96.1), glow=.7), host("explorador", [1.35, .02, .4], (0, "parado"), (94.9, "apontando"), scale=.8, lit=.14, flip=True)], DARK, dict(ambient=.42, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.3)
c.tx = [T(.4, 3.1, "O país inteiro?", position="top", size=44), T(5.6, 7.3, "Porta aberta", eyebrow="Terreiro no Rio, 2016", size=46), T(8.2, 11.3, "Luiz Antonio Simas", eyebrow="Historiador", size=40), T(36.6, 38.8, "Quem só passava", size=42), T(46.7, 48.0, "Adotou", color="primary", size=48), T(53.6, 57.2, "E ninguém sabe quem puxou", position="top", size=36), T(60.6, 62.2, "As fontes discordam", size=42), T(75.4, 78.3, "1904 – 1979", eyebrow="Tata Tancredo", size=50), T(81.8, 84.8, "Mais conhecida, mais forte", eyebrow="A umbanda, em revista antiga", size=40), T(85.4, 87.8, "Um país inteiro", color="primary", size=50)]
c.so += [S("impacto", .4, volume=.6), S("impacto", 5.8, volume=.5), *[S("clique", a) for a in (11.7, 12.4, 13.2, 13.9)], S("clique", 21.2), S("clique", 22.6), S("vento", 24.4, durationMs=5000, volume=.5), S("impacto", 32.0, volume=.6), S("vento", 36.2, durationMs=9000, volume=.6), S("impacto", 46.8, volume=.7), *[S("clique", 50.0 + i * .4, volume=.45) for i in range(17)], S("impacto", 63.9, volume=.6), S("impacto", 68.2, volume=.6), S("subida", 71.0, durationMs=1700), S("impacto", 75.3, volume=.6), S("subida", 83.6, durationMs=1700), S("impacto", 85.4), S("clique", 88.9), S("impacto", 90.0, volume=.6), S("carimbo", 96.1)]
c.salva()

# 7 ================================================================ os fogos
c = Cap(7, 78.6, dict(already=4, alreadyPaid=[1, 2]))
c.foto("meridien", 6.3, "mer0", (.5, .55, 1.05), (.5, .4, 1.35))
HOTEL = predio(0, -.4, 1.5, 3.0, "#3A3530", 9)
c.maq("cascata", 12.6, [-2.4, 1.3, 8.2], [1.4, 1.6, 7.2], [0, 1.6, 0], [*praia(2.0), *HOTEL, *predio(-2.3, -.6, 1.2, 1.5, n=4), *predio(2.3, -.6, 1.2, 1.3, n=4), *cai(0, 3.05, .05, 9.0, 13.0, 10, 1.4), lz(0, 0, 2.2, 1.2, 9, 5, fromMs=k(9.0)), *povo(2, 13, .52, 1.2, .5, e=.8)], PB, dict(NOITE, level=lv((6, .6)), focus=[0, 1, 0]), fov=33, blur=1.2, reconstruction=True)
c.foto("olham", 15.0, "copa8", (.5, .95, 1.8), (.5, .4, 1.3))
RUA = [i for j, (x, h) in enumerate(((-2.8, 1.6), (-1.4, 2.0), (1.4, 1.8), (2.8, 1.5))) for i in predio(x, -.5, 1.1, h, "#39424E", 5)]
c.maq("hoteis", 22.5, [2.6, 1.6, 8.4], [-1.2, 1.8, 7.4], [0, 1.6, 0], [*praia(2.0), *HOTEL, *RUA, *povo(2, 15, .46, 1.2, .5, e=.8), *cai(0, 3.05, .05, 14.8, 22.8, 7, 1.3), *[o for x, y, a, cr in ((-2.8, 2.5, 16.2, "#FF8A7A"), (1.4, 2.7, 17.2, "#8FD0FF"), (-1.4, 2.9, 18.2, "#FFE08A"), (2.8, 2.4, 18.9, "#B5F09A"), (-2.4, 2.8, 19.6, "#8FD0FF"), (2.0, 2.9, 20.3, "#FF8A7A"), (-1.2, 2.6, 21.0, "#FFE08A"), (2.7, 2.7, 21.5, "#F0A6E0")) for o in estouro(x, y, -.2, a, cr)], lz(0, 0, 2.4, 1.2, 9, 6)], PB, dict(NOITE, level=lv((15, .7)), focus=[0, 1, 0]), fov=35, blur=1.1, reconstruction=True)
c.foto("milhoes", 28.5, "copa9", (.5, .6, 1.35), (.5, .5, 1.05))
c.maq("velas", 33.7, [-2.4, 1.2, 5.4], [.6, 1.1, 4.6], [0, .4, 1.0], [*praia(3.0), *mar(), *[i for j in range(9) for i in ([cil(.045, .3, .045, [-2.4 + j * .6, .23, 1.3 + .25 * (j % 2)], "#F4EEDD"), bola(.055, [-2.4 + j * .6, .44, 1.3 + .25 * (j % 2)], "#FFC560", glow=3, untilMs=k(29.6 + ((j * 5) % 9) * .36)), lz(0, -2.4 + j * .6, .6, 1.5, 1.2, 1.4, untilMs=k(29.6 + ((j * 5) % 9) * .36))])]], PB, dict(NOITE, level=lv((28, .8), (33, .45)), focus=[0, .3, 1]), fov=32, blur=1.6)
c.foto("manjar", 40.8, "oferenda", (.5, .5, 1.05), (.45, .6, 1.35))
LEVA = [i for j in range(8) for i in anda(pessoa(-1.4 + j * .42, .2 + .4 * (j % 2), BR, j, 1.15, .08, turb=j % 3 == 0), (41.6, 0, 0, 0), (46.8, -4.6, 0, .3))]
c.maq("outras", 47.4, [-1.0, 1.7, 7.2], [-1.6, 1.5, 6.4], [.3, .6, .3], [*praia(3.0), *mar(), *LEVA, *povo(3, 6, .46, -.3, .55, MIX, x0=1.3, e=1.1), lz(0, 2.2, 2.4, .8, 6, 4, "#9FC4FF"), placa("OUTRA PRAIA", [-1.9, 1.75, -.6], 1.45, .4, 58, fromMs=k(43.6)), placa("PALCO", [2.5, 1.9, -1.2], 1.4, .46, 70, "#B3261E", glow=.7)], PB, dict(NOITE, level=lv((40, .9))), fov=33, blur=1.3, reconstruction=True)
c.maq("festa", 53.4, [-2.8, 2.0, 7.4], [1.0, 1.8, 6.4], [0, .8, 0], [*casa(-1.7, -.6, 1.7), *povo(3, 6, .4, .2, .45, MIX, x0=-2.9, e=.95), *casa(2.3, -.6, 1.2, "#C9D0D6", False), lz(0, -1.7, 2.2, .8, 7, 4), dict(host("padrao", [-.3, .02, 1.0], (0, "parado"), (50.6, "andando"), (52.8, "parado"), scale=.62, lit=.2), moves=mv((50.7, -.3, .02, 1.0), (52.8, 1.7, .02, .6)))], bx(7.4, 4.2, "#33402E"), dict(QUENTE, level=lv((47, .9))), fov=33, blur=1.2)
PULO = [dict(q, moves=[dict(atMs=k(56.0 + n * .4), position=[q["position"][0], q["position"][1] + (.22 if n % 2 else 0), q["position"][2]]) for n in range(15)]) for x in (-2.6, -1.9, 2.3) for q in pessoa(x, -.75, BR, int(x * 3) % 4, 1.1, .08)]
c.maq("areia", 61.9, [-2.2, 1.7, 7.0], [1.2, 1.6, 6.0], [0, .55, .4], [*praia(3.0), *mar(), *povo(4, 12, .5, -.1, .55, e=1.1), *PULO, lz(0, 0, 2.4, 1.8, 6, 6)], PB, dict(NOITE, level=lv((53, 1.0))), fov=33, blur=1.3)

c.motion("dono", 65.8, P("ListaRiscada", y=.5, s=1.35, largura=600, itens=[dict(texto="A festa é a mesma", emMs=100, riscaMs=c.r(63.0)), dict(texto="A roupa é a mesma", emMs=c.r(64.3))]), fundo="papel")
def lado(o, dx): return [dict(i, position=[i["position"][0] + dx, *i["position"][1:]], **({"moves": [dict(m, position=[m["position"][0] + dx, *m["position"][1:]]) for m in i["moves"]]} if "moves" in i else {})) for i in o]
c.maq("comoda", 74.3, [2.8, 1.8, 7.0], [.7, 1.6, 6.3], [.3, 1.2, 0], [*lado(comoda(99), -.7), host("explorador", [1.6, .02, .5], (0, "parado"), (70.6, "apontando"), scale=.8, lit=.14, flip=True), placa("PAZ", [-.7, 2.15, -.2], 1.0, .5, 80, "#F2EFE8", color="#1A212B", fromMs=k(70.4), untilMs=k(71.6)), placa("DINHEIRO?", [-.7, 2.15, -.2], 1.9, .5, 80, "#F2C230", color="#1A212B", fromMs=k(71.7), untilMs=k(73.2)), placa("AMOR?", [-.7, 2.15, -.2], 1.3, .5, 80, "#D3342B", fromMs=k(73.3))], rd(2.6, "#242A33"), dict(ambient=.4, beam=.2, focus=[0, .8, 0]), fov=31, blur=1.3)
c.maq("gaveta", 78.6, [-1.6, 1.9, 4.6], [.4, 1.8, 3.6], [0, .6, .2], comoda(75.2), rd(2.6, "#242A33"), dict(QUENTE, ambient=.6), fov=31, blur=1.4)
c.tx = [T(.4, 3.4, "Anos 1980", eyebrow="O Méridien, em foto de 2006", size=54), T(3.9, 6.1, "39 andares", size=52), T(10.2, 12.4, "Cascata de fogos", size=44), T(15.4, 17.3, "Os outros hotéis", position="top", size=40), T(20.0, 22.3, "Shows e turistas", size=44), T(26.2, 28.3, "Milhões", eyebrow="Réveillon de 2024", size=58), T(34.4, 38.0, "Anos 1990", eyebrow="Ainda havia, até meados dos", size=52), T(38.3, 40.5, "Oferendas na areia", size=46), T(45.8, 47.2, "Ou outra data", size=42), T(57.2, 59.4, "Roupa do terreiro", size=46), T(60.0, 61.7, "Onda do terreiro", size=46, color="secondary")]
c.so += [S("impacto", .4), S("clique", 4.0), S("subida", 7.4, durationMs=1600), S("impacto", 9.0), S("vento", 9.2, durationMs=3500, volume=.7), *[S("impacto", a, volume=.45) for a in (16.2, 17.2, 18.2, 18.9, 19.6, 20.3, 21.0, 21.5)], S("impacto", 26.2, volume=.7), S("vento", 28.6, durationMs=5000, volume=.7), S("vento", 41.0, durationMs=6000, volume=.6), S("clique", 57.4), S("clique", 60.1), S("clique", 63.0), S("impacto", 64.3, volume=.7), S("clique", 70.4), S("clique", 71.7), S("clique", 73.3), S("passagem", 75.2)]
c.salva()

# 8 ================================================================ a gaveta de baixo
c = Cap(8, 85.2, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 69.2))
c.maq("gaveta", 4.2, [1.8, 2.0, 4.8], [.3, 1.8, 3.8], [0, .7, .2], comoda(.4), rd(2.6, "#242A33"), dict(QUENTE, ambient=.6), fov=31, blur=1.4)
c.maq("varal", 9.3, [-1.6, 1.6, 6.6], [.6, 1.6, 5.8], [0, 1.6, 0], [*VARAL(), *camisa(-1.7, 2.28, 0, BR, .85), *ate(calcinha(.1, 2.2, 0, CORES["amarelo"], 1.05), 6.4), *ate(cueca(1.6, 2.2, 0, CORES["azul"], .95), 8.0)], bx(6.6, 3, "#33402E"), dict(QUENTE, ambient=.7), fov=32, blur=1.3)
QD = [("amarelo", 9.6, "Dinheiro"), ("vermelho", 11.6, "Paixão"), ("rosa", 13.6, "Amor e carinho"), ("verde", 15.7, "Saúde e esperança"), ("azul", 18.3, "Tranquilidade")]
c.maq("cinco", 20.3, [-.8, 1.7, 7.0], [.6, 1.7, 6.4], [0, 1.5, 0], [*VARAL(), *[i for j, (n, a, _) in enumerate(QD) for i in ate(calcinha(-2.1 + j * 1.05, 2.2, 0, CORES[n], .88), a)], *[lz(0, -2.1 + j * 1.05, 1.7, .8, 4, 2, CORES[n], fromMs=k(a), untilMs=k(a + 1.8)) for j, (n, a, _) in enumerate(QD)]], bx(6.6, 3, "#33402E"), dict(QUENTE, ambient=.75), fov=32, blur=1.1)
c.maq("cardapio", 26.6, [1.8, 1.6, 6.4], [.4, 1.6, 5.6], [.4, 1.15, 0], [bloco([2.0, 2.3, .08], [-.9, 1.3, -.3], "#23312A"), placa("CARDÁPIO", [-.9, 2.15, -.24], 1.6, .36, 66, "#23312A", glow=.4), *[i for j, n in enumerate(CORES) for i in (bola(.09, [-1.6, 1.78 - j * .27, -.22], CORES[n]), bloco([.95, .05, .02], [-.85, 1.78 - j * .27, -.24], "#D9D4C6"))], placa("SEM DEVOLUÇÃO", [-.9, .5, -.2], 1.6, .32, 50, "#B3261E", fromMs=k(24.8), glow=.6), host("explorador", [1.25, .02, .2], (0, "parado"), (21.9, "apontando"), scale=.8, lit=.14, flip=True)], DARK, dict(ambient=.42, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.3)
c.motion("suspeitos", 31.4, P("Suspeitos", qtd=5, texto="QUEM COMEÇOU?"))
c.motion("mundo", 39.7, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=10, lat=40, graus=50), dict(atMs=c.r(34.6), lon=8, lat=40, graus=56), dict(atMs=c.r(36.6), lon=-64, lat=-11, graus=122), dict(atMs=8300, lon=-65, lat=-11, graus=116)], territorios=[dict(paises=["Italy"], emMs=c.r(32.0), durMs=900, cor=CORES["vermelho"], origem=[12.5, 42]), dict(paises=["Colombia"], emMs=c.r(36.4), durMs=900, cor=CORES["amarelo"], origem=[-74, 4.5]), dict(paises=["Chile"], emMs=c.r(36.9), durMs=900, cor=CORES["amarelo"], origem=[-70.6, -33.4])], pinos=[dict(em=[12.5, 41.9], texto="Itália", sub="vermelha", emMs=c.r(32.4)), dict(em=[-74.1, 4.6], texto="Colômbia", sub="amarela", emMs=c.r(37.0)), dict(em=[-70.6, -33.4], texto="Chile", sub="amarela", emMs=c.r(37.3))]))
c.motion("origem", 42.6, P("Carimbo", .5, .48, 1.5, ini=c.r(40.4), texto="ORIGEM INCERTA", corpo=84, giro=-6), fundo="papel")
def pano(x, cor, a, z=0): return [cil(.42, .9, .5, [x, .47, z], "#2B333E"), *ate([cil(.44, .06, .44, [x, .95, z], cor), cil(.05, 1.0, .34, [x, 1.46, z], cor), lz(0, x, 2.0, .8, 5, 2.6, cor)], a)]
ORI = [*pano(-2.1, "#E5B53A", 46.7), *pano(-.7, "#3FA35B", 51.6), *pano(.7, "#C5352C", 56.0), *pano(2.1, "#8FC1EC", 59.8), bola(.17, [-2.1, 2.1, 0], "#F6D98A", glow=.5, fromMs=k(46.7)), modelo("lp.tree_oak", [-.7, 1.9, 0], .65, fromMs=k(51.6))]
PL = [placa(t, [x, .5, .52], 1.15, .46, 50, "#0D1117", fromMs=k(a)) for t, x, a in (("OXUM", -2.1, 47.2), ("OXÓSSI", -.7, 53.2), ("IANSÃ", .7, 57.4), ("IEMANJÁ", 2.1, 61.8))]
c.maq("tem_dono", 51.3, [-3.0, 1.8, 6.4], [-1.7, 1.7, 5.4], [-1.5, 1.2, 0], [*ORI, *PL], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.12, focus=[0, 1, 0], angle=.8, level=lv((42, 1.2))), fov=32, blur=1.1)
c.maq("orixas", 60.3, [-.4, 1.7, 5.8], [1.0, 1.8, 6.6], [-.3, 1.2, 0], [*ORI, *PL], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.12, focus=[0, 1, 0], angle=.8, level=lv((50, 1.0))), u=[.6, 1.2, 0], fov=32, blur=1.1)
c.foto("iemanja", 63.2, "estatua", (.5, .5, 1.08), (.5, .4, 1.3))
c.maq("conta", 68.9, [-1.6, 1.6, 6.8], [.3, 1.6, 5.8], [.3, 1.2, 0], [*calcinha(-1.9, 1.75, 0, CORES["amarelo"], .95), placa("= ?", [-.65, 1.5, 0], .9, .6, 90, "#0D1117"), cil(.05, 1.0, .34, [.3, 1.5, 0], "#E5B53A"), bola(.17, [.3, 2.12, 0], "#F6D98A", glow=.4), host("detetive", [1.75, .02, .3], (0, "parado"), (64.0, "apontando"), scale=.8, lit=.12, flip=True)], rd(2.7, "#242A33"), dict(ambient=.4, beam=.2, focus=[0, 1.2, 0]), fov=31, blur=1.2)
c.motion("encontro", 75.7, P("AntesDepois", camadas=[dict(conteudo=c.fig("copa9", .5, .5, 1.1), rotulo="UM PEDIDO"), dict(conteudo=c.fig("altar", .5, .45, 1.1), rotulo="ALGUÉM")], cortes=[caminho((0, .5), (c.r(71.2), .5), (c.r(71.9), .82), (c.r(73.4), .82), (c.r(74.4), .2), (6800, .2))]))
c.motion("camadas", 85.2, P("VistaExplodida", .5, .54, 1.3, tamanho=300, abreMs=300, camadas=[dict(rotulo="?", cor="#B3261E"), dict(rotulo="PEDIDO", cor="#F2C230"), dict(rotulo="PAZ", cor="#F2EFE8")]))
c.tx = [T(2.1, 4.0, "Branco, por fora", size=44), *[T(a, b, t, size=50, position="top") for (_, a, t), b in zip(QD, (11.4, 13.4, 15.5, 18.1, 20.1))], T(43.7, 46.2, "As cores têm dono", eyebrow="No terreiro", size=44, position="top"), T(60.6, 63.0, "Iemanjá", eyebrow="Azul e branco", size=52), T(65.9, 68.7, "Sem prova", stamp=True, position="free", x=90, y=70, size=44, color="accent")]
c.so += [S("passagem", .5), S("clique", 6.4), S("impacto", 8.0, volume=.5), *[S("toque", a) for _, a, _ in QD], S("passagem", 20.4), S("carimbo", 24.8), S("carimbo", 40.4), S("impacto", 28.0, volume=.6), S("clique", 32.4), S("clique", 37.0), S("clique", 37.3), *[S("impacto", a, volume=.55) for a in (46.7, 51.6, 56.0, 59.8)], S("carimbo", 65.9), S("impacto", 69.2, volume=.7), S("passagem", 73.5), S("subida", 80.4, durationMs=1800), S("impacto", 82.4)]
c.salva()

# 9 ================================================================ clímax
c = Cap(9, 80.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("morte", 3.2, P("TituloAreia", texto="A MORTE", corpo=170, durMs=1000, cor="#F2EFE8"))
c.globo("asia", 7.1, gc((3.0, 80, 20, 1.9, .05), (7.3, 108, 28, 1.3, .1)), (100, 10), clouds=lv((0, .4)), exposure=1.0)
c.foto("luto", 11.4, "axe", (.55, .5, 1.1), (.6, .45, 1.35), look="escuro")
c.maq("axexe", 17.3, [2.0, 2.4, 6.8], [-1.0, 1.9, 5.6], [0, .5, 0], [i for j in range(14) for i in pessoa(1.9 * math.cos(math.tau * j / 14), 1.9 * math.sin(math.tau * j / 14), BR, j, 1.05, turb=j % 2 == 0)] + [*vela(-.2, .1), *vela(.2, .1), *vela(0, -.2), lz(0, 0, .8, .2, 4, 3)], rd(3.0, "#2A2620"), dict(QUENTE, level=lv((11, .4), (15.6, .8))), fov=32, blur=1.4, reconstruction=True)
c.maq("dois", 26.6, [-1.6, 1.4, 6.0], [.6, 1.4, 5.2], [0, .9, 0], [*pessoa(0, 0, "#FFFFFF", 0, 2.1, turb=True), lz(0, -2.0, 1.5, .8, 9, 4.5, "#FFC98A", fromMs=k(22.4)), lz(0, 2.0, 1.5, .8, 9, 4.5, "#6F92E0", fromMs=k(23.5))], DARK, dict(ambient=.25, beam=.2, focus=[0, .9, 0], level=lv((17, .3), (22, .4), (24, .5))), fov=30, blur=1.6)
PORTAL = [bloco([.18, 2.5, .3], [-.8, 1.27, 0], PEDRA), bloco([.18, 2.5, .3], [.8, 1.27, 0], PEDRA), bloco([1.9, .2, .34], [0, 2.6, 0], PEDRA), lz(0, 1.6, 1.4, -.4, 9, 4, "#6F92E0"), lz(0, -1.6, 1.4, .6, 7, 4, "#FFC98A")]
c.maq("atravessa", 30.6, [-1.4, 1.5, 6.6], [.8, 1.5, 6.0], [0, 1.2, 0], [*PORTAL, *anda(pessoa(-1.9, .1, "#FFFFFF", 0, 1.8, turb=True), (26.9, 0, 0, 0), (30.2, 3.8, 0, 0))], rd(2.7, "#242A33"), dict(ambient=.35, beam=.2, focus=[0, 1, 0]), fov=31, blur=1.4)
MOST = [bloco([.09, .95, .05], [0, 2.17, -.22], BR), bloco([.13, .62, .05], [0, 2.0, -.2], "#B3261E")]
MARCAS = [bloco([.07, .16 if i % 3 else .26, .04], [1.12 * math.sin(math.pi * i / 6), 1.72 + 1.12 * math.cos(math.pi * i / 6), -.25], "#D9D4C6") for i in range(12)]
c.maq("virada", 39.0, [-1.6, 1.7, 7.8], [.8, 1.7, 7.0], [0, 1.45, 0], [bloco([2.7, 2.7, .1], [0, 1.72, -.36], "#1A2430"), *MARCAS, *MOST, bola(.09, [0, 1.72, -.18], "#D9B45A"), placa("2026", [-2.2, 1.5, .1], 1.3, .7, 100, "#F2EFE8", color="#1A212B", untilMs=k(34.4)), placa("2026", [-2.2, 1.5, .1], 1.3, .7, 100, "#1A212B", color="#4A5461", fromMs=k(34.4), glow=0), placa("2027", [2.2, 1.5, .1], 1.3, .7, 100, "#B3261E", fromMs=k(35.9), glow=.9)], bx(7, 3.4, "#242A33"), dict(ambient=.4, beam=.2, focus=[0, 1.4, 0], angle=.75, level=lv((30, .8), (34.2, .8), (34.4, .25), (35.7, .25), (36.0, 1.3))), fov=32, blur=1.1)
c.foto("sabiam", 41.0, "altar", (.5, .5, 1.05), (.45, .42, 1.2))
c.foto("copiou", 45.9, "copa8", (.35, .85, 1.7), (.5, .6, 1.2))
c.maq("por_baixo", 49.8, [-1.4, 1.7, 6.0], [.4, 1.7, 5.2], [0, 1.6, 0], [*VARAL(), *[i for j, n in enumerate(CORES) for i in calcinha(-2.1 + j * 1.05, 2.2, 0, CORES[n], .88)]], bx(6.6, 3, "#33402E"), dict(QUENTE, ambient=.75), fov=31, blur=1.3)
c.foto("por_cima", 53.9, "guia", (.5, .52, 1.06), (.45, .44, 1.25))
c.foto("e_oxala", 55.4, "oxala", (.46, .3, 1.04), (.46, .28, 1.1))
c.foto("e_iemanja", 56.9, "estatua", (.5, .45, 1.05), (.5, .4, 1.15))
tata(c, "e_tata", 60.9, [.3, .3, 2.1], [-.1, .4, 1.6], [0, .3, 0], [0, .43, 0])
c.motion("fim_comeco", 64.0, P("Chave", .5, .5, 1.7, trocas=[c.r(62.6)], ligada=False, largura=300, cor="#FFC46B"))
c.foto("meia_noite", 70.4, "copa9", (.5, .5, 1.3), (.5, .5, 1.1))
c.maq("convite", 74.2, [2.2, 2.1, 6.8], [-.8, 1.8, 5.8], [0, .6, .5], [*praia(3.0), *povo(5, 15, .44, -.2, .5), *mar(), *vela(-1.0, 2.1, .2, .08), *vela(1.0, 2.1, .2, .08)], PB, dict(NOITE, level=lv((69, 1.1))), fov=33, blur=1.4)
c.foto("e_voce", 80.4, "copa8", (.5, .45, 1.25), (.5, .5, 1.03))
c.tx = [T(4.9, 6.9, "Luto", eyebrow="Em muitas culturas da Ásia", size=56), T(8.8, 11.2, "Uma despedida", eyebrow="No candomblé", size=46), T(13.7, 16.9, "Axexê", eyebrow="Todos de branco", size=54), T(22.4, 23.4, "Nascimento", position="free", x=140, y=330, size=42, color="primary"), T(23.6, 26.3, "Morte", position="free", x=900, y=330, size=42, color="secondary"), T(39.4, 40.8, "Já sabiam", size=46), T(44.2, 45.7, "Sem querer", size=46), T(48.0, 49.6, "O pedido", eyebrow="Por baixo", size=46), T(52.0, 53.7, "Agora você sabe", eyebrow="Por cima", size=42), T(54.1, 55.2, "Oxalá", size=50), T(55.6, 56.7, "Iemanjá", size=50), T(57.4, 60.6, "A ideia de um sambista", size=42), T(61.2, 62.2, "Fim", position="top", size=54), T(62.4, 63.8, "Começo", position="top", size=54, color="primary"), T(64.4, 67.4, "Quase meia-noite", size=44)]
c.so += [S("subida", .1, durationMs=1700), S("impacto", 1.9), S("vento", 3.3, durationMs=4000, volume=.5), S("impacto", 13.7, volume=.6), S("impacto", 22.4, volume=.6), S("impacto", 23.5, volume=.9), S("vento", 26.8, durationMs=3400, volume=.6), *[S("clique", 30.9 + i * .85, volume=.7) for i in range(4)], S("impacto", 34.4, volume=.6), S("impacto", 35.9), S("passagem", 45.8, volume=.6), S("impacto", 54.1, volume=.5), S("impacto", 55.6, volume=.5), S("impacto", 57.3, volume=.6), S("clique", 62.6), S("vento", 64.0, durationMs=9000, volume=.7), S("impacto", 72.0, volume=.6)]
c.salva()
print("9 storyboards")
