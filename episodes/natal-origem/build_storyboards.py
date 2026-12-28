#!/usr/bin/env python3
"""Monta os storyboards de natal-origem-c01..c10 (python3 episodes/natal-origem/build_storyboards.py). Kit em kit.py."""
from kit import *

SOL, PRES = "sol_busto", "natividade_david"
def imp(c, f, w, h, leg=None, presa="fita", **z): return dict(largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def cartao(c, f, w, h, leg=None, presa="alfinete", **z): return grupo(P("FotoImpressa", 0, 0, **imp(c, f, w, h, leg, presa, **z)))

def mini(c, f, x=.5, y=.5, zoom=1): return grupo(P("FotoImpressa", 132 / 1280, 142 / 720, **imp(c, f, 216, 140, None, "nada", x=x, y=y, zoom=zoom)))

# 1 ================================================================ gancho
c = Cap(1, 67.7, dict(lightAt=[20200, 23000, 25700, 28400]))
c.pag("pagina", 4.8, "dedicatio", [-.5, -1.3, 3.6], [.1, .1, 2.6], [0, .3, 0], [0, -.05, 0])
c.pag("livro", 9.2, "dezembro", [.9, -.5, 3.3], [.1, .3, 2.3], [0, -.1, 0], [-.05, .35, 0], light="right")
c.foto("nao_jesus", 11.6, PRES, (.5, .55, 1.05), (.5, .62, 1.2), look="escuro")
c.motion("invicto", 14.2, P("Trecho", antes="25 de dezembro:", frase="nascimento do Invicto", depois="jogos ordenados, trinta corridas.", marcaMs=c.r(12.4), corpo=60, largura=900), reconstruction=True)
c.foto("sol", 15.5, "gema", (.49, .47, 1.7), (.49, .46, 2.4), look="vivo", entra="chicote")
c.motion("pagao", 20.2, P("AntesDepois", camadas=[dict(conteudo=c.fig("sol_capa", .5, .28), rotulo="SOL"), dict(conteudo=c.fig(PRES, .5, .62, 1.25), rotulo="NATAL")], cortes=[caminho((0, 1), (1500, .52), (3000, .56), (4700, .46))]))
c.foto("q1", 22.9, "boneco", (.5, .2, 1.05), (.5, .15, 1.2))
c.foto("q2", 25.5, SOL, (.5, .4, 1.05), (.55, .32, 1.3))
c.foto("q3", 28.3, "tryal", (.45, .05, 1.05), (.35, .08, 1.3), look="contraste")
c.maq("promessa", 33.7, [1.6, 1.5, 7.6], [.5, 1.7, 6.4], [1.0, 1.15, 0],
      [modelo("furn.table", [-1.05, .02, 0], .85, .2), modelo("furn.books", [-1.0, .88, 0], .42, .5), host("detetive", [.4, .02, .5], (0, "parado"), (30, "apontando"), scale=.86, lit=.1, flip=True)],
      rd(2.2, "#242A33"), dict(level=lv((28.1, .02), (28.8, 1)), ambient=.24, beam=.22, focus=[-.3, 1, 0]), fov=30, blur=1.4, focusAt=[0, 1.1, 0])
c.foto("biblia", 35.9, "biblia", (.4, .25, 1.6), (.45, .35, 1.9), look="escuro")
c.globo("belem", 39.1, gc((35.6, 25, 38, 1.4, .1), (39.4, 35.2, 31.8, .3, .45)), (100, 5), clouds=lv((0, .25)), exposure=.95, pins=[pin(BELEM, "Belém", 37.4)])
c.foto("magos", 42.5, "magos", (.5, .3, 1.05), (.5, .6, 1.3))
c.foto("gruta", 44.4, "gruta", (.5, .55, 1.05), (.5, .6, 1.2), look="escuro")
c.motion("sem_data", 48.3, P("ListaRiscada", y=.5, s=1.25, largura=560, itens=[dict(texto="O dia", emMs=0, riscaMs=c.r(44.7)), dict(texto="O mês", emMs=250, riscaMs=c.r(45.6)), dict(texto="A estação do ano", emMs=500, riscaMs=c.r(46.7))]))
c.globo("clemente", 53.7, gc((48, 24, 36, 1.2, .1), (54, 29.9, 31.3, .32, .45)), (100, 0), clouds=lv((0, .2)), exposure=.95, countries=["Egypt"], pins=[pin(ALEX, "Alexandria", 50.1, side="left")])
c.motion("palpites", 61.4, P("CartoesNumero", y=.5, s=1.15, largura=250, itens=["20\nMAI", "20\nABR", "21\nABR"], em=[c.r(54.3), c.r(56.3), c.r(56.9)], rotulo="palpites do ano 200"))
c.foto("sem_dia", 64.4, "natividade_bart", (.45, .35, 1.04), (.5, .75, 1.3))
c.foto("roma", 67.7, "saturno_1890", (.5, .55, 1.04), (.3, .5, 1.22))
c.tx = [T(.25, 4.6, "Ano 354", eyebrow="Calendário romano · cópia de 1620", size=56), T(5.9, 9.0, "25 de dezembro", eyebrow="Um aniversário", size=48), T(9.5, 11.4, "Não é Jesus", size=48),
        T(20.2, 22.7, "Por que presentes em dezembro?", position="top", size=36), T(23, 25.3, "O que o deus Sol faz aqui?", position="top", size=36), T(25.7, 28.1, "Natal com multa?", position="top", size=38),
        T(28.9, 33.4, "A segunda linha", eyebrow="Guarde essa", eyebrowColor="accent", position="free", x=745, y=240, size=42),
        T(42.6, 44.3, "Nenhuma data", size=48), T(48.8, 53.5, "Clemente de Alexandria", eyebrow="Por volta do ano 200", size=42), T(58.3, 61.1, "Dezembro: nada", color="primary", position="bottom", size=44), T(61.6, 64.2, "Sem dia marcado", size=46), T(65.2, 67.5, "Dezembro, ocupado", eyebrow="Templo de Saturno, Roma", size=44)]
c.so = [S("impacto", 0), S("passagem", 4.6), S("impacto", 12.6), S("impacto", 14.4), S("toque", 20.2), S("toque", 23), S("toque", 25.7), S("subida", 26.6, durationMs=1700), S("impacto", 28.4), S("passagem", 35.6), S("impacto", 42.7, volume=.7), S("clique", 44.7), S("clique", 45.6), S("clique", 46.7),
        S("clique", 54.3), S("clique", 56.3), S("clique", 56.9), S("subida", 62.9, durationMs=1700), S("impacto", 65.2, volume=.8)]
c.salva()

# 2 ================================================================ Saturnália
c = Cap(2, 92.3, dict(already=4))
c.layers = dict(already=4, pay=[dict(layer=1, atMs=k(70.3))])
c.foto("forum", 6.6, "forum1909", (.35, .5, 1.05), (.6, .5, 1.22))
c.maq("casa", 13.2, [-3.0, 2.4, 7.4], [1.8, 2.0, 6.8], [0, .8, 0],
      [coluna(-2.5, -1.2), coluna(-.85, -1.4), coluna(.85, -1.4), coluna(2.5, -1.2), modelo("furn.tableRound", [.6, .02, -.1], .62), modelo("lp.cheese", [.45, .64, -.05], .16), modelo("lp.apple", [.8, .64, .1], .14), modelo("lp.watermelon", [.75, .64, -.3], .16),
       modelo("lp.blocky_b", [-.35, .02, -.5], 1.15, .9), modelo("lp.blocky_c", [1.65, .02, .1], 1.15, -1.2), modelo("lp.blocky_d", [.75, .02, -1.0], 1.15, 0),
       host("soldado_romano", [-1.5, .02, .1], (0, "andando"), (8, "segurando"), scale=.76, lit=.16, moves=mv((6.3, -2.6, .02, .3), (8, -1.45, .02, .1))), luz([.4, 1.7, .6], i=4)],
      bx(6.6, 4, "#4A3A2A"), dict(ambient=.5, key="#FFC98A", focus=[0, .6, 0], angle=.6), fov=32, blur=1.4, reconstruction=True)
c.foto("saturnalia", 16.9, "rei_bebe", (.5, .5, 1.05), (.55, .45, 1.2))
c.foto("saturno", 21.0, "templo_nicolle", (.5, .45, 1.25), (.55, .45, 1.45), look="sepia")
c.foto("escravo", 25.1, "escravo", (.5, .3, 1.05), (.5, .25, 1.12), layout="card")
c.maq("pileo", 31.3, [2.0, 1.4, 6.6], [-1.1, 1.8, 5.8], [.55, 1.2, 0],
      [cil(.42, .9, .55, [0, .47, 0], PEDRA), cil(.05, .62, .42, [0, 1.25, 0], "#B5573A"), bola(.09, [0, 1.56, 0], "#B5573A"), cil(.45, .1, .45, [0, .97, 0], "#97452D")],
      rd(2.1, "#242A33"), dict(level=lv((24.9, .15), (27.1, .15), (27.9, 1)), ambient=.28, beam=.2, focus=[0, 1.1, 0]), fov=30, blur=1.4, focusAt=[0, 1.2, 0])
c.foto("dado", 34.3, "dado", (.48, .52, 1.3), (.48, .52, 1.65))
c.pag("mesa_dados", 37.0, "dezembro", [-.9, -.7, 1.9], [-.45, -.25, 1.6], [-.35, -.1, 0], light="right")
c.motion("sorteio", 40.0, P("Tambor", s=1.1, palavras=["COZINHEIRO", "PADEIRO", "ESCRAVO", "SOLDADO", "REI!"], passoMs=430, corpo=110, cor=OURO), entra="chicote")
c.maq("ordem", 44.9, [-1.9, 1.7, 7.2], [1.2, 1.5, 6.4], [0, 1.1, 0],
      [bloco([1.5, .42, 1.2], [0, .23, -.3], MAD), host("padrao", [0, .44, -.2], (0, "parado"), (40.4, "apontando"), (42.2, "pulando"), scale=.72, lit=.16), *coroa(0, 1.93, -.17, 1.1), modelo("lp.blocky_a", [-1.6, .02, .5], .9, .9), modelo("lp.blocky_a", [1.6, .02, .4], .9, -.9),
       modelo("lp.blocky_e", [-1.0, .02, 1.1], .9, 2.4), modelo("lp.barrel", [1.5, .02, -.9], .75), bloco([.9, .35, .9], [1.15, .2, 1.05], "#2F7FB5")],
      rd(2.6, "#4A2B2B"), dict(ambient=.45, focus=[0, .9, 0]), fov=31, blur=1.4)
c.maq("firma", 49.9, [2.6, 1.8, 7.4], [.9, 1.7, 6.3], [.2, 1.15, 0],
      [bloco([2.4, .3, 1.5], [-.5, .17, 0], "#5A3A78"), placa("FESTA DA FIRMA", [-.5, .85, -.75], 2.3, .5, 58, "#8E2B2B", glow=.5, post=True), cil(.025, 1.0, .03, [-.1, .82, .45], "#222831"), bola(.08, [-.1, 1.36, .45], "#C9CED6"),
       host("padrao", [-.55, .32, .15], (0, "pulando"), (47.3, "segurando"), scale=.7, lit=.2), modelo("furn.speaker", [-1.9, .02, .3], 1.0, .3), modelo("lp.blocky_d", [1.35, .02, .9], .85, -1.0), modelo("lp.blocky_f", [1.9, .02, .2], .85, -1.2),
       luz([-.9, 1.7, 1.0], "#FF4FA0", 6), luz([.9, 1.6, .8], "#46C8FF", 5)],
      rd(2.8, "#2B2540"), dict(ambient=.42, key="#FFD9F0", focus=[-.2, 1, 0]), fov=31, blur=1.4)
c.motion("dia19", 53.5, P("CartaoData", y=.5, s=1.1, semana="Dia", dia="19", mes="Dez", abreMs=c.r(51.7)), fundo="papel")
c.maq("velas", 55.4, [-1.8, 1.0, 5.2], [1.0, 1.2, 4.5], [0, .55, 0], [o for i, (x, z, h) in enumerate([(-1.3, .1, .8), (-.85, .55, .5), (-.45, -.2, 1.0), (0, .4, .62), (.4, -.25, .85), (.85, .4, .55), (1.25, 0, .95)]) for o in vela(x, z, h)] +
      [luz([0, 1.2, .8], "#FFB35C", 7, 5)], rd(2.1, "#33261C"), dict(level=lv((0, .12)), ambient=.25, beam=.06, focus=[0, .5, 0]), fov=30, blur=2.2)
c.foto("brinquedo", 57.7, "carrinho", (.45, .5, 1.15), (.4, .5, 1.35))
c.foto("boneco", 60.2, "boneco2", (.5, .2, 1.02), (.5, .12, 1.3))
c.motion("marcial", 65.8, P("Investigacao", pistas=[dict(x=250, y=330, giro=-5, emMs=0, conteudo=cartao(c, "lampada", 250, 240, "Saturnália", y=.5)), dict(x=640, y=390, giro=4, emMs=c.r(61.9), conteudo=cartao(c, "pente", 190, 340, "pente", y=.12, zoom=1.5)), dict(x=1000, y=330, giro=-3, emMs=c.r(64.3), conteudo=cartao(c, "papagaio", 290, 300, "papagaio", y=.3))]))
c.foto("magos", 69.9, "magos", (.6, .55, 1.15), (.45, .5, 1.4))
c.foto("antes", 74.8, "panini", (.5, .5, 1.05), (.55, .55, 1.25))
c.maq("resumo", 79.8, [-2.2, 1.7, 7.0], [1.5, 1.7, 6.2], [.15, .9, 0],
      [*ate([bloco([.7, .5, .6], [-1.5, .27, .2], "#B23A3A"), bloco([.12, .52, .62], [-1.5, .27, .2], OURO)], 74.8), *ate(vela(-.7, .5, .7), 75.6), *ate([modelo("furn.tableRound", [.35, .02, -.3], .6), modelo("lp.cake", [.35, .62, -.3], .4)], 76.1),
       host("detetive", [1.55, .02, .3], (0, "parado"), (78, "segurando"), scale=.8, lit=.16)],
      rd(2.6), dict(ambient=.4, focus=[0, .7, 0], angle=.6), fov=31, blur=1.4)
DIAS = [placa(str(17 + i), [-2.0 + i * .5, .62, .25 - .02 * i], .44, .5, 74, "#8E5A1C", glow=.5, fromMs=k(82.0 + i * .7)) for i in range(7)] + [placa("24", [1.5, .62, .1], .44, .5, 74, "#20262F"), placa("25", [2.02, .95, .1], .5, .6, 84, "#8E2B2B", glow=.2)]
c.maq("dias", 89.6, [-2.9, 1.5, 6.4], [1.5, 1.4, 6.0], [-.6, .85, 0], [*DIAS, bloco([4.9, .34, .7], [0, .19, 0], MAD), bloco([.5, .3, .6], [2.02, .5, -.02], MAD)],
      bx(5.8, 2.6, "#242A33"), dict(ambient=.4, focus=[0, .7, 0], angle=.62), u=[.7, .85, 0], fov=31, blur=1.2)
c.foto("dono", 92.3, "solar", (.5, .16, 1.4), (.5, .15, 1.9))
c.tx = [T(.55, 3.2, "17 de dezembro", eyebrow="Fórum Romano · foto de 1909", size=48), T(3.4, 6.4, "Tudo parado", size=44), T(8.1, 11.6, "O dono serve", position="top", size=40), T(13.6, 16.7, "Saturnália", size=60), T(17.6, 20.8, "Templo de Saturno", eyebrow="Ao fundo, em Roma", size=44),
        T(21.6, 24.9, "Todos iguais. Por uns dias", eyebrow="Menino escravizado · estátua romana", size=42), T(28.3, 31.1, "Píleo", eyebrow="O gorro da liberdade", position="free", x=790, y=270, size=56), T(31.6, 34.1, "Dado romano", size=44), T(34.5, 36.8, "Dados na página de dezembro", eyebrow="Calendário de 354", size=36),
        T(37.4, 39.8, "Rei por sorteio", size=46), T(57.9, 60, "Boneco de barro", eyebrow="Mais antigo que o Natal", size=42), T(68.3, 69.8, "Os Reis Magos", size=44), T(70.2, 74.6, "Roma já trocava presentes", color="secondary", size=42), T(78, 79.7, "Resolvido?", position="top", size=44), T(85.8, 89.3, "Para no dia 23", eyebrow="Saturnália", position="top", size=44), T(89.8, 92.1, "O dono do 25", size=46)]
c.so += [S("impacto", .55, volume=.7), S("passagem", 6.3), S("impacto", 13.3), S("impacto", 27.3, volume=.7), S("clique", 32.7), S("passagem", 44.7), S("clique", 47.6), S("impacto", 51.7, volume=.6), S("clique", 60.4), S("clique", 61.9), S("clique", 64.3),
         S("subida", 68.4, durationMs=1700), S("impacto", 70.3), S("clique", 74.9), S("clique", 75.6), S("clique", 76.1), *[S("clique", 82.0 + i * .7, volume=.5) for i in range(7)], S("impacto", 89.8)]
c.efeito("crowd_gasp", 39.3, .16)
c.salva()

# 3 ================================================================ Sol
c = Cap(3, 85.0, {}); c.layers = dict(already=4, alreadyPaid=[1], pay=[dict(layer=2, atMs=k(67.7))])
c.foto("ceu", 3.6, "aurora", (.5, .3, 1.05), (.65, .05, 1.25), look="vivo")
c.globo("inverno", 13.2, gc((3.3, 5, 28, 2.7, 0), (13.5, 14, 52, 1.7, .05)), [(-20, -23.4, 3.3), (120, -23.4, 13.5)], clouds=lv((0, .3)), exposure=1.2)
ARCO = mv((13, -1.9, 2.1, -.7), (14.7, -.9, 1.35, -.7), (16.2, 0, .95, -.7), (17.3, 0, .95, -.7), (18.8, .9, 1.45, -.7), (20.5, 1.9, 2.3, -.7))
c.maq("baixo", 20.2, [-1.6, 1.3, 7.4], [1.2, 1.5, 6.6], [0, 1.2, 0], [dict(type="block", shape="sphere", size=[.34, 0, 0], color="#FFB03A", glow=2.2, moves=ARCO), dict(type="light", color="#FFB35C", intensity=9, distance=6, moves=ARCO),
      coluna(-2.0, .1, 1.7), coluna(-1.0, .3, 1.7), coluna(1.0, .3, 1.7), coluna(2.0, .1, 1.7)], bx(5.6, 3, "#3A2F2A"), dict(level=lv((13, .5), (16.4, .08), (20.4, .8)), ambient=.35, background="#171225", focus=[0, .8, 0]), fov=31, blur=1.2)
c.foto("nascimento", 25.0, "lairesse", (.5, .7, 1.1), (.3, .25, 1.5))
c.foto("aureliano", 29.8, "aureliano", (.4, .5, 1.05), (.27, .5, 1.35))
c.motion("imperio", 37.3, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=17, lat=42, graus=68), dict(atMs=6500, lon=19, lat=41, graus=56)], pinos=[dict(em=ROMA, texto="Roma", emMs=200), dict(em=[38.27, 34.55], texto="Palmira", emMs=c.r(33.0)), dict(em=[4.4, 47.5], texto="Gália", emMs=c.r(34.9))],
         ataques=[dict(de=ROMA, ate=[37, 35], emMs=c.r(32.3), curva=.25), dict(de=ROMA, ate=[5, 47], emMs=c.r(34.1), curva=-.2)]), entra="tinta")
