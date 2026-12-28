#!/usr/bin/env python3
"""Monta os storyboards de misterios-do-egito-c01..c11 (python3 episodes/misterios-do-egito/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
NIN = "Representação simplificada"
def camada(t, c0): return txt(t, 34)

# 1 ================================================================ gancho
c = Cap(1, 59.4, dict(lightAt=[14800, 17700, 21500, 24700]))
c.maq("vazio", 6.3, [-2.6, 1.9, 8.2], [.2, 1.35, 5.2], [0, 1.2, 0], [*piramide(), *camaras(), *vazio(fromMs=k(1.1))], BASE, SOL, u=[.15, 1.05, 0], **F31)
c.maq("predio", 10.3, [-1.8, 1.6, 6.2], [.3, 1.4, 5.4], [0, 1.0, 0], [*predio(-.2, .05, .5, 1.05, untilMs=k(8.0)), *predio(0, 1.0, .35, 1.05, True, fromMs=k(8.0)), *piramide(16, z=-.2, cor="#B08A58", cor2="#9C7844"), *povo(1, 5, .3, 1.2, .3, ("#D3342B", "#4C8FD6", "#F3EEE2"), x0=.9, e=.45)], BASE, SOL, **F31)
c.foto("ninguem", 14.5, "galeria1", (.5, .5, 1.05), (.5, .45, 1.45), look="vivo")
c.maq("q_como", 17.3, [2.2, 1.5, 6.6], [.6, 1.3, 5.8], [0, 1.1, 0], [*piramide(cor="#8A6A40", cor2="#75572F"), *chuva(14.5, 17.4, (-1.8, -1.2, -.6, 0, .6, 1.2, 1.8), 3.4, .2, .06, z=.35)], BASE, dict(ESP, focus=[0, .9, 0]), **F31)
c.foto("q_rainha", 21.2, "nef1", (.5, .5, 1.0), (.5, .56, 1.15), look="vivo")
c.maq("q_mar", 24.4, [-2.4, 1.5, 5.8], [.3, 1.2, 4.9], [0, .8, 0], [*mar(), *anda(sub(-2.4, 1.6, .5), (21.2, 0, 0, 0), (24.6, 1.9, -.2, 0))], None, MAR, reconstruction=True, **F31)
c.maq("promessa", 29.9, [2.0, 2.1, 4.8], [.3, 1.75, 3.9], [0, .35, 0], [*mesa(0, 0, 3.4, 1.8, .3, "#5A3B28"), *lata(-.1, .33, 0, 1.05), luz([0, 2.1, 1.0], "#FFD9A8", 8, 4)], bx(5, 3), QUENTE, reconstruction=True, **F31)
c.maq("perdida", 33.7, [-1.8, 1.7, 5.4], [.1, 1.5, 4.3], [0, 1.3, -1], [*prateleira(), *lata(.0, 1.36, -.62, .42), luz([0, 2.1, .4], "#FFD9A8", 7, 3)], bx(5.4, 3), QUENTE, **F31)
c.foto("porta", 37.3, "entrada2", (.45, .6, 1.05), (.5, .5, 1.35), look="vivo")
c.maq("ilha", 43.8, [2.4, 1.6, 6.4], [.2, 1.2, 4.3], [.1, 1.0, 0], [*piramide(), *camaras(), *vazio()], BASE, SOL, **F31)
c.maq("furadeira", 46.9, [-1.9, 1.5, 5.0], [-.2, 1.35, 4.2], [.1, .95, 0], [*parede(False), host("explorador", [1.0, .02, .75], (0, "parado"), (45.0, "em_panico"), scale=.95, lit=.15, rotationY=-.5, flip=True), bloco([.24, .24, .5], [-.55, .95, .32], "#D3342B"), bloco([.14, .36, .16], [-.55, .72, .46], PRETO), bloco([.05, .05, .3], [-.55, .95, -.02], "#E8ECF2"), *[bola(.03, [-.55 + .16 * math.cos(i), .95 + .16 * math.sin(i), -.1], "#E8D2A0") for i in range(7)], luz([0, 2.2, 1.4], "#FFD9A8", 7, 5)], bx(5.4, 3), QUENTE, **F31)
c.motion("tres", 54.8, P("Etapas", .5, .5, 1.05, titulo="3 LUGARES FECHADOS", passos=[dict(rotulo="a pirâmide", conteudo=txt("CERTEZA", 30), emMs=c.r(48.0)), dict(rotulo="uma parede", conteudo=txt("APOSTA", 30), emMs=c.r(50.5)), dict(rotulo="o fundo do mar", conteudo=txt("APOSTA", 30), emMs=c.r(51.2))], cor=OURO))
c.foto("semdono", 59.4, "rei3", (.5, .55, 1.0), (.5, .72, 1.4), look="vivo")
c.tx = [T(3.5, 6.1, "30 metros vazios", size=54, color="secondary"), T(8.1, 10.2, "10 andares, deitado", size=46), T(12.8, 14.4, "Ninguém entrou", size=50), T(14.8, 17.1, "Como sabem?", size=50), T(17.7, 21.0, "Que rainha?", size=50), T(21.5, 24.2, "O que ela procurava?", size=44), T(25.6, 29.7, "Mais velha que o dono", eyebrow="Peça da pirâmide", size=46, color="secondary"), T(30.2, 33.5, "70 anos perdida", size=48), T(35.9, 37.1, "Sem porta", size=54), T(41.0, 43.6, "Só furando", size=50), T(57.9, 59.2, "Cadê o dono?", size=50)]
c.so += [S("subida", .1, durationMs=1000), S("impacto", 1.1), S("impacto", 8.0), S("toque", 14.8), S("toque", 17.7), S("toque", 21.5), S("subida", 24.4, durationMs=1200), S("impacto", 25.6), S("impacto", 35.9, volume=.6), S("motor", 43.9, durationMs=1100, volume=.6), S("clique", 50.5), S("clique", 51.2), S("clique", 48.0), S("impacto", 53.4, volume=.7)]
c.salva()

# 2 ================================================================ o dono sumiu
c = Cap(2, 76.5, dict(already=4))
c.globo("gize", 5.5, gc((0, 20, 24, .9, .1), (5.6, 31.1, 29.6, .3, .2)), (20, 15), clouds=lv((0, .1)), exposure=1.15, pins=[pin([31.13, 29.98], "Gizé, Egito", 1.4)])
c.foto("blocos", 9.6, "entrada1", (.35, .6, 1.4), (.6, .5, 1.1), look="vivo")
c.motion("recorde", 14.9, P("Contador", .5, .48, 1.35, valor=3700, rotulo="anos no topo do mundo", durMs=3000), fundo="escuro")
c.foto("longe", 18.3, "estatueta2", (.5, .16, 1.0), (.5, .14, 1.15), look="vivo")
c.foto("marfim", 22.9, "estatueta", (.5, .22, 1.0), (.5, .16, 1.2), look="vivo")
c.maq("bolso", 27.2, [-2.6, 1.5, 6.6], [-.2, 1.3, 5.2], [.2, 1.0, 0], [*piramide(16, False, .82, -.9, -1.6), host("explorador", [1.35, .02, .7], (0, "parado"), (24.7, "apontando"), scale=.95, lit=.15, rotationY=-.5, flip=True), cil(.16, .55, .2, [.35, .3, .9], "#5A3B28"), *anda([bloco([.07, .12, .07], [.35, .64, .9], "#F3E6C8", glow=.5), bola(.045, [.35, .74, .9], "#F3E6C8", glow=.5), cil(.02, .07, .035, [.35, .8, .9], "#F3E6C8", glow=.5)], (22.9, 0, .6, 0), (24.6, 0, 0, 0))], BASE, SOL, **F31)
c.maq("camaras", 38.1, [-2.0, 1.5, 6.9], [.3, 1.0, 4.6], [0, 1.1, 0], [*piramide(), bloco([4.6, .6, .5], [0, -.28, -.27], "#6E5434"), *camaras(), vao(8, -4, 14, 5, "#FFB35C", .05, glow=1.6, fromMs=k(30.8), untilMs=k(33.9)), vao(-2, 23.5, 8, 7, "#FFB35C", .05, glow=1.6, fromMs=k(34.0), untilMs=k(35.4)), vao(-16, 45.5, 11, 7, "#FFB35C", .05, glow=1.8, fromMs=k(35.5))], BASE, SOL, u=[-.05, .85, 0], **F31)
c.foto("caixao", 44.3, "rei3", (.5, .6, 1.05), (.5, .75, 1.5), look="vivo")
c.motion("ladroes", 49.4, P("Lanterna", children=c.fig("desc", .5, .5, 1.05), onde=caminho([0, [350, 300]], [1500, [520, 480]], [3200, [820, 470]], [5000, [700, 380]]), raio=270))
c.foto("recado", 55.2, "vyse", (.45, .4, 1.1), (.5, .45, 1.4))
c.foto("pichacao", 57.8, "grafite", (.5, .5, 1.0), (.5, .5, 1.2), look="vivo")
c.motion("time", 62.8, P("Trecho", .5, .5, 1.1, antes="Nome da equipe, em tinta vermelha:", frase="A coroa branca de Quéops é poderosa", depois="", marcaMs=1500), reconstruction=True)
c.maq("torcida", 67.6, [-2.4, 1.6, 6.2], [.2, 1.4, 5.0], [0, .8, 0], [*piramide(14, False, .7, 0, -2.6), *povo(3, 9, .46, .3, .5, ("#F3EEE2", "#D3342B", "#F3EEE2", "#E9B949"), e=1.0), placa("VAI, QUÉOPS!", [0, 1.45, .2], 2.6, .5, 130, "#B8322B", glow=.55), *[cil(.03, 1.3, .03, [d, .7, .15], MAD) for d in (-1.25, 1.25)], luz([0, 2.3, 1.6], "#FFD9A8", 7, 6)], BASE, SOL, **F31)
c.foto("medida", 73.8, "galeria4", (.5, .5, 1.05), (.5, .45, 1.35), look="vivo")
c.maq("palmo", 76.5, [-1.2, 1.3, 4.2], [.1, 1.05, 2.6], [.1, .95, -.2], [*parede(), placa("20 cm", [.1, 1.32, -.1], .5, .18, 100, "#B8322B", glow=.55), luz([.6, 1.6, 1.2], "#FFD9A8", 6, 4)], bx(5.4, 3), QUENTE, **F31)
c.tx = [T(.4, 5.2, "Quéops", eyebrow="Faraó, c. 2600 a.C.", size=60), T(6.6, 9.4, "2,3 milhões de blocos", size=48), T(18.6, 22.7, "7 centímetros", eyebrow="A única imagem inteira", size=52), T(24.0, 27.0, "Cabe num bolso", size=48), T(28.6, 33.8, "3 câmaras conhecidas", size=46), T(35.7, 38.0, "Câmara do rei", size=48), T(43.0, 44.2, "Vazio", size=60, color="secondary"), T(47.0, 49.2, "Ladrões", size=54), T(50.4, 55.0, "Recado dos pedreiros", size=46), T(55.5, 57.6, "O nome dele: Khufu", size=46), T(67.9, 73.6, "Sem segredos?", size=50)]
c.so += [S("passagem", .4), S("impacto", 9.7, volume=.5), S("subida", 10.6, durationMs=2200), S("toque", 18.6), S("toque", 24.6), S("clique", 30.8), S("clique", 34.0), S("impacto", 35.5, volume=.6), S("impacto", 43.0), S("toque", 55.5), S("impacto", 62.9, volume=.6), S("impacto", 75.0, volume=.7)]
c.salva()

# 3 ================================================================ a portinha
c = Cap(3, 70.4, dict(already=4))
c.foto("rainha", 4.0, "rainha1", (.5, .5, 1.0), (.5, .6, 1.25), look="vivo")
c.maq("gato", 11.2, [2.2, 1.5, 5.2], [.3, 1.05, 3.7], [.1, .85, -.1], [*parede(), *anda(gato(-1.4, .03, .7, 1.25), (4.0, -1.2, 0, 0), (7.2, 0, 0, 0), (8.6, 0, 0, 0), (9.3, .35, 0, -.1)), placa("20 cm", [.1, 1.32, -.1], .5, .18, 100, "#B8322B", glow=.55), luz([.4, 2.0, 1.4], "#FFD9A8", 7, 4)], bx(5.4, 3), QUENTE, **F31)
c.foto("desenho", 15.0, "corte2", (.5, .5, 1.05), (.45, .45, 1.3))
c.maq("sobem", 19.3, [-1.6, 1.5, 6.4], [.1, 1.1, 4.4], [0, 1.0, 0], [*piramide(), *camaras("rainha"), *[dict(i, fromMs=k(15.1 + j * .16)) for s in (-1, 1) for j, i in enumerate(rampa(-2 + s * 5, 26, -2 + s * 36, 62, 2.4, "#FFD23F", 18, .05, glow=1.8))]], BASE, SOL, **F31)
c.motion("ano93", 23.2, P("AnoGigante", ano="1993", frase="Um robô sobe o duto", foto=c.fig("gp2", .5, .6, 1.05)))
c.maq("robo", 28.8, [-2.3, 1.4, 4.9], [.1, 1.05, 3.6], [0, .75, 0], [*mesa(0, 0, 3.4, 1.7, .4, "#5A3B28"), *robo(0, .43, 0, 1.35), *pessoa(-1.9, -.9, "#4C8FD6", 1, 2.0), luz([0, 2.0, 1.4], "#E8F0FF", 8, 4)], bx(5.4, 3.2), FRIO, reconstruction=True, **F31)
c.maq("sobe", 32.9, [-2.6, 1.2, 5.4], [-.3, 1.0, 4.4], [0, .7, 0], [*duto(), *anda(robo(-2.0, .16, 0, 1.0), (28.8, 0, 0, 0), (31.6, 2.55, 0, 0)), *portinha(1.75), lz(0, .9, .8, .5, 4, 2.4, "#CFEFFF")], None, DENTRO, reconstruction=True, **F31)
c.maq("macaneta", 39.9, [-.9, .95, 3.6], [.35, .82, 2.3], [1.5, .72, .2], [*duto(), *portinha(1.75), *robo(-.3, .16, -.25, .9), lz(0, .9, .9, .7, 5, 2.4, "#FFE2B0")], None, DENTRO, reconstruction=True, **F31)
c.foto("noveanos", 42.0, "aereo1", (.4, .5, 1.05), (.6, .5, 1.2))
c.maq("fura", 47.5, [-1.6, 1.15, 4.4], [.5, .85, 3.0], [1.0, .65, 0], [*duto(), *anda([*robo(.1, .16, .1, .95), bloco([.55, .035, .035], [.8, .45, .26], "#E8ECF2")], (42.0, -1.2, 0, 0), (43.2, 0, 0, 0), (44.4, .28, 0, 0), (46.4, .5, 0, 0)), *portinha(1.75, furo=44.3), *[bola(.02, [1.55 - .04 * i, .45 + .05 * (i % 4), .3 + .05 * (i % 3)], "#E8D2A0", fromMs=k(43.4 + i * .06), untilMs=k(44.6 + i * .05), moves=mv((43.4 + i * .06, 1.55, .45, .3), (44.6 + i * .05, 1.2 - .06 * i, .18, .35))) for i in range(10)], lz(0, .9, .9, .7, 5, 2.4, "#CFEFFF")], None, DENTRO, reconstruction=True, **F31)
c.maq("outra", 50.3, [1.0, .85, 3.2], [1.5, .8, 2.7], [1.9, .72, 0], [*duto(6.4), *portinha(1.15), *portinha(2.35, cor="#CDB07C"), lz(0, 1.75, .9, .4, 7, 1.8, "#FFE2B0")], None, DENTRO, reconstruction=True, **F31)
c.maq("tinta", 59.0, [.2, 1.3, 4.0], [1.35, 1.05, 2.8], [1.75, .5, 0], [*duto(6.4), *portinha(1.15), *portinha(2.35, cor="#CDB07C"), *[bola(.035, [round(.1 + i * .075, 3), .45 + .04 * math.sin(i * .5), .28], "#2A2E38", fromMs=k(51.0 + i * .06)) for i in range(16)], *[bola(.035, [round(1.3 + .33 * math.sin(i * .28), 3), .45 + .02 * i, .28 - .012 * i], "#2A2E38", fromMs=k(52.4 + i * .1)) for i in range(9)], bola(.05, [1.55, .66, .2], "#8FE3FF", glow=3, fromMs=k(53.5)), *[bloco(s, p, "#D3342B", glow=1.0, fromMs=k(55.8 + j * .25)) for j, (s, p) in enumerate((([.05, .012, .5], [1.55, .17, .2]), ([.28, .012, .05], [1.72, .17, .05]), ([.05, .012, .32], [1.95, .17, .28]), ([.2, .012, .05], [2.02, .17, .5])))], lz(0, 1.75, .9, .5, 7, 2.0, "#FFE2B0")], None, DENTRO, reconstruction=True, **F31)
c.motion("fechada", 62.7, P("Rolagem", .5, .48, 1.5, valores=["1993", "2002", "2011", "HOJE"], em=[50, 550, 1050, 1650], rotulo="a segunda porta continua fechada", tamanho=170, cor="#FF5A50"))
c.foto("esconde", 66.8, "giza1", (.4, .5, 1.05), (.5, .5, 1.25), look="vivo")
c.foto("atraves", 70.4, "gp1", (.5, .5, 1.05), (.5, .5, 1.5), look="vivo")
c.tx = [T(.4, 3.8, "Câmara da rainha", eyebrow="No meio da pirâmide", size=48), T(8.6, 11.0, "Nem gato passa", size=48), T(12.9, 14.8, "Para que serve?", size=48), T(17.5, 19.1, "Até onde vão?", size=48), T(23.4, 26.9, "Rudolf Gantenbrink", eyebrow="Engenheiro", size=48), T(27.3, 28.7, "E manda subir", size=48), T(31.7, 32.8, "Parou", size=56, color="secondary"), T(35.9, 39.7, "2 peças de cobre", size=48), T(40.2, 41.8, "9 anos depois", size=48), T(42.1, 44.5, "2002", eyebrow="Outro robô", size=60), T(49.0, 50.2, "Outra porta!", size=54, color="secondary"), T(50.5, 53.6, "2011", eyebrow="Câmera flexível", size=60), T(55.8, 58.8, "Tinta vermelha", size=48), T(68.5, 70.1, "Olhar através", size=48)]
c.so += [S("toque", 8.6), S("toque", 15.1), S("motor", 28.8, durationMs=2800, volume=.7), S("impacto", 31.7, volume=.7), S("motor", 42.8, durationMs=1700), S("impacto", 49.0), S("clique", 53.5), S("impacto", 55.8, volume=.5), S("clique", 59.6), S("clique", 60.1), S("impacto", 60.7, volume=.7)]
c.salva()

# 4 ================================================================ chuva do espaço
c = Cap(4, 76.4, dict(already=4)); pay(c, (1, 48.7))
c.maq("chove", 9.4, [-2.4, 1.6, 6.2], [.2, 1.4, 5.0], [0, 1.1, 0], [*mesa(.5, .2, 1.0, .6, .6), *pessoa(-.4, .2, "#4C8FD6", 1, 2.1), *chuva(.2, 9.6, (-2, -1.4, -.8, -.4, 0, .6, 1.2, 1.9), 3.5, .1, .09, z=.2)], bx(5.4, 3.2), dict(ESP, focus=[0, .9, 0]), **F31)
c.maq("teto", 13.3, [2.2, 1.6, 6.2], [.2, 1.4, 5.2], [0, 1.0, 0], [bloco([3.0, .1, 1.6], [0, 1.95, 0], "#A34A32", glow=.15), *[bloco([.1, 1.9, .1], [d, .97, -.7], "#E9E2D3") for d in (-1.4, 1.4)], bloco([3.0, 1.9, .06], [0, .97, -.8], "#D9CDB4"), bloco([1.5, .3, .7], [-.4, .2, 0], "#4C5B78"), *pessoa(.8, .2, "#D3342B", 0, 1.9), *chuva(9.4, 13.5, (-1.2, -.6, 0, .5, .8, 1.2), 3.5, .1, .08, z=.35)], bx(5.4, 3.2), dict(FRIO, focus=[0, .9, 0]), **F31)
c.maq("segura", 22.3, [-2.2, 1.6, 7.0], [.2, 1.3, 6.2], [0, 1.2, 0], [*piramide(cor="#A98250", cor2="#94703F"), *chuva(13.3, 22.6, (-1.7, -1.0, -.4, .3, .9, 1.6), 3.7, 2.2, .1, z=.3), *[gota(x, 1.0, .1, round(13.8 + i * .42, 2), .35) for i, x in enumerate((-2.4, 2.5, -2.2, 2.3, 2.6, -2.6) * 3)], gota(-.3, .7, .1, 17.0, .35), gota(.5, .7, .1, 20.8, .35)], BASE, dict(ESP, focus=[0, 1.0, 0]), **F31)
c.maq("goteira", 29.7, [2.4, 1.6, 5.8], [.2, 1.25, 4.6], [0, .95, 0], [bloco([4.4, .1, 2.0], [0, 2.1, -.2], "#A34A32"), bloco([4.4, 2.1, .06], [0, 1.05, -1.1], "#D9CDB4"), cil(.3, .36, .22, [-.3, .2, .4], "#4C8FD6"), *[gota(-.3, 2.0, .35, round(22.4 + i * .5, 2), .4, .05) for i in range(14)], gota(-1.4, 2.0, .05, 23.4, .4, .03), gota(1.0, 2.0, .05, 26.4, .4, .03), host("explorador", [1.25, .02, .35], (0, "parado"), (27.3, "apontando"), scale=1.0, lit=.15, rotationY=-.6, flip=True), luz([0, 1.9, 1.5], "#FFD9A8", 7, 5)], bx(5.4, 3.2), QUENTE, **F31)
c.foto("equipe", 31.5, "gp2", (.5, .5, 1.05), (.5, .5, 1.15), look="vivo")
c.foto("detectores", 36.8, "detec", (.5, .88, 2.1), (.54, .88, 2.6))
c.motion("meses", 40.3, P("Ampulheta", .5, .5, 1.3, durMs=3300, cor=OURO))
c.motion("ano17", 43.1, P("AnoGigante", ano="2017", frase="Sai o resultado", foto=c.fig("galeria1", .5, .45, 1.1)))
c.foto("galeria", 48.5, "galeria3", (.5, .5, 1.05), (.5, .4, 1.3), look="vivo")
c.maq("achado", 55.7, [-2.0, 1.6, 6.4], [.3, 1.25, 4.1], [.1, 1.0, 0], [*piramide(), *camaras(), *rampa(30, 24, -10, 45, 9, "#FFD23F", 16, .045, glow=1.0), *vazio(fromMs=k(48.6))], BASE, SOL, **F31)
c.maq("tres", 62.9, [2.4, 1.7, 6.8], [.1, 1.4, 5.8], [0, 1.1, 0], [*piramide(), *camaras(), *vazio(), *tresraios(56.2)], BASE, dict(SOL, ambient=.6), **F31)
c.foto("chuvaentrou", 68.8, "galeria4", (.5, .55, 1.3), (.5, .4, 1.05), look="vivo")
c.foto("hawass", 76.4, "hawass2", (.5, .3, 1.0), (.5, .28, 1.2), look="vivo")
c.tx = [T(3.9, 9.2, "Múons", eyebrow="Partículas do espaço", size=58), T(12.1, 13.2, "E seguem", size=46), T(18.4, 22.0, "Mais pedra, menos múon", size=44), T(27.5, 29.6, "Onde pinga mais?", size=46), T(32.0, 36.5, "Egito, França, Japão", eyebrow="ScanPyramids", size=46), T(37.5, 40.1, "Meses de espera", size=48), T(43.4, 48.3, "A Grande Galeria", size=48), T(48.8, 50.3, "Um vazio", size=58, color="secondary"), T(50.6, 55.5, "Pelo menos 30 m", size=50), T(59.7, 62.7, "O mesmo buraco", size=48), T(74.8, 76.2, "“Não acharam nada”", eyebrow="Zahi Hawass", size=46)]
c.so += [S("vento", .2, durationMs=4000, volume=.4), *[S("clique", round(22.9 + i * .5, 1), volume=.5) for i in range(13)], S("subida", 46.8, durationMs=1700), S("impacto", 48.7), S("toque", 56.2), S("toque", 56.75), S("toque", 57.3), S("impacto", 59.7, volume=.7), S("impacto", 74.8, volume=.7)]
c.salva()

# 5 ================================================================ para que serve um vazio
c = Cap(5, 69.0, dict(already=4, alreadyPaid=[1]))
c.foto("zahi", 6.1, "hawass", (.5, .4, 1.0), (.5, .35, 1.2), look="vivo")
c.maq("obra", 10.5, [-2.4, 1.7, 6.0], [.1, 1.4, 4.9], [0, .8, 0], [bloco([5.0, .5, 1.6], [0, .27, -.4], PED2), *[bloco([.7, .42, .8], [-1.9 + i * .74, .73, -.6], PED if i % 2 else PED2) for i in range(6)], *[bloco([.7, .42, .8], [-1.9 + i * .74, 1.55, -.6], PED if i % 2 else PED2) for i in range(6)], bloco([.5, .42, .8], [-2.1, 1.14, -.6], PED2), bloco([.5, .42, .8], [2.1, 1.14, -.6], PED2), bloco([3.6, .34, .1], [0, 1.14, -.95], "#1A120C"), *[p for i in range(4) for p in pessoa(-1.2 + i * .8, .15, "#F3EEE2", i, .8, .52)], luz([0, 2.0, 1.4], "#FFD9A8", 7, 5)], BASE, SOL, reconstruction=True, **F31)
c.foto("galdisc", 14.2, "galeria1", (.5, .45, 1.35), (.5, .5, 1.08), look="vivo")
c.foto("alivio", 22.2, "rei2", (.5, .7, 1.1), (.5, .3, 1.1))
c.motion("balanca", 30.6, P("Balanca", .5, .5, 1.25, esquerda=txt("SOBRA", 40), direita=txt("SALA", 40), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(25.2), peso=.6), dict(atMs=c.r(27.0), peso=-.5), dict(atMs=c.r(29.0), peso=0)], cor=OURO))
c.foto("chevron", 36.4, "quefren2", (.5, .55, 1.0), (.5, .5, 1.3), look="vivo")
c.maq("endoscopio", 43.8, [-2.2, 1.5, 5.2], [.0, 1.2, 3.9], [.1, 1.0, 0], [*parede(False), bloco([1.6, .2, .3], [-.42, 1.5, -.05], "#C79C5E", rotationY=0), bloco([.06, .5, .06], [.1, .98, -.12], "#0A0806"), *[bola(.03, [round(-1.6 + i * .085, 3), .55 + .42 * (i / 20) ** 2, round(.9 - i * .05, 3)], PRETO, fromMs=k(40.8 + i * .06)) for i in range(20)], bola(.05, [.1, .99, -.06], "#8FE3FF", glow=4, fromMs=k(42.1)), *pessoa(1.75, .5, "#F2C230", 1, 1.7), luz([.4, 2.1, 1.4], "#FFD9A8", 7, 4)], bx(5.4, 3), SOL, reconstruction=True, **F31)
c.maq("corredor", 52.2, [.0, .85, 4.6], [0, .85, 2.2], [0, .85, -3], [bloco([2.2, .1, 7], [0, .05, -1.5], "#8E6A40"), *[bloco([.1, .9, 7], [d, .5, -1.5], "#A98250") for d in (-1.1, 1.1)], *[bloco([.26, .16, 7], [s * (1.0 - i * .24), 1.0 + i * .15, -1.5], "#C49B63" if i % 2 else "#B98D50") for i in range(5) for s in (-1, 1)], bloco([2.2, 1.9, .1], [0, .9, -5], "#5E4426"), lz(0, 0, .8, 1.6, 6, 5, "#CFEFFF")], None, DENTRO, reconstruction=True, **F31)
c.maq("exato", 56.5, [2.2, 1.4, 6.4], [1.4, .7, 3.6], [.4, 1.0, 0], [*piramide(), *camaras(), *vazio(), *corredor(), lz(0, *pm(94, 21.5), .5, 5, 2, "#5BE0C0")], BASE, SOL, u=[1.45, .45, 0], **F31)
c.foto("mudou", 61.6, "hawass2", (.5, .28, 1.2), (.5, .3, 1.0), look="vivo")
c.foto("funciona", 64.3, "gp1", (.5, .5, 1.05), (.5, .5, 1.2), look="vivo")
c.motion("net", 69.0, P("Celular", .5, .5, .92, children=c.fig("quefren", .62, .5, 1.1), altura=640))
c.tx = [T(.4, 5.9, "Zahi Hawass", eyebrow="Arqueólogo", size=54), T(6.4, 10.3, "Sobra de obra?", size=50), T(10.8, 14.0, "Equipe discorda", size=48), T(16.0, 22.0, "5 vãos de alívio", eyebrow="Acima da câmara do rei", size=48), T(30.9, 36.2, "Outro vazio", eyebrow="Perto da entrada", size=50), T(39.7, 43.6, "2023", eyebrow="Câmera fininha", size=60), T(44.0, 47.0, "9 metros", eyebrow="Corredor de verdade", size=56), T(47.3, 52.0, "Fechado há 4.500 anos", size=46), T(52.4, 56.3, "No lugar previsto", size=46), T(59.2, 61.4, "“Grande descoberta”", size=46, color="primary"), T(62.5, 64.2, "O método funciona", size=48)]
c.so += [S("toque", 6.4), S("toque", 25.2), S("toque", 27.0), S("impacto", 30.9, volume=.6), S("clique", 42.1), S("impacto", 44.0), S("vento", 46.0, durationMs=5500, volume=.4), S("toque", 59.2), S("clique", 65.2)]
c.salva()

# 6 ================================================================ a cidade que não estava lá
def imaginada(a=None):
    q = dict(fromMs=k(a)) if a is not None else {}
    return [*piramide(12, False, .5, 0, -.3), *[dict(i, position=[i["position"][0], i["position"][1] - .0, i["position"][2]]) for i in piramide(10, False, .3, -1.7, -.5) + piramide(8, False, .22, 1.6, -.4)]], [cil(.1, 1.7, .1, [x, -.98, z], "#8E5BD6", glow=1.1, **q) for x in (-.66, -.22, .22, .66) for z in (-.35, .15)] + [bloco([.7, .5, .6], [x, -2.05, -.1], "#8E5BD6", glow=1.1, **q) for x in (-.5, .5)]
c = Cap(6, 78.0, dict(already=4, alreadyPaid=[1]))
c.motion("celular", 4.0, P("Celular", .5, .56, altura=640, children=c.fig("quefren", .62, .5, 1.1)))
A, B = imaginada(4.2)
c.maq("cidade", 11.3, [-2.4, .9, 7.6], [.3, .2, 6.4], [0, -.4, 0], [*A, *B, bloco([6.2, .12, 2.6], [0, -.06, -.2], "#8E6F45")], None, dict(ESP, focus=[0, -.2, 0]), reconstruction=True, **F31)
c.foto("lindo", 14.9, "gp4", (.6, .45, 1.05), (.45, .5, 1.25), look="vivo")
c.maq("radar", 24.9, [2.2, 1.7, 6.8], [.2, 1.4, 5.9], [0, 1.1, 0], [*estrelas(14, 60), *piramide(18, False, .62, 0, -.3), bloco([6.4, .5, 2.4], [0, -.2, -.2], "#8E6F45"), *anda([bloco([.3, .22, .22], [0, 2.3, .3], "#D9DCE2"), *[bloco([.5, .03, .22], [d, 2.3, .3], "#3B6FB5") for d in (-.42, .42)]], (14.9, -1.0, 0, 0), (24.9, .8, 0, 0)), *[bola(.035, [0, 2.2, .5], "#FF8A5A", glow=3, fromMs=k(t), untilMs=k(t + 1.6), moves=mv((t, -.6 + (t - 15) * .16, 2.2, .5), (t + .8, x, .1, .9), (t + 1.6, x + .5, 2.2, .9))) for i, (t, x) in enumerate((15.3 + j * .45, -1.6 + (j % 7) * .52) for j in range(18))]], None, dict(ESP, focus=[0, 1.0, 0]), reconstruction=True, **F31)
c.maq("envelope", 29.8, [-2.2, 2.0, 6.4], [.2, 1.6, 5.4], [0, 1.0, 0], [bloco([6.2, .1, 3.0], [0, .02, -.2], "#5E7A4A"), bloco([.42, .02, .28], [.6, .09, .8], "#F6F0DF", glow=.5), bola(.04, [.6, .11, .8], "#D3342B", glow=.6), *anda([cil(.18, .4, .18, [-.62, 1.75, .1], "#E9ECF2"), bloco([1.5, .3, .3], [0, 1.75, .1], "#E9ECF2"), bloco([.3, .04, 1.7], [.05, 1.72, .1], "#B9BFCA"), bloco([.2, .4, .05], [-.68, 2.02, .1], "#D3342B"), *[bola(.035, [-.4 + i * .2, 1.80, .26], "#BDE9FF", glow=1.4) for i in range(5)]], (24.9, -1.6, 0, 0), (29.8, 1.0, 0, 0))], None, dict(FRIO, focus=[0, 1.0, 0]), **F31)
c.motion("anulado", 39.0, P("Dossie", .5, .5, 1.05, codigo="REMOTE SENSING · 2022", linhas=[dict(rotulo="Tema", valor="Radar de satélite"), dict(rotulo="Dizia ver", valor="Estruturas secretas"), dict(rotulo="Situação", valor="Retratado, 10/08/26")], foto=c.fig("gp4", .45, .5, 1.1), carimbo="ANULADO", carimboMs=c.r(33.6)), reconstruction=True)
c.motion("motivo", 46.0, P("Trecho", .5, .5, 1.1, antes="Motivo da revista, em resumo:", frase="falhas graves no método e erros de estatística", depois="", marcaMs=c.r(43.0)), reconstruction=True)
c.foto("ninguemconf", 51.3, "giza2", (.4, .5, 1.05), (.6, .5, 1.2), look="vivo")
c.maq("prova", 57.6, [-2.2, 1.7, 6.6], [.0, 1.4, 5.8], [0, 1.1, 0], [*piramide(), *camaras(), *vazio(), *tresraios(53.6)], BASE, dict(SOL, ambient=.6), **F31)
c.foto("filmou", 61.5, "quefren2", (.5, .5, 1.3), (.5, .5, 1.05), look="vivo")
A, B = imaginada()
c.maq("desenho", 64.1, [1.6, .4, 6.8], [.6, .0, 5.8], [0, -.5, 0], [*A, *B, bloco([6.2, .12, 2.6], [0, -.06, -.2], "#8E6F45")], None, dict(ESP, focus=[0, -.2, 0]), reconstruction=True, **F31)
c.foto("vale", 70.1, "vale4", (.35, .5, 1.05), (.6, .5, 1.3), look="vivo")
c.foto("parede", 75.0, "kv6", (.3, .5, 1.05), (.7, .5, 1.05), look="vivo")
c.foto("olho", 78.0, "nefolho", (.5, .5, 1.05), (.55, .5, 1.35), look="vivo")
c.tx = [T(4.3, 7.0, "Uma cidade?", eyebrow="O boato de 2025", size=54), T(7.2, 11.1, "Nunca confirmada", size=48, color="secondary"), T(13.1, 14.7, "O problema: o radar", size=46), T(15.2, 18.1, "Quase não entra na pedra", size=42), T(18.4, 21.7, "“Lemos vibrações”", eyebrow="Os autores", size=46), T(22.0, 24.8, "“Impossível”", eyebrow="Especialista em radar", size=50), T(26.8, 29.6, "Carta fechada, do avião", size=44), T(46.2, 47.9, "Os autores discordam", size=46), T(48.2, 51.1, "Ninguém confirmou", size=48), T(53.6, 57.4, "3 equipes, 1 buraco", size=48), T(59.4, 61.3, "Filmado", size=52, color="primary"), T(62.5, 64.0, "Imaginação", size=50, color="secondary"), T(65.6, 69.9, "Prova contra vontade", eyebrow="Segundo lugar", size=46), T(70.4, 74.8, "Uma sala atrás?", size=48)]
c.so += [S("clique", .8), S("subida", 4.0, durationMs=1200), S("impacto", 13.1, volume=.6), *[S("clique", round(16.1 + i * .9, 1), volume=.35) for i in range(6)], S("motor", 24.9, durationMs=4200, volume=.4), S("carimbo", 33.8), S("toque", 43.0), S("toque", 53.6), S("toque", 54.2), S("toque", 54.7), S("impacto", 56.0, volume=.6), S("impacto", 62.5, volume=.5), S("impacto", 76.5, volume=.6)]
c.salva()

# 7 ================================================================ o rosto sem corpo
c = Cap(7, 62.8, dict(already=4, alreadyPaid=[1]))
c.motion("ano12", 3.0, P("AnoGigante", ano="1912", frase="6 de dezembro", foto=c.fig("amarna2", .5, .5, 1.05)))
c.maq("escava", 8.1, [-2.4, 1.7, 5.8], [.0, 1.3, 4.4], [.1, .4, .2], [bloco([5.4, .3, 3.0], [0, .12, -.2], "#A98250"), *[bloco([1.0, .7, .2], [-2.0 + i * 1.02, .6, -1.3], "#B98D50") for i in range(5)], cil(.7, .12, .55, [.1, .3, .3], "#6B4E2C"), *[p for x, z, c0, pe in ((-1.2, .1, "#F3EEE2", 0), (1.35, -.1, "#F3EEE2", 1), (-.7, -.6, "#D9CDB4", 2), (.9, -.75, "#4C5B78", 3)) for p in pessoa(x, z, c0, pe, 1.3, .27)], *anda([cil(.2, .34, .11, [.1, .62, .3], "#2F5E8A", glow=.3), bola(.115, [.1, .42, .3], "#C98A5C"), cil(.06, .2, .1, [.1, .26, .3], "#C98A5C"), cil(.14, .035, .137, [.1, .56, .3], "#E9B949", glow=.4)], (3.0, 0, -.5, 0), (5.6, 0, -.32, 0), (8.0, 0, .12, 0)), lz(0, .1, 1.4, 1.2, 6, 3, "#FFD9A8")], None, SOL, reconstruction=True, **F31)
c.foto("rosto", 13.0, "nef2", (.5, .42, 1.0), (.5, .44, 1.25), look="vivo")
c.foto("casal", 17.4, "nefsol", (.45, .22, 1.0), (.45, .18, 1.15), look="vivo")
c.foto("capital", 20.4, "amarna1", (.4, .55, 1.05), (.6, .5, 1.2), look="vivo")
c.foto("umdeus", 23.6, "nefadora", (.45, .5, 1.05), (.6, .5, 1.15), look="vivo")
c.foto("golpe", 27.5, "nefrei", (.5, .3, 1.0), (.5, .4, 1.2), look="vivo")
c.motion("some", 29.7, P("Tubo", .5, .5, 1.0, children=c.fig("nef4", .5, .52, 1.1), desligaMs=c.r(28.4)))
c.motion("anos", 35.6, P("Etapas", .5, .5, 1.15, titulo="REINADO DO MARIDO", passos=[dict(rotulo="nome dela", conteudo=txt("ANO 16", 34), emMs=c.r(30.2)), dict(rotulo="silêncio", conteudo=txt("ANO 17", 34), emMs=c.r(33.9))], cor=OURO))
c.foto("virou", 40.6, "nef3", (.5, .36, 1.0), (.45, .38, 1.2), look="vivo")
c.foto("tumulo", 46.3, "vale1", (.4, .5, 1.05), (.55, .5, 1.3), look="vivo")
c.foto("soorosto", 50.3, "nefolho", (.55, .5, 1.3), (.5, .5, 1.02), look="vivo")
c.foto("menino", 55.9, "mascara2", (.5, .36, 1.0), (.5, .38, 1.2), look="vivo")
c.foto("tesouro", 60.2, "burton1", (.5, .5, 1.05), (.55, .4, 1.3))
c.foto("pequena", 62.8, "kv1", (.5, .5, 1.2), (.5, .5, 1.02), look="vivo")
c.tx = [T(3.3, 7.8, "Ateliê de um escultor", eyebrow="Amarna, Egito", size=46), T(11.3, 12.9, "Nefertiti", size=62), T(13.2, 16.3, "Rainha", eyebrow="Mulher de Aquenáton", size=54), T(17.7, 20.2, "Nova capital", size=50), T(20.6, 23.4, "Um deus acima de todos", size=44), T(24.8, 27.3, "Coisa de rei", size=50), T(38.3, 40.4, "Virou faraó?", size=52), T(41.0, 46.0, "Nem túmulo, nem corpo", size=46, color="secondary"), T(48.9, 50.1, "E só o rosto", size=50), T(52.0, 55.7, "Tutancâmon", size=58), T(60.4, 62.4, "Pequena demais", size=50)]
c.so += [S("passagem", .3), S("toque", 5.6), S("subida", 6.6, durationMs=1500), S("impacto", 9.7), S("impacto", 28.4), S("clique", 30.2), S("impacto", 33.9, volume=.7), S("toque", 38.3), S("impacto", 52.4, volume=.6), S("toque", 60.4)]
c.salva()

# 8 ================================================================ sim, não, talvez
def furo_vale(a):
    """corte do terreno: a tumba embaixo, o furo estreito e o carrinho com câmera"""
    t = [bloco([2.4, 1.9, .9], [-1.9, 1.0, -.5], "#B98D50"), bloco([2.6, 1.9, .9], [1.9, 1.0, -.5], "#B98D50"), bloco([1.3, 1.05, .9], [-.05, 1.42, -.52], "#A97C44"), bloco([1.4, .2, .9], [0, .12, -.5], "#8E6F45"), bloco([1.4, .7, .06], [0, .55, -.9], "#2A1C10")]
    t += [bloco([.07, 1.1, .03], [.15, 1.42, -.05], "#0A0806", fromMs=k(a)), *[bloco([.05, 1.0, .05], [.15 + d, 2.35, -.2], "#8A8F99") for d in (-.22, .22)], bloco([.6, .06, .2], [.15, 2.85, -.2], "#D3342B")]
    t += anda([cil(.03, 1.0, .03, [.15, 2.45, -.02], "#E8ECF2", glow=.3)], (a - 1.0, 0, 0, 0), (a + 1.0, 0, -1.0, 0), (a + 2.2, 0, -1.0, 0), (a + 2.8, 0, .1, 0))
    return t + anda([bloco([.16, .07, .12], [.15, 2.2, .0], "#D9DCE2"), bola(.035, [.24, 2.24, .03], "#8FE3FF", glow=4)], (a + 2.6, 0, 0, 0), (a + 4.0, 0, -1.92, 0), (a + 5.0, -.4, -1.92, 0))
c = Cap(8, 99.2, dict(already=4, alreadyPaid=[1])); pay(c, (2, 37.7))
c.foto("tut", 3.6, "mascara2", (.5, .4, 1.25), (.5, .36, 1.0), look="vivo")
c.maq("planta", 9.5, [-1.8, 4.2, 4.6], [.1, 3.9, 3.6], [-.2, .1, .1], [*tumba(), luz([0, 2.4, 1.0], "#FFD9A8", 8, 5)], bx(5.2, 3.2), QUENTE, **F31)
c.foto("outra", 13.3, "mascara", (.5, .45, 1.0), (.55, .4, 1.25), look="vivo")
c.foto("faraoa", 19.3, "nef4", (.5, .5, 1.1), (.5, .54, 1.5), look="vivo")
c.foto("reeves", 25.5, "factum2", (.5, .5, 1.05), (.4, .5, 1.25), look="vivo")
c.maq("riscos", 30.8, [-1.6, 1.4, 4.8], [.1, 1.15, 3.6], [0, 1.0, -.4], [bloco([4.6, 2.2, .2], [0, 1.12, -.6], "#C9963F"), *[p for i in range(6) for p in (bloco([.26, .95, .02], [-1.9 + i * .76, .98, -.49], ("#F3EEE2", "#8A4B2A", "#E9E2D3", "#A5532E", "#F3EEE2", "#2B2A30")[i]), bola(.11, [-1.9 + i * .76, 1.58, -.47], "#8A4B2A"), bloco([.3, .1, .02], [-1.9 + i * .76, 1.12, -.475], ("#B8322B", "#2F5E8A")[i % 2]))], *[bloco(s, p, "#E0140A", glow=.7, fromMs=k(25.8)) for s, p in (([.05, 1.75, .03], [.2, .9, -.42]), ([.05, 1.75, .03], [1.1, .9, -.42]), ([.95, .05, .03], [.65, 1.8, -.42]))], luz([0, 2.0, 1.4], "#FFD9A8", 7, 4)], bx(5.2, 3), QUENTE, reconstruction=True, **F31)
c.maq("saladafrente", 38.7, [1.8, 4.0, 4.6], [.0, 4.1, 3.4], [0, .1, -.4], [*tumba(tesouro=False), *oculta(34.2), lz(0, 0, .8, -1.65, 6, 2, "#FF5A50", fromMs=k(34.2))], bx(5.2, 4.4), QUENTE, reconstruction=True, **F31)
c.motion("novela", 50.0, P("ListaRiscada", .5, .5, 1.3, itens=[dict(texto="1º radar: tem algo", emMs=c.r(40.0), riscaMs=c.r(47.0)), dict(texto="2018: não tem nada", emMs=c.r(44.0))], largura=620))
c.motion("ano26", 52.8, P("AnoGigante", ano="2026", frase="Setembro: novo capítulo", foto=c.fig("vale3", .5, .5, 1.05)))
c.foto("gravid", 58.3, "vale2", (.4, .5, 1.05), (.6, .5, 1.2), look="vivo")
c.maq("gravidade", 63.7, [-2.2, 1.8, 6.0], [.2, 1.5, 5.0], [0, .9, 0], [bloco([5.2, 1.2, 1.4], [0, .62, -.5], "#B98D50"), bloco([.8, .34, .06], [.7, .65, .19], "#0A0806"), *[bola(.05, [round(-2.3 + i * .33, 2), 1.45 - (.17 if i in (8, 9, 10) else 0), .1], "#FF5A50" if i in (8, 9, 10) else "#7FE3F2", glow=2.5, fromMs=k(58.4 + i * .15)) for i in range(15)], *[bloco([.012, .16, .012], [round(-2.3 + i * .33, 2), 1.3, .1], "#5B6472") for i in range(15)], *pessoa(-1.6, -.5, "#F2C230", 1, 1.1, 1.22)], BASE, SOL, reconstruction=True, **F31)
c.maq("corredor", 70.3, [-1.6, 4.0, 4.6], [.3, 3.9, 3.7], [0, .1, -.4], [*tumba(tesouro=False), bloco([.5, .06, 1.1], [.0, .06, -1.62], "#5A1A16", fromMs=k(63.9)), *[bloco([.05, .4, 1.1], [d, .24, -1.62], "#FF4A3D", glow=1.2, fromMs=k(63.9)) for d in (-.28, .28)], *[bola(.07 + .02 * (i % 3), [round(-.16 + (i % 4) * .11, 2), .16 + .05 * (i % 2), round(-1.2 - (i // 4) * .24, 2)], "#9C7844", fromMs=k(66.7 + i * .05)) for i in range(16)]], bx(5.2, 4.4), QUENTE, reconstruction=True, **F31)
c.motion("opinioes", 77.4, P("Etapas", .5, .5, 1.1, titulo="E QUEM É DE FORA?", passos=[dict(rotulo="diz um", conteudo=txt("PLAUSÍVEL", 30), emMs=c.r(70.6)), dict(rotulo="está o outro", conteudo=txt("DIVIDIDO", 30), emMs=c.r(73.3))], cor=OURO))
c.maq("furo", 83.7, [-2.0, 1.8, 6.2], [.2, 1.5, 4.8], [.05, 1.2, 0], furo_vale(78.6), None, SOL, reconstruction=True, **F31)
c.foto("pedido", 90.2, "vale3", (.4, .5, 1.05), (.5, .4, 1.25), look="vivo")
c.foto("mesma", 94.8, "kv5", (.6, .5, 1.05), (.45, .5, 1.25), look="vivo")
c.foto("terceiro", 99.2, "taposiris3", (.5, .5, 1.05), (.5, .35, 1.3), look="vivo")
c.tx = [T(.4, 3.4, "Morto aos 19", eyebrow="Tutancâmon", size=54), T(4.4, 9.2, "4 cômodos apertados", size=46), T(10.0, 13.1, "Feito para outra pessoa", size=44), T(16.4, 19.1, "Ela?", size=60), T(19.6, 25.3, "2015", eyebrow="Nicholas Reeves", size=60), T(28.3, 30.6, "Uma porta tapada?", size=46), T(35.0, 37.4, "A primeira dona", size=48, color="secondary"), T(37.7, 38.6, "Nefertiti?", size=58), T(55.0, 58.1, "+1.200 medidas", eyebrow="Gravidade e radar", size=50), T(60.3, 63.5, "Falta pedra ali", size=48), T(66.7, 70.1, "Corredor entupido", eyebrow="2 m de largura", size=48), T(78.6, 81.6, "Furo de 8 cm", size=52), T(81.9, 83.5, "Carrinho com câmera", size=44), T(86.6, 90.0, "Sem resposta pública", eyebrow="Governo do Egito", size=46), T(91.9, 94.6, "Ninguém fura", size=52, color="secondary"), T(96.2, 98.9, "Ela furou", eyebrow="Por 20 anos", size=54)]
c.so += [S("toque", 10.0), S("impacto", 25.8, volume=.6), S("subida", 32.0, durationMs=2100), S("impacto", 34.2, volume=.6), S("impacto", 37.7), S("clique", 40.0), S("clique", 44.0), S("impacto", 47.0, volume=.6), S("passagem", 50.1), S("impacto", 60.3, volume=.5), S("impacto", 63.9, volume=.6), S("toque", 70.6), S("toque", 73.3), S("motor", 77.6, durationMs=2800, volume=.7), S("clique", 82.4), S("impacto", 96.2, volume=.7)]
c.salva()

# 9 ================================================================ a advogada
c = Cap(9, 81.8, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 54.9))
ALE, TAP = [29.9, 31.2], [29.52, 30.95]
c.maq("mesa", 4.0, [-2.2, 1.6, 5.4], [.0, 1.35, 4.3], [0, .85, 0], [*mesa(0, .2, 2.2, .9, .62, "#5A3B28"), *pessoa(0, -.45, "#7A2F4A", 1, 1.9), *[bloco([.5, .05 + .03 * i, .36], [-.7 + i * .02, .68 + i * .05, .25], ("#E9E2D3", "#C9A368", "#E9E2D3", "#B8322B")[i]) for i in range(4)], bloco([.4, .012, .3], [.35, .655, .35], "#F6F0DF", glow=.4), *[bloco([.32, 1.1 + .1 * (i % 3), .3], [-2.1 + i * .36, .6, -1.2], ("#5E3B2A", "#2F4A5E", "#6B5A2C", "#3E2A44")[i % 4]) for i in range(12)], luz([0, 2.0, 1.2], "#FFD9A8", 7, 4)], bx(5.2, 3.2), QUENTE, reconstruction=True, **F31)
c.foto("cleo", 8.7, "cleob", (.5, .4, 1.0), (.5, .4, 1.2), look="vivo")
c.motion("alex", 17.3, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=27, lat=27.5, graus=34), dict(atMs=3200, lon=29.9, lat=30.4, graus=14), dict(atMs=8600, lon=29.9, lat=30.7, graus=11)], pinos=[dict(em=ALE, texto="Alexandria", sub="o palácio submergiu", emMs=c.r(10.9))]))
c.foto("trofeu", 22.3, "cleocabanel", (.6, .5, 1.05), (.65, .4, 1.3), look="vivo")
c.foto("corpo", 25.4, "cleovat", (.5, .4, 1.0), (.5, .38, 1.2), look="vivo")
c.motion("cinquenta", 29.5, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=29.8, lat=30.9, graus=7), dict(atMs=3800, lon=29.7, lat=31.0, graus=3.4)], rotas=[dict(de=ALE, ate=TAP, curva=.2, emMs=300, durMs=1700)], pinos=[dict(em=ALE, texto="Alexandria", emMs=50), dict(em=TAP, texto="Taposiris Magna", sub="a uns 50 km", emMs=c.r(27.3), lado="esquerda")]))
c.foto("vinteanos", 31.7, "taposiris3", (.35, .5, 1.05), (.6, .55, 1.25), look="vivo")
c.foto("moedas", 34.8, "cleom", (.5, .5, 1.0), (.5, .45, 1.25), look="vivo")
c.maq("lingua", 38.8, [-1.7, 1.5, 4.8], [.0, 1.2, 3.4], [0, 1.0, 0], [bloco([3.6, .3, 1.5], [0, .16, 0], "#8E6F45"), bola(.72, [0, 1.08, 0], "#C2AC7E"), *[bloco([1.52 - .22 * abs(i - 2), .1, .06], [0, 1.36 + i * .13 - .26 + .12, .6 - .1 * abs(i - 1)], "#D9C7A0") for i in range(4)], *[bola(.09, [d, 1.22, .68], PRETO) for d in (-.24, .24)], bloco([.46, .17, .1], [0, .82, .66], "#1A0F0A"), bloco([.24, .3, .07], [0, .7, .76], "#FFC72E", glow=.7, fromMs=k(35.1)), *[bola(.022, [round(.4 * math.cos(i), 2), round(.72 + .3 * math.sin(i * 2), 2), .85], "#FFE9A8", glow=4, fromMs=k(35.3 + i * .15), untilMs=k(35.9 + i * .15)) for i in range(16)], lz(0, 0, 1.6, 1.8, 6, 3.4, "#FFD9A8")], bx(5, 3), DENTRO, reconstruction=True, **F31)
c.maq("tunel", 45.9, [.0, 1.0, 4.8], [0, .9, 2.2], [0, .75, -3], [bloco([2.6, .1, 8], [0, .02, -2], "#6E5434"), *[bloco([.4, 1.7, 8], [d, .85, -2], "#A98250") for d in (-1.1, 1.1)], bloco([2.6, .3, 8], [0, 1.75, -2], "#8E6A40"), *[bloco([.5, .14, .06], [d, .3 + .4 * (i % 4), 1.4 - i * .7], "#7E5E38") for i in range(9) for d in (-.98, .98)], bloco([1.7, .02, 8], [0, .14, -2], "#2F7FA0", glow=.3), bola(.5, [0, .9, -6.2], "#8FE3FF", glow=2.4), lz(0, 0, 1.2, 1.4, 5, 4, "#FFD9A8")], None, DENTRO, reconstruction=True, **F31)
c.foto("ballard", 49.8, "ballard2", (.6, .35, 1.0), (.62, .3, 1.25), look="vivo")
c.maq("porto", 59.4, [2.6, 1.6, 6.2], [-.2, 1.1, 4.4], [0, .7, -.2], [*mar(7), *anda(sub(-1.8, 1.7, .5, 1.1), (49.8, -.8, .2, 0), (59.4, 1.9, -.3, 0)), lz(0, 0, 1.4, .6, 6, 3, "#BDF1FF", fromMs=k(52.6))], None, MAR, reconstruction=True, **F31)
c.foto("nemsinal", 62.4, "taposiris6", (.5, .5, 1.05), (.6, .5, 1.25), look="vivo")
c.foto("cavartudo", 69.4, "taposiris2", (.35, .5, 1.05), (.6, .5, 1.3), look="vivo")
c.motion("tres", 74.9, P("Etapas", .5, .5, 1.05, titulo="CONTINUAM FECHADOS", passos=[dict(rotulo="na pirâmide", conteudo=txt("SALA", 34), emMs=c.r(69.6)), dict(rotulo="na tumba", conteudo=txt("PAREDE", 34), emMs=c.r(70.4)), dict(rotulo="na costa", conteudo=txt("MAR", 34), emMs=c.r(71.3))], cor=OURO))
c.maq("prateleira", 81.8, [-1.8, 1.7, 5.4], [.0, 1.45, 3.6], [0, 1.4, -1], [*prateleira(), *lata(.0, 1.36, -.62, .42), placa("ÁSIA", [0, 1.24, -.34], .5, .17, 100, "#3A3427", fromMs=k(80.2)), luz([0, 2.1, .4], "#FFD9A8", 7, 3)], bx(5.4, 3), QUENTE, **F31)
c.tx = [T(.4, 3.8, "Kathleen Martínez", eyebrow="Advogada criminal", size=48), T(4.2, 8.5, "Caso Cleópatra", eyebrow="2 mil anos sem corpo", size=52), T(19.4, 22.1, "Não virar troféu", size=48), T(22.5, 25.2, "E se esconderam?", size=46), T(29.7, 31.5, "20 anos cavando", size=48), T(31.9, 34.6, "O rosto dela", eyebrow="Moedas", size=50), T(35.1, 38.6, "Língua de ouro", size=50, color="primary"), T(39.2, 43.5, "1.300 metros", eyebrow="Túnel achado em 2022", size=52), T(43.8, 45.7, "Rumo ao mar", size=48), T(46.2, 49.6, "Bob Ballard", eyebrow="Achou o Titanic", size=54), T(50.0, 52.4, "2025", size=62), T(54.9, 59.2, "Um porto afundado?", size=46, color="secondary"), T(60.4, 62.2, "Da tumba, nada", size=48), T(64.0, 69.2, "Falta cavar tudo", size=48), T(80.2, 81.5, "Etiqueta errada", size=48, color="secondary")]
c.so += [S("toque", 4.2), S("impacto", 15.8, volume=.6), S("passagem", 25.6), S("toque", 27.3), S("toque", 35.1), S("vento", 39.0, durationMs=6000, volume=.4), S("impacto", 46.2, volume=.6), S("subida", 53.0, durationMs=1800), S("impacto", 54.9), S("clique", 69.6), S("clique", 70.4), S("clique", 71.3), S("impacto", 80.2, volume=.6)]
c.salva()

# 10 =============================================================== a lata de charutos (clímax)
c = Cap(10, 107.5, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("ano72", 4.0, P("AnoGigante", ano="1872", frase="De volta à pirâmide", foto=c.fig("dauzats", .5, .4, 1.05)))
c.foto("dutos", 8.6, "rainha1", (.5, .6, 1.25), (.5, .5, 1.0), look="vivo")
c.foto("bola", 12.8, "dixon2", (.4, .5, 1.05), (.55, .55, 1.3), look="vivo")
def reliquias(dy=0): return [bola(.3, [-1.0, .75, .1], "#3C4440"), cil(.02, .02, .02, [0, .5, 0], COBRE), bloco([.5, .06, .1], [0, .5, .15], "#5E9A80"), bloco([.08, .06, .3], [.24, .5, .1], "#5E9A80"), *madeira(1.05, .52, .15, .95)]
c.maq("tres", 17.1, [1.8, 1.8, 4.6], [.6, 1.5, 3.6], [.2, .5, 0], [*mesa(0, .1, 3.4, 1.4, .42, "#3A2A20"), *reliquias(), lz(0, 1.05, 1.3, .7, 5, 2, "#FFE2B0")], bx(5, 3), QUENTE, reconstruction=True, **F31)
c.maq("mochila", 23.3, [-2.0, 1.7, 5.0], [.1, 1.45, 4.0], [0, .8, 0], [*mesa(0, .1, 3.4, 1.5, .42, "#3A2A20"), bloco([1.0, 1.0, .5], [0, .95, -.2], "#D3342B"), bloco([.7, .42, .16], [0, .75, .12], "#A82822"), bloco([.8, .06, .4], [0, 1.47, -.2], PRETO), *[cil(.04, .8, .04, [d, 1.0, .08], "#7E1C18") for d in (-.36, .36)], *[dict(i, moves=mv((17.1, *i["position"]), (19.6, *i["position"]), (20.6, 0, 1.95, 0), (21.6, 0, 1.2, -.2)), untilMs=k(21.6)) for i in reliquias()], luz([0, 2.2, 1.2], "#FFD9A8", 7, 4)], bx(5, 3), QUENTE, **F31)
c.foto("museu", 28.3, "dixon1", (.5, .5, 1.0), (.5, .55, 1.3), look="vivo")
c.foto("aberdeen", 34.3, "aberd1", (.4, .5, 1.05), (.55, .5, 1.25), look="vivo")
c.foto("sumiu", 38.5, "aberd2", (.5, .7, 1.0), (.5, .75, 1.4), look="vivo")
c.maq("dentro", 43.0, [1.8, 1.7, 5.4], [.2, 1.5, 4.6], [0, 1.3, -1], [*prateleira(), *lata(.0, 1.36, -.62, .42), lz(0, .5, 1.8, .5, 5, 3, "#FFD9A8")], bx(5.4, 3), dict(FRIO, focus=[0, 1.2, -1]), **F31)
c.maq("caixas", 52.6, [-2.4, 1.7, 5.8], [-.1, 1.4, 4.6], [0, .9, -.2], [*prateleira(-1.4), *mesa(0, .3, 2.6, .8, .62, "#5A3B28"), *pessoa(-.2, -.35, "#2F7F8A", 1, 1.9), *[bloco([.5, .34, .4], [-.9 + i * .8, .83, .3], ("#8E7A58", "#5E6B78", "#94654A")[i]) for i in range(3)], placa("COLEÇÃO ÁSIA", [0, .44, .74], 1.7, .34, 150, "#3A3427", glow=.5, border=False), luz([0, 2.2, 1.2], "#E8F0FF", 7, 4)], bx(5.4, 3.4), FRIO, reconstruction=True, **F31)
c.maq("lata", 58.5, [-1.9, 2.3, 4.6], [.1, 1.8, 3.1], [0, .5, 0], [*mesa(0, 0, 3.4, 1.8, .3, "#5A3B28"), *lata(0, .33, 0, 1.15), luz([0, 2.1, 1.0], "#FFD9A8", 8, 4)], bx(5, 3), QUENTE, reconstruction=True, **F31)
c.globo("escocia", 62.9, gc((58.4, 31, 27, .7, .1), (60.4, 14, 44, .95, .1), (63, -2, 56, .5, .2)), (20, 15), clouds=lv((0, .1)), exposure=1.15, pins=[pin([31.2, 30.0], "Cairo", 58.7), pin([-2.1, 57.15], "Aberdeen", 60.4)], routes=[rota(58.8, 60.4, [31.2, 30.0], [-2.1, 57.15])])
c.maq("teste", 67.6, [1.7, 2.0, 4.4], [.1, 1.65, 3.0], [-.05, .5, 0], [*mesa(0, 0, 3.4, 1.8, .3, "#5A3B28"), *lata(-.3, .33, -.1, 1.0, abre=63.0), *[i for i in madeira(-.3, .78, -.05, .95)], luz([0, 2.1, 1.0], "#E8F0FF", 8, 4)], bx(5, 3), FRIO, reconstruction=True, **F31)
c.motion("quinhentos", 70.8, P("Rolagem", .5, .48, 1.6, valores=["…", "+500"], em=[50, c.r(68.0)], rotulo="anos mais velha que Quéops", tamanho=150, cor="#FF5A50"))
c.foto("maisvelha", 74.8, "gp2", (.5, .7, 1.0), (.5, .72, 1.25), look="vivo")
c.maq("tora", 83.3, [-1.8, 2.6, 4.4], [.1, 2.4, 3.0], [0, .5, 0], [*tora(0, .05, 0, 1.0, .5), bola(.1, [0, .59, 0], "#FF5A50", glow=2.6, fromMs=k(80.2)), *[cil(1.0 - .001, .004, 1.0 - .001, [0, .52, 0], "#7FE3F2", glow=1.2, fromMs=k(78.6), untilMs=k(80.0))], luz([.4, 2.4, 1.2], "#FFD9A8", 8, 4)], bx(5, 3.4), QUENTE, **F31)
c.maq("reuso", 88.4, [2.2, 1.6, 5.2], [.1, 1.3, 4.2], [0, .7, 0], [*[bloco([2.0 - .1 * (i % 3), .1, .5], [-.7 + .06 * (i % 2), .1 + i * .11, -.1], ("#8A5B34", "#A9764A", "#6B4322")[i % 3], rotationY=.04 * (i % 3 - 1)) for i in range(7)], *pessoa(1.0, 0, "#F3EEE2", 0, 1.9), placa("NÃO JOGA FORA!", [-.7, 1.2, .15], 1.9, .4, 150, "#B8322B", glow=.55, border=False), *piramide(12, False, .5, 1.8, -2.4), luz([0, 2.2, 1.2], "#FFD9A8", 7, 5)], BASE, SOL, **F31)
c.foto("antiguidade", 94.4, "entrada3", (.5, .75, 1.0), (.5, .55, 1.25), look="vivo")
c.maq("outra", 103.8, [-1.2, 1.2, 4.6], [.7, .9, 3.0], [.9, .55, 0], [*duto(6.4), *robo(-1.0, .16, 0, 1.0), *madeira(1.9, .24, .1, .9), *[bola(.02, [round(-.4 + i * .15, 2), .52 - .012 * i, .1], "#CFEFFF", glow=3, fromMs=k(97.9 + i * .05)) for i in range(15)], lz(0, 1.6, .9, .7, 5, 2.4, "#CFEFFF", fromMs=k(98.0))], None, DENTRO, reconstruction=True, **F31)
c.foto("alcanca", 107.5, "desc", (.5, .5, 1.05), (.5, .5, 1.6), look="vivo")
c.tx = [T(4.3, 8.4, "Waynman Dixon", eyebrow="Engenheiro", size=52), T(11.5, 12.7, "Bola e gancho", size=48), T(13.5, 16.9, "Cedro, 13 cm", size=52), T(21.8, 23.1, "Cabem na mochila", size=46), T(23.5, 26.3, "Museu Britânico", size=48), T(28.6, 34.1, "Aberdeen, 1946", eyebrow="A madeira foi doada", size=48), T(37.4, 38.4, "Sumiu", size=62, color="secondary"), T(41.2, 43.0, "2019", size=62), T(43.2, 49.2, "Abeer Eladany", eyebrow="Curadora", size=52), T(53.8, 58.3, "Lata de charutos", eyebrow="Com a antiga bandeira egípcia", size=48), T(65.6, 67.4, "Não batia", size=52, color="secondary"), T(73.8, 74.7, "Não", size=66), T(78.7, 80.0, "O cedro vive séculos", size=44), T(80.2, 83.1, "O miolo é mais velho", size=44), T(89.4, 94.2, "Já era antiguidade?", size=46), T(96.2, 97.8, "1993", eyebrow="Imagem do robô", size=60), T(98.0, 101.8, "Outro pedaço", size=50), T(104.0, 107.0, "Continua lá", size=54, color="secondary")]
c.so += [S("toque", 11.5), S("toque", 13.5), S("passagem", 20.4), S("impacto", 21.6, volume=.6), S("impacto", 37.4), S("toque", 41.2), S("impacto", 53.8), S("passagem", 58.8), S("toque", 60.4), S("clique", 63.6), S("impacto", 65.6, volume=.6), S("subida", 66.0, durationMs=1900), S("impacto", 68.0), S("impacto", 73.8, volume=.7), S("toque", 80.2), S("clique", 97.9), S("impacto", 104.0, volume=.6)]
c.salva()

# 11 =============================================================== escutando a pedra
def som(a, b, passo=.7): return [bola(.05, [0, 0, .25], "#7FE3F2", glow=3, fromMs=k(t), untilMs=k(t + 1.3), moves=mv((t, x0, y0, .28), (t + 1.2, x1, y1, .28))) for i in range(int((b - a - 1.3) / passo)) for t in (a + i * passo,) for x0, y0, x1, y1 in ((-1.55, .5, -.1, .98), (1.5, .5, .5, .95), (-1.0, 1.25, .05, 1.1), (1.0, 1.25, .4, 1.1))]
c = Cap(11, 47.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("nov", 3.6, "gp4", (.6, .5, 1.05), (.5, .5, 1.2), look="vivo")
c.maq("som", 13.2, [-2.2, 1.6, 6.8], [.2, 1.2, 4.9], [0, 1.05, 0], [*piramide(), *camaras(), *vazio(), *som(6.8, 13.4), *[cil(.1, .05, .1, [x, y, .2], "#D9DCE2") for x, y in ((-1.55, .5), (1.5, .5), (-1.0, 1.25), (1.0, 1.25))]], BASE, SOL, reconstruction=True, **F31)
c.maq("quadro", 17.7, [2.0, 1.5, 5.0], [.2, 1.3, 4.2], [0, 1.05, 0], [bloco([5.0, 2.4, .1], [0, 1.2, -.7], "#7C8F86"), bloco([.9, .7, .05], [-1.2, .4, -.5], "#D9A62E"), bloco([.74, .54, .06], [-1.2, .4, -.49], "#C97B45"), host("explorador", [.75, .02, 0], (0, "parado"), (13.8, "apontando"), scale=1.0, lit=.15, rotationY=-.5, flip=True), *[cil(.1 + .08 * i, .02, .1 + .08 * i, [-.3, 1.3, -.62], "#F3EEE2", glow=1, fromMs=k(14.0 + i * .12), untilMs=k(14.5 + i * .12)) for i in range(3)], luz([0, 2.2, 1.4], "#FFD9A8", 7, 5)], bx(5.4, 3), QUENTE, **F31)
c.foto("altura", 21.4, "gp1", (.5, .75, 1.35), (.5, .45, 1.05), look="vivo")
c.maq("forma", 30.5, [1.8, 1.4, 5.2], [.3, 1.1, 3.6], [.2, 1.0, 0], [*piramide(), *camaras(), *vazio(), *som(21.6, 30.6, .9)], BASE, SOL, reconstruction=True, **F31)
c.foto("semdata", 33.7, "giza1", (.6, .5, 1.05), (.45, .5, 1.2), look="vivo")
c.foto("escura", 40.7, "gemq", (.5, .35, 1.0), (.5, .45, 1.3), look="vivo")
c.foto("batendo", 47.4, "gp2", (.5, .6, 1.25), (.5, .55, 1.0), look="vivo")
c.tx = [T(.4, 3.4, "Nov. de 2026", eyebrow="Cairo e Munique", size=54), T(6.9, 9.2, "Som para dentro", size=48), T(11.4, 13.0, "O som muda", size=48), T(18.0, 21.2, "138 metros", size=58), T(22.7, 26.0, "Tamanho e forma", size=48), T(28.9, 30.3, "Sem furar nada", size=48)]
c.so += [*[S("clique", round(6.8 + i * .7, 1), volume=.5) for i in range(8)], S("toque", 14.0), S("toque", 14.4), S("toque", 14.8), S("impacto", 18.0, volume=.6), S("impacto", 44.9), S("impacto", 45.35), S("impacto", 45.8)]
c.salva()
