#!/usr/bin/env python3
"""Monta os storyboards de epidemia-de-danca-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
STR, SAV, LIE, AAC, ECH = [7.75, 48.58], [7.36, 48.74], [5.57, 50.63], [6.08, 50.78], [6.42, 49.81]
RENO = [[7.6, 47.56], [7.8, 48.58], [8.4, 49.05], [8.45, 49.6], [8.25, 50.0], [7.6, 50.36], [7.0, 50.94], [6.7, 51.4], [6.1, 51.85], [4.6, 51.9]]
MOSELA = [[6.45, 48.15], [6.15, 48.7], [6.18, 49.1], [6.4, 49.5], [6.64, 49.75], [7.15, 50.1], [7.6, 50.36]]
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, *itens):
    for i, b, v, *m in itens: c.filme(i, b, v, *m, **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.25), (.5, .5, 1.03)], [(.58, .5, 1.06), (.44, .48, 1.24)], [(.5, .55, 1.04), (.5, .45, 1.26)]
PQ = [(.5, .5, 1.0), (.5, .5, 1.1)]
def rt(cy, z=1.0, cx=.5): return [(cx, cy, z), (cx, cy, z + .12)]
def zo(x, y, a=1.35, b=1.65): return [(x, y, a), (x, y, b)]
PR, GR, TE, MD, PD, NT = bx(9.0, 5.0, "#8A7A66"), bx(8.6, 4.8, "#5A7A42"), bx(7.6, 4.6, "#8E6B45"), bx(7.0, 4.2, "#4A3A34"), bx(7.4, 4.4, "#5E5A54"), bx(8.4, 4.6, "#2E2A2C")
DIA = dict(key="#FFE6B8", rim="#9FC4E8", background="#141C22", ambient=.85, angle=.85, beam=.04, focus=[0, .8, 0])
CAPE = dict(key="#FFB56A", rim="#7F9AD0", background="#0A0706", ambient=.55, angle=.8, beam=.1, focus=[0, .8, 0])
CEU = bloco([26, 14, .1], [0, 3.5, -4.2], "#8DB4CC"); CEUT = bloco([26, 14, .1], [0, 3.5, -4.2], "#C98A5E"); CEUN = bloco([26, 14, .1], [0, 3.5, -4.2], "#141C34")
def cena(c, i, b, p, q, t, o, base, mood, ceu=None, **x):
    if mood is DIA and not any((a.get("size") or [0])[0] >= 11 for a in o): o = [*o, ceu or CEU]
    elif ceu: o = [*o, ceu]
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def pa_(a, b, *t, x0=0, z0=0): return [q for i, (x, z) in enumerate(t) for q in dg(x + x0, z + z0, a, b, i)]
def rios(a, b): return [rota(a, b, *RENO, cor="#7FC8F0"), rota(a + .3, b + .3, *MOSELA, cor="#7FC8F0")]
def ergo(): return [parede("#4A3E34"), *janela2(-2.1)]
TRO = ("m", VM)
def troffea(x, z, a, b, e=1.6, **q): return danca(gente(x, z, "m", VM, e, 1, alto=True, **q), a, b, 0, .15)

# 1 ================================================================ gancho
c = Cap(1, 41.95, dict(lightAt=[24800, 27700, 29600, 32700]))
cena(c, "rua", 7.4, [-2.2, 2.2, 8.0], [.2, 1.6, 5.4], [0, .95, 0], [*rua(), *anda(gente(0, .4, "m", VM, 1.65, 1, alto=True), (0, -1.0, 0, -.9), (2.6, 0, 0, 0), *[(2.9 + j * .32, .16 if j % 2 else -.16, .13 if j % 2 else 0, 0) for j in range(17)])], PR, DIA, CEUT)
seq(c, ("semfesta", 10.5, "hond1", *zo(.5, .55, 1.15, 1.35)))
cena(c, "cai", 12.4, [1.3, 1.5, 4.6], [.2, 1.2, 3.8], [0, .45, 0], [*rua(), *caida(0, .5, 1.6, VM)], PR, CAPE, CEUN)
cena(c, "pes", 16.6, [-.7, .55, 2.6], [.25, .42, 1.9], [0, .28, .4], [*rua(), *danca([p for d in (-1, 1) for p in (cil(.1, .85, .1, [d * .2, .55, .4], "#E8C4A4"), bloco([.17, .13, .4], [d * .2, .1, .48], "#D86A54"), *[bola(.035, [d * .2 + (j - 1.5) * .045, .09, .69], "#E07A62") for j in range(4)])] + [cil(.28, .5, .46, [0, 1.05, .4], VM)], 12.4, 16.7, 0, .09, .36), lz(0, 0, .5, 2.4, 5, 5)], PR, DIA)
seq(c, ("quatro", 19.7, "bruegel", *zo(.55, .45, 1.05, 1.25)), ("medicos", 22.0, "medico", *rt(.3, 1.0)))
cena(c, "receita", 24.7, [1.7, 1.8, 5.6], [-.1, 1.5, 4.5], [0, 1.05, 0], [parede("#5E4A3E"), *janela2(2.2), *gente(-.95, .2, "med", e=1.7), CARTAZ("DANÇAR MAIS", .35, 1.78, -1.1, 2.0, .44, 150, VM, fromMs=k(23.2)), *troffea(.75, .35, 22.0, 24.8, 1.5)], MD, SALA)
seq(c, ("q1", 27.6, "gaita2", *rt(.4, 1.0)), ("q2", 29.5, "s_ergot", *rt(.4, 1.0)))
cena(c, "q3", 32.6, [-1.2, 1.1, 3.6], [.35, .85, 2.7], [0, .5, 0], [parede("#1E1A20"), *pedestal(0, 0, 1.5, .34), *sapato(-.15, .37, -.12, 1.0), *sapato(.12, .37, .2, 1.0), lz(0, 0, 1.6, 1.0, 5, 4)], NT, SALA)
seq(c, ("promessa", 36.5, "cavaleiros", *rt(.55, 1.0)), ("prova", 41.95, "roda", *A4))
c.tx = [T(1.6, 3.4, "Julho de 1518", size=56), T(9.2, 10.4, "Sem música", size=56), T(16.9, 19.5, "400 pessoas?", size=56, color="secondary"), T(25.0, 27.4, "Uma banda?", size=56), T(27.9, 29.4, "O pão?", size=58), T(29.9, 32.3, "Sapatos vermelhos?", size=50), T(33.7, 36.3, "Até morrer?", size=58), T(39.3, 41.0, "Ninguém provou", size=54)]
c.so += [S("vento", .1, durationMs=4000, volume=.5), S("toque", 3.6), S("impacto", 9.1), S("impacto", 11.8), S("toque", 16.8), S("impacto", 23.3), S("toque", 24.9), S("toque", 27.8), S("toque", 29.7), S("impacto", 32.8), S("subida", 36.8)]
c.salva()

# 2 ================================================================ a senhora Troffea
c = Cap(2, 62.96, dict(already=4))
c.globo("onde", 4.6, gc((0, 4, 45, 1.0, .1), (4.4, 7.6, 48.6, .3, .3)), (10, 20), pins=[pin(STR, "Estrasburgo", .9, size=28)], routes=rios(2.6, 4.4), clouds=lv((0, .12)), exposure=1.3)
seq(c, ("cidade", 7.0, "s_catedral", *rt(.7, 1.0)), ("cronica", 10.2, "medico", *rt(.35, 1.0)))
cena(c, "quem", 16.0, [-1.8, 1.8, 6.0], [.1, 1.6, 4.6], [0, 1.15, 0], [*enx(-1.9, -1.4), *enx(1.9, -1.4, cor="#D9B98A"), *[p for p in gente(0, .2, "m", VM, 1.7)], *[CARTAZ("?", x, y, .1, .36, .4, 160, VM, fromMs=k(t)) for x, y, t in ((-1.0, 1.3, 13.0), (1.0, 1.35, 13.8), (.62, 1.8, 14.8))]], PR, CAPE, CEUT)
seq(c, ("porque", 18.2, "casal", *rt(.24, 1.0)))
cena(c, "marido", 22.3, [1.8, 1.9, 6.2], [-.1, 1.6, 5.0], [0, 1.05, 0], [*rua(), *troffea(.75, .4, 18.0, 22.5), *mov(gente(-1.0, .5, "h", "#3F5E7A", 1.7), 18.6, 20.4, .55)], PR, DIA)
cena(c, "noite", 27.2, [-1.7, 1.9, 6.2], [.2, 1.5, 4.9], [0, .85, 0], [*rua(acesa=True), *[dict(p, untilMs=k(24.6)) for p in troffea(0, .5, 22.2, 24.7)], *[dict(p, fromMs=k(24.6)) for p in caida(0, .6, 1.6, VM)], *vela(-1.5, .9, .3)], PR, dict(CAPE, key="#A8BEE8"), CEUN)
seq(c, ("manha", 31.8, "durer", *rt(.3, 1.0)))
cena(c, "plateia", 40.8, [-2.4, 2.6, 8.4], [.3, 2.0, 6.2], [0, .95, 0], [*rua(), *troffea(0, -.1, 31.8, 41.0), *[dict(p, fromMs=k(t)) for x, z, tp, t in ((-2.6, .5, "car", 34.4), (-1.7, .9, "car", 34.6), (2.6, .5, "men", 35.3), (1.8, .95, "men", 35.5), (-2.2, 1.5, "pad", 36.1), (-1.1, 1.6, "pad", 36.3), (2.3, 1.6, "fre", 37.0), (1.2, 1.7, "fre", 37.2)) for p in gente(x, z, tp, ROUPAS[int(t * 10) % 7], 1.35)]], PR, DIA)
seq(c, ("vendo", 42.6, "mendigos", *rt(.35, 1.0)))
cena(c, "contagio", 47.0, [1.9, 1.7, 5.8], [-.2, 1.4, 4.9], [0, .95, 0], [*rua(), *[p for i, (x, t) in enumerate(((-1.8, 99), (-.9, 45.4), (0, 43.4), (.9, 46.2), (1.8, 99))) for p in (gente(x, .4, ("h", "car", "m", "fre", "h")[i], ROUPAS[i], 1.5) if t > 90 else [*[dict(q, untilMs=k(t)) for q in gente(x, .4, ("h", "h", "m", "fre", "h")[i], ROUPAS[i], 1.5)], *[dict(q, fromMs=k(t)) for q in danca(gente(x, .4, ("h", "h", "m", "fre", "h")[i], ROUPAS[i], 1.5, alto=True), t, 47.3, i)]])]], PR, DIA)
cena(c, "carroca", 54.2, [-2.4, 2.1, 7.4], [.2, 1.7, 6.2], [0, .9, 0], [*rua(), *mov([*carroca(-1.6, .5, 1.05, coberta=False), *cavalo(.15, .5, 1.05), *gente(-1.6, .5, "m", VM, 1.2, alto=True, y=.5)], 50.2, 54.2, 3.4), *gente(-2.6, .9, "con", e=1.45), *gente(-3.1, .4, "con", e=1.4)], PR, DIA, CEUT)
seq(c, ("tarde", 56.0, "beham2", *zo(.12, .5, 1.45, 1.65)))
c.motion("trinta", 59.1, P("Contador", .5, .48, 1.35, valor=30, rotulo="ou mais, em poucos dias", durMs=1500))
seq(c, ("rostos", 62.96, "hond1", (.5, .5, 1.25), (.47, .44, 2.0)))
c.tx = [T(4.9, 6.8, "Sacro Império", size=54), T(7.6, 9.9, "Frau Troffea", size=56, color="secondary"), T(16.3, 18.0, "Por quê?", size=58), T(21.0, 22.2, "Não parou", size=56), T(27.6, 30.6, "Antes da fome", size=54), T(32.1, 34.2, "Terceiro dia", size=54), T(41.0, 42.5, "Todo mundo vendo", size=50), T(47.4, 50.0, "Quarto ao sexto dia", size=48), T(54.5, 55.9, "Tarde demais", size=54), T(61.2, 62.7, "Ninguém sorri", size=54)]
c.so += [S("toque", .9), S("toque", 13.0), S("toque", 13.8), S("toque", 14.8), S("impacto", 24.7), S("clique", 34.5), S("clique", 35.4), S("clique", 36.2), S("clique", 37.1), S("impacto", 43.4), S("impacto", 45.4), S("toque", 46.2), S("passagem", 50.2), S("clique", 56.4), S("impacto", 61.1)]
c.salva()

# 3 ================================================================ sangue quente
c = Cap(3, 51.2, dict(already=4))
seq(c, ("prefeitura", 2.7, "s_casa", *rt(.35, 1.0)), ("trinta", 5.2, "beham1", *zo(.35, .55, 1.15, 1.35)))
cena(c, "bracos", 10.7, [-1.6, 1.8, 6.0], [.2, 1.4, 4.4], [0, 1.0, 0], [*rua(), *pa_(5.0, 10.9, (-1.7, .2), (-.6, .6), (.55, .5), (1.6, .1), (0, -.35)), *[gota(round(-1.6 + i * .42, 2), 1.5, .9, 7.2 + (i * 5 % 8) * .4, .85, .025) for i in range(9)]], PR, DIA)
seq(c, ("socorro", 13.6, "hond2", *zo(.45, .5, 1.2, 1.55)))
cena(c, "castigo", 16.4, [1.5, 1.8, 5.2], [-.1, 1.5, 4.4], [0, 1.1, 0], [parede("#4A4038"), disco(.4, .06, [0, 2.15, -1.42], "#5E7FA8", glow=.7), *gente(-.8, .2, "pad", e=1.65), *gente(.8, .2, "pad", e=1.6), CARTAZ("CASTIGO", 0, 1.5, -.7, 1.3, .4, 150, VM, fromMs=k(15.2))], PD, CAPE)
seq(c, ("vito", 20.8, "s_vito", *zo(.36, .52, 1.05, 1.2)))
cena(c, "conselho", 26.8, [-1.9, 2.0, 6.2], [.2, 1.6, 4.9], [0, 1.0, 0], [parede("#5A3A32"), *janela2(-2.3), *janela2(2.3), *gente(-1.2, -.5, "con", e=1.5), *gente(0, -.55, "con", e=1.55), *gente(1.2, -.5, "con", e=1.5), bloco([3.4, .08, .8], [0, .72, .2], "#6B4830"), bloco([3.2, .7, .06], [0, .36, .5], "#4F3422"), *vela(-.6, .2, .2, .76), *vela(.6, .2, .2, .76), *mov(gente(2.9, .7, "med", e=1.6), 23.6, 25.0, -1.35)], MD, SALA)
c.motion("lista", 31.7, P("ListaRiscada", y=.5, s=1.3, largura=640, itens=[dict(texto="Santo", emMs=200, riscaMs=c.r(27.9)), dict(texto="Demônio", emMs=700, riscaMs=c.r(28.8)), dict(texto="Doença natural", emMs=c.r(29.7))]), fundo="papel")
cena(c, "sangue", 34.2, [1.3, 1.5, 4.4], [-.1, 1.25, 3.5], [0, .95, 0], [parede("#3A2A28"), *pedestal(0, 0, 1.0, .45), *chamas(0, .5, 0, .5, 7, .7, 31.6, 34.4), cil(.3, .7, .3, [0, 1.25, 0], "#C22A24", glow=.7), cil(.33, .05, .33, [0, 1.62, 0], "#CFE4EE"), cil(.33, .05, .33, [0, .9, 0], "#CFE4EE"), *[bola(.06, [round(-.16 + (i * 5 % 7) * .055, 2), 1.0, .22], "#FF7A6A", glow=1.2, moves=[dict(atMs=k(31.7 + (i % 5) * .4), position=[round(-.16 + (i * 5 % 7) * .055, 2), 1.0, .24]), dict(atMs=k(32.6 + (i % 5) * .4), position=[round(-.16 + (i * 5 % 7) * .055, 2), 1.75, .24])]) for i in range(9)]], MD, SALA)
seq(c, ("sangria", 37.8, "sangria", *A3), ("naoreceita", 41.4, "medico", *rt(.22, 1.1, .7)))
c.motion("relogio", 45.1, P("Relogio", .5, .48, 1.2, de=600, ate=2040, durMs=3200))
seq(c, ("livrar", 47.3, "beham3", *A1))
cena(c, "lenha", 51.2, [-1.8, 1.9, 6.0], [.1, 1.6, 4.8], [0, 1.0, 0], [*enx(-1.8, -1.4), *enx(1.9, -1.4, cor="#D9B98A"), *enx(0, -.7, 1.5, 1.2), *chamas(0, .6, .1, 1.7, 11, 1.7, 47.2, 51.4), *mov([*gente(-2.2, .9, "con", e=1.5), deitado(.09, .8, [-1.95, 1.1, 1.15], "#7A5230"), deitado(.09, .8, [-1.95, 1.27, 1.15], "#8E6238")], 47.4, 49.6, .9)], PR, ALERTA, CEUN)
c.tx = [T(.4, 2.5, "Você é a prefeitura", size=48), T(11.0, 13.4, "Pedem socorro", size=54), T(17.0, 18.7, "São Vito", size=56, color="secondary"), T(20.9, 23.4, "Ser moderno", size=54), T(34.5, 37.6, "Tirar sangue", size=54), T(38.2, 41.2, "Dessa vez, não", size=54), T(45.4, 47.2, "Dançar até passar", size=50)]
c.so += [S("toque", 5.3), S("impacto", 15.3), S("passagem", 23.8), S("clique", 27.9), S("clique", 28.8), S("impacto", 29.8), S("vento", 31.8, durationMs=2200, volume=.4), S("impacto", 38.2), S("impacto", 41.6), S("clique", 43.8), S("vento", 47.4, durationMs=3500, volume=.6)]
c.salva()

# 4 ================================================================ a banda
c = Cap(4, 72.0, dict(already=4))
seq(c, ("banda", 2.9, "tambor", *rt(.2, 1.0)), ("elas", 6.5, "s_casa", *rt(.55, 1.3)))
cena(c, "saloes", 12.0, [1.9, 2.1, 6.6], [-.2, 1.7, 5.3], [0, .95, 0], [parede("#6E5440"), *[bloco([.14, 3.0, .14], [x, 1.5, -1.35], MAD2) for x in (-2.8, -.95, .95, 2.8)], *janela2(-1.9), *janela2(1.9), CARTAZ("CARPINTEIROS", 0, 1.9, -1.38, 1.5, .3, 100, "#5E3E22"), *mov([*mesa(-.6, .4, 1.5, .7, .62), *gente(-1.6, .4, "h", ROUPAS[0], 1.5), *gente(.4, .4, "h", ROUPAS[2], 1.5)], 7.4, 11.4, 2.6), *[bloco([.3, .4, .3], [x, .22, -.7], MADEIRA, untilMs=k(t)) for x, t in ((-2.2, 8.4), (-1.7, 9.2), (2.0, 10.0))]], TE, SALA)
cena(c, "monta", 16.0, [-2.4, 2.3, 7.4], [.3, 1.8, 5.8], [0, .85, 0], [*rua(), *cavalo(2.7, .7, .8), *cavalo(-3.0, .9, .8, "#3E2A1C"), *[dict(p, fromMs=k(12.1 + i * .16)) for i, p in enumerate(palco())], *[p for x, z, q in ((-1.9, .7, 0), (1.9, .5, 3)) for p in gente(x, z, "h", ROUPAS[q], 1.4)], *[bloco([.06, .06, .14], [-1.6, .9, .85], "#9FA6AE", moves=[dict(atMs=k(12 + j * .3), position=[-1.6, .8 + .22 * (j % 2), .85]) for j in range(14)])]], PR, DIA)
seq(c, ("verem", 18.5, "baile", *A1))
cena(c, "musicos", 23.6, [1.8, 1.9, 6.2], [-.1, 1.6, 4.9], [0, 1.15, 0], [*rua(), *palco(0, 0, 3.6, 1.3), *[p for i, t in enumerate((20.6, 21.3, 21.9, 22.5)) for p in musico(-1.3 + i * .87, .05, i, 1.4, .46, fromMs=k(t))]], PR, DIA)
seq(c, ("fortes", 28.8, "hond1", (.5, .5, 1.0), (.5, .56, 1.3)))
cena(c, "pense", 36.0, [-2.6, 2.6, 8.4], [.2, 2.1, 6.6], [0, .95, 0], [*rua(), *[dict(p, fromMs=k(31.4)) for p in palco(0, -.2, 3.4)], *[dict(p, fromMs=k(31.4)) for i in range(3) for p in dg(-1.0 + i, -.2, 31.4, 36.2, i, 1.3, y=.46)], *[dict(p, fromMs=k(32.7)) for p in povo(2, 8, .62, 1.0, .5, ROUPAS, e=1.15)], *[p for i, x in enumerate((-2.4, 2.4)) for p in musico(x, .1, (0, 2)[i], 1.35, fromMs=k(34.2))]], PR, DIA)
cena(c, "aviso", 40.6, [1.6, 1.8, 5.4], [-.1, 1.5, 4.5], [0, 1.15, 0], [*rua(), *gente(-1.25, .3, "con", e=1.65), bloco([.1, 2.1, .1], [.5, 1.05, -.1], MADEIRA), CARTAZ("AVISO", .5, 1.84, 0, 1.3, .32, 130, VM), *papel(.5, 1.1, .02, 1.3, 1.0), CARTAZ("DOENÇA À SOLTA", .5, 1.17, .06, 1.24, .26, 90, "#5A1E1A", fromMs=k(38.6))], PR, DIA)
c.motion("quatro", 46.3, P("Contador", .5, .48, 1.35, valor=400, rotulo="pessoas em um mês", durMs=2600))
cena(c, "derruba", 48.8, [-2.0, 2.0, 6.6], [.1, 1.6, 5.4], [0, .75, 0], [*rua(), *[q for i, p in enumerate(palco()) for q in anda([p], (47.0 + i * .05, 0, 0, 0), (47.7 + i * .05, ((i * 5 % 7) - 3) * .13, -p["position"][1] + .06 + (i % 3) * .05, (i % 3 - 1) * .3))], *gente(-2.2, .7, "con", e=1.5), *gente(2.2, .7, "h", ROUPAS[2], 1.5)], PR, DIA)
c.pag("ordem", 54.2, "ordem", [-.12, .3, 1.9], [.1, -.1, 1.35], [0, .15, 0], [0, 0, 0])
c.motion("pode", 60.4, P("ListaRiscada", y=.5, s=1.3, largura=640, itens=[dict(texto="Corda, em casamento", emMs=c.r(55.6)), dict(texto="Tambor", emMs=c.r(57.4), riscaMs=c.r(58.8)), dict(texto="Pandeiro", emMs=c.r(57.8), riscaMs=c.r(59.4))]), fundo="papel")
seq(c, ("data", 64.1, "ordem", *zo(.45, .75, 1.3, 1.6)))
cena(c, "pandeiro", 66.9, [-1.5, 1.7, 5.4], [.1, 1.4, 4.2], [0, 1.05, 0], [*rua(), *pedestal(0, 0, .8, .7), *pandeiro(0, 1.1, 0, 1.0), *vigia(-1.35, .2), *vigia(1.35, .2), *[bloco([.06, .7, .06], [x, .35, .85], VM) for x in (-1.1, 0, 1.1)], bloco([2.3, .05, .05], [0, .62, .85], OUROS)], PR, DIA)
cena(c, "escondido", 72.0, [2.1, 2.2, 7.0], [-.3, 1.6, 5.2], [0, .9, -.2], [*rua(acesa=True), *enx(-1.95, .75, 1.5, 1.7), *enx(2.05, .75, 1.5, 1.6, cor="#D9B98A"), *pa_(66.8, 72.1, (-.55, .1), (.45, .3), (0, -.45))], PR, dict(CAPE, key="#A8BEE8"), CEUN)
c.tx = [T(.4, 2.7, "Uma banda?", size=56), T(3.2, 4.4, "A prefeitura", size=56, color="secondary"), T(12.4, 15.4, "Mercado de cavalos", size=48), T(16.5, 18.3, "Para todos verem", size=50), T(24.0, 28.4, "Pagos para segurar", size=48), T(46.6, 48.5, "Derrubem tudo", size=54), T(50.6, 54.0, "Proibido até setembro", size=46), T(60.9, 63.9, "2 de agosto de 1518", size=50), T(69.7, 71.6, "Longe dos olhos", size=52)]
c.so += [S("toque", .3), S("impacto", 3.1), *[S("clique", 12.4 + i * .6) for i in range(6)], S("clique", 20.6), S("clique", 21.3), S("clique", 21.9), S("clique", 22.5), S("impacto", 31.4), S("toque", 32.7), S("toque", 34.2), S("impacto", 38.6), S("subida", 40.8), S("impacto", 47.1), S("carimbo", 50.5), S("clique", 58.8), S("clique", 59.4), S("impacto", 62.6), S("toque", 64.3)]
pay(c, (1, 3.1)); c.salva()

# 5 ================================================================ a ponte e o sapato
c = Cap(5, 57.05, dict(already=4, alreadyPaid=[1]))
seq(c, ("azar", 3.2, "hond2", *rt(.6, 1.05)))
c.motion("volta", 8.8, P("LinhaDoTempo", paradas=[dict(ano=1518, emMs=0, titulo="Estrasburgo"), dict(ano=1374, emMs=c.r(6.6), titulo="Alemanha")], pxPorAno=9, passo=20, cor=OURO))
seq(c, ("maos", 12.6, "roda", *zo(.55, .55, 1.15, 1.45)))
c.globo("fronteira", 15.8, gc((12.4, 7.2, 50.6, .3, .2), (15.8, 5.9, 50.7, .16, .3)), (10, 20), pins=[pin(AAC, "Aachen", 12.6, size=26), pin(LIE, "Liège", 14.3, size=26, side="left")], routes=[rota(13.2, 14.6, AAC, LIE)], clouds=lv((0, .06)), exposure=1.3)
cena(c, "bico", 21.4, [-1.6, 1.5, 5.6], [.1, 1.25, 4.6], [0, .9, 0], [*rua(), *pedestal(0, .3, 1.7, .45), *sapato(-.2, .48, .3, 1.35, "#3F5E9E", "fino"), *[p for i, x in enumerate((-1.75, -2.5, 1.75, 2.5)) for p in mov(dg(x, .1, 15.8, 21.6, i, 1.4), 15.8, 16.0, 0)]], PR, DIA)
cena(c, "quadrado", 26.6, [1.5, 1.7, 6.2], [-.1, 1.4, 5.2], [0, 1.15, 0], [parede("#5E4A3A"), *mesa(0, .1, 2.4, .9, .62), *sapato(-.55, .65, .15, 1.0, "#3F5E9E", "fino", untilMs=k(23.5)), *sapato(-.55, .65, .15, 1.0, "#3F5E9E", "quadrado", fromMs=k(23.5)), *sapato(.65, .65, .1, .8, "#8C3B2E", "quadrado", fromMs=k(24.4)), *gente(0, -.6, "h", ROUPAS[3], 1.6), CARTAZ("SÓ BICO QUADRADO", 0, 2.12, -1.3, 2.4, .36, 120, VM, fromMs=k(23.4))], TE, SALA)
cena(c, "ponte0", 30.3, [-3.2, 2.0, 8.2], [-1.4, 1.8, 6.8], [0, .8, 0], [*ponte(), *arv(-3.3, -1.2, 1.0), *arv(3.2, -1.4, 1.1), CEU], dict(shape="none"), DIA)
cena(c, "ponte1", 35.6, [1.8, 2.2, 7.4], [.2, 1.9, 6.2], [0, .95, 0], [*ponte(34.3), *arv(-3.3, -1.2, 1.0), *arv(3.2, -1.4, 1.1), CEU, *[p for i in range(7) for p in anda([q for q in gente(round(-1.5 + i * .5, 2), (.22, -.22)[i % 2], ("m", "h")[i % 2], ROUPAS[i % 7], .95, y=1.08, alto=True)], *[(30.3 + j * .34, .07 if (j + i) % 2 else -.07, .08 if (j + i) % 2 else 0, 0) for j in range(12)], (34.35, 0, 0, 0), (35.1, (i - 3) * .06, -1.25, .3))]], dict(shape="none"), DIA)
cena(c, "capela", 40.7, [-2.2, 2.0, 7.4], [.4, 1.7, 5.8], [0, 1.0, 0], [*capela3(.9, -.9, 1.35), *arv(-2.7, -1.2, 1.1), *arv(3.1, -1.0, 1.0), *mov([p for i in range(4) for p in gente(-3.0 + i * .7, .7 + (i % 2) * .3, ("h", "m", "men", "m")[i], ROUPAS[i], 1.25)], 35.6, 40.4, 1.7)], GR, DIA)
seq(c, ("vito", 42.2, "s_vito", *zo(.48, .62, 1.3, 1.5)))
c.globo("waller", 49.7, gc((42.2, 7.2, 50.0, .42, .15), (49.7, 6.9, 49.8, .28, .25)), (10, 20), routes=rios(46.6, 48.8), pins=[pin(STR, "Estrasburgo", 43.0, size=24), pin(AAC, "Aachen", 43.8, size=24, side="left"), pin([6.96, 50.94], "Colônia", 45.0, size=24), pin([6.18, 49.12], "Metz", 45.6, size=24, side="left")], clouds=lv((0, .05)), exposure=1.3)
seq(c, ("rio", 54.4, "holler", *zo(.5, .82, 1.25, 1.55)))
c.motion("suspeito", 57.05, P("Suspeitos", qtd=3, alvo=1, alvoMs=900))
c.tx = [T(.5, 3.0, "Só azar?", size=56), T(9.2, 12.3, "De mãos dadas", size=54), T(16.3, 19.8, "Bico fino, não", size=52), T(27.0, 30.0, "Ponte, 1278", size=54), T(30.8, 33.8, "200 pessoas", size=56), T(40.9, 42.1, "São Vito", size=56, color="secondary"), T(50.0, 54.0, "Água? Comida?", size=54)]
c.so += [S("passagem", 6.4), S("toque", 14.3), S("impacto", 23.5), S("impacto", 34.3), S("vento", 34.4, durationMs=1500), S("impacto", 40.9), *[S("clique", a, volume=.6) for a in (43.0, 43.8, 45.0, 45.6)], S("toque", 46.7), S("impacto", 55.4)]
c.salva()

# 6 ================================================================ o pão
c = Cap(6, 73.04, dict(already=4, alreadyPaid=[1]))
cena(c, "pao", 4.7, [1.2, 1.4, 3.9], [-.1, 1.15, 3.0], [0, .85, 0], [parede("#2E2420"), *pedestal(0, 0, 1.1, .6), *pao(0, .63, 0, 1.15), lz(0, 0, 1.9, .9, 5, 3)], MD, SALA)
seq(c, ("campo", 9.6, "espigas", *A1), ("nome", 11.2, "s_fungo", *A2), ("chifre", 13.4, "s_ergot", *zo(.72, .25, 1.7, 2.0)))
cena(c, "moinho", 15.1, [-1.5, 1.8, 4.8], [.1, 1.4, 3.9], [0, .7, 0], [parede("#5E4A3A"), cil(.9, .25, .9, [0, .4, 0], "#8E8A84"), cil(.75, .22, .75, [0, .65, 0], "#A8A49C"), cil(.1, .3, .16, [0, .88, 0], MADEIRA), *[bola(.045, [round(.95 * math.cos(i * .8), 2), .1, round(.95 * math.sin(i * .8), 2)], "#1A1218" if i % 3 == 0 else "#E0B85A") for i in range(8)], *espiga(-1.7, .02, .3, 1.1), *espiga(1.7, .02, .3, 1.1)], TE, SALA)
cena(c, "visoes", 18.2, [1.6, 1.8, 5.0], [-.1, 1.5, 4.0], [0, 1.1, 0], [*ergo(), *gente(0, .1, "h", ROUPAS[1], 1.6), *pao(.35, .85, .5, .5), *[bola(r, [x, 1.7, -.4], cc, glow=1.0, fromMs=k(16.4 + i * .15), moves=[dict(atMs=k(16.4 + j * .45), position=[round(x + .18 * math.sin(j + i), 2), round(1.6 + .3 * math.cos(j * .9 + i), 2), -.4]) for j in range(6)]) for i, (x, r, cc) in enumerate(((-1.5, .2, "#E86AC8"), (-1.0, .13, "#6AE8C8"), (-.6, .1, "#F2C230"), (.8, .15, "#6A9AF0"), (1.3, .22, "#F27A3A"), (1.8, .12, "#B06AF0")))]], TE, SALA)
seq(c, ("lsd", 23.1, "s_cogumelos", *zo(.82, .66, 1.7, 2.0)))
cena(c, "caso", 28.3, [-1.4, 1.6, 4.6], [.1, 1.35, 3.6], [0, 1.0, 0], [parede("#2E2420"), *pedestal(0, 0, 1.1, .6), *pao(0, .63, 0, 1.15), CARTAZ("CASO ENCERRADO?", 0, 1.5, -.5, 2.1, .38, 130, "#2E7A46", fromMs=k(25.8), untilMs=k(27.3)), CARTAZ("NÃO", 0, 1.5, -.5, 1.0, .4, 160, VM, fromMs=k(27.3))], MD, SALA)
cena(c, "vaso", 34.0, [.9, 1.5, 4.6], [-.1, 1.3, 3.7], [0, 1.05, 0], [parede("#3A1E22"), *[bloco([4.4, .5, .5], [0, 1.05 + d * .72, -.1], "#A8484A", moves=[dict(atMs=k(30.4), position=[0, 1.05 + d * .72, -.1]), dict(atMs=k(32.4), position=[0, 1.05 + d * .33, -.1])]) for d in (-1, 1)], *[bola(.1, [-2.0, 1.05, .1], "#E8332A", glow=.4, fromMs=k(28.3 + (i % 8) * .3), moves=[dict(atMs=k(28.3 + (i % 8) * .3), position=[-2.1, round(.85 + (i * 3 % 5) * .1, 2), .1]), dict(atMs=k(30.0 + (i % 8) * .22), position=[round(1.9 - (i % 8) * .1, 2), round(.9 + (i * 3 % 5) * .08, 2), .1])], untilMs=k(31.6 + (i % 8) * .12)) for i in range(16)], *[bola(.1, [round(-2.0 + (i % 6) * .24, 2), round(.99 + (i // 6) * .13, 2), .16], "#8E1E1A", fromMs=k(32.2)) for i in range(9)]], MD, SALA)
seq(c, ("escurece", 37.9, "s_antonio", *rt(.4, 1.0)))
cena(c, "sentado", 40.7, [1.5, 1.8, 6.0], [-.1, 1.5, 5.0], [0, 1.1, 0], [parede("#4A3E34"), *mesa(0, -.1, 1.2, .6, .5), *[p for p in gente(0, -.05, "h", ROUPAS[0], 1.4, y=.42) if p["position"][1] > .62], *[p for d in (-1, 1) for p in (cil(.05, .5, .05, [d * .16, .32, .36], "#D9B08C"), bloco([.13, .1, .28], [d * .16, .07, .44], "#1E1418"))], CARTAZ("DANÇAR? NÃO", 0, 2.05, -1.2, 1.7, .34, 130, VM, fromMs=k(39.4))], TE, SALA)
c.globo("centeio", 44.8, gc((40.6, 7.0, 49.6, .4, .2), (44.8, 7.4, 49.2, .3, .3)), (10, 20), routes=rios(40.8, 42.6), pins=[pin(STR, "Estrasburgo", 41.2, size=24)], clouds=lv((0, .05)), exposure=1.3)
c.motion("segundo", 46.9, P("Suspeitos", qtd=3, alvo=2, alvoMs=700))
seq(c, ("paracelso", 51.5, "paracelso", *rt(.35, 1.0)), ("ri", 55.0, "paracelso", *rt(.3, 1.3)))
cena(c, "birra", 61.6, [-1.8, 1.9, 6.2], [.1, 1.6, 5.0], [0, 1.05, 0], [*rua(), *troffea(-.1, .3, 55.0, 61.8), *gente(-1.5, .5, "h", "#3F5E7A", 1.6), CARTAZ("TEORIA DE PARACELSO", 0, 2.02, -.6, 2.4, .3, 95, "#5A5F6E"), *[dict(p, fromMs=k(59.0 + i * .5)) for i, (x, z) in enumerate(((1.2, .5), (2.1, .2), (.9, -.5))) for p in dg(x, z, 59.0, 61.9, i * 2, 1.45, tipo="m")]], PR, DIA)
seq(c, ("pes", 65.4, "hond1", *zo(.5, .8, 1.4, 1.75)))
c.motion("riscos", 70.5, P("ListaRiscada", y=.5, s=1.3, largura=640, itens=[dict(texto="Veneno no pão", emMs=200, riscaMs=c.r(67.9)), dict(texto="Teatro", emMs=700, riscaMs=c.r(69.8))]), fundo="papel")
seq(c, ("cabeca", 73.04, "s_demonios", *zo(.5, .42, 1.15, 1.35)))
c.tx = [T(.3, 1.8, "O pão?", size=58), T(5.0, 6.2, "Boa resposta", size=54), T(9.9, 11.1, "Esporão", size=58, color="secondary"), T(18.6, 22.8, "Origem do LSD", size=54), T(34.3, 36.5, "O pé escurece", size=54), T(41.2, 44.4, "Nem todos comiam", size=48), T(47.2, 50.0, "Oito anos depois", size=52), T(50.3, 51.5, "Paracelso", size=58, color="secondary"), T(61.9, 65.2, "Por birra?", size=56), T(70.7, 72.6, "O que pensavam?", size=50)]
c.so += [S("toque", .3), S("toque", 9.8), S("vento", 13.5, durationMs=1500, volume=.4), S("subida", 16.4), S("toque", 25.8), S("impacto", 27.3), S("impacto", 32.3), S("impacto", 39.4), S("toque", 45.7), S("toque", 50.3), S("clique", 59.0), S("clique", 59.5), S("clique", 60.0), S("clique", 67.9), S("clique", 69.8)]
pay(c, (2, 27.3)); c.salva()

# 7 ================================================================ o santo
c = Cap(7, 68.26, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "mesa", 4.1, [-1.4, 1.7, 4.8], [.1, 1.35, 3.8], [0, .85, 0], [*ergo(), *mesa(0, .2, 1.7, .8, .62), cil(.24, .09, .14, [0, .69, .25], "#8E6238"), cil(.2, .02, .2, [0, .73, .25], "#3E2A1C"), *gente(-.55, -.55, "m", ROUPAS[1], 1.45), *gente(.6, -.55, "h", ROUPAS[2], 1.45)], TE, dict(SALA, ambient=.45))
seq(c, ("fome", 8.2, "mendigos", *rt(.55, 1.0)), ("morrendo", 10.3, "cavaleiros", *rt(.7, 1.05)), ("peste", 12.2, "morte", *rt(.5, 1.0)), ("sifilis", 16.1, "leito", *rt(.25, 1.05)))
cena(c, "calor", 18.4, [1.8, 1.7, 6.6], [-.2, 1.9, 5.6], [0, 1.4, 0], [*rua(), bola(.75, [1.0, 3.6, -3.2], "#FFB02E", glow=2.2), lz(0, 1.0, 2.6, 1.0, 5, 6, "#FFB02E"), *gente(-.6, .5, "car", ROUPAS[3], 1.4), *gente(.8, .6, "m", ROUPAS[4], 1.4)], PR, DIA, bloco([26, 14, .1], [0, 3.5, -4.2], "#E0A860"))
seq(c, ("cabeca", 20.3, "hond2", *zo(.45, .62, 1.4, 1.65)), ("vito", 23.5, "s_vito", *zo(.38, .5, 1.0, 1.15)), ("martir", 29.1, "s_vito", *zo(.42, .62, 1.35, 1.6)), ("rezava", 31.8, "s_choro", *A1))
cena(c, "castiga", 37.3, [-1.7, 1.8, 5.4], [.1, 1.5, 4.4], [0, 1.1, 0], [parede("#2A2024"), *altar(-1.0, -.6, 1.0), lz(0, -1.0, 2.2, .3, 6, 3.5, "#FF3A2A", fromMs=k(34.6)), *[dict(q, untilMs=k(35.6)) for q in gente(1.0, .3, "h", ROUPAS[5], 1.55)], *[dict(q, fromMs=k(35.6)) for q in danca(gente(1.0, .3, "h", ROUPAS[5], 1.55, alto=True), 35.6, 37.6)]], PD, CAPE)
cena(c, "viaja", 42.4, [2.2, 2.4, 7.4], [-.2, 1.9, 6.0], [0, .75, 0], [bloco([11, .06, 1.5], [0, .05, -.6], "#2F6480"), *[bloco([.7, .03, .05], [round(-2.6 + i * 1.1, 2), .1, round(-.9 + (i % 3) * .3, 2)], "#8FC0D8", glow=.3) for i in range(6)], *[p for x, z in ((-3.2, -1.7), (-1.4, -1.9), (.6, -1.75), (2.6, -1.9)) for p in arv(x, z, .9)], CEU, *mov([p for i in range(4) for p in gente(-3.2 + i * .75, .75 + (i % 2) * .25, ("pad", "car", "m", "h")[i], ROUPAS[i + 2], 1.3)], 37.3, 42.4, 2.2)], GR, DIA)
seq(c, ("praca", 48.2, "bruegel", *A1), ("vizinha", 52.6, "hond1", *zo(.42, .5, 1.45, 1.8)))
cena(c, "pequei", 56.9, [1.3, 1.7, 6.6], [-.1, 1.7, 5.8], [0, 1.15, 0], [parede("#2A2024"), *santo(0, -.9, 2.3, .5), *pedestal(0, -.9, 1.4, .5), *gente(0, .8, "h", ROUPAS[1], 1.1), lz(0, 0, 2.6, .2, 6, 3.5, "#FF5A3A")], PD, CAPE)
cena(c, "treme", 58.9, [-.8, .7, 2.8], [.2, .55, 2.1], [0, .4, 0], [*rua(), *[q for d in (-1, 1) for q in danca([cil(.09, .7, .1, [d * .2, .5, .3], "#D9C7A8"), bloco([.17, .12, .38], [d * .2, .08, .38], "#4A3222")], 56.9, 59.1, 0, .05 if d > 0 else .004, .12)], cil(.3, .5, .42, [0, 1.0, .3], ROUPAS[1]), lz(0, 0, .5, 2.4, 5, 5)], PR, CAPE, CEUT)
cena(c, "piorideia", 63.1, [2.4, 2.4, 7.6], [-.2, 1.9, 6.0], [0, 1.0, 0], [*rua(), *palco(0, -.2, 3.2), *[p for i in range(3) for p in dg(-1.0 + i, -.2, 58.9, 63.3, i, 1.3, y=.46)], *povo(2, 8, .62, 1.0, .5, ROUPAS, e=1.15), CARTAZ("PIOR IDEIA", 0, 2.3, -.8, 1.7, .36, 150, VM, fromMs=k(61.6))], PR, ALERTA, CEUT)
seq(c, ("testou", 68.26, "s_estrada", *A4))
c.tx = [T(2.9, 4.0, "Quase nada", size=56), T(4.4, 6.3, "3 anos de fome", size=54), T(10.6, 12.1, "Peste", size=58), T(13.8, 16.0, "Sífilis", size=58), T(16.4, 18.2, "Julho muito quente", size=48), T(18.8, 20.2, "E a cabeça?", size=54), T(21.6, 23.4, "São Vito", size=56, color="secondary"), T(26.4, 28.9, "Morto por sua fé", size=52), T(29.4, 31.6, "Quem dançava rezava", size=46), T(37.7, 40.0, "Crença segue rios", size=50), T(53.0, 54.9, "O santo está aqui", size=50), T(65.5, 67.8, "Testou sem querer", size=50)]
c.so += [S("impacto", 2.9), S("toque", 4.4), S("toque", 10.5), S("toque", 13.8), S("impacto", 21.6), S("impacto", 34.6), S("passagem", 37.4), S("impacto", 53.7), S("impacto", 57.0), S("impacto", 61.6), S("subida", 65.4)]
c.salva()

# 8 ================================================================ os sapatos vermelhos
c = Cap(8, 97.6, dict(already=4, alreadyPaid=[1, 2]))
c.globo("saverne", 5.8, gc((0, 7.9, 48.5, .3, .1), (5.8, 7.55, 48.66, .13, .3)), (10, 20), pins=[pin(STR, "Estrasburgo", .4, size=26), pin(SAV, "Saverne", 2.8, size=26, side="left")], routes=[rota(1.4, 3.4, STR, SAV)], clouds=lv((0, .04)), exposure=1.3)
seq(c, ("morro", 8.3, "s_estrada", *zo(.25, .3, 1.2, 1.4)), ("capela", 9.7, "s_capela", *A2), ("parou", 12.3, "s_vito", *zo(.35, .5, 1.1, 1.3)))
cena(c, "carrocas", 19.8, [-3.0, 2.3, 8.6], [.2, 1.8, 6.6], [0, .85, 0], [*rua(), *mov([p for i in range(3) for p in (*carroca(-4.6 + i * 2.5, .5, .85, coberta=False), *cavalo(-3.2 + i * 2.5, .5, .85, ("#6B4A34", "#3E2A1C", "#8E6A4A")[i]), *gente(-4.85 + i * 2.5, .5, "m", ROUPAS[i], .95, y=.4, alto=True), *gente(-4.35 + i * 2.5, .45, "h", ROUPAS[i + 3], .95, y=.4, alto=True))], 12.4, 19.8, 2.4)], PR, DIA)
seq(c, ("estrada", 21.7, "s_peregrinos", *A1))
cena(c, "embaixo", 26.1, [1.6, 2.0, 5.8], [-.1, 1.7, 4.8], [0, 1.15, 0], [parede("#5A4A44"), disco(.5, .06, [-2.0, 2.2, -1.42], "#C98A3E", glow=.8), disco(.5, .06, [2.0, 2.2, -1.42], "#5E7FA8", glow=.8), *altar(0, -.9, 1.25), *gente(-1.7, .1, "pad", e=1.5), *gente(1.7, .1, "pad", e=1.5), *[p for i in range(3) for p in dg(-.75 + i * .75, .75, 21.6, 26.3, i, 1.2)]], PD, CAPE)
cena(c, "escultura", 31.2, [-1.5, 1.6, 4.6], [.6, 1.4, 3.2], [0, 1.15, 0], [parede("#2A2024"), *pedestal(0, -.1, 1.2, .5), *santo(0, -.1, 1.5, .52), *vela(-1.1, .1, .5), *vela(1.1, .1, .5), lz(0, .4, 1.6, 1.6, 5, 5)], PR, SALA)
cena(c, "calca", 36.5, [-1.4, 1.6, 5.2], [.1, 1.2, 3.9], [0, .85, 0], [parede("#5A4A44"), *gente(1.5, -.4, "pad", e=1.6), *[dict(q, untilMs=k(34.4)) for q in gente(0, .2, "m", ROUPAS[4], 1.65, sap="#D86A54")], *[dict(q, fromMs=k(34.4)) for q in gente(0, .2, "m", ROUPAS[4], 1.65, sap=VERM2)], *cruzp(-.36, .82, .42, 1.0, fromMs=k(31.4)), lz(0, 0, .6, 1.3, 3, 3, fromMs=k(34.4))], PD, CAPE)
cena(c, "vermelho", 39.5, [1.3, 1.0, 3.4], [-.2, .8, 2.5], [0, .5, 0], [parede("#1E1A20"), *pedestal(0, 0, 1.5, .34), *sapato(-.1, .37, 0, 1.4), lz(0, 0, 1.6, 1.0, 5, 4), *[CARTAZ("?", .62, .74, -.1, .28, .32, 130, VM, fromMs=k(37.4))]], NT, SALA)
cena(c, "cruzes", 46.1, [-1.0, 1.7, 2.7], [.2, 1.35, 2.2], [0, .5, 0], [parede("#3A302C"), *pedestal(0, 0, 1.8, .34), *sapato(-.1, .37, -.2, 1.3, cruz=dict(fromMs=k(41.0))), bloco([.8, .24, .05], [0, .5, .42], "#3E2418", fromMs=k(43.2)), bloco([.3, .05, .02], [0, .5, .46], "#FFE9A8", glow=1.2, fromMs=k(43.5)), bloco([.06, .2, .02], [0, .5, .46], "#FFE9A8", glow=1.2, fromMs=k(43.5)), *[gota(round(-.35 + i * .12, 2), 1.5, .7, 44.6 + i * .16, 0, .03) for i in range(7)]], PD, SALA)
seq(c, ("latim", 48.2, "s_catedral", *rt(.8, 1.2)))
cena(c, "param", 52.3, [1.7, 1.8, 5.6], [-.1, 1.5, 4.6], [0, .95, 0], [parede("#5A4A44"), *altar(0, -1.0, 1.1), *[p for i, x in enumerate((-1.4, 0, 1.4)) for p in [*[dict(q, untilMs=k(49.6)) for q in dg(x, .5, 48.0, 49.8, i, 1.4, sap=VERM2)], *[dict(q, fromMs=k(49.6)) for q in gente(x, .5, ("m", "h", "m")[i], ROUPAS[i], 1.4, sap=VERM2)]]]], PD, CAPE)
cena(c, "desce", 59.7, [-2.6, 2.6, 8.4], [.3, 2.1, 6.8], [0, 1.2, -.4], [*morro(0, -1.2, 1.0), *mov([*carroca(-3.0, 1.35, .75, coberta=False), *cavalo(-1.8, 1.35, .75), *gente(-3.0, 1.35, "m", ROUPAS[3], .9, y=.35, alto=True)], 53.4, 58.8, 2.6), CARTAZ("PERDÃO", 0, 3.55, -.9, 1.7, .42, 150, "#2E7A46", fromMs=k(52.5))], GR, DIA)
cena(c, "teste", 64.3, [-1.6, 2.1, 7.4], [.1, 1.8, 6.2], [0, 1.0, 0], [parede("#4A4440"), bloco([.06, 2.8, 2.6], [0, 1.4, -.2], "#2A2624"), *palco(-1.75, -.1, 2.4, 1.1, .36), *[p for i in range(3) for p in dg(-2.5 + i * .75, -.1, 59.6, 64.5, i, 1.25, y=.4)], CARTAZ("PALCO: ESPALHOU", -1.75, 2.2, -.6, 2.5, .38, 115, VM, fromMs=k(59.9)), *[p for i in range(3) for p in gente(1.0 + i * .75, .1, ("m", "h", "m")[i], ROUPAS[i], 1.3, sap=VERM2)], CARTAZ("SAPATO: PARARAM", 1.75, 2.2, -.6, 2.5, .38, 115, "#2E7A46", fromMs=k(62.2))], PD, DIA)
cena(c, "fungo", 68.7, [1.1, 1.4, 3.9], [-.1, 1.15, 3.1], [0, .85, 0], [parede("#2E2420"), *pedestal(-.8, 0, .9, .45), *sapato(-.85, .48, .1, 1.0), *espiga(.9, .05, 0, 1.15), *risco(.9, 1.0, .35, 1.3, fromMs=k(65.7))], MD, SALA)
seq(c, ("coletivo", 73.4, "bodas", *A1))
c.motion("receita", 78.1, P("Passos", .5, .48, 1.25, itens=[dict(texto="Corpo no limite", emMs=c.r(73.6)), dict(texto="Crença forte", emMs=c.r(74.9)), dict(texto="Alguém na frente", emMs=c.r(76.2))], corpo=54))
seq(c, ("real", 81.7, "hond2", *zo(.42, .45, 1.3, 1.65)))
c.globo("africa", 85.9, gc((81.6, 20, 5, 1.6, 0), (85.9, 31.7, -1.8, .45, .2)), (35, 5), pins=[pin([31.65, -1.6], "Tanganica, 1962", 84.4, size=26)], clouds=lv((0, .12)), exposure=1.25)
cena(c, "riso", 90.6, [-1.7, 1.8, 5.8], [.1, 1.5, 4.6], [0, 1.0, 0], [parede("#8E9A7E"), bloco([2.4, 1.1, .05], [0, 1.75, -1.42], "#2E4A3A"), *[p for i, x in enumerate((-1.2, 0, 1.2)) for p in (*mesa(x, .75, .9, .45, .5), *anda([q for q in pessoa(x, .2, "#E9EEF2", (0, 2, 0)[i], 1.35) + rosto(x, .2, 1.35, .02) + [bola(.118 * 1.35, [x, .98, .16], "#1A1412"), bloco([.075, .035, .02], [x, .86, .345], "#F2F4F6")]], *[(85.8 + j * .22, .03 if j % 2 else -.03, .05 if j % 2 else 0, 0) for j in range(23)]), CARTAZ("HA HA", x + .1, 1.55 + (i % 2) * .25, .1, .72, .32, 120, "#C98A1E", fromMs=k(87.4 + i * .5)))]], TE, DIA)
c.motion("noventa", 92.7, P("Gente", .5, .48, 1.05, total=159, acesos=95, colunas=27, acendeMs=100, durMs=1300, corpo=46))
cena(c, "professor", 94.4, [1.3, 1.7, 4.8], [.1, 1.5, 4.2], [0, 1.1, 0], [parede("#8E9A7E"), bloco([2.8, 1.2, .05], [0, 1.75, -1.42], "#2E4A3A"), *civil(0, .1, "#3F5E7A", 1.7, 0), CARTAZ("PROFESSORES: 0", 0, 1.95, -1.3, 2.3, .4, 120, "#5A5F6E")], TE, DIA)
c.motion("escolas", 97.6, P("Contador", .5, .48, 1.35, valor=14, rotulo="escolas fechadas", durMs=1300))
c.tx = [T(10.0, 12.1, "Lá, ela parou", size=54), T(20.0, 21.5, "Três dias de estrada", size=46), T(27.0, 30.8, "ELA AINDA EXISTE", size=46), T(46.4, 48.0, "Incenso e latim", size=52), T(50.0, 51.0, "Pararam", size=58, color="secondary"), T(56.3, 59.4, "Uma semana", size=56), T(64.7, 66.6, "Fungo, não", size=54), T(67.0, 68.5, "Medo?", size=58), T(71.9, 73.2, "Surto coletivo", size=54, color="secondary"), T(80.3, 81.5, "Dor de verdade", size=52)]
c.so += [S("toque", 2.8), S("impacto", 9.9), S("passagem", 15.8), S("toque", 24.0), S("impacto", 26.3), S("toque", 31.4), S("impacto", 34.4), S("toque", 37.4), S("clique", 41.0), S("clique", 43.5), S("impacto", 49.7), S("subida", 52.4), S("impacto", 59.9), S("impacto", 62.2), S("impacto", 65.7), S("impacto", 71.8), S("clique", 73.7), S("clique", 75.0), S("clique", 76.3), S("clique", 87.4), S("clique", 87.9), S("clique", 88.4), S("clique", 94.6)]
pay(c, (3, 62.2)); c.salva()

# 9 ================================================================ até morrer?
c = Cap(9, 58.7, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("morte", 2.1, "morte", *rt(.45, 1.0)))
c.motion("quinze", 5.6, P("Contador", .5, .48, 1.35, valor=15, rotulo="mortos por dia, dizem", durMs=1500))
seq(c, ("centenas", 8.4, "cavaleiros", *rt(.7, 1.0)))
cena(c, "arquivo", 13.7, [-1.7, 1.8, 5.2], [.1, 1.5, 4.0], [0, 1.0, 0], [parede("#3E322A"), *[bloco([1.1, .06, .4], [x, y, -1.2], MADEIRA) for x in (-1.9, 1.9) for y in (.6, 1.2, 1.8)], *[p for x in (-1.9, 1.9) for y in (.63, 1.23, 1.83) for p in livros(x - .2, y, -1.2, 3, .7)], *mesa(0, .1, 2.0, .9, .66), *[bloco([.42, .02, .56], [x, .71 + j * .02, .15], "#EADBB4", rotationY=g) for x, j, g in ((-.55, 0, .2), (-.5, 1, -.1), (.1, 0, .05), (.62, 0, -.25), (.6, 1, .1))], *vela(-.05, -.15, .26, .69), *papel(0, 1.75, -1.0, .7, .9, fromMs=k(10.6))], MD, SALA)
c.motion("ficha", 21.0, P("Dossie", codigo="1518", linhas=[dict(rotulo="DANÇA:", valor="anotada"), dict(rotulo="PROIBIÇÃO:", valor="anotada"), dict(rotulo="PANDEIRO:", valor="anotado"), dict(rotulo="MORTOS:", valor="nada escrito")], carimbo="NADA CONSTA", carimboMs=c.r(19.6)), **R)
c.pag("nenhum", 23.5, "ordem", [.15, .1, 1.5], [-.1, -.2, 1.15], [0, 0, 0], [0, -.1, 0])
c.motion("seculo", 31.9, P("LinhaDoTempo", paradas=[dict(ano=1518, emMs=300, titulo="A dança"), dict(ano=1636, emMs=c.r(27.8), titulo="O relato dos mortos")], pxPorAno=11, passo=20, cor=OURO))
seq(c, ("relato", 35.5, "hond2", *zo(.6, .35, 1.3, 1.5)))
cena(c, "pode", 41.4, [1.6, 1.7, 5.4], [-.1, 1.3, 4.3], [0, .75, 0], [*rua(), *caida(-.2, .6, 1.6, ROUPAS[4]), *gente(1.25, .3, "fre", e=1.5), *gente(-1.6, .1, "h", ROUPAS[1], 1.5), bola(.6, [2.4, 3.6, -3.2], "#FFB02E", glow=2)], PR, DIA, bloco([26, 14, .1], [0, 3.5, -4.2], "#E0A860"))
seq(c, ("provar", 43.7, "ordem", *zo(.5, .4, 1.1, 1.3)))
c.motion("balanca", 49.0, P("Balanca", .5, .5, 1.25, esquerda=txt("1 PANDEIRO", 34), direita=txt("15 MORTOS POR DIA", 26), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(45.6), peso=-.6)], cor=OURO))
cena(c, "perdido", 51.4, [-1.3, 1.8, 5.0], [.1, 1.5, 4.0], [0, 1.0, 0], [parede("#3E322A"), *mesa(-.6, 0, 1.4, .8, .66), *[bloco([.36, .02, .48], [round(-.9 + i * .1, 2), .72 + i * .02, .1], "#EADBB4", rotationY=.2 * i, moves=[dict(atMs=k(49.2 + i * .22), position=[round(-.9 + i * .1, 2), .72 + i * .02, .1]), dict(atMs=k(50.1 + i * .22), position=[round(.3 + i * .3, 2), 1.5 - (i % 3) * .2, .3]), dict(atMs=k(51.0 + i * .22), position=[round(1.4 + i * .3, 2), .1 + (i % 2) * .5, .8])]) for i in range(6)], *chamas(1.9, .02, .4, .7, 6, .7, 49.0, 51.6)], MD, SALA)
cena(c, "boca", 55.4, [1.9, 1.9, 6.6], [-.1, 1.6, 5.6], [0, 1.15, 0], [*rua(), *[p for i in range(5) for p in (*gente(-2.2 + i * 1.1, .4, ("h", "m", "men", "m", "car")[i], ROUPAS[i], 1.35), CARTAZ("†", round(-2.2 + i * 1.1, 2), round(1.7 + i * .05, 2), .3, round(.24 + i * .11, 2), round(.26 + i * .1, 2), 130 + i * 12, VM, fromMs=k(51.7 + i * .7)))]], PR, CAPE, CEUT)
seq(c, ("contava", 58.7, "roda", *A3))
c.tx = [T(.2, 1.9, "Até morrer?", size=56), T(5.9, 8.2, "Seriam centenas", size=52), T(8.7, 10.4, "Vamos aos papéis", size=50), T(21.3, 23.3, "Nem um número", size=54, color="secondary"), T(32.2, 35.2, "Relato de 1636", size=52), T(37.6, 41.0, "Pode ter havido", size=52), T(41.8, 43.5, "Ninguém provou", size=54, color="secondary"), T(55.8, 58.0, "Um pouco mais", size=54)]
c.so += [S("impacto", .2), S("clique", 4.0), S("toque", 10.6), S("clique", 13.9), S("clique", 15.5), S("clique", 17.3), S("carimbo", 19.6), S("passagem", 26.6), S("impacto", 30.0), S("impacto", 42.0), S("toque", 45.6), S("vento", 49.2, durationMs=1800, volume=.5), *[S("clique", 51.7 + i * .7, volume=.6) for i in range(5)]]
c.salva()

# 10 =============================================================== a cidade que ainda dança
c = Cap(10, 42.7, dict(already=4, alreadyPaid=[1, 2, 3]))
cena(c, "setembro", 3.6, [-1.8, 1.9, 6.4], [.1, 1.5, 5.0], [0, .95, 0], [*rua(), *[p for i, x in enumerate((-1.3, 0, 1.3)) for p in [*[dict(q, untilMs=k(1.0 + i * .5)) for q in dg(x, .4, 0, 1.2 + i * .5, i, 1.45)], *[dict(q, fromMs=k(1.0 + i * .5)) for q in gente(x, .4, ("m", "h", "m")[i], ROUPAS[i], 1.45)]]]], PR, DIA, CEUT)
cena(c, "some", 6.2, [1.6, 1.8, 6.0], [-.2, 1.7, 5.6], [0, 1.0, 0], [*rua(acesa=True), *[dict(p) for p in mov([q for q in gente(0, .5, "m", VM, 1.5) if q not in rosto(0, .5, 1.5, .26)], 3.4, 6.4, 1.6, 0, -.7)]], PR, dict(CAPE, key="#A8BEE8"), CEUN)
seq(c, ("casos", 9.4, "beham4", *A1), ("sobrou", 13.1, "v_danca1", *A3))
c.globo("ech", 15.5, gc((13.0, 6.8, 49.6, .5, .1), (15.5, 6.5, 49.75, .22, .3)), (10, 20), pins=[pin(ECH, "Echternach", 13.4, size=30)], clouds=lv((0, .05)), exposure=1.3)
fl(c, ("pula", 19.6, "v_danca2", *PQ), ("lencos", 22.7, "v_danca1", *PQ), ("procissao", 26.6, "v_danca3", *PQ), ("tembanda", 27.9, "v_banda", *PQ), ("santo", 30.7, "v_igreja", *PQ))
seq(c, ("para", 33.7, "v_farda", *A2))
cena(c, "sozinha", 39.8, [2.2, 2.2, 8.0], [-.2, 1.6, 5.6], [0, .95, 0], [*rua(), *troffea(0, .4, 33.6, 40.0, 1.65)], PR, DIA, CEUT)
cena(c, "musica", 42.7, [-.2, 1.7, 6.0], [.1, 1.9, 6.8], [0, .95, 0], [*rua(), *troffea(0, .4, 39.8, 43.0, 1.65), *[p for i, x in enumerate((-2.3, -1.3, 1.3, 2.3)) for p in musico(x, .1, i, 1.4, fromMs=k(40.0 + i * .35))]], PR, DIA, CEUT)
c.tx = [T(.4, 1.8, "Setembro", size=56), T(4.0, 5.9, "Some dos papéis", size=52), T(6.6, 9.0, "Mais um século", size=52), T(11.7, 12.9, "Menos um lugar", size=50), T(15.9, 18.6, "Todo ano, na terça", size=48)]
c.so += [S("impacto", .3), S("vento", 3.6, durationMs=2200, volume=.4), S("toque", 13.4), S("subida", 30.9), S("toque", 34.0), S("impacto", 40.1)]
c.salva()