c.foto("invicto", 42.9, "redon", (.45, .3, 1.05), (.35, .3, 1.55), look="vivo")
c.maq("templo", 51.2, [-3.4, 1.4, 7.4], [1.8, 1.9, 6.8], [.1, 1.2, 0],
      [bloco([4.4, .2, 2.4], [0, .12, -.3], PEDRA), bloco([4.0, .2, 2.1], [0, .32, -.35], PEDRA), *[modelo("lp.column", [x, .42, .45], 1.5) for x in (-1.6, -.8, .8, 1.6)], *[modelo("lp.column", [x, .42, -1.1], 1.5) for x in (-1.6, 1.6)],
       bloco([3.9, .22, 2.1], [0, 2.02, -.35], PEDRA), *ate([bola(.34, [0, 1.25, -.5], "#FFB03A", glow=2.0), luz([0, 1.3, .2], "#FFB35C", 8, 5)], 45), host("soldado_romano", [2.35, .02, 1.0], (0, "parado"), (47.9, "apontando"), scale=.62, lit=.16, flip=True)],
      bx(6.6, 4, "#3A332A"), dict(key="#FFC98A", ambient=.45, focus=[0, .9, 0], angle=.62, level=lv((42.7, .3), (44.8, .3), (45.6, 1))), fov=32, blur=1.3, reconstruction=True)
