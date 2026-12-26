#!/usr/bin/env python3
"""Monta os storyboards de cesio-137-c01..c11 (python3 episodes/cesio-137/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
GYN, RIO, ABA = [-49.26, -16.68], [-43.2, -22.9], [-49.44, -16.76]
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.46, e=1.0, em=None, **z):
    o = P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {})); return dict(o, fromMs=em) if em else o
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
RT = [(.5, .3, 1.0), (.5, .26, 1.14)]
MD, MD2, TR, CZ = bx(6.8, 4.2, "#4A3A34"), bx(6.8, 4.2, "#3E434C"), bx(7.6, 4.6, TERRA), bx(7.4, 4.4, "#8A8F96")
def cena(c, i, b, p, q, t, o, base, mood, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def deposito(brilho=0): return [*telhado(), *sucata(-1.3), *miolo(0, .02, .3, 1.15, brilho)]

# 1 ================================================================ gancho
c = Cap(1, 44.9, dict(lightAt=[29200, 32000, 34400, 37600]))
cena(c, "brilho", 8.0, [2.0, 1.7, 5.4], [-.3, 1.4, 3.6], [0, .5, .1], deposito(), TR, BREU)
cena(c, "azul", 12.6, [-.5, 1.9, 3.0], [.3, 1.5, 2.3], [0, .5, .3], deposito(), TR, BREU)
cena(c, "casa", 18.6, [-1.8, 1.8, 5.2], [.3, 1.5, 4.1], [0, .85, 0], [parede("#3E4A5E"), *mesa(0, .2, 1.8, 1.0, .6), *miolo(0, .63, .2, .62, 0), *rapaz(-1.35, -.1, "#C9A24B", 1.7, 0), *mulher(-.72, -.55, "#D3506A", 1.6, 3), *rapaz(.8, -.5, "#4C8FD6", 1.65, 1), *mulher(1.4, -.1, "#3FA35B", 1.55, 0)], MD, BREU)
cena(c, "pele", 22.6, [1.0, 1.7, 3.4], [-.2, 1.5, 2.6], [0, .75, 0], [parede("#26304A"), *[p for d, q in ((-.6, 0), (.6, 3)) for p in (deitado(.13, 1.5, [d * 1.25, .72, .2], PELE[q]), bola(.17, [d * .42, .74, .2], PELE[q]), *[deitado(.035, .24, [d * .42 - (.2 if d > 0 else -.2), .74, .06 + j * .09], PELE[q]) for j in range(4)])], *po(-.62, .87, .24, 26, .34, 4, 18.8), *po(.62, .87, .24, 26, .34, 8, 19.6), lz(0, 0, 1.6, .9, 8, 3.4, AZ1)], MD2, BREU)
seq(c, ("fila", 26.7, "medir", (.5, .5, 1.02), (.62, .5, 1.3)), ("equipe", 29.1, "equipe", (.5, .55, 1.3), (.45, .5, 1.03)))
c.foto("q1", 31.9, "sala", (.5, .5, 1.0), (.5, .42, 1.25), **V)
c.foto("q2", 34.3, "medicos", (.5, .5, 1.04), (.5, .4, 1.4), **V)
c.foto("q3", 37.5, "cadeira", (.5, .6, 1.0), (.5, .7, 1.25), **V)
c.foto("quem", 44.9, "gabia", (.5, .3, 1.0), (.45, .36, 1.16), **V)
c.tx = [T(.4, 3.4, "Goiânia, 1987", size=54), T(8.8, 10.8, "Nada ligado", size=52), T(11.1, 12.5, "Uma luz azul", size=54), T(19.0, 22.3, "Como brilho de Carnaval", size=46), T(24.4, 26.6, "Fila no estádio", size=52), T(29.4, 31.7, "Quem deixou?", size=54), T(32.2, 34.1, "Ninguém percebeu?", size=52), T(34.8, 37.3, "Uma cadeira?", size=54), T(38.8, 42.0, "Quem salvou a cidade", size=50)]
c.so += [S("vento", .1, durationMs=5000), S("subida", 9.4), S("impacto", 11.1), S("passagem", 14.6), S("passagem", 18.7), S("impacto", 24.3), S("toque", 29.3), S("toque", 32.1), S("toque", 34.5), S("impacto", 42.3)]
c.salva()

# 2 ================================================================ a máquina
c = Cap(2, 88.7, dict(already=4))
c.globo("onde", 4.8, gc((0, -52, -20, .9, .2), (4.6, -49.3, -16.7, .2, .3)), (-40, 0), clouds=lv((0, .15)), exposure=1.25)
seq(c, ("cura", 8.6, "cobalto", *A1), ("mudou", 10.5, "sala", (.5, .5, 1.0), (.5, .42, 1.2)))
cena(c, "maquina", 15.6, [2.0, 1.9, 5.6], [-.3, 1.6, 4.5], [-.1, 1.15, 0], [parede("#8FA79A"), *maquina(0, 0, 1.0)], CZ, LAB)
cena(c, "corte", 20.4, [1.4, 2.6, 3.8], [-.2, 2.2, 3.0], [0, .4, 0], corte(), MD2, LAB)
seq(c, ("sal", 24.7, "sal", *A4))
cena(c, "cura2", 29.5, [-1.7, 1.9, 5.2], [.3, 1.6, 4.4], [0, 1.0, 0], [parede("#8FA79A"), *maquina(.1, 0, 1.0), deitado(.17, 1.1, [.5, .84, 0], "#8FB4D9"), bola(.13, [-.2, .84, 0], PELE[1]), *medico(1.7, .3, 1.7)], CZ, LAB)
seq(c, ("briga", 32.4, "igr1", *A1), ("demole", 36.3, "igr3", *A3), ("portas", 40.5, "igr2", *A4))
cena(c, "ruina", 45.9, [-2.0, 1.9, 6.4], [.2, 1.6, 4.6], [.1, .9, -.4], [*tijolo(-1.7, 6.6, 2.0), *mato(1.1), *maquina(.3, -.5, .95, True)], TR, TARDE)
cena(c, "papeis", 56.9, [1.5, 1.8, 5.4], [-.2, 1.6, 4.6], [0, 1.15, 0], [parede("#4A5668"), *mesa(0, .4, 4.2, 1.0, .6), *papelada("CLÍNICA", 49.5, -1.35), *papelada("COMISSÃO", 52.5, 0), *papelada("ESTADO", 55.4, 1.35)], MD2, SALA)
cena(c, "impede", 64.9, [2.0, 1.7, 5.8], [-.3, 1.5, 4.8], [0, .9, 0], [*tijolo(-1.7, 6.6, 1.9), *mato(1.3, 12), *civil(-.7, .3, "#E9E4D4", 1.7, 3), bloco([.6, .42, .4], [-.25, .6, .5], "#A8794A"), *civil(.75, .3, "#3A4C66", 1.75, 1), cil(.17, .08, .19, [.75, 1.4, .3], "#26324E"), *civil(1.5, .0, "#3A4C66", 1.75, 0), cil(.17, .08, .19, [1.5, 1.4, .0], "#26324E")], TR, TARDE)
c.motion("bomba", 70.9, P("Trecho", antes="Quem ficou com o terreno responde", frase="pela bomba de césio", depois="Maio de 1987", marcaMs=c.r(68.6), corpo=58, largura=940), **R)
c.motion("regra", 82.9, P("LinhaDoTempo", paradas=[dict(ano=1978, emMs=c.r(73.6), titulo="A regra é prometida"), dict(ano=1987, emMs=c.r(76.6), titulo="O acidente"), dict(ano=1988, emMs=c.r(78.4), titulo="A regra fica pronta")], pxPorAno=90, passo=1, cor=OURO))
seq(c, ("portao", 88.7, "ruina", (.35, .5, 1.05), (.6, .5, 1.3)))
c.tx = [T(2.0, 4.6, "Goiânia, Goiás", size=54), T(5.4, 8.3, "Fim de 1985", size=52), T(18.6, 20.2, "Césio-137", size=56, color="secondary"), T(20.8, 23.5, "Parece sal", size=54), T(25.0, 27.0, "Dentro: cura", size=52), T(29.9, 32.2, "Disputa na justiça", size=50), T(36.6, 40.2, "Sem porta, sem janela", size=48), T(43.2, 45.6, "E ela lá dentro", size=52), T(58.0, 61.0, "A polícia impediu", size=50), T(84.2, 87.8, "O portão estava aberto", size=48)]
c.so += [S("toque", 2.0), S("clique", 13.1), S("impacto", 18.4), S("vento", 36.5, durationMs=6000), S("clique", 49.5), S("clique", 52.5), S("clique", 55.4), S("impacto", 69.0), S("toque", 73.6), S("toque", 76.6), S("toque", 78.4), S("subida", 82.6)]
pay(c, (1, 46.2)); c.salva()

# 3 ================================================================ o carrinho
c = Cap(3, 75.4, dict(already=4, alreadyPaid=[1]))
cena(c, "dois", 9.7, [-2.0, 1.8, 6.0], [.3, 1.5, 4.6], [0, .85, 0], [*tijolo(-1.7, 6.6, 2.0), *mato(1.3, 14), *rapaz(-.45, .5, "#4C8FD6", 1.7, 0), *rapaz(.45, .4, "#F2C230", 1.75, 1)], TR, TARDE)
seq(c, ("vigia", 15.1, "ruina", *A3), ("metal", 19.2, "cabeca", (.5, .7, 1.0), (.5, .68, 1.2)))
cena(c, "carro", 28.1, [1.6, 1.7, 5.6], [-.3, 1.4, 4.6], [0, .7, 0], [*muro(-1.2), *mov(carrinho(0, .3, 1.0), 19.3, 28.4, .9), *mov(rapaz(-1.55, .3, "#4C8FD6", 1.7, 0), 19.3, 28.4, .9), *mov(rapaz(-.2, -.45, "#F2C230", 1.7, 1), 19.3, 28.4, .9)], TR, TARDE)
c.foto("bairro", 33.2, "aerea57", (.4, .5, 1.03), (.6, .5, 1.3), **V)
c.foto("estadio", 35.1, "barraca", (.5, .3, 1.35), (.5, .35, 1.2), **V)
cena(c, "noite", 40.9, [1.6, 1.8, 5.2], [-.2, 1.5, 4.2], [0, .75, 0], [parede("#2A3452"), *cama(-.9, -.2, 1.0), *mesa(1.2, .1, .9, .7, .56), cil(.2, .03, .2, [1.2, .62, .1], "#F4F0E4"), bola(.1, [1.2, .68, .1], "#C98A4A"), bola(.12, [-.2, 2.3, -1.3], "#F4F0D8", glow=1.4)], MD2, NOITE)
seq(c, ("mao", 49.0, "wagner", (.5, .5, 1.03), (.62, .52, 1.4)))
cena(c, "mangueira", 54.4, [-1.8, 1.9, 5.6], [.2, 1.6, 4.6], [0, .9, 0], [*muro(-1.6), modelo("lp.tree_oak", [.5, .02, -.7], 2.5), *miolo(-.3, .02, .5, .95), *[bola(.09, [x, y, .1], "#F2B02E") for x, y in ((.1, 1.75), (.9, 1.6), (.5, 2.0), (-.1, 2.1))]], TR, TARDE)
cena(c, "fura", 60.2, [1.2, 2.0, 3.6], [-.2, 1.7, 2.8], [0, .55, 0], [*miolo(0, .1, 0, 1.5), *mov([cil(.05, .5, .05, [0, 1.6, .06], "#C9CCD2"), cil(.11, .46, .11, [0, 2.05, .06], "#E0431E")], 54.6, 56.2, 0, -.62), *po(0, .76, .02, 14, .16, 3, 57.0), lz(0, 0, 1.3, .7, 7, 3, AZ1, fromMs=k(57.0))], MD2, QUENTE)
cena(c, "graos", 66.0, [-.9, 1.9, 3.0], [.2, 1.6, 2.4], [0, .7, 0], [*miolo(0, .1, 0, 1.5, 0), *po(.0, .77, .1, 30, .42, 5, 60.6)], MD2, BREU)
cena(c, "polvora", 70.7, [1.1, 1.8, 3.6], [-.1, 1.5, 3.0], [0, .6, 0], [cil(.7, .06, .7, [0, .3, 0], "#8E979F"), *po(0, .36, 0, 40, .4, 7), bloco([.5, .04, .04], [.45, .75, .1], "#E9D3A8", tilt=[dict(atMs=0, value=.4)]), bola(.07, [.2, .66, .1], "#FFB03A", glow=3, untilMs=k(69.2)), lz(0, .2, .9, .4, 5, 2.4, "#FF9A3A", untilMs=k(69.2)), lz(0, 0, 1.3, .6, 5, 3, AZ1)], MD2, BREU)
seq(c, ("vendeu", 75.4, "dep2", *A1))
c.tx = [T(.4, 2.5, "13 de setembro", size=52), T(8.1, 9.5, "Roberto e Wagner", size=50), T(12.0, 14.9, "O vigia não veio", size=50), T(17.4, 19.0, "Metal é dinheiro", size=50), T(24.8, 27.8, "O carrinho entortou", size=50), T(33.4, 35.0, "Guarde isto", size=56, color="secondary"), T(38.3, 40.7, "Foi a comida?", size=52), T(46.3, 48.8, "Alergia?", size=56), T(58.2, 60.0, "1 milímetro", size=56), T(67.6, 69.0, "Pólvora?", size=56), T(71.8, 74.4, "18 de setembro", size=52)]
c.so += [S("passagem", 9.7), S("motor", 19.6, durationMs=1), S("impacto", 24.4), S("toque", 33.4), S("clique", 42.2), S("impacto", 56.2), S("subida", 60.4), S("toque", 63.2), S("passagem", 69.1), S("carimbo", 72.8)]
c.so = [s for s in c.so if s.get("durationMs") != 1]; c.salva()

# 4 ================================================================ o presente
c = Cap(4, 97.2, dict(already=4, alreadyPaid=[1]))
seq(c, ("devair", 3.0, "dep", *A1))
cena(c, "viu", 6.9, [-1.8, 1.8, 5.4], [.2, 1.5, 4.2], [0, .7, 0], [*deposito(), *rapaz(-1.5, .5, "#C9A24B", 1.8, 0)], TR, BREU)
seq(c, ("cher", 11.1, "cherenkov", (.5, .5, 1.0), (.5, .6, 1.25)))
cena(c, "umidade", 18.0, [1.2, 1.9, 4.2], [-.2, 1.6, 3.4], [0, .85, 0], [*miolo(0, .05, 0, 1.2, 0), *[bola(.05, [round(.75 * math.cos(i * 1.05) * (1 + .3 * (i % 3)), 2), round(1.0 + .24 * (i % 4), 2), round(.4 * math.sin(i * 1.05), 2)], "#BFE8FF" if i % 2 else AZ2, glow=.3 if i % 2 else 2.6, fromMs=k(11.4 + (i % 6) * .3 + (2.4 if i % 2 == 0 else 0))) for i in range(18)]], MD2, BREU)
cena(c, "aviso", 24.1, [-.7, 1.9, 3.4], [.3, 1.6, 2.7], [0, .55, .2], [*deposito(), CARTAZ("PERIGO", 0, 1.35, .1, 1.5, .4, 150, "#C9261E", fromMs=k(20.2))], TR, BREU)
cena(c, "tesouro", 34.9, [1.8, 1.8, 5.2], [-.3, 1.5, 4.0], [0, .85, 0], [parede("#3A3450"), *mesa(0, .2, 1.8, 1.0, .6), *miolo(0, .63, .2, .62, 0), *rapaz(-1.15, -.2, "#C9A24B", 1.75, 0), *[dict(i, fromMs=k(33.9)) for i in [*mulher(-.45, -.6, "#D3506A", 1.6, 3), *rapaz(.6, -.55, "#4C8FD6", 1.7, 1), *mulher(1.3, -.15, "#3FA35B", 1.6, 0)]]], MD, BREU)
seq(c, ("casa", 37.9, "dep3", *A3))
cena(c, "graos", 46.6, [-1.0, 1.9, 3.4], [.2, 1.6, 2.6], [0, .72, 0], [*mesa(0, 0, 2.2, 1.2, .6), *miolo(-.62, .63, -.1, .66, 0), *[deitado(.022, .1, [round(.15 + .15 * (i % 6), 2), .66, round(-.22 + .17 * (i // 6), 2)], AZ2, glow=2.4, rotationY=i * .7, fromMs=k(38.2 + i * .13)) for i in range(18)], *po(.5, .645, .1, 34, .42, 12, 43.8), lz(0, .5, 1.3, .6, 5, 2.8, AZ1)], MD, BREU)
cena(c, "bolso", 51.6, [1.4, 1.7, 5.0], [-.2, 1.5, 4.0], [0, .85, 0], [parede("#26304A"), *rapaz(-.7, 0, "#D3342B", 1.9, 1), *po(-.7, 1.0, .28, 18, .16, 3), *rapaz(.7, 0, "#3FA35B", 1.9, 0), bloco([.22, .22, .06], [.8, .5, .3], "#2F7A4A"), *po(.8, .64, .34, 14, .1, 5), lz(0, 0, 1.4, 1.2, 6, 3, AZ1)], MD2, BREU)
c.motion("anel", 55.7, P("Baloes", .5, .48, 1.3, itens=[dict(texto="Isso não daria um anel?", lado="e", emMs=c.r(53.2))], largura=700, corpo=42), **R)
seq(c, ("odesson", 66.7, "odesson", (.45, .45, 1.03), (.3, .45, 1.35)))
cena(c, "espalha", 76.5, [-2.0, 2.4, 6.0], [.3, 2.0, 5.0], [0, .5, 0], [*casa(-2.3, -.6, 1.1, "#E9E2D3"), *casa(2.4, -.7, 1.0, "#D9C9A8"), *casa(.3, -1.5, 1.0, "#C9B28A"), *mov(bus(-.2, .9, .62), 72.6, 76.8, 1.2), *[p for i, (x, z, a) in enumerate(((-1.6, .1, 67.0), (-.9, .3, 68.0), (.6, .1, 69.4), (1.3, .4, 71.0), (2.2, .3, 72.2))) for p in po(x, .07, z, 12, .3, i, a)], *rapaz(-1.2, .2, "#D3342B", .95, 1), *mulher(.95, .2, "#D3506A", .9, 3)], TR, NOITE)
seq(c, ("ivo", 81.2, "casa8", (.4, .5, 1.03), (.55, .5, 1.25)))
seq(c, ("menina", 88.8, "leide", (.5, .16, 1.0), (.5, .1, 1.08)))
cena(c, "ovo", 97.2, [1.2, 2.0, 3.8], [-.15, 1.7, 3.0], [0, .7, 0], [parede("#3A3450"), *mesa(0, 0, 2.2, 1.2, .6), cil(.36, .03, .3, [.1, .64, .1], "#F4F0E4"), bola(.12, [.1, .74, .1], "#FFF8EA"), *po(-.55, .645, .0, 34, .38, 11), *po(.35, .66, .3, 10, .16, 2, 91.4), cil(.12, .26, .1, [.8, .75, -.2], "#BFE0EE"), lz(0, -.5, 1.4, .6, 6, 3, AZ1)], MD, BREU)
c.tx = [T(.4, 2.8, "Devair, o dono", size=52), T(7.1, 8.4, "Por que brilha?", size=54), T(18.4, 20.0, "Não era enfeite", size=52), T(26.0, 28.4, "Pedra preciosa?", size=52), T(35.2, 37.7, "3 dias de visita", size=52), T(41.4, 43.6, "Grãos de arroz", size=52), T(61.1, 62.7, "Parecia cimento", size=52), T(63.0, 66.4, "Oito dias depois", size=50), T(77.0, 79.0, "24 de setembro", size=52), T(83.8, 87.0, "Leide, 6 anos", size=54)]
c.so += [S("subida", 4.2), S("impacto", 5.5), S("toque", 13.8), S("carimbo", 20.2), S("passagem", 33.9), S("clique", 38.4), S("toque", 53.2), S("impacto", 65.5), S("passagem", 72.6), S("impacto", 93.9)]
c.salva()

# 5 ================================================================ sem nome
c = Cap(5, 71.8, dict(already=4, alreadyPaid=[1]))
seq(c, ("gabi", 6.2, "gabi", (.5, .4, 1.0), (.5, .38, 1.2)))
cena(c, "hosp", 14.0, [-1.8, 1.8, 5.2], [.3, 1.5, 4.2], [0, .8, 0], [parede("#A9C4C0"), *cama(-.6, -.1, 1.15), *medico(1.1, .1, 1.75), bloco([.36, .5, .03], [1.35, .95, .5], "#F2EFE8"), *[bloco([.24, .03, .01], [1.35, 1.08 - i * .1, .52], "#6A6052") for i in range(4)]], CZ, LAB)
c.motion("alergia", 17.7, P("Carimbo", .5, .48, 1.4, texto="ALERGIA", corpo=92, giro=-6), **R)
seq(c, ("func", 20.3, "fvw", (.5, .35, 1.0), (.5, .3, 1.2)), ("vizinha", 23.4, "fv2", *A1), ("wag", 28.8, "wagner", (.6, .5, 1.35), (.5, .5, 1.05)))
cena(c, "medico", 34.4, [1.7, 1.8, 5.2], [-.3, 1.5, 4.3], [0, .95, 0], [parede("#A9C4C0"), *medico(-1.0, .1, 1.85, 3), *medico(0, -.2, 1.85, 1), *medico(1.0, .1, 1.85, 0), *[CARTAZ("?", x, 1.75, .1, .4, .4, 170, AZUL, fromMs=k(29.2 + i * .5)) for i, x in enumerate((-1.0, 0, 1.0))]], CZ, LAB)
c.motion("sinais", 41.1, P("ListaRiscada", y=.5, s=1.3, largura=640, itens=[dict(texto="Comida estragada", emMs=c.r(35.6), riscaMs=c.r(40.6)), dict(texto="Alergia", emMs=c.r(36.6), riscaMs=c.r(40.8)), dict(texto="Radiação", emMs=c.r(38.6))]), fundo="papel")
cena(c, "sangue", 48.1, [-1.4, 1.7, 4.6], [.3, 1.4, 3.6], [0, .9, 0], [parede("#3A1A22"), deitado(.42, 3.6, [0, .9, -.1], "#E9DCC4"), deitado(.26, 3.65, [0, .9, .12], "#8E2A32"), *[bola(.13, [round(-1.4 + i * .4, 2), round(.9 + .1 * (-1) ** i, 2), .36], "#E0303A", glow=.5, untilMs=k(42.6 + (i * 3 % 8) * .55)) for i in range(8)]], MD2, ALERTA)
c.foto("boato", 52.5, "centro", (.4, .5, 1.03), (.6, .5, 1.25), **V)
seq(c, ("cabelo", 58.1, "hgg", *A3))
cena(c, "conta", 67.4, [1.8, 1.8, 5.2], [-.2, 1.5, 4.0], [0, .95, 0], [parede("#4A4258"), *mulher(-1.35, .3, "#D3506A", 1.95, 3), *miolo(1.15, .6, -.3, .5, 0), *mesa(1.15, -.3, 1.0, .8, .56), *[p for i, x in enumerate((-.35, .15, .65)) for p in [bloco([.36, .46, .03], [x, 1.75, -1.2], "#F1EBD8", fromMs=k(62.4 + i * 1.1)), bola(.09, [x, 1.8, -1.17], PELE[i % 3], fromMs=k(62.4 + i * 1.1))]], *[bloco([.03, 1.0, .02], [round(-.2 + i * .45, 2), 1.25, -1.15], "#FF5A50", glow=.8, tilt=[dict(atMs=0, value=.75 - i * .25)], fromMs=k(65.4 + i * .3)) for i in range(3)]], MD, SALA)
seq(c, ("resposta", 71.8, "gabi", (.5, .42, 1.25), (.5, .4, 1.5)))
c.tx = [T(.6, 4.2, "Maria Gabriela", size=54), T(4.5, 6.0, "37 anos", size=54), T(18.0, 20.1, "Os funcionários", size=50), T(20.6, 23.2, "Vizinha, parentes", size=50), T(23.7, 28.4, "Doenças tropicais?", size=50), T(41.6, 44.5, "Por dentro", size=52), T(45.0, 47.8, "Não se vê", size=54), T(50.4, 52.3, "Um refrigerante?", size=50), T(54.4, 57.8, "O cabelo caía", size=52), T(69.4, 71.2, "Perto do brilho", size=54, color="secondary")]
c.so += [S("passagem", 9.0), S("carimbo", 14.6), S("toque", 29.2), S("toque", 29.7), S("toque", 30.2), S("clique", 35.6), S("clique", 36.6), S("impacto", 38.6), S("subida", 62.4), S("impacto", 69.4)]
pay(c, (2, 31.5)); c.salva()

# 6 ================================================================ o ônibus
c = Cap(6, 79.4, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("sumiu", 6.0, "fv3b", *A1), ("terceiro", 9.1, "papel", *A3))
cena(c, "saco", 20.9, [-1.8, 1.8, 5.4], [.3, 1.5, 4.0], [0, .75, 0], [*telhado(-1.9, "#6E7A84"), *sucata(-1.4, 8), *mulher(-1.05, .3, "#D3506A", 1.8, 3), *rapaz(1.05, .3, "#4C8FD6", 1.8, 1), *miolo(0, .02, .5, .8, 0, untilMs=k(14.4)), *[dict(i, fromMs=k(14.4)) for i in saco(0, .02, .5, 1.1)]], TR, TARDE)
cena(c, "onibus", 31.3, [2.0, 1.8, 6.4], [-.4, 1.4, 5.0], [0, .75, 0], [*predios(-1.8, 6, 9, .85, (.8, 1.7), ("#D9CBB2", "#C9A98A", "#B9C4C9", "#E0D2B4")), bloco([8, .04, 1.6], [0, .04, .6], "#4A4E55"), *[bloco([.5, .02, .06], [round(-3 + i * 1.2, 1), .07, 1.2], "#F2EFE8") for i in range(6)], *mov([*bus(-.8, .5, 1.05), *[bola(.12, [x, 1.1, 1.0], PELE[i % 4]) for i, x in enumerate((-2.1, -1.6, -.55, 0.0))], bola(.16, [-1.08, 1.06, 1.02], AZ2, glow=2.4)], 21.0, 31.6, 1.6), lz(0, 0, 1.6, 1.8, 3, 3, AZ1)], bx(8, 4.6, "#8A8F96"), TARDE)
c.foto("rota", 35.9, "mapa", (.45, .5, 1.05), (.52, .5, 1.7), **V)
cena(c, "mesa", 47.0, [1.7, 1.8, 5.0], [-.2, 1.5, 3.8], [0, .95, 0], [parede("#8E9C8A"), *mesa(0, .3, 2.4, 1.0, .62), *saco(0, .65, .3, .85), *mulher(-1.45, .2, "#D3506A", 1.9, 3), *civil(1.35, -.1, "#E9E4D4", 1.85, 3), CARTAZ("VIGILÂNCIA SANITÁRIA", 0, 1.82, -1.4, 2.4, .32, 130, "#2F6B4A")], MD, SALA)
cena(c, "cadeira", 58.4, [-2.0, 1.9, 5.8], [.2, 1.5, 4.0], [0, .85, 0], [*muro(-1.3), *cadeira(0, .2, 1.0), *[dict(i, fromMs=k(51.7)) for i in saco(0, .76, .2, .95)], modelo("lp.tree_fat", [2.6, .02, -.8], 1.8), *mato(-.7, 10)], TR, TARDE)
cena(c, "solta", 63.0, [1.5, 1.5, 4.0], [-.2, 1.3, 3.1], [0, .95, 0], [*muro(-1.3), *cadeira(0, .2, 1.0), *saco(0, .76, .2, .95), *[disco(round(.7 + i * .5, 2), .01, [0, 1.15, -.9], "#2F5F9E", glow=.25, fromMs=k(58.8 + i * .7)) for i in range(3)][::-1]], TR, BREU)
c.foto("prova", 69.7, "cadeira", (.5, .6, 1.0), (.5, .62, 1.22), **V)
c.foto("cano", 79.4, "cano", (.5, .5, 1.22), (.4, .5, 1.03), **V)
c.tx = [T(2.8, 5.8, "Já tinha sido vendida", size=48), T(6.3, 8.9, "28 de setembro", size=52), T(17.6, 20.7, "Mais de 20 quilos", size=52), T(21.2, 23.8, "De ônibus", size=56, color="secondary"), T(25.0, 28.2, "Queimou o ombro", size=50), T(40.9, 43.0, "\u201cEstá matando minha família\u201d", size=44), T(52.0, 54.0, "Uma cadeira", size=56), T(64.9, 67.6, "A foto real", size=54), T(70.8, 73.8, "Cano e concreto", size=52), T(77.6, 79.0, "E a cadeira", size=54)]
c.so += [S("passagem", 6.1), S("passagem", 14.4), S("motor", 21.0, durationMs=9500, volume=.5), S("toque", 32.2), S("impacto", 34.2), S("clique", 49.5), S("impacto", 52.0), S("subida", 60.6), S("impacto", 64.9), S("carimbo", 77.6)]
pay(c, (3, 56.4)); c.salva()

# 7 ================================================================ o aparelho
c = Cap(7, 73.1, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("medicos", 3.9, "corredor", (.5, .5, 1.0), (.5, .4, 1.25)), ("walter", 10.9, "walter", (.5, .14, 1.0), (.5, .16, 1.1)), ("detector", 15.1, "cintil", *A1))
cena(c, "agulha", 25.0, [.9, 1.6, 4.4], [-.2, 1.4, 3.3], [0, 1.25, 0], [*medidor(0, 1.3, 0, 1.0, ((15.3, .05), (17.0, .05), (17.4, 1), (19.3, .97), (19.6, 1), (21.2, .97), (21.5, 1), (24.0, .98), (24.3, 1)), "MÁX"), lz(0, 0, 2.0, 1.4, 6, 4, "#FF5A3A", fromMs=k(17.2))], MD2, SALA)
cena(c, "quebrado", 35.2, [-1.8, 1.8, 5.4], [.3, 1.5, 4.4], [0, .85, 0], [*predios(-1.8, 9, 9, .85, (.8, 1.6), ("#D9CBB2", "#C9A98A", "#B9C4C9")), *rapaz(-.5, .5, "#8FB4D9", 1.9, 1), bloco([.34, .24, .22], [-.2, .92, .8], "#5E6B4A"), bola(.05, [-.2, 1.08, .88], "#FF3B30", glow=3), *[bola(.05, [round(.6 + i * .42, 2), .09, .5], AZ2, glow=1.8, fromMs=k(30.4 + i * .3)) for i in range(6)], CARTAZ("80 M", 1.45, .75, .5, .9, .36, 150, AZUL, fromMs=k(32.8))], CZ, TARDE)
cena(c, "bomb", 47.4, [2.0, 1.9, 6.0], [-.3, 1.6, 4.8], [0, .8, .2], [*muro(-1.7), *bombeiros(-1.3, -.7, 1.0), *mov(bombeiro(.35, .7, 1.75), 42.6, 45.0, .55), *mov(saco(.75, .72, 1.0, .62), 42.6, 45.0, .55), *[dict(i, fromMs=k(45.3)) for i in rapaz(2.1, .7, "#8FB4D9", 1.8, 1)]], TR, TARDE)
cena(c, "rio", 53.3, [-1.7, 2.2, 5.2], [.3, 1.8, 4.2], [0, .3, .4], [bloco([8, .5, 1.4], [0, .2, -1.5], "#6E8E4A"), modelo("lp.tree_fat", [-2.4, .45, -1.4], 1.4), modelo("lp.tree_oak", [2.2, .45, -1.5], 1.6), *rio(.5), *[bola(.06, [-1.6, .13, .5], AZ2 if i % 2 else AZ1, glow=2.6, fromMs=k(48.0), moves=[dict(atMs=k(48.0), position=[-1.6, .13, .5]), dict(atMs=k(53.4), position=[round(-1.2 + i * .19, 2), .13, round(.5 + .6 * math.sin(i * 1.9), 2)])]) for i in range(22)]], bx(8, 4.6, "#7A5A3A"), NOITE)
seq(c, ("esvazia", 57.6, "policial", *A1), ("rua", 62.6, "carromed", *A4))
cena(c, "onibus", 67.5, [-2.0, 1.8, 6.2], [.3, 1.5, 5.0], [0, .8, 0], [*casa(-2.2, -1.1, 1.3, "#D9C9A8", False), *casa(2.4, -1.2, 1.2, "#E9E2D3", False), *bus(.2, .3, 1.0, cor="#2F5FA0"), *povo(1, 5, .42, 1.3, .3, ("#D3506A", "#4C8FD6", "#F2EFE8", "#3FA35B"), -2.3, 1.0), lz(0, 1.9, 1.0, 1.0, 5, 3, "#FFE0A0")], TR, NOITE)
seq(c, ("palavra", 73.1, "motoc", (.5, .35, 1.0), (.42, .22, 1.35)))
c.tx = [T(.4, 3.6, "29 de setembro", size=52), T(8.3, 10.7, "Walter Mendes, físico", size=48), T(12.9, 14.9, "Para achar urânio", size=50), T(17.1, 18.9, "No máximo", size=56, color="secondary"), T(25.2, 27.4, "Está quebrado?", size=52), T(40.8, 42.4, "Jogar no rio", size=54), T(45.6, 47.2, "Ele entrou na frente", size=48), T(49.9, 53.0, "Dissolve na água", size=52), T(57.8, 62.2, "Rua, muro, chão", size=52), T(71.7, 72.9, "Radiação", size=56, color="secondary")]
c.so += [S("clique", 15.3), S("impacto", 17.2), S("toque", 21.1), S("toque", 23.9), S("passagem", 28.5), S("motor", 35.4, durationMs=5000, volume=.5), S("impacto", 45.5), S("subida", 48.6), S("motor", 63.0, durationMs=4300, volume=.4), S("impacto", 71.7)]
c.salva()

# 8 ================================================================ o estádio
c = Cap(8, 71.9, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("estadio", 6.1, "estad", (.35, .5, 1.05), (.62, .5, 1.2)), ("cidade", 9.0, "grupo", *A1))
c.motion("mil", 12.8, P("Contador", .5, .48, 1.35, valor=112800, rotulo="pessoas medidas", durMs=2400))
seq(c, ("mede", 18.4, "medir", (.6, .5, 1.05), (.7, .55, 1.5)), ("fila", 21.6, "fila2", *A3))
seq(c, ("barraca", 24.7, "barraca", (.5, .5, 1.03), (.5, .6, 1.25)))
cena(c, "banho", 31.2, [-1.9, 2.0, 5.8], [.3, 1.7, 4.6], [0, .7, 0], [*estadio(), *tenda(-1.9, -.4, .95), *tenda(2.0, -.5, .9), *[cil(.2, .3, .17, [x, .22, .8], c0) for x, c0 in ((-.6, "#4C8FD6"), (0, "#D9A441"))], bloco([.3, .16, .2], [.6, .2, .8], "#F4F0E4"), CARTAZ("ÁGUA", -.6, .62, .8, .5, .2, 90, AZUL, fromMs=k(26.2)), CARTAZ("VINAGRE", 0, .62, .8, .56, .2, 90, AZUL, fromMs=k(26.8)), CARTAZ("SABÃO", .62, .62, .8, .52, .2, 90, AZUL, fromMs=k(27.6)), *tecnico(.0, -.3, 1.45), *rapaz(1.1, .1, "#F2F4F6", 1.4, 0)], CZ, TARDE)
c.globo("voo", 35.6, gc((30.5, -49, -17, .35, .2), (35.6, -45.4, -20.6, .3, .35)), (-20, -10), pins=[pin(GYN, "Goiânia", 31.3), pin(RIO, "Rio de Janeiro", 33.2)], routes=[rota(31.8, 35.2, GYN, RIO, cor="#7FE3F2")], clouds=lv((0, .12)), exposure=1.3)
cena(c, "medo", 47.0, [1.9, 1.8, 5.6], [-.3, 1.5, 4.6], [0, .85, 0], [parede("#5E4A5E"), bloco([1.3, 1.9, .12], [0, .95, -1.0], "#7A4E2E"), bola(.05, [.5, .95, -.9], OURO), CARTAZ("NÃO ENTRE", 0, 1.35, -.9, 1.1, .3, 120, VM, fromMs=k(39.8)), *mov(mulher(-.6, .6, "#D3506A", 1.7, 1), 42.6, 46.0, -.7), *mov(rapaz(.0, .75, "#F2C230", 1.15, 1), 42.6, 46.0, -.7), *mov(rapaz(1.0, .3, "#4C8FD6", 1.75, 3), 42.6, 46.0, 1.1)], MD, FRIO)
seq(c, ("maquinas", 50.7, "escava", *A1), ("casas", 55.7, "rua57a", *A3), ("caixas", 58.5, "caixa5", *A4))
cena(c, "coisas", 63.2, [-1.6, 2.0, 5.0], [.2, 1.7, 4.0], [0, .6, 0], [*muro(-1.5), *caixa(.9, -.2, .02, 1.3), *[dict(i, fromMs=k(58.6)) for i in cama(-1.6, -.4, .85)[:3]], *[dict(i, fromMs=k(59.5)) for i in camisa(-.3, 1.05, .1, "#D3506A", .7)], *[dict(i, fromMs=k(60.3)) for i in (cil(.12, .05, .12, [-.35, .1, 1.0], OURO, glow=.5), bola(.05, [-.35, .17, 1.0], "#E0435C", glow=.6))], *[dict(i, fromMs=k(61.1)) for i in (bloco([.6, .07, .42], [.45, .08, 1.1], "#7A2E3A"), bloco([.24, .02, .3], [.32, .125, 1.1], "#F1EBD8"), bloco([.24, .02, .3], [.6, .125, 1.1], "#F1EBD8"))]], TR, TARDE)
seq(c, ("lourdes", 66.5, "lourdes", (.6, .45, 1.03), (.68, .4, 1.3)), ("aviao", 71.9, "aviao", *A2))
c.tx = [T(.3, 4.2, "Lembra do estádio?", size=50), T(13.2, 16.2, "Mãos, pés, cabelo", size=50), T(18.7, 21.4, "249 contaminadas", size=54, color="secondary"), T(21.9, 24.4, "Dormiram no gramado", size=48), T(36.6, 39.4, "O segundo contágio: medo", size=46), T(51.0, 53.4, "41 casas vazias", size=52), T(54.0, 55.6, "7 derrubadas", size=54), T(63.5, 66.2, "Lourdes, a mãe", size=52), T(69.6, 71.4, "Ela não sabia", size=54)]
c.so += [S("toque", .3), S("subida", 9.0), S("impacto", 11.4), S("toque", 26.3), S("toque", 26.9), S("toque", 27.6), S("vento", 31.3, durationMs=4000), S("carimbo", 39.8), S("motor", 47.2, durationMs=3400, volume=.5), S("impacto", 54.2), S("clique", 58.6), S("clique", 59.5), S("clique", 60.3), S("clique", 61.1)]
c.salva()

# 9 ================================================================ os quatro nomes
c = Cap(9, 80.0, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("leide", 5.0, "leide", (.5, .1, 1.0), (.5, .1, 1.1)), ("hosp", 8.9, "marcilio", *A4), ("gabi", 13.7, "gabi", (.5, .4, 1.0), (.5, .38, 1.15)))
seq(c, ("israel", 19.3, "coroa", (.5, .5, 1.0), (.5, .45, 1.15)), ("chumbo", 24.8, "cabeca", (.5, .68, 1.2), (.5, .7, 1.0)))
seq(c, ("caixao", 29.4, "caixao", *A1), ("guind", 31.6, "bloco", *A3), ("cemit", 33.5, "mult", *A1), ("pedras", 39.1, "pedras", (.5, .5, 1.02), (.68, .5, 1.35)), ("mae", 45.0, "luto", (.5, .4, 1.0), (.5, .45, 1.16)))
c.motion("volta", 47.1, P("Calendario", .5, .5, 1.35, folhas=["23 OUT", "17 OUT", "10 OUT", "4 OUT"], durMs=1500, faixa="1987"))
seq(c, ("aeroporto", 50.2, "despede", (.5, .3, 1.0), (.5, .25, 1.18)), ("mascara", 62.7, "gabia", (.5, .33, 1.0), (.45, .3, 1.28)))
cena(c, "seela", 74.3, [1.8, 1.9, 6.6], [-.3, 1.7, 5.7], [0, .7, 0], [*deposito(), *[p for i, x in enumerate((-2.1, -1.4, 1.4, 2.1)) for p in ((rapaz if i % 2 else mulher)(x, .5 + .2 * (i % 2), ("#D3506A", "#4C8FD6", "#3FA35B", "#F2C230")[i], 1.6, i))], *[p for i, x in enumerate((-2.1, -1.4, 1.4, 2.1)) for p in po(x, .9, .85, 10, .16, i, 66.6 + i * 1.2)]], TR, BREU)
seq(c, ("fisico", 76.8, "walter", (.5, .16, 1.0), (.5, .2, 1.12)), ("quem", 80.0, "gabi", (.5, .4, 1.1), (.5, .38, 1.3)))
c.tx = [T(.3, 4.8, "Leide, 6 anos", size=54), T(9.2, 13.4, "Maria Gabriela, 37 anos", size=48), T(14.6, 16.8, "Israel, 22 anos", size=50), T(17.1, 19.2, "Admilson, 18 anos", size=50), T(27.2, 29.2, "700 quilos", size=56), T(34.0, 38.8, "Medo e pedras", size=52), T(47.4, 50.0, "4 de outubro", size=52), T(58.9, 62.4, "\u201cQueria que sarasse logo\u201d", size=46), T(74.6, 76.6, "Achou a radiação", size=50), T(77.2, 79.4, "Descobriu o acidente", size=50, color="secondary")]
c.so += [S("impacto", .2), S("passagem", 9.0), S("impacto", 24.9), S("vento", 32.0, durationMs=6000), S("passagem", 45.2), S("subida", 60.6), S("impacto", 76.9)]
c.salva()

# 10 =============================================================== 19 gramas
c = Cap(10, 60.3, dict(already=4, alreadyPaid=[1, 2, 3]))
cena(c, "colher", 6.0, [1.3, 1.9, 3.8], [-.3, 1.6, 2.9], [-.2, .5, 0], colher(0, .5, 0, 1.1), MD2, BREU)
c.motion("ton", 10.4, P("Balanca", .5, .5, 1.25, esquerda=txt("19 GRAMAS", 30), direita=txt("6 MIL TONELADAS", 26), pesos=[dict(atMs=0, peso=-.3), dict(atMs=c.r(7.6), peso=.85)], cor=OURO))
seq(c, ("terra", 13.0, "oito", *A1), ("tambores", 15.0, "tambores", *A3), ("pilha", 17.4, "pilha", *A1), ("radio", 22.4, "radio", (.5, .6, 1.02), (.5, .62, 1.3)))
seq(c, ("ninguem", 26.5, "caixas", *A4))
c.foto("deposito", 33.5, "deposito", *A1, **V)
seq(c, ("morro", 38.0, "morro", *A3))
cena(c, "corte", 49.5, [-1.8, 1.9, 5.8], [.3, 1.6, 4.6], [0, .75, 0], [*morro_corte(), *[CARTAZ(t, x, 2.0, .3, .92, .34, 130, AZUL, fromMs=k(a)) for t, x, a in (("30 ANOS", -1.3, 44.6), ("300 ANOS", .9, 47.8))]], bx(7.6, 4.6, "#6A4630"), TARDE)
seq(c, ("cidade", 53.5, "abadia", *A1))
cena(c, "bandeira", 60.3, [1.3, 1.8, 5.2], [-.2, 1.7, 4.5], [.1, 1.72, 0], [cil(.04, 2.7, .05, [-1.25, 1.35, 0], "#C9CCD2"), bloco([2.4, 1.4, .05], [0, 1.95, 0], "#F4F0E4"), *[bloco([.72, 1.4, .055], [d * .86, 1.95, .002], "#D3202B") for d in (-1, 1)], disco(.4, .03, [0, 1.95, .04], "#F2C230"), disco(.09, .04, [0, 1.95, .06], PRETO), *[bloco([.16, .24, .03], [round(.24 * math.cos(a), 3), round(1.95 + .24 * math.sin(a), 3), .065], PRETO, tilt=[dict(atMs=0, value=round(a - P2, 3))]) for a in (P2, P2 + math.tau / 3, P2 - math.tau / 3)], modelo("lp.tree_fat", [2.2, .02, -.9], 1.4)], bx(6.4, 4, "#6E9E4A"), TARDE)
c.tx = [T(2.7, 5.8, "19 gramas", size=56, color="secondary"), T(13.2, 15.0, "4 mil tambores", size=52), T(15.3, 17.2, "1.300 caixas", size=54), T(19.0, 22.2, "Virou peça de museu", size=48), T(24.6, 26.4, "Ninguém quis", size=54), T(29.8, 33.2, "Abadia de Goiás", size=50), T(36.4, 37.9, "Parece um parque", size=50), T(38.9, 42.0, "Embaixo", size=54), T(51.8, 53.3, "Virou cidade", size=54), T(55.2, 58.2, "Na bandeira", size=52)]
c.so += [S("toque", .2), S("impacto", 2.7), S("impacto", 8.0), S("clique", 13.2), S("clique", 15.2), S("passagem", 26.7), S("vento", 34.0, durationMs=4500), S("toque", 44.6), S("impacto", 47.8), S("carimbo", 58.5)]
c.salva()

# 11 =============================================================== tem que falar
c = Cap(11, 78.8, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("pena", 13.0, P("Dossie", codigo="1996", linhas=[dict(rotulo="CONDENADOS:", valor="cinco pessoas"), dict(rotulo="PENA:", valor="3 anos e 2 meses"), dict(rotulo="CUMPRIDA EM:", valor="serviço comunitário")], carimbo="SEM PRISÃO", carimboMs=c.r(9.4)), **R)
seq(c, ("devair", 17.5, "dep3", *A1), ("culpa", 23.5, "rua26", *A3))
cena(c, "rapazes", 28.4, [-1.8, 1.7, 5.4], [.3, 1.4, 4.4], [0, .7, 0], [*muro(-1.3), *carrinho(.5, .3, .95, False), *rapaz(-1.2, .3, "#4C8FD6", 1.75, 0), *rapaz(-.55, -.2, "#F2C230", 1.75, 1)], TR, TARDE)
seq(c, ("expo", 36.6, "expo", *A1), ("quatro", 41.9, "tumulos", *A3), ("familias", 48.5, "mural", *A1))
seq(c, ("terreno", 56.5, "dephoje", *A3), ("lourdes", 64.5, "lourdes", (.55, .45, 1.03), (.66, .4, 1.28)))
seq(c, ("erro", 70.8, "sala", (.5, .5, 1.15), (.5, .45, 1.0)))
cena(c, "final", 78.8, [1.0, 1.7, 5.4], [-.3, 1.5, 4.6], [.3, .8, 0], [parede("#26304A"), *mulher(-1.0, .3, "#D3506A", 1.9, 3), *mesa(.9, -.2, 1.1, .8, .56), *miolo(.9, .59, -.2, .52, 0)], MD, BREU)
c.tx = [T(20.8, 23.3, "7 anos depois", size=52), T(26.2, 28.2, "Sobreviveram", size=54), T(34.0, 36.4, "\u201cEstava abandonado\u201d", size=48), T(38.0, 39.3, "Oficial: 4", size=56), T(39.8, 41.8, "Associação: mais de 100", size=46), T(50.8, 53.6, "O ferro-velho, hoje", size=48)]
c.so += [S("carimbo", 9.4), S("passagem", 23.6), S("toque", 38.2), S("toque", 40.8), S("vento", 48.8, durationMs=6000), S("impacto", 62.4), S("subida", 72.0)]
c.salva()
