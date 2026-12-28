#!/usr/bin/env python3
"""Monta os storyboards de tetris-uniao-sovietica-c01..c12. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
MOS, BUD, TOQ, SEA = [37.6, 55.75], [19.04, 47.5], [139.7, 35.7], [-122.3, 47.6]
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, *itens):
    """(id, fim, filme, de, ate, desde, corta)"""
    for i, b, v, *m in itens: c.filme(i, b, v, *m, **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.25), (.5, .5, 1.03)], [(.58, .5, 1.06), (.44, .48, 1.24)], [(.5, .55, 1.04), (.5, .45, 1.26)]
PQ = [(.5, .5, 1.0), (.5, .5, 1.1)]
def rt(cy, z=1.0, cx=.5): return [(cx, cy, z), (cx, cy, z + .12)]
MD, MD2, CZ, NV = bx(6.8, 4.2, "#4A3A34"), bx(6.8, 4.2, "#33394A"), bx(7.4, 4.4, "#7E858F"), bx(7.4, 4.6, "#DDE6EE")
def cena(c, i, b, p, q, t, o, base, mood, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def reuniao(quem, *extra, cor="#5A5148"):
    """mesa da Elorg com quem está sentado do outro lado"""
    return [*sala(cor), *mesa(0, .35, 3.4, 1.0, .62), *beli(-1.25, -.35, 1.7), *quem, *[p for e in extra for p in e]]
def apto(): return [parede("#7A5E48"), *janela(1.7, 1.75), *mesa(0, .3, 1.5, .9, .6), *garrafa(-.05, .63, .15, .8), *copo(-.4, .63, .4), *copo(.4, .63, .4), *pajit(-1.0, .1, 1.75), *rog(1.0, .1, 1.75), lz(0, 0, 2.3, .6, 7, 4)]
def corrente(a, risca=None):
    n = [("STEIN", -2.1), ("MAXWELL", -.7), ("ATARI", .7), ("JAPÃO", 2.1)]
    return [p for i, (t, x) in enumerate(n) for p in [*elo(t, x, 1.55 - .16 * i, a[i], ("#5A5F6E", "#8E2A32", "#C98A1E", "#2E6E8E")[i], risca=risca[i] if risca else None), *([bloco([.34, .05, .05], [x - .7, 1.63 - .16 * i, 0], "#E9E4D4", tilt=[dict(atMs=0, value=-.35)], fromMs=k(a[i]))] if i else [])]]

# 1 ================================================================ gancho
c = Cap(1, 41.0, dict(lightAt=[22000, 25600, 28400, 31100]))
fl(c, ("kremlin", 3.6, "v_kremlin", *A1), ("rua", 7.5, "v_rua", *A2))
cena(c, "tres", 15.9, [2.0, 1.8, 7.2], [-.3, 1.6, 6.0], [0, 1.35, 0], [parede("#5E6B7A"), *porta(0, -1.45), *rog(-1.5, .5, 1.75, fromMs=k(8.7)), *stei(0, .75, 1.75, fromMs=k(9.4)), *kev(1.5, .5, 1.8, fromMs=k(10.1))], NV, FRIO)
cena(c, "sete", 21.9, [-1.6, 1.6, 7.0], [.3, 1.3, 6.2], [0, .75, 0], [parede("#26304A"), *[dict(i, untilMs=k(19.5)) for i in [cil(.42, .95, .42, [-1.4, .5, 0], "#22252B"), cil(.44, .05, .44, [-1.4, .72, 0], "#C9A24B"), *risco(-1.4, .6, .55, 1.3, fromMs=k(16.4))]], *[dict(i, untilMs=k(19.5), fromMs=k(17.5)) for i in [bloco([1.1, .8, .12], [1.3, .6, 0], "#A97F4E"), CARTAZ("SEGREDO", 1.3, .6, .08, .9, .26, 120), *risco(1.3, .6, .25, 1.3, fromMs=k(18.4))]], *[p for i, (f, x) in enumerate(zip("IOTSZLJ", (-2.55, -1.65, -.95, -.1, .8, 1.7, 2.6))) for p in cai(f, x, .05 + (.0 if i % 2 else .0), .2 * (i % 2), .22, 19.6 + i * .17, .55, 2.2)]], MD2, SALA)
seq(c, ("q1", 25.5, "ccentro", *A1), ("q2", 28.3, "sholo", *PQ), ("q3", 31.0, "c64", (.5, .55, 1.0), (.42, .5, 1.3)))
seq(c, ("promessa", 37.5, "b_pajcasa2", *rt(.3)))
cena(c, "qual", 41.0, [.4, 1.6, 5.8], [-.2, 1.5, 5.0], [0, 1.2, 0], [parede("#22283A"), *rog(-1.3, 0, 1.9), *stei(0, .2, 1.9), *kev(1.3, 0, 1.9), CARTAZ("?", 0, 1.95, 0, .6, .6, 210, AZUL, fromMs=k(38.6))], MD2, BREU)
c.tx = [T(.9, 3.4, "Moscou, 1989", size=54), T(8.9, 11.2, "Três homens", size=54), T(14.0, 15.8, "A mesma coisa", size=52), T(20.6, 21.9, "Sete pecinhas", size=54, color="secondary"), T(22.2, 25.3, "Pararam um centro?", size=52), T(25.8, 28.1, "Sem dono?", size=56), T(28.7, 30.8, "Um teclado?", size=56), T(33.6, 37.2, "Dez anos sem receber", size=48)]
c.so += [S("vento", .1, durationMs=6500), S("passagem", 7.6), S("clique", 8.7), S("clique", 9.4), S("clique", 10.1), S("impacto", 16.4), S("impacto", 18.4), *[S("clique", 20.1 + i * .17) for i in (0, 2, 4, 6)], S("toque", 22.1), S("toque", 25.7), S("toque", 28.5), S("impacto", 31.1), S("subida", 37.7)]
c.salva()

# 2 ================================================================ a mesa da meia-noite
c = Cap(2, 64.8, dict(already=4))
c.globo("onde", 4.7, gc((0, 30, 48, .9, .2), (4.6, 37.6, 55.7, .25, .3)), (20, 10), clouds=lv((0, .15)), exposure=1.25)
seq(c, ("paj", 9.5, "cozinha", *rt(.3, 1.0, .55)), ("academia", 14.7, "b_quadro", *A3))
cena(c, "noite", 21.6, [2.0, 1.8, 6.0], [-.3, 1.5, 4.6], [0, .95, 0], [parede("#3A3F55"), *janela(-2.1, 1.8), *[p for x, z in ((-1.9, -.5), (1.9, -.5)) for p in (*mesa(x, z, 1.2, .7, .56), *monitor(x, .58, z, .7, jogo=False, tela="#1A1F26"), *cad(x + .1, z + .75, "#5A3E2A", .8))], *mesa(0, .1, 1.5, .8, .6), *monitor(-.1, .62, -.05, .9), *teclado(-.1, .67, .38, .42), *pajit(1.05, .35, 1.7), lz(0, -.1, 1.3, .9, 6, 3, "#6BE39A")], MD2, NOITE)
seq(c, ("voz", 26.0, "e602", *A1))
cena(c, "escuta", 32.1, [-1.5, 1.7, 4.6], [.2, 1.5, 3.6], [0, 1.0, 0], [parede("#3A2A30"), *mesa(0, .2, 1.6, .9, .6), bloco([.8, .16, .5], [0, .72, .2], PRETO), cil(.12, .1, .12, [0, .85, .2], "#26282E"), bloco([.95, .12, .16], [0, .95, .2], "#26282E", moves=[dict(atMs=0, position=[0, .95, .2])]), *[bola(.12, [d, .95, .2], "#26282E") for d in (-.42, .42)], bola(.07, [.3, .82, .47], "#FF3B30", glow=4, fromMs=k(28.4)), lz(0, .3, 1.2, .9, 9, 3, "#FF3B30", fromMs=k(28.4)), *[bloco([.05, h, .04], [round(-1.0 + i * .22, 2), 1.95, -1.3], "#FF5A50", glow=1, fromMs=k(28.6 + i * .12)) for i, h in enumerate((.2, .5, .9, .4, .75, 1.0, .5, .8, .3, .15))]], MD, SALA)
seq(c, ("escondido", 34.6, "b_corredor", *A4))
fl(c, ("loja", 43.2, "v_pecas", *PQ))
seq(c, ("caixa", 46.1, "pentob", *A4))
cena(c, "tira", 54.1, [1.2, 1.7, 5.2], [-.2, 1.5, 4.3], [.1, 1.2, 0], [parede("#3A3450"), *cubo(-.9, 1.1, 0, .44, "#F0892B"), *cubo(-.46, 1.1, 0, .44, "#F0892B"), *cubo(-.02, 1.1, 0, .44, "#F0892B"), *cubo(.42, 1.1, 0, .44, "#F0892B"), *anda(cubo(.86, 1.1, 0, .44, "#E0453A"), (0, 0, 0, 0), (52.9, 0, 0, 0), (53.5, 1.3, -.6, .3), (53.9, 1.7, -.86, .4)), CARTAZ("5", -.0, 1.72, 0, .6, .6, 210, VM, untilMs=k(53.1)), CARTAZ("4", -.0, 1.72, 0, .6, .6, 210, "#3F9A4C", fromMs=k(53.1))], MD2, SALA)
cena(c, "formatos", 59.8, [-1.4, 1.7, 6.6], [.2, 1.5, 5.8], [0, 1.2, 0], [parede("#26304A"), *[p for i, (f, x, y) in enumerate((("I", -1.9, 1.75), ("O", -.35, 1.6), ("T", .75, 1.6), ("S", 2.0, 1.6), ("Z", -1.5, .55), ("L", .1, .55), ("J", 1.6, .55))) for p in pec(f, x, y, 0, .29, fromMs=k(54.4 + i * .28))]], MD2, SALA)
cena(c, "caem", 64.8, [1.6, 1.9, 6.0], [-.2, 1.7, 5.0], [0, 1.4, 0], [parede("#1E2740"), *poco(0, 0, 3.0, 2.9), *base_pilha(alturas=(2, 2, 1, 1, 1, 0, 0, 1, 2, 2)), *cai("O", .15, .1, 0, .3, 60.2, 2.4, 2.6), *cai("L", -.9, .4, 0, .3, 62.4, 1.8, 2.5)], MD2, SALA)
c.tx = [T(2.2, 4.6, "Moscou, 1984", size=54), T(5.2, 7.4, "Alexey Pajitnov", size=54), T(7.6, 9.4, "28 anos", size=56), T(12.6, 14.6, "Falta mesa", size=56), T(16.4, 18.4, "Até a meia-noite", size=52), T(22.8, 25.8, "Entender a voz humana", size=48), T(33.0, 34.5, "Joguinhos", size=56), T(40.0, 43.0, "12 peças de 5", size=54), T(55.3, 57.0, "Sete formatos", size=54), T(62.2, 64.4, "Elas caem", size=56, color="secondary")]
c.so += [S("toque", 2.2), S("clique", 16.4), S("impacto", 28.4), S("clique", 33.1), S("clique", 40.0), S("impacto", 53.0), *[S("clique", 54.4 + i * .28) for i in range(7)], S("passagem", 59.9), S("impacto", 62.6)]
c.salva()

# 3 ================================================================ colchetes
c = Cap(3, 81.2, dict(already=4))
seq(c, ("e60", 6.5, "e60", *A1))
fl(c, ("placa", 8.6, "v_tela", *PQ))
seq(c, ("colchetes", 14.8, "versao1", (.5, .62, 1.0), (.5, .7, 2.6)))
fl(c, ("enche", 19.8, "v_tela2", *PQ))
cena(c, "linha", 23.6, [1.2, 1.8, 5.4], [-.2, 1.5, 4.4], [0, 1.1, 0], [parede("#1E2740"), *poco(0, 0, 3.0, 2.6), *[p for i in range(10) for p in cubo(round((i - 4.5) * .3, 2), .25, 0, .3, list(CORP.values())[i % 7], untilMs=k(21.9))], *[p for i in range(10) for p in [bloco([.3, .3, .3], [round((i - 4.5) * .3, 2), .25, 0], "#FFFFFF", glow=2.4, fromMs=k(21.9), untilMs=k(22.25))]], *mov([dict(p, position=[p["position"][0], p["position"][1] + .3, p["position"][2]]) for p in base_pilha(alturas=(1, 2, 2, 1, 0, 0, 1, 1, 2, 1))], 22.25, 22.45, 0, -.3)], MD2, SALA)
cena(c, "nome", 30.6, [-1.5, 1.7, 5.2], [.2, 1.5, 4.3], [0, 1.15, 0], [parede("#3A3450"), *pec("T", -1.25, .75, 0, .34, fromMs=k(25.6)), CARTAZ("TETRA", -1.25, 1.85, 0, 1.5, .42, 150, AZUL, fromMs=k(25.6)), bola(.34, [1.25, 1.05, 0], "#D8E84A", glow=.3, fromMs=k(27.9)), bloco([.7, .03, .03], [1.25, 1.05, .33], "#F4F6E4", fromMs=k(27.9), tilt=[dict(atMs=0, value=.5)]), CARTAZ("TÊNIS", 1.25, 1.85, 0, 1.5, .42, 150, "#3F9A4C", fromMs=k(27.9))], MD2, SALA)
fl(c, ("pronto", 35.2, "v_tv", *PQ))
seq(c, ("gruda", 37.5, "b_pccaixa", *A1), ("dupla", 40.2, "dos2", *PQ), ("cor", 43.4, "pc85", *PQ), ("disco", 46.9, "flop", *A3))
fl(c, ("avenida", 50.7, "v_avenida", *A1))
seq(c, ("diretor", 56.0, "b_diretor", *rt(.3, 1.0, .25)))
fl(c, ("semfim", 63.9, "j_nes2", *PQ))
cena(c, "culpa", 67.3, [.6, 1.6, 4.6], [-.2, 1.5, 3.9], [0, 1.0, 0], [parede("#26304A"), *pec("Z", .85, .05, 0, .42), host("padrao", [-.75, 0, .2], (0, "em_panico"), (64.0, "apontando"), scale=.95, lit=.15)], MD2, SALA)
cena(c, "instituto", 73.5, [2.0, 2.2, 6.2], [-.3, 1.9, 5.0], [0, .85, 0], [parede("#A9C4C0"), *[p for x, z in ((-2.0, -.5), (0, -.5), (2.0, -.5), (-1.1, .7), (1.1, .7)) for p in (*mesa(x, z, 1.2, .7, .56), *monitor(x, .58, z - .05, .7), *homem(x + .1, z + .62, "#F2F4F6", 1.35, int(x * 3) % 4))]], CZ, LAB)
cena(c, "apaga", 76.7, [1.6, 1.9, 5.6], [.2, 1.6, 4.6], [0, .85, 0], [parede("#2A3452"), *janela(-2.2, 1.9), *[p for i, x in enumerate((-1.9, 0, 1.9)) for p in (*mesa(x, -.4, 1.2, .7, .56), *monitor(x, .58, -.45, .8, apaga=74.6 + i * .5))], *homem(.95, .7, "#E9E4D4", 1.7, 1, cab="#6E6A64")], MD2, NOITE)
c.motion("frase", 81.2, P("Baloes", .5, .48, 1.3, itens=[dict(texto="Não consigo mais viver com o seu Tetris", lado="e", emMs=c.r(78.2))], largura=760, corpo=42), **R)
c.tx = [T(.6, 3.0, "Elektronika 60", size=54), T(7.0, 8.5, "Só letras e sinais", size=50), T(11.8, 14.6, "Dois colchetes", size=54, color="secondary"), T(17.0, 19.6, "Enche em segundos", size=50), T(30.9, 33.0, "Três semanas", size=54), T(38.0, 40.1, "Mais dois amigos", size=52), T(41.2, 43.3, "Agora com cor", size=54), T(45.0, 46.8, "De graça", size=56), T(47.4, 50.5, "Sem loja de programas", size=48), T(54.0, 55.9, "Trabalho parado", size=52, color="secondary"), T(57.4, 60.0, "Não tem final", size=54), T(61.4, 63.6, "Só perder mais tarde", size=48)]
c.so += [S("clique", 11.6), S("impacto", 13.4), S("subida", 21.0), S("impacto", 21.9), S("toque", 25.6), S("toque", 27.9), S("passagem", 30.8), S("clique", 41.0), S("clique", 45.0), S("impacto", 54.0), S("passagem", 67.5), S("clique", 74.6), S("clique", 75.1), S("impacto", 75.6), S("toque", 78.2)]
pay(c, (1, 54.2)); c.salva()

# 4 ================================================================ vendeu sem ter
c = Cap(4, 77.0, dict(already=4, alreadyPaid=[1]))
c.globo("rota", 8.5, gc((0, 37, 55, .5, .3), (3.5, 32, 53, .45, .35), (8.4, 20, 47.8, .3, .3)), (20, 10), routes=[rota(1.2, 6.4, MOS, BUD)], pins=[pin(MOS, "Moscou", .4), pin(BUD, "Budapeste", 6.2)], clouds=lv((0, .12)), exposure=1.25)
fl(c, ("carro", 11.8, "v_steincarro", *PQ))
seq(c, ("stein", 14.3, "steinrec", *rt(.3, 1.0, .75)))
passos = [(14.4, -2.4, 0, .5), (18.3, .2, 0, .5), (19.2, 2.2, 0, .5), (20.4, .3, 0, .5), (21.3, 2.0, 0, .5), (22.3, .55, 0, .2)]
cena(c, "volta", 25.3, [-1.4, 1.8, 6.2], [.3, 1.6, 5.0], [0, .95, 0], [parede("#8E7A5E"), *mesa(-.2, -.7, 1.4, .8, .6), *monitor(-.3, .62, -.75, .95), *anda(stei(0, 0, 1.75), *[(a, x, y, z) for a, x, y, z in passos])], MD, SALA)
cena(c, "carimbos", 32.0, [1.7, 1.8, 5.2], [-.2, 1.6, 4.3], [0, 1.1, 0], [*sala("#5A5148"), *mesa(0, .4, 3.0, .9, .6), *[p for i in range(5) for p in folha(round(-1.4 + i * .7, 2), 1.15, .45, .58, .8, 4, fromMs=k(25.8 + i * .5))], *[CARTAZ("AGUARDE", round(-1.4 + i * .7, 2), .98, .5, .54, .17, 70, "#C9261E", fromMs=k(28.6 + i * .6)) for i in range(5)]], MD, SALA)
c.motion("conversa", 38.0, P("Baloes", .5, .48, 1.3, itens=[dict(texto="Sim, tenho interesse", lado="e", emMs=c.r(33.4)), dict(texto="Fechado!", lado="d", emMs=c.r(36.8))], largura=700, corpo=46), **R)
seq(c, ("vende", 42.5, "ad", *PQ))
fl(c, ("bandeira", 48.0, "v_bandeira", *PQ))
fl(c, ("magnata", 50.9, "v_maxtel", *PQ))
cena(c, "vazio", 55.5, [-1.2, 1.9, 4.6], [.2, 1.7, 3.7], [0, .95, 0], [*sala("#4A4038", False), *mesa(0, .2, 2.0, 1.0, .6), bloco([1.0, .04, .75], [0, .64, .2], "#A97F4E"), bloco([1.0, .75, .04], [0, 1.0, -.17], "#B98C58"), CARTAZ("CONTRATO", 0, 1.05, -.13, .85, .24, 110), *risco(0, .98, .4, .7, fromMs=k(53.4)), *stei(-1.3, -.2, 1.7)], MD, SALA)
cena(c, "vizinho", 59.7, [1.7, 1.7, 5.6], [-.2, 1.5, 4.6], [0, .95, 0], [*casa(.9, -.7, 1.9, "#E9D9B8"), bloco([1.6, .06, .06], [-1.7, .8, .4], "#8A5A34"), *[bloco([.07, .9, .07], [round(-2.4 + i * .28, 2), .45, .4], "#F2EFE8") for i in range(6)], *homem(-1.5, -.1, "#3FA35B", 1.5, 1, cab="#B9B4AC"), CARTAZ("ALUGA-SE", .1, .62, .8, 1.1, .34, 140, "#C9261E", fromMs=k(56.6)), bloco([.05, .5, .05], [.1, .25, .76], "#6B4830", fromMs=k(56.6)), host("explorador", [1.75, 0, .7], (0, "apontando"), (57.4, "parado"), scale=.75, lit=.15)], bx(7.4, 4.4, "#5E8E45"), SALA)
seq(c, ("lojas", 64.7, "b_loja", *A1), ("igreja", 68.4, "tengenbox", (.5, .35, 1.1), (.5, .3, 1.5)))
seq(c, ("cortina", 72.7, "b_artigo", *A4))
fl(c, ("desfile", 77.0, "v_desfile", *PQ))
c.tx = [T(4.4, 6.0, "1986", size=56), T(12.0, 14.2, "Robert Stein, Londres", size=48), T(23.8, 25.2, "Não levanta mais", size=52), T(29.0, 31.8, "Semanas de espera", size=52), T(40.8, 42.4, "Uma americana", size=54), T(43.0, 45.6, "E uma inglesa", size=54), T(49.2, 50.8, "Robert Maxwell", size=54), T(60.4, 63.4, "Janeiro de 1988", size=54), T(66.6, 68.2, "Letra virada", size=56), T(74.8, 76.8, "Ninguém assinou", size=52, color="secondary")]
c.so += [S("passagem", 1.4), S("toque", 6.2), S("clique", 18.4), S("clique", 20.5), S("clique", 22.3), *[S("carimbo", 28.6 + i * .6) for i in range(5)], S("toque", 33.4), S("impacto", 36.8), S("impacto", 53.4), S("toque", 56.6), S("passagem", 59.9), S("impacto", 74.8)]
c.salva()

# 5 ================================================================ de quem é
c = Cap(5, 75.4, dict(already=4, alreadyPaid=[1]))
seq(c, ("dono", 2.8, "dos0", *PQ), ("praca", 6.5, "redsq", *A1), ("sonho", 9.9, "paj", *PQ))
cena(c, "chefe", 16.4, [-1.8, 1.8, 5.8], [.3, 1.6, 4.6], [0, 1.1, 0], [*sala("#5A5148"), *mesa(.2, .1, 1.6, .9, .6), *monitor(.2, .62, 0, 1.0), *pajit(-1.4, .2, 1.75), *homem(1.7, .1, "#3A3F4C", 1.8, 1, cab="#B9B4AC", gravata="#A83A32"), CARTAZ("DO ESTADO", .2, 1.85, .2, 1.7, .44, 150, "#C9261E", fromMs=k(15.0))], MD, SALA)
cena(c, "dezanos", 23.5, [1.5, 1.7, 4.8], [-.2, 1.5, 3.9], [0, .95, 0], [*sala("#4A4038", False), *cofre(0, 0, 1.25), CARTAZ("10 ANOS", 0, 1.3, .72, 1.6, .44, 150, AZUL, fromMs=k(20.2)), *pec("T", 1.6, .05, .3, .26), *pec("L", -1.6, .05, .3, .26)], MD, SALA)
seq(c, ("elorg", 29.2, "elorg", *PQ), ("lojas", 33.5, "b_loja", *A3), ("assina", 37.9, "b_assin", *A4), ("papel", 41.4, "b_contrato0", *A1), ("sopc", 44.5, "ec", (.5, .3, 1.0), (.5, .3, 1.15)))
cena(c, "corrente", 54.0, [1.4, 1.9, 7.4], [-.2, 1.7, 6.6], [0, 1.3, 0], [parede("#26304A"), *corrente((44.8, 47.8, 50.2, 53.0))], MD2, SALA)
seq(c, ("flip", 55.9, "arcade", *PQ), ("casa", 57.9, "hvc", *A4))
cena(c, "prego", 63.1, [-1.2, 1.9, 6.0], [.2, 1.7, 4.8], [0, 1.4, 0], [parede("#6B5A4A"), cil(.05, .3, .05, [0, 2.45, -1.3], "#C9CCD2", tilt=[dict(atMs=0, value=.35)]), bola(.09, [.05, 2.6, -1.28], "#E9E4D4"), bloco([.03, .4, .03], [0, 2.2, -1.25], "#E9E4D4"), *[p for i, (t, cr) in enumerate((("STEIN", "#5A5F6E"), ("MAXWELL", "#8E2A32"), ("ATARI", "#C98A1E"), ("JAPÃO", "#2E6E8E"))) for p in [*elo(t, 0, 1.9 - i * .48, None, cr, -1.2, 1.5), bloco([.03, .14, .03], [0, 1.66 - i * .48, -1.2], "#E9E4D4")]]], MD, SALA)
fl(c, ("moscou", 67.9, "v_moscou", *A1, 11))
seq(c, ("belikov", 73.2, "belikov", *rt(.3)))
cena(c, "vazia", 75.4, [.9, 1.8, 3.8], [-.1, 1.6, 3.2], [0, .85, 0], [*sala("#4A4038", False), *mesa(0, .2, 1.9, 1.0, .6), bloco([1.0, .04, .75], [0, .64, .2], "#A97F4E"), bloco([1.0, .75, .04], [0, 1.0, -.17], "#B98C58"), CARTAZ("TETRIS", 0, 1.05, -.13, .8, .24, 110, AZUL), *moeda(.1, .69, .3, 1)], MD, SALA)
c.tx = [T(.5, 2.7, "Sem dono?", size=56), T(3.4, 6.3, "União Soviética", size=54), T(21.0, 23.3, "Guarde esse prazo", size=50), T(28.0, 29.1, "Elorg", size=58), T(33.9, 37.6, "Maio de 1988", size=54), T(42.4, 44.3, "Só computadores", size=54, color="secondary"), T(54.3, 55.8, "Fliperama", size=56), T(56.2, 57.8, "Videogame", size=56), T(68.2, 71.0, "Nikolai Belikov", size=54)]
c.so += [S("toque", .3), S("carimbo", 15.0), S("impacto", 20.2), S("passagem", 23.8), S("clique", 36.0), S("impacto", 42.4), *[S("clique", a) for a in (44.8, 47.8, 50.2, 53.0)], S("impacto", 61.2), S("passagem", 63.4), S("impacto", 73.5)]
pay(c, (2, 15.2)); c.salva()

# 6 ================================================================ o turista
c = Cap(6, 70.9, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("porta", 2.2, "b_porta", *A4), ("rogers", 6.0, "b_rogfoto", *rt(.3, 1.0, .45)), ("japao", 8.8, "rogers", *rt(.3, 1.0, .35)), ("feira", 14.1, "b_usatela", *PQ))
cena(c, "naosai", 16.4, [1.2, 1.6, 4.2], [-.1, 1.5, 3.6], [0, 1.0, 0], [parede("#5B4A6B"), *mesa(.6, -.2, 1.2, .8, .6), *monitor(.6, .62, -.25, .95), *rog(-.5, .3, 1.85)], MD2, SALA)
cena(c, "segredo", 24.7, [-1.5, 1.8, 4.6], [.2, 1.5, 3.4], [0, .95, 0], [parede("#26304A"), *mesa(0, .1, 1.6, .9, .4), *gameboy(0, .43, .1, .95), *mov([bloco([1.1, 1.35, .7], [0, 1.1, .12], "#8E2A32"), bola(.1, [0, 1.8, .12], "#C9A24B")], 18.8, 20.4, 0, 2.6), lz(0, 0, 1.6, 1.4, 7, 3, "#C8E86A", fromMs=k(19.6))], MD2, SALA)
seq(c, ("chefe", 28.3, "linara", *rt(.12)))
cena(c, "todos", 34.2, [1.6, 2.0, 6.6], [-.2, 1.7, 5.6], [0, .9, 0], [parede("#3A3450"), *[p for i in range(3) for p in homem(-2.1 + i * .55, .2 + .3 * (i % 2), ("#D3342B", "#3F6FD9", "#D3342B")[i], 1.1, i, cab=("#8A5A34", CAB, "#C9A24B")[i])], *[dict(p, fromMs=k(31.5 + (j % 4) * .4)) for j, (x, z, cr, e, cb) in enumerate(((.4, .5, "#D3506A", 1.6, "#5A3A24"), (.95, .1, "#4C8FD6", 1.7, CAB), (1.5, .5, "#B45BD9", 1.5, "#B9B4AC"), (2.05, .1, "#3A4C66", 1.75, "#6E6A64"), (2.6, .5, "#F2C230", 1.1, CAB), (.75, 1.0, "#4FBF5B", 1.1, "#8A5A34"), (1.8, 1.0, "#F0892B", 1.5, "#17130F"))) for p in homem(x, z, cr, e, j, cab=cb)], CARTAZ("MARIO", -1.55, 1.75, 0, 1.2, .36, 140, "#C9261E"), CARTAZ("TETRIS", 1.55, 2.05, -.2, 1.5, .4, 140, AZUL, fromMs=k(31.4))], MD2, SALA)
seq(c, ("enrola", 37.9, "b_st2", *rt(.3, 1.0, .45)))
fl(c, ("aviao", 40.9, "v_aviao", *PQ))
cena(c, "visto", 47.1, [1.4, 1.7, 4.8], [-.2, 1.5, 3.8], [0, .95, 0], [*sala("#5E6B7A", False), *mesa(0, .3, 2.4, .9, .6), bloco([1.1, .05, .8], [-.4, .65, .35], "#2A3F6E"), CARTAZ("TURISTA", -.4, 1.1, .4, 1.2, .36, 140, "#2F6B4A", fromMs=k(42.6)), bloco([.75, .5, .3], [1.5, .3, .8], "#8A5A34"), *rog(1.35, -.2, 1.8), CARTAZ("NEGÓCIO", -.4, 1.62, .4, 1.2, .3, 120, "#5A5F6E", fromMs=k(43.7)), *risco(-.4, 1.62, .55, .6, fromMs=k(45.7))], MD, SALA)
fl(c, ("hotel", 51.5, "v_rogers", *PQ), ("rua", 55.6, "v_dirige", *PQ), ("bate", 59.1, "v_elorg", *PQ))
cena(c, "pensa", 68.4, [-1.7, 1.8, 5.8], [.3, 1.6, 4.6], [0, 1.1, 0], [*sala("#5A5148"), *mesa(-.4, .3, 1.8, .9, .62), *beli(-.4, -.4, 1.85), *[p for i, (t, a, cr) in enumerate((("STEIN", 60.6, "#5A5F6E"), ("MAXWELL", 61.4, "#8E2A32"), ("ROGERS", 64.9, "#2F6B4A"))) for p in elo(t, 1.75, 2.1 - i * .58, a, cr, -.6, 1.4)]], MD, SALA)
seq(c, ("amanha", 70.9, "b_porta", *A2))
c.tx = [T(2.6, 5.8, "Henk Rogers", size=54), T(6.3, 8.6, "Jogos, no Japão", size=52), T(12.2, 14.0, "Simples demais?", size=52), T(22.7, 24.5, "Game Boy", size=58, color="secondary"), T(36.4, 37.8, "Stein enrolava", size=52), T(38.8, 40.8, "Comprou a passagem", size=48), T(49.8, 51.3, "Ninguém sabe", size=54), T(55.9, 58.8, "Sem convite", size=54), T(68.9, 70.4, "Volte amanhã", size=54)]
c.so += [S("impacto", .7), S("subida", 18.7), S("impacto", 20.4), S("passagem", 31.4), S("motor", 38.2, durationMs=2600, volume=.4), S("carimbo", 42.6), S("impacto", 45.7), S("motor", 51.8, durationMs=3500, volume=.4), S("impacto", 55.7), S("clique", 60.6), S("clique", 61.4), S("impacto", 64.9)]
c.salva()

# 7 ================================================================ a caixa vermelha
c = Cap(7, 80.6, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "explica", 10.1, [1.9, 1.9, 6.0], [-.3, 1.7, 4.8], [0, 1.05, 0], reuniao(rog(.6, -.35, 1.75), pajit(2.0, -.5, 1.7)), MD, SALA)
fl(c, ("barba", 15.3, "v_pajneve", *PQ), ("noite", 18.6, "v_noite2", *PQ))
cena(c, "vodca", 25.3, [-1.5, 1.8, 5.0], [.2, 1.6, 3.9], [0, 1.0, 0], apto(), MD, SALA)
seq(c, ("dois", 27.4, "rogpaj", *rt(.35)), ("assina", 33.2, "pajrog", *rt(.45)), ("vida", 35.2, "b_rogers89", *rt(.3, 1.05, .8)))
cena(c, "presente", 41.8, [1.5, 1.8, 4.8], [-.1, 1.6, 3.5], [0, 1.0, .2], [*sala("#5A5148"), *mesa(0, .35, 2.4, 1.0, .62), *rog(.95, -.2, 1.8), bloco([.6, .42, .24], [.5, .85, .3], "#5A3A24"), *mov(caixav(.5, .7, .3, 1.0), 37.8, 39.3, -.65, .0, .25), lz(0, -.1, 1.6, 1.2, 5, 2.5, "#FF8A7A", fromMs=k(38.6))], MD, SALA)
seq(c, ("bps", 45.6, "bpsbox", *A4), ("pilha", 47.9, "fccart", *PQ), ("gela", 51.7, "b_caixa3", (.5, .5, 1.03), (.5, .5, 1.3)), ("oque", 55.8, "b_belikov", *rt(.25)))
cena(c, "volta", 63.2, [-1.4, 1.9, 7.4], [.2, 1.7, 6.7], [0, 1.3, 0], [parede("#26304A"), *corrente((55.9, 55.9, 55.9, 55.9)), *[dict(p, fromMs=k(a), untilMs=k(b)) for x, y, a, b in ((.7, 1.23, 55.9, 57.4), (-.7, 1.39, 57.4, 58.7), (-2.1, 1.55, 58.7, 60.4)) for p in [bola(.12, [x, y + .45, .1], "#F2C230", glow=2.4)]], *risco(-2.1, 1.55, .2, .8, fromMs=k(61.0))], MD2, SALA)
cena(c, "pirata", 68.9, [1.5, 1.8, 6.0], [-.1, 1.6, 5.2], [.2, 1.2, 0], [*sala("#5A4440"), *mesa(0, .55, 1.4, .7, .6), *caixav(0, .63, .55, .9), *rog(0, -.35, 1.85), *beli(-1.5, .1, 1.8), *homem(1.5, .1, "#4A5B52", 1.8, 1, cab="#B9B4AC", gravata="#A83A32"), *homem(2.4, -.4, "#3A3F4C", 1.7, 1, cab=CAB, gravata="#2E6E8E"), CARTAZ("PIRATA", 0, 1.98, -.3, 1.4, .42, 150, "#C9261E", fromMs=k(65.8))], MD, ALERTA)
cena(c, "cheque", 75.5, [-1.0, 2.0, 4.0], [.2, 1.8, 3.1], [0, .95, .1], [*sala("#4A4038", False), *mesa(0, .2, 2.4, 1.1, .62), bloco([1.7, .72, .03], [0, 1.05, .15], "#DDEBD8", fromMs=k(70.8)), CARTAZ("US$ 40.000", .1, 1.1, .18, 1.35, .3, 150, "#2F6B4A", fromMs=k(72.3)), bloco([.6, .02, .01], [.4, .8, .18], "#26324E", fromMs=k(71.4)), *caixav(-1.0, .65, -.05, .7)], MD, SALA)
fl(c, ("primeira", 80.6, "v_basilio", *A1))
c.tx = [T(5.0, 7.1, "Sem pressionar", size=52), T(13.9, 15.1, "Pajitnov", size=56), T(19.6, 21.3, "Falando de jogos", size=50), T(27.8, 30.2, "21 de fevereiro", size=54), T(31.0, 33.0, "Aparelhos de mão", size=52), T(42.2, 43.8, "Vendido no Japão", size=50), T(45.7, 47.8, "130 mil cópias", size=54, color="secondary"), T(48.2, 49.6, "A sala gela", size=54), T(53.4, 55.6, "\u201cNunca demos\u201d", size=54), T(77.6, 80.0, "Pagou sem cobrarem", size=48)]
c.so += [S("passagem", 10.3), S("toque", 13.9), S("clique", 19.4), S("carimbo", 30.0), S("subida", 37.6), S("impacto", 39.3), S("impacto", 48.1), S("clique", 57.4), S("clique", 58.7), S("impacto", 61.0), S("impacto", 65.8), S("clique", 70.8), S("carimbo", 72.3), S("passagem", 75.8)]
c.salva()

# 8 ================================================================ o teclado
c = Cap(8, 74.1, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("belikov", 4.2, "belikov", *rt(.3)))
fl(c, ("stein", 9.5, "v_steincarro", *PQ))
cena(c, "corredor", 15.2, [1.6, 1.8, 6.2], [-.2, 1.6, 5.2], [0, 1.1, 0], [parede("#5E6B5E"), bloco([.14, 2.4, 2.2], [0, 1.2, -.4], "#4A5548"), *stei(-1.5, .3, 1.75), *cad(-2.4, .1, "#6B4830", 1.1), *mov(rog(1.0, .3, 1.75), 9.6, 12.4, 1.0), *mov(beli(.45, .1, 1.75), 9.6, 12.4, 1.0)], MD, SALA)
cena(c, "papel", 20.7, [-1.5, 1.8, 5.2], [.2, 1.6, 4.0], [0, 1.05, 0], reuniao(stei(1.25, -.35, 1.7), folha(0, 1.12, .5, .75, .95, 6, "ATUALIZAÇÃO", px=60, fromMs=k(15.6))), MD, SALA)
seq(c, ("multas", 26.2, "b_clausula", (.35, .1, 1.5), (.45, .15, 1.75)))
fl(c, ("hotel", 30.0, "v_hotel", *A1))
cena(c, "briga", 37.3, [1.5, 1.8, 5.0], [-.2, 1.6, 4.0], [0, 1.1, 0], reuniao(stei(1.25, -.35, 1.7), [p for i in range(3) for p in (CARTAZ("MULTA", -.62 + i * .62, 1.15 + .12 * (i % 2), .5, .58, .24, 100, "#C9261E", fromMs=k(30.2 + i * .7), **({"untilMs": k(34.6)} if i == 2 else {})),)]), MD, SALA)
cena(c, "isca", 44.3, [-1.2, 1.7, 4.6], [.2, 1.5, 3.7], [0, 1.1, 0], [parede("#1E3A5A"), bloco([.02, 1.3, .02], [0, 2.1, 0], "#E9E4D4"), bloco([.07, .7, .07], [0, 1.2, 0], "#C9CCD2"), *[bola(.05, [round(-.22 + .22 * math.cos(q), 3), round(.86 + .22 * math.sin(q), 3), 0], "#C9CCD2") for q in [-(math.pi) * i / 12 for i in range(13)]], CARTAZ("MULTA", -.2, .72, .12, .85, .32, 130, "#C9261E"), *[p for x in (1.5,) for p in mov([bloco([.8, .4, .16], [x, .75, .1], "#F0892B"), cil(.0, .4, .26, [x + .5, .75, .1], "#F0892B", tilt=[dict(atMs=0, value=1.57)]), bola(.05, [x - .25, .82, .2], PRETO)], 38.0, 43.6, -.85)], *[bola(.05, [round(1.0 - i * .1, 2), 1.4 + .25 * i, .2], "#BFE0EE", glow=.3) for i in range(4)]], bx(6.8, 4.2, "#174F73"), FRIO)
seq(c, ("clausula", 54.1, "b_clausula", (.3, .38, 1.05), (.95, .2, 2.0)))
seq(c, ("cade", 58.3, "hvc", (.5, .7, 1.0), (.5, .72, 1.35)))
cena(c, "separa", 62.6, [1.8, 2.1, 6.2], [-.2, 1.8, 5.2], [0, .85, 0], [parede("#3A3450"), *teclado(-1.4, .2, .3, 1.0), *monitor(-1.4, .1, -.7, 1.0), *mov([*famicom(1.1, .02, .3, 1.1), *famicom(2.3, .02, -.5, .9)], 59.6, 61.4, 1.3, 0, .3), *gameboy(1.0, .02, -.8, .8), *[bloco([.06, .04, .4], [0, .05, round(-1.4 + i * .6, 2)], "#F2C230", glow=.8, fromMs=k(58.4 + i * .1)) for i in range(6)]], MD2, SALA)
seq(c, ("flip", 65.9, "ffarc", *PQ))
fl(c, ("casa", 71.7, "j_nes1", *PQ))
seq(c, ("foi", 74.1, "steincar", *rt(.35, 1.1)))
c.tx = [T(5.2, 7.2, "Agora, Stein", size=54), T(12.8, 15.0, "Não podem se cruzar", size=48), T(22.6, 26.0, "Multas absurdas", size=52), T(37.5, 39.3, "Era a isca", size=56), T(47.6, 49.8, "O que é computador?", size=50), T(52.9, 54.0, "E teclado", size=58, color="secondary"), T(56.9, 58.2, "Cadê?", size=58), T(63.0, 65.6, "Só o fliperama", size=52), T(67.8, 70.6, "Valia milhões", size=54), T(71.9, 73.6, "Sem perceber", size=54)]
c.so += [S("passagem", 9.6), S("clique", 15.6), S("impacto", 24.4), *[S("impacto", 30.2 + i * .7, volume=.6) for i in range(3)], S("carimbo", 35.8), S("subida", 38.0), S("clique", 49.9), S("clique", 50.8), S("clique", 51.7), S("impacto", 52.9), S("passagem", 59.6), S("impacto", 71.8)]
c.sobre(53.1, 54.1, P("Rabisco", x=.78, y=.29, largura=250, altura=84))
pay(c, (3, 52.9)); c.salva()

# 9 ================================================================ o filho do bilionário
c = Cap(9, 81.4, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("manha", 4.2, "b_porta", *A1))
fl(c, ("kevin", 7.3, "v_kevaero", *PQ))
seq(c, ("gorb", 10.1, "maxgorb", *rt(.35)), ("filho", 12.6, "b_maxs", *rt(.35, 1.0, .6)), ("caixa", 16.8, "b_caixa1", *A4))
fl(c, ("pirata", 19.6, "v_kevin", *PQ))
seq(c, ("letra", 25.4, "b_letra", (.4, .25, 1.05), (.45, .3, 1.35)), ("familia", 31.4, "maxwells", *rt(.3)))
cena(c, "volta", 38.5, [1.4, 1.9, 5.6], [-.2, 1.7, 4.6], [0, 1.1, 0], [*sala("#5A5148"), *mesa(0, .3, 2.6, 1.0, .62), *beli(0, -.45, 1.85), *folha(-.75, 1.0, .5, .5, .66, 4, fromMs=k(33.9)), *caixav(.75, .65, .5, .9, fromMs=k(34.6)), *cai("T", 1.95, .05, .2, .28, 36.6, .8, 2.4), *cai("L", -1.95, .05, .2, .28, 35.6, .8, 2.4)], MD, SALA)
cena(c, "falta", 43.6, [-1.6, 1.8, 5.4], [.2, 1.5, 4.4], [0, .95, 0], [parede("#26304A"), *gameboy(-1.3, .02, .1, 1.15), CARTAZ("ROGERS", -1.3, 1.75, .1, 1.2, .34, 130, "#2F6B4A"), *famicom(1.3, .1, .1, 1.3), CARTAZ("?", 1.3, 1.75, .1, .6, .5, 190, "#C9261E", fromMs=k(41.3))], MD2, SALA)
fl(c, ("volta2", 47.2, "v_dirige", *PQ, 15))
seq(c, ("nint", 53.6, "large", *rt(.25)))
cena(c, "quarto", 58.9, [1.7, 1.9, 5.8], [-.2, 1.6, 4.7], [0, .85, 0], [parede("#7A6A5E"), *janela(-2.4, 1.9, noite=True), *camav(-.4, -.4, 1.25), *geladeira(1.9, -.5, 1.15), *homem(-1.9, .7, "#3A4C66", 1.6, 1, cab="#6E6A64", gravata="#A83A32"), *homem(.85, .8, "#4A4A55", 1.55, 1, cab="#17130F", gravata="#2E6E8E")], MD, SALA)
seq(c, ("oferta", 63.0, "b_preco", *A1))
cena(c, "sushi", 70.2, [-1.4, 1.9, 5.2], [.2, 1.6, 4.0], [0, 1.0, 0], [parede("#6E2A26"), *mesa(0, .4, 3.0, 1.0, .62), *[p for i in range(5) for p in sushi(round(-1.1 + i * .5, 2), .65, .65)], *pajit(0, -.35, 1.8), *rog(1.3, -.35, 1.75), *homem(-1.3, -.35, "#3A4C66", 1.75, 1, cab="#6E6A64"), *anda([bola(.09, [.35, .74, .4], "#6FA83A")], (0, 0, 0, 0), (67.0, 0, 0, 0), (68.6, -.3, .37, -.42)), bola(.02, [0, 0, 0], "#6FA83A")], MD, SALA)
seq(c, ("gb", 75.6, "gbtet", *A4))
fl(c, ("furia", 81.4, "v_maxcar", *PQ, 0, 4.6))
c.tx = [T(4.5, 7.2, "Kevin Maxwell", size=54), T(7.7, 9.9, "O pai e Gorbachev", size=50), T(15.4, 16.7, "E esta aqui?", size=54), T(17.9, 19.5, "Deve ser pirata", size=52), T(21.0, 25.0, "Era da família", size=52, color="secondary"), T(37.0, 38.4, "De volta", size=56), T(45.8, 47.1, "Um mês depois", size=52), T(48.0, 51.0, "Arakawa e Lincoln", size=50), T(55.0, 56.8, "Uma cama só", size=54), T(60.4, 62.8, "5 milhões de dólares", size=48), T(67.4, 69.8, "Raiz-forte", size=54), T(73.2, 75.4, "Ainda inédito", size=54), T(76.0, 77.4, "Assinado", size=54)]
c.so += [S("passagem", 4.4), S("impacto", 15.4), S("impacto", 17.9), S("subida", 23.5), S("impacto", 31.5), S("clique", 33.9), S("clique", 34.6), S("clique", 36.4), S("impacto", 37.4), S("toque", 41.3), S("impacto", 60.4), S("toque", 68.6), S("carimbo", 76.0), S("subida", 78.4)]
c.salva()

# 10 =============================================================== o jogo proibido
c = Cap(10, 73.7, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("max", 3.3, "maxgorb", *rt(.35, 1.05)))
fl(c, ("gorb", 7.1, "v_gorb", *PQ))
cena(c, "fones", 11.3, [1.3, 1.7, 4.8], [-.1, 1.5, 3.8], [0, 1.0, 0], [*sala("#5A4440"), *mesa(0, .4, 3.0, .9, .62), *beli(0, -.45, 1.85), *[p for i, x in enumerate((-1.1, 0, 1.1)) for p in [*fone(x, .64, .5, .95), bola(.05, [x + .16, .82, .68], "#FF3B30", glow=3, fromMs=k(7.6 + i * .8)), lz(0, x, 1.3, 1.0, 3, 2, "#FF3B30", fromMs=k(7.6 + i * .8))]]], MD, ALERTA)
fl(c, ("kreml", 14.4, "v_plateia", *PQ), ("tengen", 18.3, "v_tengen", *PQ))
seq(c, ("copias", 22.4, "tenduo", *PQ), ("nint", 24.6, "b_nintend", *A1))
cena(c, "chefes", 31.0, [-1.5, 1.7, 6.2], [.2, 1.6, 5.4], [0, 1.25, 0], [*sala("#4A3A3A"), *beli(0, .5, 1.6), *[p for i, x in enumerate((-1.7, 0, 1.7)) for p in homem(x, -.7 + .2 * abs(i - 1), "#22252B", 2.0, 1, cab=("#B9B4AC", "#6E6A64", CAB)[i], gravata="#A83A32")], CARTAZ("INVESTIGAÇÃO", 0, 2.2, -1.2, 2.2, .36, 130, "#C9261E", fromMs=k(27.7))], MD, ALERTA)
seq(c, ("sf", 35.7, "b_tribunal", *A1), ("nes", 39.0, "nesus", *PQ), ("juiza", 43.9, "b_clausula", (.32, .4, 1.3), (.95, .2, 2.0)))
fl(c, ("jornal", 48.1, "v_jornal", *PQ), ("lixo", 51.3, "v_lixo", *PQ))
seq(c, ("nada", 54.2, "b_gorb", *rt(.3, 1.05)))
fl(c, ("casa", 58.3, "v_avenida", *A3))
seq(c, ("gb", 61.8, "gbeu", *PQ), ("dentro", 64.1, "gbcart", *PQ))
fl(c, ("vende", 66.9, "j_gb1", *PQ))
seq(c, ("recreio", 68.9, "linsov", *A1), ("aviao", 70.7, "hillary", *PQ), ("espaco", 73.7, "mir", *PQ))
c.tx = [T(4.6, 7.0, "Uma promessa", size=54), T(11.6, 14.2, "Querem ver os papéis", size=48), T(16.8, 18.2, "Atari lança o dela", size=50), T(20.4, 22.2, "300 mil cópias", size=54), T(31.4, 33.0, "São Francisco", size=54), T(36.2, 38.8, "É um computador?", size=52), T(42.7, 43.8, "Teclado", size=58, color="secondary"), T(44.1, 45.9, "Antes do almoço", size=52), T(49.4, 51.1, "Destruídas", size=56), T(52.6, 54.0, "Não deu em nada", size=52), T(62.0, 63.9, "Dentro da caixa", size=52), T(64.4, 66.7, "35 milhões", size=58, color="secondary"), T(71.0, 73.2, "No espaço", size=56)]
c.so += [S("passagem", 3.4), *[S("toque", 7.6 + i * .8) for i in range(3)], S("impacto", 16.8), S("impacto", 22.6), S("impacto", 27.7), S("motor", 31.2, durationMs=3000, volume=.4), *[S("clique", a) for a in (40.4, 41.3, 42.1)], S("impacto", 42.8), S("carimbo", 46.2), S("impacto", 49.6), S("subida", 62.4), S("impacto", 64.4), S("passagem", 70.9)]
c.sobre(42.9, 43.9, P("Rabisco", x=.78, y=.29, largura=250, altura=84))
c.salva()

# 11 =============================================================== o homem que não ganhou nada
c = Cap(11, 76.0, dict(already=4, alreadyPaid=[1, 2, 3]))
def pod(t, x, h, a, cor): return [bloco([1.25, h, 1.0], [x, h / 2, 0], cor, fromMs=k(a)), CARTAZ(t, x, h * .55, .53, 1.15, .26, 90, cor, fromMs=k(a)), *[dict(m, fromMs=k(a + .2)) for m in moeda(x - .3, h + .03, .25, 6) + moeda(x + .1, h + .03, .3, 9) + moeda(x + .4, h + .03, .1, 5)]]
cena(c, "lista", 7.8, [-1.7, 1.9, 7.6], [.3, 1.6, 6.8], [0, .95, 0], [parede("#26304A"), *pod("NINTENDO", -2.1, 1.3, .2, "#A3262B"), *pod("ESTADO", -.7, 1.1, 2.0, "#8E2A32"), *pod("ROGERS", .7, .8, 4.2, "#2F6B4A"), bloco([1.25, .14, 1.0], [2.1, .07, 0], "#5A5F6E", fromMs=k(5.8)), CARTAZ("?", 2.1, .7, 0, .5, .5, 190, "#5A5F6E", fromMs=k(6.2))], MD2, SALA)
fl(c, ("quanto", 11.3, "v_pajcasa", *PQ))
cena(c, "nada", 16.7, [1.2, 1.7, 4.9], [-.1, 1.5, 4.1], [-.1, 1.0, 0], [parede("#22283A"), *mesa(0, .2, 1.8, 1.0, .6), bloco([1.1, .1, .8], [0, .67, .2], "#8A5A34"), *[bloco([1.1, .34, .06], [0, .8, .2 + d], "#A97F4E") for d in (-.38, .38)], *[bloco([.06, .34, .8], [d, .8, .2], "#A97F4E") for d in (-.53, .53)], CARTAZ("US$ 0", 0, 1.42, .1, 1.1, .4, 160, "#C9261E"), *pajit(-1.4, -.1, 1.75)], MD2, BREU)
seq(c, ("amigo", 19.0, "pajrog", *rt(.45, 1.1)))
cena(c, "promete", 29.3, [-1.3, 1.7, 4.8], [.3, 1.55, 3.6], [.1, 1.05, 0], apto(), MD, SALA)
c.globo("muda", 33.9, gc((0, 60, 62, .7, .2), (32.3, 25, 68, .8, .2), (33.8, -115, 52, .55, .25)), [(40, 30, 0), (-60, 30, 32)], routes=[rota(30.6, 33.4, MOS, SEA)], pins=[pin(MOS, "Moscou", 29.5, untilMs=k(31.8)), pin(SEA, "Estados Unidos", 32.8)], clouds=lv((0, .15)), exposure=1.25)
seq(c, ("bandeira", 37.7, "b_russia", *A4))
cena(c, "sumiu", 42.2, [1.2, 1.7, 4.8], [-.2, 1.5, 4.0], [0, 1.1, 0], [parede("#3A2A30"), cil(.04, 2.4, .05, [-1.0, 1.2, 0], "#C9CCD2"), *mov([bloco([1.5, .95, .05], [-.2, 1.85, 0], "#C9261E"), bloco([.34, .06, .06], [-.65, 2.08, .03], "#F2C230", tilt=[dict(atMs=0, value=.7)]), bloco([.06, .3, .06], [-.65, 2.05, .03], "#F2C230", tilt=[dict(atMs=0, value=-.5)])], 37.9, 40.2, 0, -1.35), *cai("O", 1.4, .05, .1, .34, 40.4, .9, 2.6)], MD, FRIO)
c.motion("prazo", 47.7, P("LinhaDoTempo", paradas=[dict(ano=1985, emMs=c.r(42.5), titulo="Dez anos com o Estado"), dict(ano=1995, emMs=c.r(46.2), titulo="O prazo vence")], pxPorAno=110, passo=1, cor=OURO))
fl(c, ("belikov", 51.7, "v_moscou", *A3, 12))
seq(c, ("dono", 57.9, "elorg", *A2))
B1, B2 = "#A83A32", ("#E9E4D4", "#3F6FD9")
cena(c, "metade", 66.5, [-1.0, 1.8, 6.2], [.4, 1.6, 5.4], [.5, 1.2, 0], [parede("#26304A"), *[p for y in (0, 1) for p in mov(cubo(-.3, .7 + y * .6, 0, .6, B1), 60.0, 61.2, -.75)], *mov(cubo(.3, 1.3, 0, .6, "#F2C230"), 60.0, 61.2, .75), *mov(cubo(.3, .7, 0, .6, "#3F6FD9"), 60.0, 61.2, .75), CARTAZ("BELIKOV", -1.05, 1.95, .1, 1.3, .32, 120, B1, fromMs=k(61.0)), CARTAZ("ROGERS", 2.15, 1.3, .1, 1.2, .3, 120, "#8A6A10", fromMs=k(64.5)), CARTAZ("PAJITNOV", 2.15, .7, .1, 1.2, .3, 120, "#2E5AB8", fromMs=k(65.3))], MD2, SALA)
fl(c, ("praia", 70.5, "v_praia", *A1))
seq(c, ("ganhou", 73.8, "b_paj04", *rt(.25, 1.0, .6)), ("cumpriu", 76.0, "pajea", *A4))
c.tx = [T(8.2, 11.0, "Por cópia vendida?", size=50), T(17.0, 18.8, "Mas tinha um amigo", size=48), T(24.2, 26.0, "\u201cVou cuidar de você\u201d", size=48), T(29.6, 31.0, "1991", size=58), T(35.3, 37.5, "Fim da União Soviética", size=46), T(40.6, 42.0, "O jogo continuou", size=52), T(47.9, 49.8, "Rogers esperava", size=52), T(55.8, 57.7, "O funcionário virou dono", size=44), T(66.8, 69.6, "1996", size=60), T(71.0, 73.6, "Começou a receber", size=50, color="secondary"), T(74.0, 75.4, "Promessa cumprida", size=50)]
c.so += [S("impacto", .2), S("impacto", 2.0), S("impacto", 4.2), S("toque", 6.2), S("impacto", 11.5), S("clique", 20.6), S("passagem", 30.6), S("vento", 34.2, durationMs=5000), S("impacto", 41.3), S("toque", 42.5), S("impacto", 46.2), S("passagem", 60.0), S("clique", 64.5), S("clique", 65.3), S("subida", 68.4), S("impacto", 70.7)]
c.salva()

# 12 =============================================================== a última peça
c = Cap(12, 79.6, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("stein", 7.4, "steinrec", *rt(.3, 1.0, .75)), ("iate", 11.7, "b_iate", *A1), ("max", 15.8, "livromax", *PQ), ("belikov", 21.3, "belikov", *rt(.3, 1.05)))
fl(c, ("copias", 26.3, "j_gb2", *PQ), ("regra", 30.4, "j_nes2", *PQ))
seq(c, ("garoto", 36.0, "scuti", *rt(.35, 1.0, .45)))
fl(c, ("jogando", 45.0, "j_nes4", *PQ))
seq(c, ("trava", 51.2, "j_nes3", (.5, .5, 1.0), (.5, .62, 1.3)), ("chegou", 53.7, "scuti3", *rt(.12)), ("parabens", 60.2, "dupla24", *PQ))
seq(c, ("amigos", 61.9, "pajea", *A1))
cena(c, "mesa", 65.9, [1.8, 1.8, 5.6], [-.1, 1.5, 4.6], [0, .95, 0], [parede("#3A3F55"), *janela(-1.9, 1.8), *mesa(0, .1, 1.5, .8, .6), *monitor(-.1, .62, -.05, .9), *teclado(-.1, .67, .38, .42), *pajit(1.05, .35, 1.7), lz(0, -.1, 1.3, .9, 6, 3, "#6BE39A")], MD2, NOITE)
fl(c, ("pais", 68.4, "v_kremlin", *A1))
cena(c, "acordos", 74.4, [-1.3, 1.9, 5.2], [.1, 1.7, 4.4], [0, .95, 0], [*sala("#4A4038", False), *mesa(0, .3, 3.0, 1.0, .62), *[p for i in range(4) for p in deitada(-1.05 + i * .28, .66 + i * .025, .35, .6, .45)], bloco([.14, .3, .14], [.25, .82, .4], "#6B4830"), bloco([.34, .08, .24], [.25, .68, .4], "#C9261E"), *teclado(1.05, .7, .35, .45)], MD, SALA)
cena(c, "vodca", 79.6, [1.0, 1.7, 4.8], [-.2, 1.6, 4.1], [0, 1.0, 0], apto(), MD, SALA)
c.tx = [T(3.2, 5.0, "US$ 200 mil", size=54), T(10.2, 11.6, "1991", size=56), T(13.6, 15.6, "Dívidas de bilhões", size=50), T(19.2, 21.1, "US$ 15 milhões", size=54), T(22.6, 24.7, "500 milhões de cópias", size=46), T(28.0, 30.2, "Só perder mais tarde", size=48), T(30.8, 33.0, "Dezembro de 2023", size=52), T(33.4, 35.8, "13 anos", size=58), T(40.0, 42.0, "40 minutos", size=56), T(47.7, 49.2, "A tela trava", size=54, color="secondary"), T(51.5, 53.5, "O primeiro", size=56), T(58.3, 59.4, "Eles", size=56)]
c.so += [S("toque", .3), S("vento", 7.6, durationMs=4000), S("impacto", 13.6), S("impacto", 19.4), S("impacto", 22.6), S("passagem", 30.7), S("subida", 43.0), S("impacto", 47.7), S("toque", 58.3), S("passagem", 62.0), S("clique", 72.2), S("toque", 77.2)]
c.salva()