c.foto("festa", 53.5, "corrida", (.4, .65, 1.05), (.7, .62, 1.35))
c.foto("moeda", 58.9, "raios", (.49, .49, 1.7), (.48, .47, 2.2), look="vivo")
c.foto("lado_sol", 64.8, "gema", (.49, .46, 2.4), (.49, .47, 1.5), look="vivo")
c.motion("sol_justica", 69.4, P("FotoImpressa", .36, .42, **imp(c, "cristo_sol", 360, 390, "mosaico no Vaticano", zoom=1.05)), P("FotoImpressa", .68, .42, ini=c.r(66.9), **imp(c, "sol_justica", 360, 450, "gravura de Dürer", y=.3)), fundo="escuro")
c.maq("por_cima", 76.7, [-1.9, 1.5, 6.6], [1.1, 1.6, 5.8], [0, 1.15, 0],
      [dict(type="image", image=c.img("sol_face"), height=1.9, position=[0, .12, -.35]), dict(type="image", image=c.img(PRES), height=1.9, moves=mv((69, 2.6, .12, .1), (71, 2.3, .12, .1), (73.2, .5, .12, .1)))],
      bx(6.2, 2.4, "#242A33"), dict(ambient=.4, focus=[0, 1, 0], angle=.62), fov=31, blur=1.0, focusAt=[0, 1.1, 0], reconstruction=True)
c.foto("pausa", 80.6, "arco_const", (.5, .55, 1.05), (.48, .58, 1.35), look="noite")
c.motion("conta", 85.0, P("Equacoes", children=grupo(P("BordaViva", .5, .5, largura=680, altura=190, children=txt("25 MAR + 9 = ?", 84)))))
c.tx = [T(4.4, 9.2, "Dias mais curtos", eyebrow="Dezembro, hemisfério norte", size=44), T(9.5, 13, "Solstício de inverno", eyebrow="A noite mais longa", size=44), T(14.5, 17.4, "25 de dezembro", eyebrow="Solstício no calendário romano", position="top", size=44), T(22.8, 24.8, "Nasce o Sol", size=50), T(26.6, 29.6, "Aureliano", eyebrow="Imperador, ano 270", size=52),
        T(30.2, 33, "Império em pedaços", size=42), T(35.1, 37.1, "Unido de novo", eyebrow="Quatro anos depois", size=42), T(39.3, 42.7, "Sol Invicto", eyebrow="O padroeiro", size=60), T(43.4, 47.6, "Ano 274", eyebrow="Templo novo em Roma", position="top", size=48), T(48.8, 51, "25 de dezembro", eyebrow="A data mais aceita", position="top", size=44),
        T(54.6, 58.7, "Coroa de raios", eyebrow="Imperador em moeda romana", size=46), T(60.6, 64.6, "Um deus de luz", eyebrow="De um lado", size=48), T(66.9, 69.2, "Sol da Justiça", eyebrow="Do outro: Jesus", size=44), T(73.8, 76.5, "A teoria famosa", position="top", size=42), T(78.6, 80.4, "Existe outra", color="primary", size=48)]
c.sobre(55.6, 58.7, P("Rabisco", .3, .28, tipo="circulo", largura=300, altura=300, cor="#E9B949"))
c.so += [S("vento", 3.7, durationMs=9000, volume=.6), S("impacto", 9.6, volume=.6), S("subida", 16.2, durationMs=1800), S("impacto", 24.1, volume=.7), S("passagem", 32.3), S("passagem", 34.1), S("impacto", 39.4), S("impacto", 45), S("clique", 55.6), S("subida", 65.9, durationMs=1700), S("impacto", 67.7), S("passagem", 71, durationMs=1700), S("impacto", 73.3, volume=.7), S("vento", 76.8, durationMs=3600, volume=.7), S("impacto", 83.9)]
c.salva()

# 4 ================================================================ março
c = Cap(4, 92.3, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.foto("papiro", 5.9, "papiro", (.45, .4, 1.1), (.55, .5, 1.45), look="escuro")
c.foto("morte", 10.3, "crucif_ang", (.5, .3, 1.02), (.5, .08, 1.25))
c.foto("marco", 15.2, "crucificacao", (.5, .35, 1.02), (.5, .3, 1.15), layout="card")
c.globo("equinocio", 20.0, gc((15, 40, 12, 2.7, 0), (20.3, 14, 22, 2.2, 0)), [(-20, 0, 15), (-75, 0, 20.3)], clouds=lv((0, .25)), exposure=1.2)
c.motion("etapas", 30.1, P("Etapas", y=.5, s=1.05, titulo="25 DE MARÇO", passos=[dict(rotulo="a morte", emMs=c.r(21.2), conteudo=mini(c, "crucif_ang", .5, .1, 1.3)), dict(rotulo="a criação", emMs=c.r(26.2), conteudo=mini(c, "orion", .7, .25, 1.6)), dict(rotulo="a concepção", emMs=c.r(28.1), conteudo=mini(c, "anunciacao", .55, .3, 1.2))]))
c.foto("perfeita", 34.6, "ceia_orley", (.5, .4, 1.15), (.5, .42, 1.4))
GIRO = [dict(atMs=k(34.6 + i * 6.4 / 24), position=[1.75 * math.sin(math.tau * i / 24), .24, 1.35 * math.cos(math.tau * i / 24)]) for i in range(25)]
c.maq("volta", 43.0, [-2.0, 3.6, 6.4], [1.6, 3.0, 6.0], [0, .55, 0],
      [cil(1.95, .06, 1.95, [0, .05, 0], "#8E5A1C"), cil(1.55, .08, 1.55, [0, .06, 0], "#2A313B"), dict(type="block", shape="sphere", size=[.17, 0, 0], color="#FFC25A", glow=2.2, moves=GIRO), dict(type="light", color="#FFB35C", intensity=4, distance=3, moves=GIRO),
       placa("25 MARÇO", [0, .62, 1.75], 1.4, .46, 62, "#8E2B2B", glow=.35), host("cientista", [0, .1, -.2], (0, "parado"), (40.9, "apontando"), scale=.62, lit=.18)],
      rd(2.7, "#242A33"), dict(ambient=.4, focus=[0, .4, 0], angle=.62), fov=31, blur=1.0, focusAt=[0, .5, .8])
MES = [43.4, 44.7, 45.2, 45.9, 46.35, 46.8, 47.2, 47.6, 48.2, 49.5]
c.motion("nove", 50.9, P("Rolagem", y=.5, s=1.5, valores=["MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"], em=[c.r(x) for x in MES], rotulo="dia 25", tamanho=280, cor=OURO), entra="cobre:circulos")
c.foto("gravidez", 54.2, PRES, (.5, .6, 1.05), (.5, .66, 1.3))
c.foto("anjo", 59.6, "anunciacao", (.55, .3, 1.05), (.6, .28, 1.3))
c.foto("anunciacao", 64.1, "anun_memling", (.4, .3, 1.05), (.6, .35, 1.25))
c.foto("furo", 68.1, "igreja_noite", (.5, .5, 1.2), (.5, .45, 1.45), look="escuro")
c.globo("duchesne", 75.1, gc((67.8, 8, 44, 1.3, .1), (75.4, 2.6, 48.2, .35, .35)), (20, 5), clouds=lv((0, .2)), countries=["France"], pins=[pin([2.35, 48.86], "Paris", 70.4)])
c.motion("dossie", 80.9, P("Dossie", codigo="1889", linhas=[dict(rotulo="AUTOR:", valor="Louis Duchesne"), dict(rotulo="TEORIA:", valor="a conta de março"), dict(rotulo="TEXTO ANTIGO:", valor="nenhum")], foto=c.fig("biblia", .45, .3, 1.8), carimbo="SEM PROVA", carimboMs=c.r(78.2)), reconstruction=True)
c.motion("balanca", 88.0, P("Balanca", y=.52, s=1.05, largura=760, cor=OURO, pesos=[dict(atMs=c.r(81.2), peso=0), dict(atMs=c.r(83.1), peso=-.8), dict(atMs=c.r(84.9), peso=.7), dict(atMs=c.r(86.6), peso=0)], esquerda=grupo(P("FotoImpressa", 0, 0, **imp(c, "sol_face", 170, 170, None, "nada", y=.3))), direita=grupo(P("FotoImpressa", 0, 0, **imp(c, "anunciacao", 170, 170, None, "nada", y=.3)))))
c.foto("pior", 92.3, "belem_povo", (.5, .45, 1.05), (.5, .4, 1.25))
c.tx = [T(3.2, 5.7, "Os primeiros cristãos", eyebrow="Evangelho de João · século 3", size=42), T(8.6, 10.1, "A morte", size=52), T(13.4, 15, "25 de março", size=48), T(16.6, 19.8, "Equinócio", eyebrow="Calendário romano", size=52), T(31, 34.4, "Sem fração", eyebrow="Uma vida perfeita", size=46), T(35.4, 38.3, "Vida em anos exatos", position="top", size=42), T(39.6, 42.8, "Começa e termina aqui", position="top", size=42),
        T(51.1, 54, "25 de dezembro", color="secondary", size=52), T(56, 59.4, "O aviso a Maria", size=44), T(61.6, 63.9, "25 de março, até hoje", eyebrow="Festa da Anunciação", size=42), T(66.4, 67.9, "Um furo", color="primary", size=52), T(71.3, 75, "Louis Duchesne", eyebrow="Padre e historiador", size=46), T(85.9, 87.8, "Dois buracos", color="primary", size=44), T(89.7, 92.1, "E no Oriente?", eyebrow="Arredores de Belém, c. 1890", size=46)]
c.so += [S("impacto", 9.2, volume=.8), S("impacto", 13.4, volume=.6), S("passagem", 15), S("clique", 21.2), S("clique", 26.2), S("clique", 28.1), S("toque", 34.6), S("impacto", 41, volume=.7), *[S("clique", a, volume=.6) for a in MES], S("impacto", 49.6), S("subida", 58.5, durationMs=1300), S("impacto", 62.4, volume=.7), S("impacto", 66.5, volume=.7), S("passagem", 68), S("carimbo", 78.2), S("passagem", 83), S("passagem", 84.8), S("impacto", 86.7, volume=.7)]
c.salva()

# 5 ================================================================ 6 de janeiro
c = Cap(5, 80.0, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.foto("epifania", 5.2, "murillo", (.5, .35, 1.05), (.5, .45, 1.3))
c.motion("oriente", 10.7, P("Mapa", tema="satelite", inclina=30, camera=[dict(atMs=0, lon=28, lat=36, graus=52), dict(atMs=5000, lon=33, lat=36.5, graus=38)], pinos=[dict(em=[28.97, 41.01], texto="Constantinopla", emMs=600), dict(em=[36.16, 36.2], texto="Antioquia", emMs=1200), dict(em=BELEM, texto="Jerusalém", emMs=1800), dict(em=ALEX, texto="Alexandria", emMs=2400, lado="esquerda")]))
c.motion("quatro", 18.6, P("Investigacao", pistas=[dict(x=190, y=300, giro=-4, emMs=c.r(12.1), conteudo=cartao(c, "natividade_bart", 250, 300, "nascimento", y=.8, zoom=1.3)), dict(x=490, y=390, giro=3, emMs=c.r(12.9), conteudo=cartao(c, "batismo", 260, 280, "batismo", zoom=1.1)), dict(x=790, y=300, giro=-3, emMs=c.r(13.5), conteudo=cartao(c, "magos2", 250, 300, "Reis Magos", zoom=1.7)), dict(x=1090, y=390, giro=5, emMs=c.r(14.9), conteudo=cartao(c, "cana", 230, 300, "água em vinho", y=.7, zoom=1.1))],
         fios=[dict(de=0, ate=1, emMs=c.r(16.4)), dict(de=1, ate=2, emMs=c.r(16.7)), dict(de=2, ate=3, emMs=c.r(17.0))]))
c.maq("salao", 23.1, [-2.6, 1.8, 7.4], [1.2, 1.7, 6.4], [0, .95, 0],
      [placa("CASAMENTO", [-1.7, 1.45, -.9], 1.35, .4, 60, "#8E2B2B", glow=.4), placa("BATIZADO", [0, 1.7, -.9], 1.35, .4, 60, "#2B4A6B", glow=.4, fromMs=k(19.8)), placa("FORMATURA", [1.7, 1.45, -.9], 1.35, .4, 60, "#0F4A2C", glow=.4, fromMs=k(20.5)),
       modelo("furn.table", [0, .02, .1], .55), modelo("lp.cake", [0, .57, .1], .5), modelo("lp.blocky_b", [-1.7, .02, .2], 1.1, .5), modelo("lp.blocky_c", [-1.15, .02, .5], 1.1, .3), cil(.3, .34, .16, [.95, .5, .6], PEDRA), cil(.07, .34, .2, [.95, .18, .6], PEDRA), modelo("lp.blocky_e", [1.75, .02, .3], 1.1, -.5), bloco([.46, .04, .46], [1.75, 1.16, .3], "#111111", rotationY=.6),
       luz([-1.3, 1.8, .8], "#FFB35C", 5), luz([1.3, 1.8, .8], "#46C8FF", 4)], bx(6, 3.4, "#3A2B3B"), dict(ambient=.5, key="#FFD9A8", focus=[0, .7, 0], angle=.62), fov=32, blur=1.3)
c.motion("duelo", 31.1, P("Duelo", a=dict(nome="25 DEZ", arte=boneco("soldado_romano", "parado", 470), cor="#8E2B2B"), b=dict(nome="6 JAN", arte=boneco("explorador", "apontando", 470), cor="#2B4A6B")), entra="cobre:diagonal")
c.globo("tours", 37.9, gc((30.8, 10, 44, 1.2, .1), (38.2, .7, 47.4, .3, .4)), (30, 10), clouds=lv((0, .15)), countries=["France"], pins=[pin([.69, 47.39], "Tours", 33.9)])
c.motion("doze", 42.1, P("Calendario", y=.5, s=1.2, folhas=[25, 26, 27, 28, 29, 30, 31, 1, 2, 3, 4, 5, 6], durMs=c.r(41.2), faixa="12 dias"), fundo="losangos")
c.foto("reis", 46.3, "magos2", (.5, .45, 1.5), (.5, .5, 1.9))
c.foto("armenia", 52.5, "armenio", (.33, .4, 1.05), (.33, .5, 1.35))
c.globo("ortodoxas", 60.7, gc((52.2, 40, 40, 1.6, .05), (61, 42, 48, 1.9, .05)), (60, 5), clouds=lv((0, .15)), countries=["Russia", "Serbia", "Georgia", "Ethiopia"])
c.motion("treze", 65.6, P("Contador", y=.5, s=1.4, largura=560, valor=13, rotulo="dias atrás do nosso", durMs=c.r(64.2)))
c.pag("natales", 71.0, "natales", [.7, -.9, 3.0], [-.2, .5, 2.3], [0, -.2, 0], [0, .5, 0], light="right")
c.motion("norte", 76.4, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=12, lat=46, graus=46), dict(atMs=5000, lon=10, lat=56, graus=42)], pinos=[dict(em=ROMA, texto="Roma", emMs=200), dict(em=[8, 60.5], texto="Noruega", emMs=c.r(73.2))], rotas=[dict(de=ROMA, ate=[8, 60], curva=.12, emMs=500, durMs=2200)]), entra="chicote")
c.foto("frio", 80.0, "fiorde2", (.5, .5, 1.05), (.5, .55, 1.25))
c.tx = [T(1.2, 5, "6 de janeiro", eyebrow="Epifania", size=56), T(6.2, 10.4, "O nascimento, no Oriente", position="top", size=40), T(16.6, 18.4, "Tudo em 6 de janeiro", size=40), T(33.7, 37.7, "Ano 567", eyebrow="Concílio de Tours", size=52), T(43, 46.1, "Dia de Reis", size=50), T(48, 52.3, "6 de janeiro, até hoje", eyebrow="Igreja Armênia · evangelho de 1434", size=42), T(54.4, 58.2, "7 de janeiro", eyebrow="Várias igrejas ortodoxas", size=50), T(58.9, 60.5, "= 25 de dezembro", eyebrow="Calendário antigo", size=42), T(67, 70.8, "Qual era a data?", eyebrow="Lista de aniversários · livro de 354", size=42), T(77.3, 79.8, "Na base da cerveja", size=44)]
c.so += [S("impacto", 1.3, volume=.8), S("clique", 12.1), S("clique", 12.9), S("clique", 13.5), S("clique", 14.9), S("impacto", 17, volume=.6), S("clique", 19.8), S("clique", 20.5), S("impacto", 27.6, volume=.6), S("impacto", 30.4, volume=.7), S("passagem", 31), S("impacto", 50.4, volume=.6), S("impacto", 59, volume=.8), S("vento", 71.2, durationMs=8000, volume=.7)]
c.salva()

# 6 ================================================================ Jól e árvore
c = Cap(6, 79.0, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.globo("noruega", 5.5, gc((-.3, 9, 56, .9, .1), (5.8, 8, 60.6, .4, .4)), (-120, -20), clouds=lv((0, .2)), exposure=1.3, countries=["Norway"], pins=[pin([5.4, 59.9], "Noruega", 2.8, size=22)])
c.foto("jol", 11.8, "chifre", (.5, .5, 1.05), (.6, .5, 1.3))
c.foto("haakon", 15.0, "espada", (.5, .15, 1.3), (.5, .3, 1.5), look="contraste")
c.motion("troca", 20.7, P("Rolagem", y=.52, s=1.15, valores=["JÓL", "NATAL"], em=[0, c.r(18.9)], rotulo="festa de inverno", tamanho=340, cor=CY), entra="cobre:quadrados")
BARRIS = [modelo("lp.barrel", [x, y, z], .62, i, untilMs=k(u)) for i, (x, y, z, u) in enumerate([(1.0, .02, .5, 30.4), (1.6, .02, .1, 30.4), (2.15, .02, .6, 29.6), (1.3, .62, .3, 29), (1.9, .62, .35, 28.5), (1.6, 1.22, .3, 27.9)])]
c.maq("cerveja", 30.4, [-2.4, 1.6, 7.4], [1.5, 1.7, 6.6], [.1, 1.0, 0],
      [*BARRIS, bloco([1.2, .3, 1.1], [-1.4, .17, -.2], MAD), bloco([.62, .95, .06], [-1.4, .85, -.2], "#8E2B2B"), host("padrao", [-1.4, .32, -.1], (0, "apontando"), scale=.74, lit=.16), *coroa(-1.4, 1.86, -.07, 1.1), placa("LEI", [-2.35, .4, -.6], .8, .46, 74, "#8E2B2B", glow=.3, post=True), host("explorador", [.15, .02, .8], (0, "parado"), (24.5, "em_panico"), (27.2, "segurando"), (29.6, "em_panico"), scale=.68, lit=.18),
       luz([-.35, .7, -.8], "#FF8A3C", 5)], rd(3.0, "#33402E"), dict(ambient=.42, rim="#6E8AC4", focus=[0, .7, 0], angle=.6), fov=31, blur=1.4, reconstruction=True)
c.foto("jul", 34.0, "noruega_monet", (.5, .5, 1.05), (.5, .45, 1.2))
c.motion("viking", 39.6, P("ListaRiscada", y=.5, s=1.3, largura=560, itens=[dict(texto="Árvore viking", emMs=300, riscaMs=c.r(37.8)), dict(texto="Árvore cristã", emMs=c.r(38.2))]), fundo="papel")
c.foto("estrasburgo", 44.7, "estr_1890", (.5, .5, 1.05), (.5, .3, 1.3))
c.foto("cristaos", 47.0, "lutero_arvore", (.62, .4, 1.1), (.65, .4, 1.3))
c.foto("adao", 53.6, "adao", (.5, .25, 1.05), (.5, .3, 1.35))
MACAS = [(-.32, .75, .42), (.3, .85, .4), (0, 1.15, .4), (-.2, 1.45, .28), (.2, 1.6, .22), (.02, .62, .55)]
c.maq("palco", 64.3, [-2.6, 1.6, 7.0], [.9, 1.6, 5.4], [0, 1.15, 0],
      [bloco([4.2, .3, 2.4], [0, .17, -.1], MAD), bloco([.5, 2.5, .2], [-1.95, 1.4, -.5], "#8E2B2B"), bloco([.5, 2.5, .2], [1.95, 1.4, -.5], "#8E2B2B"), bloco([4.4, .4, .24], [0, 2.75, -.5], "#8E2B2B"), modelo("lp.tree_pine", [0, .32, 0], 1.95), *[modelo("lp.apple", [x, y + .3, z], .17, untilMs=k(61.6)) for x, y, z in MACAS], *[bola(.1, [x, y + .36, z], "#E0322B", glow=1.0, fromMs=k(61.6)) for x, y, z in MACAS],
       modelo("lp.blocky_a", [-1.15, .32, .4], .95, .8), modelo("lp.blocky_d", [1.15, .32, .4], .95, -.8), luz([0, 1.4, 1.5], "#FFB35C", 5, 4)], bx(5.4, 3.6, "#2E2230"), dict(ambient=.45, key="#FFD9A8", focus=[0, 1, 0], angle=.6), fov=31, blur=1.2, reconstruction=True)
c.foto("windsor", 71.7, "windsor", (.5, .5, 1.1), (.5, .42, 1.6))
c.foto("pronta", 76.7, "arvore_homer", (.5, .86, 1.2), (.45, .84, 1.45))
c.foto("bispo", 79.0, "nicolau_icone", (.5, .25, 1.05), (.5, .2, 1.3), look="escuro")
c.tx = [T(3.0, 5.3, "Século 10", size=50), T(8, 11.6, "O Jól", eyebrow="Festa do inverno nórdico", size=60), T(12.3, 14.8, "Haakon, o Bom", eyebrow="Rei da Noruega", size=46), T(21.2, 25.4, "Cerveja obrigatória", eyebrow="Por lei", position="top", size=42), T(27.4, 30.2, "Até acabar o barril", position="top", size=42), T(32, 33.8, "Jul", eyebrow="Natal, em norueguês", size=60), T(40.9, 44.5, "1539", eyebrow="Catedral de Estrasburgo", size=60), T(45, 46.8, "Coisa de cristãos", size=42),
        T(49.1, 53.4, "24 de dezembro", eyebrow="Peça de Adão e Eva", size=46), T(54.6, 57.8, "Maçãs no pinheiro", position="top", size=42), T(61.6, 64.1, "Viraram bolas", position="top", size=42), T(64.8, 67.8, "1848", eyebrow="Illustrated London News", size=54), T(68.1, 71.5, "A família da rainha Vitória", size=42), T(74, 76.5, "Falta o entregador", size=44), T(77, 78.8, "Um bispo?", size=52)]
c.so += [S("vento", .3, durationMs=5000, volume=.7), S("impacto", 8, volume=.8), S("impacto", 12.2, volume=.6), S("impacto", 18.9), S("clique", 21.4), S("impacto", 25.6, volume=.6), *[S("clique", a, volume=.6) for a in (27.9, 28.5, 29, 29.6, 30.4)], S("impacto", 32.5, volume=.6), S("impacto", 37.8, volume=.7), S("impacto", 42, volume=.7), S("clique", 55.6), S("impacto", 61.6), S("subida", 75.3, durationMs=1600), S("impacto", 77.7)]
c.salva()

# 7 ================================================================ Nicolau
c = Cap(7, 103.9, {}); c.layers = dict(already=4, alreadyPaid=[1, 2])
c.motion("suspeito", 4.5, P("Suspeitos", qtd=5, alvo=2, alvoMs=c.r(2.9), texto="O SUSPEITO"))
c.foto("janela", 9.0, "dotes", (.2, .4, 1.8), (.24, .4, 2.3))
c.globo("mira", 14.8, gc((8.7, 22, 38, 1.0, .1), (15, 30, 36.4, .3, .45)), (90, 5), clouds=lv((0, .15)), countries=["Turkey"], pins=[pin([29.98, 36.24], "Mira", 11, size=24)])
c.foto("dote", 22.4, "dotes", (.65, .6, 1.5), (.35, .5, 1.15))
c.foto("sacos", 28.0, "gentile", (.35, .3, 1.2), (.6, .6, 1.4))
c.foto("tumulo", 34.6, "tumulo", (.5, .5, 1.05), (.5, .5, 1.25))
c.foto("santo", 38.1, "anna", (.55, .25, 1.1), (.55, .2, 1.35))
c.motion("dia6", 41.1, P("CartaoData", y=.5, s=1.1, semana="Dia", dia="6", mes="Dez", abreMs=900), fundo="papel")
c.foto("criancas", 44.6, "steen", (.4, .6, 1.05), (.5, .62, 1.3))
c.foto("lutero", 50.3, "lutero_met", (.5, .25, 1.05), (.5, .22, 1.25), entra="cobre:faixas")
c.foto("vespera", 54.9, "pastor_noite", (.5, .5, 1.05), (.5, .45, 1.25))
c.foto("menino", 57.7, "natividade_bart", (.45, .85, 1.5), (.45, .88, 1.8))
c.foto("demitido", 62.1, "nicolau_icone", (.5, .2, 1.05), (.5, .2, 1.2))
c.motion("america", 71.3, P("Mapa", tema="antigo", nuvens=True, camera=[dict(atMs=0, lon=0, lat=49, graus=44), dict(atMs=c.r(66.5), lon=-30, lat=44, graus=118)], rotas=[dict(de=[4.9, 52.4], ate=[-74, 40.7], curva=-.16, emMs=c.r(64.4), durMs=2800, icone="navio")], pinos=[dict(em=[4.9, 52.4], texto="Holanda", sub="Sinterklaas", emMs=c.r(62.6)), dict(em=[-74, 40.7], texto="Nova York", sub="Santa Claus", emMs=c.r(68.4))]), entra="tinta")
c.foto("renas", 75.6, "rena1821", (.4, .55, 1.05), (.45, .6, 1.4))
c.foto("guerra", 82.1, "nast1863", (.5, .75, 1.1), (.55, .55, 1.6))
c.motion("vermelho", 89.0, P("ListaRiscada", y=.5, s=1.3, largura=620, itens=[dict(texto="Ideia da Coca-Cola", emMs=300, riscaMs=c.r(84.6))]), fundo="losangos")
c.foto("puck", 93.0, "puck", (.5, .3, 1.05), (.5, .3, 1.35))
c.motion("veredito", 98.4, P("FotoImpressa", .5, .48, **imp(c, "nicolau_icone", 400, 460, "Nicolau de Mira", "alfinete", y=.15)), P("Carimbo", .66, .62, ini=c.r(96.4), texto="LIBERADO", cor="#1E8A4C", corpo=92), fundo="papel")
c.foto("puritano", 103.9, "puritano", (.5, .02, 1.05), (.5, .04, 1.4))
c.tx = [T(4.8, 8.8, "Ouro pela janela", eyebrow="Pintura de 1433", size=46), T(10.4, 14.6, "Nicolau de Mira", eyebrow="Bispo, século 4", size=46), T(15.2, 18.2, "Três filhas, nenhum dote", size=42), T(18.6, 22.2, "A primeira noite", size=44), T(25.4, 27.8, "Três sacos", size=48), T(28.4, 31.2, "Túmulo atribuído a ele", eyebrow="Mira, Turquia", size=42), T(31.5, 34.4, "Quase nada se sabe", size=44), T(35.6, 37.9, "Presente escondido", size=44), T(41.5, 44.4, "Dia de São Nicolau", eyebrow="Quadro de Jan Steen, c. 1665", size=42),
        T(46.4, 50.1, "Martinho Lutero", eyebrow="Século 16", size=48), T(52.4, 54.7, "24 de dezembro", eyebrow="Muda o dia", size=46), T(55.4, 57.5, "Novo entregador", size=46), T(72, 75.4, "Um trenó e uma rena", eyebrow="Livro infantil, 1821", size=42), T(77, 81.9, "Papai Noel na guerra", eyebrow="Harper's Weekly, 1863", size=42), T(86, 88.8, "Anúncio famoso: anos 30", position="bottom", size=38), T(89.5, 92.8, "1902", eyebrow="Revista Puck", size=56), T(99, 101.8, "Pagão demais?", eyebrow="O Puritano, estátua", size=44)]
c.sobre(58.3, 61.7, P("Carimbo", .5, .55, texto="DEMITIDO", cor="#FFF3E0", corpo=96))
c.so += [S("impacto", 3, volume=.8), S("clique", 6.1), S("clique", 7.4), S("impacto", 11, volume=.6), S("clique", 20.2), S("clique", 23.0), S("clique", 24.4), S("impacto", 38.8, volume=.6), S("carimbo", 58.4), S("vento", 64.4, durationMs=4000, volume=.7), S("impacto", 68.6, volume=.7), S("impacto", 84.7, volume=.7), S("impacto", 90, volume=.8), S("carimbo", 96.5), S("subida", 100.6, durationMs=1500), S("impacto", 102.4)]
c.salva()

# 8 ================================================================ proibido
c = Cap(8, 83.8, {}); c.layers = dict(already=4, alreadyPaid=[1, 2], pay=[dict(layer=3, atMs=k(59.1))])
c.motion("ano1647", 5.4, P("AnoGigante", ano="1647", frase="O Parlamento inglês contra o Natal", foto=c.fig("cromwell_met", .5, .3, 1.1)))
c.foto("puritanos", 11.0, "cromwell_met", (.5, .3, 1.05), (.5, .25, 1.3), look="contraste")
c.motion("procura", 16.3, P("Lupa", children=c.fig("biblia", .45, .3, 1.5), onde=caminho((0, [300, 250]), (1500, [900, 300]), (2900, [420, 480]), (4300, [820, 420]), (5400, [640, 360])), zoom=1.9, raio=150))
c.motion("sentenca", 22.6, P("Trecho", antes="Decide-se que a festa do Natal é", frase="sem nenhuma base na Bíblia", depois="e fica trocada por um dia de jejum.", marcaMs=c.r(18.5), corpo=56, largura=940), reconstruction=True)
c.foto("reu", 26.9, "tryal", (.4, .1, 1.05), (.35, .1, 1.3), look="contraste")
c.maq("ceia", 30.1, [-1.9, 1.7, 6.2], [1.0, 1.6, 5.2], [0, .85, 0],
      [modelo("furn.table", [0, .02, .1], .78), cil(.34, .04, .28, [-.3, .83, .2], "#F2EFE8"), bloco([.46, .02, .3], [.42, .82, .25], "#F2EFE8"), placa("CONTA", [.42, .86, .2], .5, .3, 60, "#8E2B2B", glow=.5), host("padrao", [-1.35, .02, -.2], (0, "parado"), (28.4, "em_panico"), scale=.76, lit=.18), host("jornalista", [1.45, .02, -.3], (0, "segurando"), scale=.76, lit=.14, flip=True), luz([0, 1.7, .8], "#FFB35C", 5)],
      rd(2.6, "#3A2A1E"), dict(ambient=.42, focus=[0, .8, 0], angle=.6), fov=31, blur=1.3)
c.globo("cantuaria", 38.3, gc((29.8, -2, 53, .7, .1), (38.6, 1.08, 51.3, .2, .4)), (-120, -10), clouds=lv((0, .2)), exposure=1.3, countries=["United Kingdom"], pins=[pin([1.08, 51.28], "Cantuária", 34, size=24)])
PORTA = lambda x: [bloco([1.0, 1.7, .5], [x, .87, -.6], "#B9A58A"), bloco([.55, 1.1, .06], [x, .57, -.33], "#5A3A24"), *[bola(.06, [x + .22 * math.sin(a), 1.35 + .2 * math.cos(a) - .45, -.27], "#2E7D3A") for a in [math.tau * i / 9 for i in range(9)]], *[bola(.035, [x + .22 * math.sin(a), .9 + .2 * math.cos(a), -.2], "#E0322B", glow=1.4) for a in (0, 2.1, 4.2)], cil(.0, .5, .75, [x, 1.95, -.6], "#7A4632")]
c.maq("azevinho", 44.1, [-2.6, 1.5, 7.0], [1.4, 1.4, 5.8], [0, .95, 0],
      [*[o for x in (-1.6, -.1, 1.4) for o in PORTA(x)], *[modelo(m, [x, .02, z], .85, r) for m, x, z, r in (("lp.blocky_a", -1.1, .7, .3), ("lp.blocky_c", -.4, .95, 0), ("lp.blocky_f", .45, .75, -.2), ("lp.blocky_b", 1.1, 1.0, -.4))], *[cil(.02, .7, .02, [x, .75, z + .15], MAD) for x, z in ((-.85, .7), (.7, .75))], *[bola(.07, [x, 1.14, z + .15], "#FFB03A", glow=2.4) for x, z in ((-.85, .7), (.7, .75))], luz([0, 1.3, 1.3], "#FF9A3C", 6, 5)],
      bx(5.6, 3.6, "#33302A"), dict(ambient=.45, key="#A8BEE8", background="#0A0F1A", focus=[0, .8, 0], angle=.65), fov=32, blur=1.3, reconstruction=True)
c.foto("carlos", 49.3, "hollar_c2", (.5, .1, 1.05), (.5, .12, 1.25), look="sepia")
c.globo("boston", 56.4, gc((49, -20, 46, 1.6, .05), (54, -66, 43, .7, .2), (56.7, -71, 42.3, .3, .4)), (-20, 5), clouds=lv((0, .2)), pins=[pin([-71.06, 42.36], "Boston", 53.8, size=24)], routes=[rota(49.8, 53.6, [-4, 50], [-35, 50], [-71, 42.4])])
c.foto("xelins", 62.0, "moeda_crom", (.5, .5, 1.1), (.5, .48, 1.6), look="vivo")
c.motion("anos", 65.2, P("LinhaDoTempo", paradas=[dict(ano=1659, emMs=100, titulo="Natal vira multa"), dict(ano=1681, emMs=1500, titulo="A lei cai")], passo=10, cor=OURO))
c.motion("internet", 71.5, P("Celular", .5, .56, altura=640, durMs=6300, children=grupo(P("Baloes", .14, .5, largura=320, corpo=26, itens=[dict(texto="Natal é festa pagã!", lado="e", emMs=600), dict(texto="Quem te disse isso?", lado="d", emMs=2000), dict(texto="A internet", lado="e", emMs=3600)]))), entra="chicote")
c.foto("cristaos", 77.1, "igreja_noite", (.5, .5, 1.2), (.5, .55, 1.5), look="escuro")
c.pag("volta", 83.8, "dedicatio", [.9, .5, 3.4], [.2, -.2, 2.3], [0, 0, 0], light="right")
c.tx = [T(6.5, 10.8, "Só o que está na Bíblia", eyebrow="Os puritanos · retrato de Cromwell", size=42), T(14.4, 16.1, "Nenhuma data", position="bottom", color="primary", size=46), T(22.8, 26.7, "Natal proibido", eyebrow="O julgamento do Velho Natal, 1687", color="primary", size=52), T(32.3, 37.9, "O povo não aceitou", eyebrow="Inglaterra, 1647", size=44), T(41.4, 43.9, "Rebelião decorada", position="top", size=42), T(45.6, 49.1, "1660: a volta do rei", eyebrow="Carlos II, gravura de 1649", size=42), T(54.4, 56.2, "1659", size=56), T(58.8, 61.8, "Multa: 5 xelins", eyebrow="Por comemorar o Natal", color="secondary", size=50),
        T(72.2, 74.4, "Quase 400 anos", size=48), T(74.7, 76.9, "Proibido por cristãos", size=44), T(79.6, 83.4, "Falta a prova", size=48)]
c.so += [S("impacto", 2.9), S("passagem", 11), S("impacto", 15.3, volume=.7), S("clique", 18.5), S("carimbo", 22.8), S("impacto", 25.7, volume=.6), S("clique", 28.5), S("impacto", 30.6, volume=.7), S("impacto", 41.4, volume=.7), S("impacto", 45.6, volume=.6), S("passagem", 49.8, durationMs=1900), S("subida", 57.2, durationMs=1700), S("impacto", 59.1), S("clique", 65.9), S("clique", 67.3), S("clique", 68.9), S("impacto", 75.7, volume=.8), S("subida", 81, durationMs=1700)]
c.efeito("cash_register", 59.2, .2); c.efeito("crowd_gasp", 30.8, .15)
c.salva()

# 9 ================================================================ o livro
c = Cap(9, 122.3, {}); c.layers = dict(already=4, alreadyPaid=[1, 2, 3])
c.foto("quirinal", 4.0, "quirinal", (.4, .5, 1.05), (.5, .5, 1.2))
c.pag("valentino", 10.7, "dedicatio", [-.3, .9, 3.6], [0, -.1, 1.9], [0, .7, 0], [0, .05, 0])
c.pag("copia", 14.6, "natales", [.7, -.9, 2.8], [-.2, .5, 2.2], [0, -.2, 0], [0, .6, 0], light="right")
c.ficha("linha1", 21.2, ["Calendário de 354", "25 de dezembro"], "Festas de dezembro", [(x, 17.8 + i * .06) for i, x in enumerate("N INVICTI")] + [("·", 19.4)] + [(x, 19.5 + i * .07) for i, x in enumerate("CM XXX")], "dezembro", size=58)
c.pag("dezembro", 26.8, "dezembro", [.8, .2, 3.4], [.1, .9, 2.4], [0, 0, 0], [0, .75, 0])
c.foto("falta", 33.0, SOL, (.55, .35, 1.1), (.5, .35, 1.4), look="escuro")
c.maq("paginas", 39.0, [-2.4, 2.2, 6.4], [.9, 2.3, 5.2], [-.3, 1.3, 0], [dict(type="book", left=c.img("dezembro"), right=c.img("natales")), host("detetive", [-1.95, .02, -.2], (0, "parado"), (33.4, "apontando"), scale=.88, lit=.14)],
      rd(2.7, "#242A33"), dict(ambient=.26, beam=.2, focus=[0, 1.2, 0], level=lv((0, .42))), u=[0, 1.35, 0], fov=30, blur=1.2)
c.ficha("linha2", 44.5, ["Lista de mártires", "25 de dezembro"], "Primeira linha", [(x, 42.2 + i * .045) for i, x in enumerate("NATUS CHRISTUS")], "natales", size=72)
c.motion("juntos", 49.8, P("FotoImpressa", .3, .47, **imp(c, "sol_face", 380, 430, "o Invicto", y=.25)), P("FotoImpressa", .7, .47, ini=c.r(45.4), **imp(c, PRES, 380, 430, "Cristo", y=.75, zoom=1.2)), fundo="escuro")
c.globo("roma336", 56.5, gc((49.5, 12, 44, 1.2, .1), (56.8, 12.5, 41.95, .22, .5)), (-150, 0), clouds=lv((0, .15)), exposure=1.2, countries=["Italy"], pins=[pin(ROMA, "Roma", 53.6, size=24)])
c.foto("quem", 60.7, "orion", (.4, .5, 1.05), (.7, .45, 1.35))
c.foto("igreja_tomou", 63.8, "sol_justica", (.5, .3, 1.0), (.5, .25, 1.12), layout="card")
c.foto("contrario", 69.0, "solis", (.5, .45, 1.1), (.5, .4, 1.6), look="contraste")
c.motion("linha", 76.4, P("LinhaDoTempo", paradas=[dict(ano=274, emMs=c.r(70.5), titulo="Templo do Sol", texto="em Roma"), dict(ano=336, emMs=c.r(73.4), titulo="A lista", texto="com as duas festas")], pxPorAno=12, passo=10, cor=OURO))
c.motion("nenhum", 81.3, P("Lupa", children=c.fig("forum_lorrain", .5, .5, 1.05), onde=caminho((0, [300, 420]), (1500, [760, 330]), (3000, [980, 450]), (4700, [560, 380])), zoom=1.7, raio=150))
c.motion("juliano", 88.0, P("FotoImpressa", .32, .48, **imp(c, "juliano", 360, 360, "Juliano, moeda de ouro")), P("BordaViva", .7, .46, ini=c.r(86), largura=440, altura=170, children=txt("30 anos depois", 50)), fundo="escuro")
c.foto("ninguem", 93.0, "sol_face", (.5, .3, 1.05), (.5, .3, 1.25), look="escuro")
c.foto("troca", 97.4, "igreja_noite", (.5, .5, 1.2), (.45, .45, 1.45), look="escuro")
c.globo("siria", 104.5, gc((97.1, 25, 40, 1.4, .1), (104.8, 40, 37.4, .4, .4)), (100, 5), clouds=lv((0, .15)), exposure=.95, pins=[pin([40.23, 37.91], "Amida", 101.8)])
c.maq("testemunha", 110.9, [-2.4, 1.6, 7.4], [1.4, 1.7, 6.4], [.1, 1.05, 0],
      [bloco([1.7, .95, .5], [-1.35, .5, -.6], MAD), host("jornalista", [-1.35, .35, -1.0], (0, "parado"), scale=.8, lit=.14), bloco([.9, .7, .12], [1.15, .37, .75], MAD), bloco([.12, .7, .8], [.72, .37, .4], MAD), bloco([.12, .7, .8], [1.58, .37, .4], MAD),
       host("padrao", [1.15, .02, .3], (0, "parado"), (108.3, "em_panico"), scale=.78, lit=.18), placa("TESTEMUNHA", [1.15, 1.95, -.4], 1.7, .42, 56, "#8E2B2B", glow=.4), modelo("lp.column", [-2.4, .02, -.9], 2.0), modelo("lp.column", [-.3, .02, -1.2], 2.0)],
      rd(2.8, "#3A2A1E"), dict(ambient=.42, focus=[0, .8, 0], angle=.6), fov=31, blur=1.4)
c.pag("veredito", 115.7, "dedicatio", [1.7, .3, 3.9], [1.1, 0, 3.5], [1.05, 0, 0], [.95, 0, 0], light="left")
c.foto("luz", 122.3, "campo_holanda", (.5, .45, 1.05), (.6, .4, 1.3))
c.tx = [T(.7, 3.8, "Presente de luxo", eyebrow="Roma, ano 354", size=46), T(7, 9, "Valentino", size=48), T(11.2, 14.4, "Cópia da cópia", eyebrow="Desenhos de 1620", size=44), T(21.8, 26.6, "O registro mais antigo", eyebrow="Festa do Invicto", size=42), T(27.2, 29.9, "Falta uma palavra", size=44), T(30.2, 32.8, "Quase certo: é o Sol", size=44), T(36.6, 38.8, "Lista de mártires", position="top", size=38), T(46.8, 49.6, "Mesmo dia, mesmo livro", color="secondary", size=42),
        T(53.4, 56.3, "Ano 336", eyebrow="As duas listas", size=52), T(57.2, 60.5, "Quem copiou quem?", size=48), T(61.4, 63.6, "O Natal veio depois?", size=44), T(65.4, 68.8, "Ou o Sol veio depois?", size=44), T(77.2, 81.1, "Nenhum texto da época", size=42), T(82, 85.8, "Imperador Juliano", eyebrow="Primeira prova segura, para Hijmans", size=40), T(93.8, 97.2, "Troca de propósito?", size=44), T(101.4, 104.3, "Século 12", eyebrow="Uma anotação", size=50), T(105.3, 108, "800 anos depois", position="top", size=44), T(112, 115.5, "Não prova", color="primary", stamp=True, position="free", x=800, y=330, size=56), T(119, 122.0, "A volta da luz", eyebrow="Solstício", size=48)]
c.sobre(90.9, 92.8, P("Carimbo", .52, .58, texto="NÃO PROVADO", corpo=84))
c.so += [S("impacto", 7.1, volume=.7), S("clique", 17.8), S("impacto", 18.3), S("clique", 19.5), S("passagem", 33), S("subida", 40.5, durationMs=1700), S("impacto", 42.3, volume=1.2), S("impacto", 45.4), S("toque", 46.8), S("toque", 48.4), S("passagem", 49.6), S("impacto", 54.4, volume=.8), S("vento", 56.6, durationMs=4000, volume=.8), S("impacto", 69.2, volume=.8), S("clique", 73.4), S("impacto", 84.6, volume=.6), S("carimbo", 91), S("passagem", 97.4), S("impacto", 101.8, volume=.7), S("clique", 108.3), S("carimbo", 112.1), S("vento", 115.8, durationMs=6400, volume=.6)]
c.salva()

# 10 =============================================================== fechamento
c = Cap(10, 62.0, {}); c.layers = dict(already=4, alreadyPaid=[1, 2, 3])
SALA = [cil(1.5, .02, 1.5, [0, .035, .4], "#8E3B3B"), modelo("furn.loungeSofa", [-1.5, .02, -.8], .9), modelo("lp.tree_pine", [1.7, .02, -.7], 2.1), bola(.09, [1.7, 2.12, -.7], "#FFD36B", glow=2.6), *[bola(.05, [1.7 + dx, y, -.7 + dz], cor, glow=1.8) for dx, y, dz, cor in [(-.2, .95, .3, "#FF5A50"), (.18, 1.05, .28, "#FFC46B"), (0, 1.4, .2, "#7FE3F2"), (-.1, 1.7, .12, "#FFC46B"), (.12, 1.6, .14, "#FF5A50"), (.25, .8, .3, "#7FE3F2")]],
        bloco([.5, .36, .45], [.95, .2, .1], "#B23A3A"), bloco([.08, .38, .47], [.95, .2, .1], OURO), bloco([.38, .28, .36], [1.35, .16, .55], "#2F7FB5"), modelo("furn.tableCoffee", [-1.05, .02, .45], .42), modelo("lp.cake", [-1.25, .44, .45], .3), modelo("lp.watermelon", [-.75, .44, .5], .16), luz([1.5, 1.4, .4], "#FFB35C", 5)]
c.maq("sala", 6.1, [-2.8, 1.7, 6.8], [-.2, 1.5, 5.4], [.2, .8, 0], [*SALA, host("padrao", [.0, .02, .1], (0, "parado"), (2.4, "apontando"), scale=.72, lit=.18)], bx(5.8, 3.6, "#4A3A2A"), dict(ambient=.5, key="#FFC98A", focus=[0, .6, 0], angle=.62), fov=32, blur=1.4)
c.foto("sol", 9.4, "gema", (.49, .47, 1.5), (.49, .46, 2.1), look="vivo")
c.foto("arvore", 11.3, "windsor", (.5, .4, 1.2), (.5, .4, 1.4))
c.foto("velhinho", 13.2, "anna", (.55, .22, 1.2), (.55, .2, 1.4))
c.foto("presepio", 22.6, "giotto", (.75, .97, 1.3), (.5, .9, 1.05))
c.globo("ironia", 31.8, gc((22.3, 14, 44, 1.6, .05), (26.5, 5, 30, 1.9, .05), (32, -50, -17, 1.1, .1)), [(150, -23.4, 22.3), (150, -23.4, 26.5), (300, -23.4, 30)], clouds=lv((0, .25)), exposure=1.25, countries=["Brazil"])
c.foto("paga", 34.4, PRES, (.5, .5, 1.05), (.5, .6, 1.2))
c.motion("resposta", 41.6, P("Etapas", y=.5, s=1.05, titulo="O NATAL É PAGÃO?", passos=[dict(rotulo="dia: do Sol", emMs=c.r(34.8), conteudo=mini(c, "sol_face", .5, .3)), dict(rotulo="costumes: sim", emMs=c.r(36.6), conteudo=mini(c, "preparo", .5, .5, 1.4)), dict(rotulo="história: não", emMs=c.r(39.4), conteudo=mini(c, "natividade_bart", .45, .85, 1.5))]))
c.pag("livro_fim", 45.6, "dedicatio", [-.5, -1.0, 3.0], [0, .1, 3.7], [0, 0, 0])
c.motion("e_voce", 51.8, P("AntesDepois", camadas=[dict(conteudo=c.fig("sol_capa", .5, .28), rotulo="SOL"), dict(conteudo=c.fig(PRES, .5, .62, 1.25), rotulo="NATAL")], cortes=[caminho((0, .5), (1600, .2), (3400, .24), (4700, .8), (6000, .5))]))
c.foto("fim", 62.0, "aurora_mar", (.5, .35, 1.05), (.5, .3, 1.25))
c.tx = [T(3.4, 5.9, "Presente e mesa: Roma", position="top", size=40), T(6.6, 9.2, "O dia 25: o Sol", size=46), T(9.7, 11.1, "O norte", size=46), T(11.6, 13, "Um bispo", size=46), T(14.8, 18.3, "1223", eyebrow="Francisco de Assis, em Greccio", size=54), T(18.6, 22.3, "Presépio com gente de verdade", size=42), T(24.8, 28.4, "Noite mais longa", size=46), T(29.2, 31.6, "Quase o dia mais longo", eyebrow="Brasil", size=42), T(32.2, 34.2, "Festa pagã?", size=50), T(43.1, 45.4, "As duas festas", color="secondary", size=46), T(54.4, 57.2, "1º de janeiro?", eyebrow="A próxima briga", size=48)]
c.so += [S("toque", 3.6), S("toque", 6.6), S("toque", 9.7), S("toque", 11.6), S("impacto", 14.8, volume=.6), S("passagem", 26.6, durationMs=1900), S("clique", 34.8), S("clique", 36.6), S("clique", 39.4), S("subida", 42, durationMs=1700), S("impacto", 44), S("impacto", 50.6, volume=.5), S("vento", 51.9, durationMs=9000, volume=.6)]
c.salva()
print("10 storyboards")
