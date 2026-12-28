#!/usr/bin/env python3
"""Monta os storyboards de tumba-qin-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
XIAN, MAR, JAP = [109.27, 34.38], [119.9, 35.6], [136.0, 33.7]
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, *itens):
    """(id, fim, filme, de, ate, desde, corta)"""
    for i, b, v, *m in itens: c.filme(i, b, v, *m, **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.25), (.5, .5, 1.03)], [(.58, .5, 1.06), (.44, .48, 1.24)], [(.5, .55, 1.04), (.5, .45, 1.26)]
PQ, PA = [(.5, .5, 1.0), (.5, .5, 1.1)], [(.5, .5, 1.12), (.5, .5, 1.0)]
def rt(cy, z=1.0, cx=.5): return [(cx, cy, z), (cx, cy, z + .12)]
GR, TE, MD, PD, NT = bx(8.4, 4.8, "#5A7A42"), bx(7.6, 4.6, "#8E6B45"), bx(7.0, 4.2, "#4A3A34"), bx(7.4, 4.4, "#5E5A54"), bx(7.4, 4.4, "#2A2622")
DIA = dict(key="#FFF0D2", rim="#9FC4E8", background="#141C22", ambient=.85, angle=.85, beam=.04, focus=[0, .8, 0])
TUM = dict(key="#FFB56A", rim="#7F9AD0", background="#0A0706", ambient=.5, angle=.8, beam=.1, focus=[0, .7, 0])
CEU = bloco([24, 13, .1], [0, 3.5, -3.3], "#8DB4CC")
def cena(c, i, b, p, q, t, o, base, mood, **x):
    if mood is DIA and not any((a.get("size") or [0])[0] >= 11 for a in o): o = [*o, CEU]
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def tribunal(cor="#5A2E2A"): return [parede(cor), *[cil(.13, 2.9, .13, [x, 1.45, -1.1], "#A33A2A") for x in (-3.2, -1.9, 1.9, 3.2)], bloco([2.6, .16, 1.4], [0, .08, -.7], "#8E7A58"), bloco([2.0, .16, 1.0], [0, .24, -.8], "#A08A64")]
def salao(estr=None):
    s = {"fromMs": k(estr)} if estr else {}
    return [parede("#1C1420"), *[dict(p, **s) for p in estrelas(4, 46, (-1.43, -1.41), (1.5, 2.9), 3.0)], *palacio(-1.75, -.7, .42), *palacio(1.75, -.7, .42), *palacio(0, -1.0, .5), *bau(-.95, .75, .34), *bau(1.05, .8, .34), *coroa(.35, .02, .95, .5), *jarro(-.35, .02, .95, .8)]
def veu(a, dur, n=9):  # pedaços de seda que caem
    r = random.Random(7); o = []
    for i in range(n):
        x, y, t = round(r.uniform(-.7, .7), 2), round(r.uniform(.9, 1.9), 2), a + dur * i / n
        o.append(bloco([r.uniform(.06, .14), r.uniform(.05, .12), .02], [x, y, .3], ("#5A4630", "#4A3A2A", "#6B5434")[i % 3], fromMs=k(t), moves=[dict(atMs=k(t), position=[x, y, .3]), dict(atMs=k(t + 1.1), position=[round(x + r.uniform(-.25, .25), 2), .05, .5])]))
    return o

# 1 ================================================================ gancho
c = Cap(1, 42.4, dict(lightAt=[25600, 28600, 31700, 34500]))
fl(c, ("morro", 4.1, "g_morroar", *PQ), ("estrada", 8.3, "g_estrada", *PQ, 0, 5))
seq(c, ("hg", 10.1, "hg1", *A1))
cena(c, "embaixo", 15.8, [1.8, 2.6, 8.4], [-.2, 1.7, 6.2], [0, 1.05, 0], [*monte(0, -.4, 1.0, .75, corte=True), bloco([5.4, .75, 1.9], [0, .38, -.6], "#7A5A3A"), *camara(0, .1, .55, 2.7, .95, fromMs=k(10.4)), lz(0, 0, .9, 1.4, 5, 3, "#FFC98A", fromMs=k(10.4))], GR, DIA)
cena(c, "porta", 20.2, [-1.6, 1.7, 6.4], [.1, 1.5, 5.0], [0, 1.25, 0], [parede("#3A342E", z=-1.0), *portao(0, -.5, 1.0), lz(0, 0, 2.2, 1.6, 5, 4)], PD, TUM)
fl(c, ("barro", 23.3, "n_exerc", *A1), ("ele", 25.7, "g_estnoite", *PQ, 3), ("q1", 28.5, "n_pitn", *A2), ("q2", 31.6, "nx_aguahg", *PQ))
seq(c, ("q3", 34.4, "cores", *A4), ("promessa", 38.2, "dlporta", (.5, .5, 1.02), (.5, .75, 1.5)), ("vez", 42.4, "dltorre", *A1))
c.tx = [T(1.4, 3.9, "Interior da China", size=52), T(8.5, 10.0, "Mercúrio", size=58, color="secondary"), T(11.2, 13.4, "2.200 anos", size=56), T(16.0, 18.2, "Nunca aberta", size=56), T(24.0, 25.6, "Ele, não", size=56), T(26.0, 28.3, "Um exército enterrado?", size=48), T(28.8, 31.4, "Um rio de mercúrio?", size=50), T(31.9, 34.2, "Quinze segundos?", size=52), T(35.6, 38.0, "Já abriram uma", size=54), T(38.5, 40.0, "Uma vez só", size=54)]
c.so += [S("vento", .1, durationMs=8000), S("impacto", 8.5), S("subida", 10.3), S("impacto", 16.0), S("toque", 23.5), S("toque", 25.7), S("toque", 28.6), S("toque", 31.7), S("impacto", 34.6), S("subida", 38.4)]
c.salva()

# 2 ================================================================ o poço
c = Cap(2, 69.8, dict(already=4))
c.globo("onde", 3.2, gc((0, 100, 28, .9, .2), (3.1, 109.3, 34.2, .3, .3)), (95, 15), pins=[pin(XIAN, "Xi'an", 1.2)], clouds=lv((0, .12)), exposure=1.25)
fl(c, ("seca", 5.4, "g_rostopb", *A1))
cena(c, "poco", 14.1, [2.0, 2.2, 6.4], [-.3, 1.7, 5.0], [0, .8, 0], [cil(.75, .05, .75, [0, .05, .3], "#3A2416"), cil(.62, .06, .62, [0, .06, .3], "#1A0E08"), *[bloco([.3, .2, .24], [round(.85 * math.cos(q * .7), 2), .12, round(.3 + .7 * math.sin(q * .7), 2)], ("#A5603A", "#8E5030")[q % 2]) for q in range(9)], *lavra(-1.25, .35, 1.5, "#4C6E9E"), *pa(-.75, .1, .5, 1.3), *lavra(1.25, .3, 1.45, "#6E7A5A"), *lavra(.45, -.75, 1.4, "#7E6A8E"), *lavra(-.6, -.85, 1.4, "#5A6A78"), cil(.5, .4, .85, [2.5, .2, -.6], "#7A5636"), *[bloco([.34, .14, .2], [2.0 + i * .24, .12 + (i % 2) * .14, .7], "#C25A34", glow=.15, fromMs=k(11.2 + i * .5)) for i in range(4)]], TE, DIA)
fl(c, ("terra", 17.2, "n_terra", *PQ, 0, 5), ("braco", 20.4, "n_pedacos", *A1), ("cabeca", 24.3, "dx_yang2", *PQ, 6.3), ("vila", 27.4, "dx_pit74", *PQ, 9.6))
cena(c, "travesseiro", 32.7, [-1.6, 1.9, 5.0], [.2, 1.6, 4.0], [0, .75, 0], [parede("#8E6E4C"), *janela2(), bloco([2.3, .2, 1.1], [0, .42, 0], "#6B4830"), *[bloco([.12, .4, .12], [a, .2, b], "#4F3422") for a in (-1.0, 1.0) for b in (-.42, .42)], bloco([2.2, .1, 1.0], [0, .56, 0], "#D9CDB2"), bloco([.34, .2, .62], [-.8, .7, 0], "#B8582F"), bola(.2, [-.68, .98, 0], PELE[1]), bola(.205, [-.75, 1.0, 0], CAB), deitado(.26, 1.25, [.25, .82, 0], "#5E7FA8"), *[bola(.02, [-.6, 1.02, .19], PRETO)], *[CARTAZ("Z", -.35 + i * .28, 1.2 + i * .17, .1, .26 + i * .05, .3, 170, "#8E6E4C", fromMs=k(29.8 + i * .5)) for i in range(3)]], TE, SALA)
cena(c, "carrinhos", 39.4, [1.7, 2.0, 6.4], [-.3, 1.6, 5.2], [0, .85, 0], [parede("#B8A27E"), CARTAZ("CENTRO DE CULTURA", 1.75, 1.95, -1.4, 2.2, .4, 120, VM), bloco([1.0, 1.7, .06], [1.6, .85, -1.42], "#5A3E2A"), *mov([*lavra(-.1, .55, 1.6), *[p for q in (0, 1) for p in [bloco([1.0, .08, .6], [-1.4 - q * 1.35, .42, .5 - q * .1], "#6B4830"), disco(.26, .07, [-1.4 - q * 1.35, .28, .85 - q * .1], "#3E2A1C"), *[bola(.13, [-1.7 + j * .3 - q * 1.35, .55 + (j % 2) * .1, .5 - q * .1], (BARRO, BARRO2)[j % 2]) for j in range(4)], bloco([.5, .05, .05], [-.7 - q * 1.35, .45, .5 - q * .1], "#6B4830")]]], 32.8, 36.2, .75), CARTAZ("10 IUANES", -.9, 1.75, .2, 1.7, .46, 150, "#2E7A46", fromMs=k(37.7))], TE, DIA)
seq(c, ("yang", 43.3, "yang", *rt(.35, 1.0, .5)))
fl(c, ("cavam", 48.5, "dx_cava74", *A1), ("lado", 51.0, "dx_perfura", *A3), ("fim", 54.8, "dx_moca", *A1), ("mil", 57.8, "nx_montearv", *PQ, 4))
seq(c, ("cavalos", 59.6, "geral2", *A3), ("armas", 61.3, "jian", (.4, .45, 1.3), (.6, .45, 1.5)))
cena(c, "leste", 66.1, [-3.4, 2.4, 6.4], [-2.2, 1.9, 5.4], [0, .8, 0], [*monte(-2.3, -1.3, .55), *tropa(5, 11, .42, -.9, .46, .95, x0=-1.4), bloco([.9, .05, .12], [2.6, 1.7, .4], OURO, glow=.8, fromMs=k(62.2)), CARTAZ("LESTE", 2.2, 2.05, .4, 1.0, .36, 140, AZUL, fromMs=k(62.2))], TE, DIA)
fl(c, ("posicao", 69.8, "n_cgfila", *PQ, 0, 5))
c.tx = [T(.5, 3.0, "Março de 1974", size=54), T(6.2, 8.4, "Yang Zhifa", size=54), T(8.6, 10.2, "Um poço", size=56), T(17.4, 18.7, "Um braço", size=56), T(18.9, 20.2, "Pontas de flecha", size=52), T(20.7, 23.0, "Uma cabeça", size=56, color="secondary"), T(25.4, 27.2, "Medo", size=58), T(28.8, 31.2, "Tijolo de travesseiro", size=48), T(40.0, 42.6, "Yang Zhifa", size=54), T(47.1, 48.4, "Tem soldado", size=54), T(49.7, 50.9, "Tem soldado", size=54), T(53.0, 54.6, "Não acaba", size=54), T(55.0, 57.6, "8 mil", size=56, color="secondary"), T(68.0, 69.6, "Guardando o quê?", size=52)]
c.so += [S("vento", 3.2, durationMs=2500), S("impacto", 11.2), S("impacto", 17.4), S("clique", 18.9), S("impacto", 20.7), S("toque", 28.8), S("carimbo", 37.7), S("clique", 47.1), S("clique", 49.7), S("impacto", 55.0), S("passagem", 61.4), S("subida", 66.4)]
c.salva()

# 3 ================================================================ o menino rei
c = Cap(3, 63.8, dict(already=4))
fl(c, ("reinos", 7.2, "n_batalha", *PQ, 0, 6))
cena(c, "menino", 10.5, [1.5, 1.9, 5.8], [-.1, 1.6, 4.5], [0, 1.1, 0], [*tribunal(), bloco([.9, 1.3, .12], [0, .95, -1.05], OUROS), bloco([.8, .3, .5], [0, .47, -.8], "#7A2E26"), *menino(0, -.75, 1.2, .58), *[p for x in (-1.6, 1.6) for z in (.1, .9) for p in corte_(x + (.3 if z > .5 else 0) * (1 if x > 0 else -1), z, 1.5, "#3F5A4C" if z < .5 else "#4A4A6E")]], MD, SALA)
fl(c, ("derruba", 14.5, "n_ataque", *PQ), ("sobra", 17.4, "n_batalha", *PQ, 4.5))
cena(c, "titulo", 23.0, [-1.4, 1.8, 5.8], [.1, 1.6, 4.6], [0, 1.3, 0], [*tribunal(), *imp1(0, -.7, 1.55, .32), CARTAZ("REI", 0, 2.18, -.2, .9, .42, 170, "#5A5F6E", untilMs=k(21.3)), *risco(0, 2.18, 0, .9, fromMs=k(18.6), untilMs=k(21.3)), CARTAZ("PRIMEIRO IMPERADOR", 0, 2.18, -.2, 2.9, .44, 150, VM, fromMs=k(21.3))], MD, SALA)
cena(c, "geracoes", 29.5, [-2.8, 2.0, 6.0], [-1.2, 1.8, 6.4], [.3, .9, -.4], [parede("#3A2A34"), *imp1(-1.7, .8, 1.5), *[p for i in range(6) for p in imp1(round(-.75 + i * .72, 2), round(.5 - i * .3, 2), round(1.35 - i * .14, 2), barba=i % 2 == 0, fromMs=k(23.2 + i * .42))], *[CARTAZ(t, x, y, z, .5, .3, 150, cor, fromMs=k(a)) for t, x, y, z, a, cor in (("1º", -1.7, 1.65, .8, 20, VM), ("2º", -.75, 1.5, .5, 23.3, AZUL), ("3º", -.03, 1.32, .2, 24.6, "#2E7A46"))], CARTAZ("10.000º", 2.75, 1.55, -1.0, 1.5, .5, 160, "#C98A1E", fromMs=k(27.4))], MD, SALA)
cena(c, "moeda", 31.8, [.8, 1.6, 4.0], [-.1, 1.4, 3.3], [0, 1.0, 0], [parede("#4A3A2E"), disco(.72, .12, [0, 1.05, 0], "#B8863A"), disco(.6, .14, [0, 1.05, 0], "#9C6E2C"), bloco([.34, .34, .18], [0, 1.05, .01], "#4A3A2E"), *[bloco([.1, .26, .05], [d, 1.05, .08], "#D9A84A") for d in (-.36, .36)]], MD, SALA)
seq(c, ("peso", 33.0, "peso", *A4), ("escrita", 34.4, "relevo", (.5, .35, 1.2), (.5, .4, 1.5)))
cena(c, "muralha", 37.0, [1.8, 2.0, 6.2], [-.2, 1.7, 5.2], [0, .8, 0], [*monte(-2.6, -1.4, .5), *monte(2.7, -1.5, .45), *[p for s in (-1, 1) for p in mov([p for i in range(5) for p in (bloco([.5, .7, .4], [s * (.27 + i * .52), .37, 0], ("#A8977A", "#978668")[i % 2]), *[bloco([.12, .16, .4], [s * (.27 + i * .52) + d, .8, 0], "#A8977A") for d in (-.16, .1)])] + [bloco([.62, 1.15, .55], [s * 2.6, .6, 0], "#8E7E62")], 34.5, 35.9, 0) ], *[dict(p, moves=[dict(atMs=k(34.4), position=[0, 2.6, 0]), dict(atMs=k(35.6), position=p["position"])]) for p in [bloco([.7, 1.2, .56], [0, .62, 0], "#B09E7E")]]], GR, DIA)
fl(c, ("estatua", 39.8, "g_estbus", *PQ))
cena(c, "livros", 44.3, [-1.2, 1.7, 5.2], [.2, 1.5, 4.2], [0, .95, 0], [parede("#2A1A16"), *[p for i, (x, y) in enumerate(((-.5, .35), (.1, .3), (.55, .4), (-.15, .7), (.35, .75))) for p in [dict(q, rotationY=.2 * i) for q in bambu(x, y, .1 * (i % 2), .75)]], *chamas(0, .1, .35, 1.5, 9, 1.9, 40.2), *corte_(-1.9, .2, 1.6, "#3A3A44"), *corte_(1.9, .2, 1.6, "#3A3A44")], NT, ALERTA)
seq(c, ("medo", 46.3, "qshret3_f", *rt(.42, 1.0)), ("atentado", 49.9, "atent2_f", *A1))
cena(c, "punhal", 53.4, [1.0, 2.5, 3.7], [-.1, 2.1, 2.9], [0, .75, .2], [parede("#5A2E2A"), *mesa(0, .2, 2.4, 1.1, .6), bloco([1.9, .03, .8], [0, .65, .2], "#E9DDBE"), *[bloco([.12, .12, .95], [x, .69, .2], "#7A4F30") for x in (-1.0, 1.0)], *rio3([(-.7, .0), (-.3, .2), (.1, .05), (.6, .25)], .675, "#2F6FA8", .05), *rio3([(-.6, .42), (-.1, .38), (.4, .5)], .675, "#8E6A44", .04), bloco([.62, .04, .1], [.42, .7, .3], "#4A5A68", rotationY=.35, fromMs=k(52.0)), bloco([.26, .07, .12], [.02, .7, .45], "#3A2418", rotationY=.35, fromMs=k(52.0)), bloco([.06, .08, .24], [.14, .7, .4], OUROS, rotationY=.35, fromMs=k(52.0))], MD, SALA)
def volta(o, a, b, r, f0, voltas=1.6, n=22):
    x0, z0 = r * math.cos(f0), r * .75 * math.sin(f0); return anda(o, *[(a + (b - a) * i / n, r * math.cos(f0 - math.tau * voltas * i / n) - x0, abs(math.sin(i * 1.9)) * .06, r * .75 * math.sin(f0 - math.tau * voltas * i / n) - z0) for i in range(n + 1)])
cena(c, "coluna", 56.5, [-.6, 2.4, 6.0], [.3, 2.1, 5.2], [0, 1.0, 0], [parede("#5A2E2A"), cil(.3, 3.0, .32, [0, 1.5, 0], "#B8402E"), cil(.45, .16, .5, [0, .08, 0], "#CFC6B4"), *volta(imp1(round(1.35 * math.cos(1.2), 3), round(1.35 * .75 * math.sin(1.2), 3), 1.5), 53.4, 56.8, 1.35, 1.2), *volta([*homem(round(1.35 * math.cos(2.9), 3), round(1.35 * .75 * math.sin(2.9), 3), "#4A5A3E", 1.5), bloco([.3, .04, .05], [round(1.35 * math.cos(2.9) + .28, 3), .85, round(1.35 * .75 * math.sin(2.9) + .1, 3)], "#DCE4EA", glow=.6)], 53.4, 56.8, 1.35, 2.9)], MD, SALA)
fl(c, ("resto", 59.4, "g_estatua", *PQ), ("morte", 63.8, "g_estnoite", *PQ))
c.tx = [T(3.4, 5.4, "Sete reinos", size=56), T(5.6, 7.1, "200 anos de guerra", size=48), T(8.4, 10.4, "13 anos", size=56), T(14.8, 17.2, "Menos de dez anos", size=50), T(30.2, 31.7, "Um dinheiro", size=54), T(31.9, 32.9, "Um peso", size=54), T(33.1, 34.3, "Uma escrita", size=54), T(35.8, 36.9, "Uma muralha", size=54), T(42.4, 44.1, "E estudiosos", size=52), T(44.6, 46.2, "Medo", size=56), T(47.0, 49.6, "Um mapa de presente", size=48), T(52.0, 53.3, "Um punhal", size=56, color="secondary"), T(61.4, 63.3, "Faltava a morte", size=52)]
c.so += [S("impacto", 5.6), S("toque", 8.4), S("impacto", 14.6), S("carimbo", 18.6), S("impacto", 21.3), S("clique", 23.3), S("clique", 24.6), S("impacto", 27.4), S("clique", 29.8), S("clique", 31.9), S("clique", 33.1), S("impacto", 35.6), S("vento", 40.0, durationMs=4000), S("impacto", 52.0), S("passagem", 53.4), S("subida", 59.6)]
c.salva()

# 4 ================================================================ um exército para o outro lado
c = Cap(4, 70.2, dict(already=4))
cena(c, "continua", 5.9, [-1.9, 2.3, 6.8], [.2, 1.9, 5.6], [0, .95, 0], [parede("#2E2630"), bloco([1.5, .7, .9], [0, .35, -.9], "#7A5A3A"), *imp1(0, -.9, 1.7, .72), *tropa(3, 10, .5, -.05, .5, 1.0)], TE, TUM)
cena(c, "leva", 10.4, [2.0, 2.4, 7.4], [-.2, 1.9, 6.4], [0, 1.05, 0], [*monte(0, -.4, 1.0, .75, corte=True), bloco([5.4, .75, 1.9], [0, .38, -.6], "#7A5A3A"), *camara(0, .1, .55, 3.4, 1.05, rios=False, fromMs=0), *[p for i, o in enumerate((bau(-1.25, .65, .34, .14), sold(-.75, .7, .75, .14), sold(.62, .7, .75, .14), jarro(.95, .14, .75, .9), cavalo(1.3, .55, .38, y=.14))) for p in mov([dict(q, fromMs=k(6.4 + i * .5)) for q in o], 6.4 + i * .5, 7.0 + i * .5, 0) for p in [dict(p, moves=[dict(atMs=k(6.4 + i * .5), position=[p["position"][0], p["position"][1] + 1.4, p["position"][2] + 1.3]), dict(atMs=k(7.0 + i * .5), position=p["position"])])]]], GR, DIA)
fl(c, ("antes", 15.8, "n_caixao", *PQ), ("deles", 19.2, "n_rostosn", *PQ, 0, 6))
seq(c, ("cavalarico", 22.3, "sentado_f", *PQ), ("acrobata", 24.7, "acro_f", *PQ), ("funcionario", 27.1, "atend_f", *PQ))
fl(c, ("gansos", 29.5, "gx_gansos", *PQ))
cena(c, "reparticao", 33.0, [1.5, 1.8, 5.2], [-.2, 1.6, 4.2], [0, 1.0, 0], [parede("#8E9484"), CARTAZ("SENHA 8.000", 1.15, 1.95, -1.42, 1.9, .44, 150, VM), *mesa(0, .2, 1.8, .8, .62), *sold(0, -.45, 1.6), *[bloco([.42, .03, .32], [-.55, .66 + i * .03, .2], "#F1EBD8" if i % 2 else "#E2D9C2") for i in range(9)], bloco([.16, .1, .16], [.45, .7, .25], "#C9261E"), cil(.03, .18, .03, [.45, .84, .25], "#3A2418"), *sold(-1.75, .85, 1.35), *sold(1.75, .85, 1.35)], PD, LAB)
fl(c, ("obra", 37.4, "n_montecg", *PQ), ("mil700", 41.1, "nx_obra2", *A1))
cena(c, "linha", 44.2, [-1.6, 1.9, 5.8], [.3, 1.6, 4.8], [0, .85, 0], [parede("#5A4634"), bloco([7.2, .14, .8], [0, .5, .1], "#3E3A3A"), *[cil(.06, .5, .06, [x, .25, .1], "#2A2828") for x in (-3, -1, 1, 3)], *mov([p for i in range(8) for p in sold(-3.9 + i * .95, .1, .95, .57, cabeca=i > 4)], 41.1, 44.6, .8), *lavra(-1.2, -.8, 1.5, "#6E5A44"), *lavra(1.2, -.8, 1.5, "#5A6A58")], TE, SALA)
fl(c, ("pernas", 47.1, "gx_soldado", *PQ), ("moldes", 50.0, "gx_esculpe", *PQ), ("muda", 53.3, "nx_moldao", *PQ), ("orelha", 55.3, "n_orelhas", *PQ, 1), ("gente", 59.0, "n_rostosn", *PQ, 7.5))
seq(c, ("outra", 62.3, "xa24", *A4))
fl(c, ("vala", 66.0, "gx_ossos", *PQ), ("construiram", 70.2, "gx_cranio3", *PQ))
c.tx = [T(3.2, 5.7, "Ele queria continuar", size=50), T(11.4, 14.0, "Pessoas de verdade", size=50), T(16.0, 17.6, "De barro", size=56), T(19.4, 21.8, "Cavalariços", size=54), T(22.5, 24.5, "Acrobatas", size=54), T(24.9, 26.9, "Funcionários", size=54), T(27.4, 29.3, "Gansos de bronze", size=50), T(35.0, 37.2, "Mais de 30 anos", size=52), T(37.8, 40.8, "700 mil trabalhadores", size=48, color="secondary"), T(45.0, 47.0, "Como cano de esgoto", size=48), T(47.5, 49.8, "Poucos moldes", size=52), T(55.6, 57.0, "Um por um", size=56), T(63.4, 65.8, "121 esqueletos", size=54), T(68.5, 69.9, "Os que construíram", size=48)]
c.so += [S("impacto", 3.2), *[S("clique", 7.0 + i * .5) for i in range(5)], S("impacto", 14.2), S("toque", 19.4), S("toque", 22.5), S("toque", 24.9), S("toque", 27.4), S("carimbo", 30.4), S("impacto", 37.8), S("motor", 41.2, durationMs=3000, volume=.4), S("clique", 52.2), S("clique", 53.5), S("impacto", 63.4), S("vento", 66.0, durationMs=4000)]
pay(c, (1, 3.2)); c.salva()

# 5 ================================================================ cheiro de peixe
c = Cap(5, 65.8, dict(already=4, alreadyPaid=[1]))
fl(c, ("crescia", 4.1, "nx_trab", *PQ, 0, 3))
cena(c, "mago", 7.4, [-1.4, 1.8, 5.2], [.1, 1.6, 4.3], [0, 1.05, 0], [*tribunal(), *imp1(.95, -.45, 1.75, .16), *mago(-.95, .35, 1.75), CARTAZ("ILHA", -.1, 1.95, -.9, 1.0, .4, 160, AZUL, fromMs=k(5.6))], MD, SALA)
seq(c, ("ilha", 9.2, "penglai", (.5, .4, 1.1), (.5, .5, 1.3)))
cena(c, "frota", 16.3, [2.0, 2.0, 7.4], [-.3, 1.7, 6.4], [0, 1.0, 0], [*mar(), *[bloco([11, 4, .1], [0, 2, -2.3], "#7FA8C0")], *mov([p for x, z, e in ((-2.1, -.8, .85), (0, .2, 1.15), (2.1, -.7, .9), (-1.5, 1.2, .8), (1.7, 1.1, .85)) for p in junco(x, z, e)], 9.2, 16.8, .7), CARTAZ("3.000 MENINOS", -1.2, 2.2, -.6, 2.0, .42, 140, AZUL, fromMs=k(11.6)), CARTAZ("3.000 MENINAS", 1.2, 2.2, -.6, 2.0, .42, 140, VM, fromMs=k(12.9))], bx(8.4, 4.6, "#123A56"), DIA)
c.globo("partiu", 20.6, gc((16.3, 121, 34, .5, .3), (20.4, 129, 34, .42, .3)), (120, 10), pins=[pin(MAR, "China", 16.6), pin(JAP, "Japão", 19.8)], routes=[rota(16.8, 20.2, MAR, JAP)], clouds=lv((0, .1)), exposure=1.3)
seq(c, ("japao", 24.5, "xufu2", (.5, .45, 1.05), (.5, .5, 1.3)))
cena(c, "bebe", 27.8, [1.3, 1.8, 4.6], [-.1, 1.6, 3.8], [0, 1.15, 0], [*tribunal(), *imp1(-.6, .1, 1.8), *mago(1.0, .1, 1.7), cil(.1, .12, .05, [-.2, 1.0, .42], OUROS, glow=.3), bola(.075, [-.2, 1.06, .42], HG, glow=1.2), *mesa(.2, .75, .9, .4, .5), cil(.12, .3, .16, [.2, .68, .75], "#4C9A7A"), *[bola(.045 + i * .012, [.2 + (i % 2) * .05, .95 + i * .17, .75], "#CFE4EA", fromMs=k(24.8 + i * .3)) for i in range(6)]], MD, SALA)
seq(c, ("cinabrio", 29.5, "cinab", *A1), ("mercurio", 31.8, "hg2", *A4), ("viagem", 37.1, "rotas_f", (.45, .55, 1.0), (.62, .42, 1.5)), ("idade", 39.2, "queima", *rt(.4, 1.0)))
cena(c, "segredo", 45.3, [-1.6, 1.9, 5.8], [.1, 1.6, 4.7], [0, 1.0, 0], [*carroca(0, -.2, 1.25), *corte_(-1.55, .5, 1.5), *corte_(-1.0, 1.05, 1.45, "#4A4A6E"), *corte_(1.4, .6, 1.5, "#6E4A4A"), *corte_(2.0, .1, 1.5, "#5A5A3E"), *corte_(.55, 1.15, 1.45, "#3E4E5E"), CARTAZ("SEGREDO", 0, 1.86, .1, 1.4, .4, 150, VM, fromMs=k(41.0))], TE, BREU)
fl(c, ("segue", 47.9, "n_carroca", *PQ))
cena(c, "finge", 54.4, [1.0, 1.9, 5.8], [-.1, 1.7, 5.0], [0, 1.0, 0], [parede("#B8A27E"), lz(0, 0, 1.6, 1.4, 7, 4), bloco([3.0, .1, 1.3], [0, .52, -.1], "#5A3E2A"), *[p for x in (-1.0, 1.0) for p in (disco(.42, .08, [x, .42, .62], "#3E2A1C"), disco(.3, .1, [x, .42, .62], "#A97B45"))], bloco([3.0, 1.5, .06], [0, 1.3, -.72], "#7A2E26"), bloco([3.4, .1, .5], [0, 2.1, -.6], "#2A2A34"), bloco([1.9, .2, .75], [-.3, .68, -.15], "#C9342B"), bola(.2, [-1.05, .95, -.15], "#C9CBB4"), bloco([.12, .06, .42], [-1.28, 1.0, -.15], "#121014"), deitado(.24, 1.2, [-.25, .92, -.15], "#1E1A22"), *[bola(.02, [-1.0, .98, z], PRETO) for z in (.04,)], *[dict(p, fromMs=k(50.0)) for p in (cil(.16, .1, .1, [.95, .64, .25], "#E9EEF2"), bola(.12, [.95, .7, .25], "#F2EFE8"), cil(.14, .1, .09, [1.25, .64, .0], "#3F6FB8"))], *corte_(1.55, .95, 1.5), CARTAZ("SIM, SENHOR", 1.3, 1.62, .95, 1.2, .3, 120, AZUL, fromMs=k(52.4))], TE, SALA)
seq(c, ("verao", 58.1, "li", *A1))
cena(c, "peixe", 62.2, [-1.3, 1.8, 6.2], [.2, 1.6, 5.4], [0, .9, 0], [*carroca(-.2, 0, 1.4, coberta=False), *[p for i in range(16) for p in peixe(round(-.75 + (i % 6) * .22, 2), round(.72 + (i // 6) * .12, 2), round(-.2 + (i % 3) * .2, 2), 1.15, (i % 5) * .5 - 1)], *[bola(.022, [round(-.8 + i * .2, 2), round(1.35 + (i % 3) * .16, 2), .3], PRETO, moves=[dict(atMs=k(58 + j * .3), position=[round(-.8 + i * .2 + .1 * math.sin(i + j * 1.7), 3), round(1.35 + (i % 3) * .16 + .08 * math.cos(i * 2 + j * 1.3), 3), .3]) for j in range(15)]) for i in range(7)], *cavalo(1.75, 0, .95), *corte_(-2.1, .5, 1.5)], TE, DIA)
fl(c, ("casa", 65.8, "g_carroesc", *PQ, 6))
c.tx = [T(6.4, 7.3, "Uma ilha", size=54), T(7.6, 9.1, "Ninguém morre", size=52), T(18.3, 20.0, "Nunca voltou", size=54), T(21.6, 24.2, "Santuário no Japão", size=50), T(28.1, 29.4, "Vida eterna", size=54), T(30.2, 31.7, "Mercúrio", size=58, color="secondary"), T(32.6, 35.4, "210 a.C.", size=56), T(37.3, 39.1, "49 anos", size=56), T(48.1, 49.8, "Trocam a roupa", size=50), T(50.1, 51.9, "Levam comida", size=50), T(56.1, 57.9, "Dois meses", size=56), T(59.7, 62.0, "Peixe podre", size=56, color="secondary")]
c.so += [S("toque", 5.6), S("clique", 11.6), S("clique", 12.9), S("vento", 16.4, durationMs=4000), S("toque", 24.8), S("impacto", 30.2), S("impacto", 35.8), S("impacto", 41.0), S("motor", 45.4, durationMs=2400, volume=.35), S("clique", 50.0), S("toque", 52.4), S("impacto", 59.7), S("passagem", 62.3)]
c.salva()

# 6 ================================================================ cem rios de prata
c = Cap(6, 79.4, dict(already=4, alreadyPaid=[1]))
fl(c, ("oque", 2.4, "n_montefr", *PQ), ("descricao", 4.5, "gx_livro", *PQ))
seq(c, ("sima", 8.8, "sima2", *rt(.38, 1.0, .5)))
cena(c, "fundo", 12.4, [1.9, 2.0, 6.6], [-.1, 1.3, 5.4], [0, 1.0, 0], [bloco([2.2, 2.3, 1.6], [-2.2, 1.15, -.4], "#7A5A3A"), bloco([2.2, 2.3, 1.6], [2.2, 1.15, -.4], "#7A5A3A"), *[bloco([2.2, .1, 1.62], [s * 2.2, y, -.4], "#5E4329") for s in (-1, 1) for y in (.6, 1.2, 1.75)], bloco([2.25, 2.3, .1], [0, 1.15, -1.15], "#5E4329"), *[bloco([2.2, .12, 1.6], [s * 2.2, 2.36, -.4], "#5A8A44") for s in (-1, 1)], bloco([2.2, .22, 1.5], [0, .12, -.4], "#3F7FA8", glow=.3, fromMs=k(10.6)), *mov(lavra(-.45, .0, 1.15), 8.9, 11.0, 0, .0), *lavra(.5, -.2, 1.15, "#6E5A44"), *pa(0, .3, .2, .9)], TE, DIA)
cena(c, "salao", 19.1, [-1.6, 2.2, 6.2], [.2, 1.7, 4.9], [0, 1.15, -.2], [*salao(16.2), lz(0, 0, 1.4, 1.2, 6, 4)], NT, TUM)
RIOS = ([(-2.6, -1.0), (-1.6, -.6), (-.9, -.8), (0, -.3), (.9, -.4), (1.7, .1), (2.5, 0)], [(-2.4, .3), (-1.5, .6), (-.6, .3), (.3, .7), (1.2, .6), (2.3, 1.0)], [(-.9, -.8), (-1.1, -.2), (-.6, .3)], [(.9, -.4), (.8, .2), (1.2, .6)])
cena(c, "rios", 26.0, [-1.9, 3.2, 5.4], [.3, 2.3, 4.2], [0, .2, 0], [bloco([5.8, .06, 3.0], [0, .05, 0], "#6E5A3E"), *[cil(0, .35, .3, [x, .22, z], "#5E7A44") for x, z in ((-2.0, -.2), (-.2, -1.1), (1.9, -.8), (-1.9, 1.1), (.4, .1), (2.4, .5))], *[bloco([.16, .12, .16], [x, .13, z], "#B8402E") for x, z in ((-1.2, .1), (.2, -.75), (1.5, -.3), (-.2, .95))], *[dict(p, fromMs=k(21.7 + (j * 1.0 + i * .32))) for j, r_ in enumerate(RIOS) for i, p in enumerate(rio3(r_, .1, larg=.15))], bloco([.9, .05, 3.0], [2.75, .1, 0], HG, glow=.8, fromMs=k(23.9)), lz(0, 0, 1.6, .6, 5, 4, "#CFE0FF", fromMs=k(23.9))], NT, TUM)
seq(c, ("feitos", 27.8, "hg2", *A1))
cena(c, "bestas", 31.6, [1.2, 1.7, 5.0], [-.1, 1.5, 4.2], [0, 1.05, 0], [parede("#7A6248"), *besta(-.4, 1.5, .1, 1.5), *besta(-.4, .85, .35, 1.5), *[bloco([1.1, .035, .035], [.1, y, z], "#F2F4F6", glow=.6, fromMs=k(29.7), moves=[dict(atMs=k(29.7), position=[-.1, y, z]), dict(atMs=k(30.1), position=[3.8, y, z])]) for y, z in ((1.62, .1), (.97, .35))], *[bloco([.1, h, .1], [-.6, h / 2, z], "#5A3E2A") for h, z in ((1.45, .05), (.8, .3))], *[bola(.05, [2.1, y, -1.3], PRETO) for y in ()]], NT, SALA)
ART = [parede("#3A342E", z=-1.9), *lavra(-.62, -1.2, 1.25, "#6E5A44"), *lavra(0, -1.26, 1.25, "#5A6A58"), *lavra(.62, -1.2, 1.25, "#6E4A3A"), bloco([2.4, 2.1, .04], [0, 1.05, -1.75], "#1A1210")]
PT = lambda a=None: [q for q in portao(0, -.55, 1.0, fecha=a) if q["size"][0] != 2.4]
cena(c, "sabiam", 35.6, [1.0, 1.5, 3.6], [-.2, 1.35, 2.7], [0, .95, -1.0], [*ART, lz(0, 0, 1.7, -.3, 6, 3)], PD, TUM)
cena(c, "artesaos", 41.4, [-1.5, 1.8, 6.6], [.1, 1.6, 5.6], [0, 1.2, 0], [*ART, *PT(35.8), lz(0, 0, 1.6, -.4, 5, 3, untilMs=k(37.0))], PD, TUM)
fl(c, ("lenda", 46.2, "nx_tochas", *PQ))
cena(c, "mede", 51.3, [1.9, 2.1, 6.4], [-.2, 1.7, 5.2], [0, .95, 0], [*monte(0, -1.0, .95), *homem(-1.3, 1.0, "#E9EEF2", 1.4), *homem(1.4, .9, "#E9EEF2", 1.4), *[p for x in (-.6, 0, .6) for p in (cil(.025, .9, .025, [x, .75, .85], "#C9CCD2"), bola(.07, [x, 1.22, .85], "#FF3B30", glow=2.5, fromMs=k(49.4)))], CARTAZ("Hg", 0, 1.75, .85, .8, .5, 200, VM, fromMs=k(49.4))], GR, DIA)
seq(c, ("acima", 54.1, "hg1", *A3), ("poluicao", 57.0, "vista", *A1))
cena(c, "laser", 62.0, [-1.0, 2.0, 7.4], [.1, 1.7, 6.5], [0, 1.0, 0], [*monte(.7, -1.1, .85), bloco([.7, .5, .5], [-2.0, .5, .9], "#F2F4F6"), bloco([.5, .06, .4], [-2.0, .22, .9], "#26282E"), cil(.1, .2, .1, [-1.75, .85, .8], "#26282E"), bloco([5.2, .035, .035], [.75, 1.86, .8], "#1FE05A", glow=3, tilt=[dict(atMs=0, value=.38)], fromMs=k(58.8)), *homem(-2.7, .4, "#E9EEF2", 1.4), *[bola(.05, [round(-.2 + i * .28, 2), round(1.65 + (i * 7 % 5) * .13, 2), .2], HG, glow=1.4, fromMs=k(59.6 + i * .2)) for i in range(9)]], GR, DIA)
cena(c, "rachaduras", 67.8, [1.6, 1.9, 5.8], [-.1, 1.7, 4.8], [0, 1.15, 0], [*monte(0, -.7, .95), *[bloco([.05, l, .04], [x, y, z], "#140C08", tilt=[dict(atMs=0, value=t)]) for x, y, z, l, t in ((-.5, .85, .75, .6, .5), (-.25, 1.2, .55, .5, -.4), (.55, .75, .8, .55, -.5), (.3, 1.35, .45, .45, .4))], *[bola(.05 + .02 * (i % 3), [x0, y0, z0], HG, glow=1.1, fromMs=k(62.1 + i * .28), moves=[dict(atMs=k(62.1 + i * .28), position=[x0, y0, z0]), dict(atMs=k(68), position=[round(x0 + .3 * math.sin(i * 2), 2), round(y0 + 1.5 - (i * .05), 2), z0])]) for i in range(16) for x0, y0, z0 in [((-.4, 1.05, .8), (.5, .95, .85), (.3, 1.5, .55), (-.2, 1.3, .7))[i % 4]]]], GR, DIA)
fl(c, ("rio", 71.0, "nx_aguahg", *PQ))
seq(c, ("saindo", 75.8, "monte", *A4), ("vapor", 79.4, "hg3", (.5, .5, 1.1), (.5, .5, 1.9)))
c.tx = [T(2.7, 4.3, "Uma descrição", size=52), T(6.3, 8.6, "Sima Qian", size=56), T(10.6, 12.2, "Abaixo da água", size=50), T(12.8, 14.6, "Palácios em miniatura", size=46), T(16.3, 18.8, "O teto é o céu", size=52), T(19.4, 21.3, "O chão é o mapa", size=50), T(26.0, 27.7, "Mercúrio", size=56, color="secondary"), T(28.1, 29.6, "Bestas armadas", size=52), T(32.0, 34.2, "Sabiam demais", size=52), T(39.2, 41.0, "Com eles dentro", size=52), T(43.4, 45.8, "Lenda?", size=56), T(51.6, 53.8, "Acima do normal", size=52), T(54.6, 56.8, "Poluição?", size=56), T(57.7, 59.6, "2020", size=56), T(73.3, 75.6, "Está saindo dali", size=52), T(76.2, 78.8, "Cérebro e pulmões", size=48)]
c.so += [S("toque", 4.6), S("clique", 9.0), S("impacto", 10.6), S("toque", 16.2), S("subida", 21.6), S("impacto", 26.0), S("impacto", 29.7), S("impacto", 37.0), S("impacto", 39.0), S("vento", 41.5, durationMs=4500), S("impacto", 49.4), S("clique", 58.8), S("toque", 62.2), S("impacto", 73.3)]
pay(c, (2, 73.3)); c.salva()

# 7 ================================================================ quinze segundos
c = Cap(7, 74.1, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "entra", 5.1, [1.6, 1.8, 6.4], [-.1, 1.6, 5.0], [0, 1.15, 0], [parede("#3A342E", z=-1.0), *portao(.6, -.6, .95), host("padrao", [-1.3, .02, .7], (0, "parado"), (2.4, "apontando"), scale=.62), bloco([.34, .2, .1], [-1.3, 1.28, 1.05], "#E9EEF2", fromMs=k(2.5))], PD, TUM)
fl(c, ("olhe", 8.5, "gx_fileira", *PQ, 0, 3), ("cor", 11.1, "nx_fogo", *PQ), ("pintado", 15.1, "n_pintado", *PQ))
cena(c, "roupa", 17.7, [-1.0, 1.6, 4.2], [.1, 1.4, 3.4], [0, .95, 0], [parede("#3A3450"), *sold(-.75, 0, 1.6), *sold(.75, 0, 1.6, cor=True)], TE, SALA)
seq(c, ("roxo", 21.6, "pigm", *A1))
fl(c, ("oitomil", 25.7, "n_cgcores", *PQ))
seq(c, ("laca", 28.7, "cores2", *A3))
cena(c, "umidade", 33.0, [1.5, 1.7, 5.2], [-.1, 1.4, 4.3], [0, .95, 0], [bloco([4.4, 2.2, .8], [0, 1.1, -.75], "#6B4A30"), *[bloco([4.4, .08, .82], [0, y, -.74], "#54381F") for y in (.5, 1.1, 1.7)], *[p for x in (-1.1, 0, 1.1) for p in sold(x, -.1, 1.6, cor=True)], *[gota(round(-1.8 + i * .4, 2), 2.0, 1.2, 29.0 + (i * 5 % 9) * .35, .25, .025) for i in range(10)]], TE, SALA)
fl(c, ("tira", 37.0, "dx_moca", *A1))
cena(c, "quinze", 42.6, [-1.2, 1.7, 4.6], [.1, 1.6, 4.4], [0, 1.15, 0], [parede("#7A6A5C"), *sold(0, 0, 1.75, cor=True, untilMs=k(40.6)), *sold(0, 0, 1.75, fromMs=k(40.6)), *[bloco([.07, .06, .02], [x0, y0, .32], cor, fromMs=k(t), moves=[dict(atMs=k(t), position=[x0, y0, .32]), dict(atMs=k(t + 1.2), position=[round(x0 * 1.7, 2), .06, .6])]) for i in range(22) for t, x0, y0, cor in [(37.6 + i * .19, round(-.3 + (i * 7 % 11) * .06, 2), round(.5 + (i * 5 % 9) * .13, 2), ("#C9342B", "#3F9A5C", "#4A2F3E", "#F0B8A0")[i % 4])]], CARTAZ("15 SEGUNDOS", 0, 1.93, -.3, 2.0, .4, 150, VM, fromMs=k(38.4), untilMs=k(40.2)), CARTAZ("4 MINUTOS", 0, 1.93, -.3, 1.8, .4, 150, "#5A5F6E", fromMs=k(40.2))], TE, DIA)
fl(c, ("viram", 46.6, "g_cavquebra", *PQ))
seq(c, ("nada", 48.6, "grupo", *A4))
cena(c, "cafe", 54.7, [1.3, 1.7, 4.6], [-.1, 1.5, 3.8], [0, 1.05, 0], [parede("#7E9A9E"), *mesa(-.4, .2, 1.9, .9, .62, "#8E6A48"), bloco([.6, .9, .5], [-.8, 1.1, .1], "#26282E"), bloco([.5, .14, .4], [-.8, .72, .2], "#17181C"), cil(.16, .3, .13, [-.8, .92, .22], "#5A2E1A", glow=.2), *[gota(-.8, 1.28, 1.02, 48.9 + i * .55, .22, .02) for i in range(10)], cil(.12, .2, .09, [.1, .76, .35], "#F2EFE8"), *[bola(.05, [.1 + .04 * (i % 2), 1.0 + i * .14, .35], "#E9EEF2", fromMs=k(51 + i * .3)) for i in range(4)], *sold(1.35, 0, 1.6, cor=True, untilMs=k(51.8)), *sold(1.35, 0, 1.6, fromMs=k(51.8))], MD, LAB)
fl(c, ("jeito", 57.4, "gx_colher", *PQ))
cena(c, "borrifa", 61.1, [-1.2, 1.6, 4.2], [.1, 1.45, 3.5], [0, 1.1, 0], [parede("#5E6E74"), *sold(.5, 0, 1.75, cor=True), *homem(-1.15, .1, "#E9EEF2", 1.65), bloco([.12, .24, .12], [-.55, 1.05, .3], "#4C8FD6"), bloco([.18, .06, .06], [-.48, 1.2, .3], "#F2F4F6"), *[bola(.03, [round(-.3 + j * .14, 2), round(1.2 + .04 * ((i * 3 + j) % 5 - 2), 2), .32], "#BFE4F8", glow=.8, fromMs=k(57.6 + i * .7 + j * .08), untilMs=k(57.95 + i * .7 + j * .08)) for i in range(5) for j in range(5)]], MD, LAB)
fl(c, ("funciona", 63.6, "n_dedo", *PQ))
cena(c, "seda", 67.9, [1.5, 1.8, 5.2], [-.1, 1.6, 5.2], [0, 1.1, 0], [parede("#5A4A5E"), *[dict(p, fromMs=k(63.8)) for p in veste(-1.55, 1.05, 0, .85)], *[dict(p, fromMs=k(65.4)) for p in (bloco([1.0, .7, .6], [0, .5, 0], "#8A5B34"), bloco([1.08, .08, .68], [0, .88, 0], "#6B4326"), bloco([.14, .16, .03], [0, .6, .32], OUROS))], *[dict(p, fromMs=k(66.7)) for p in bambu(1.5, .95, 0, 1.3)], *[CARTAZ("?", x, 1.95, .1, .42, .46, 190, VM, fromMs=k(a)) for x, a in ((-1.55, 64.4), (0, 66.0), (1.5, 67.2))]], MD, SALA)
fl(c, ("ninguem", 72.0, "g_verde3d", *PQ, 5), ("vez", 74.1, "gx_monteest", *PQ))
c.tx = [T(.9, 2.3, "Por que não abrir?", size=48), T(9.8, 11.0, "Não eram", size=56), T(12.0, 13.3, "Pintados", size=58, color="secondary"), T(18.0, 21.2, "Um roxo raro", size=54), T(23.0, 25.5, "8 mil coloridos", size=52), T(26.4, 28.5, "Tinta sobre laca", size=52), T(35.3, 36.9, "Ar seco", size=58), T(45.0, 46.4, "Viram acontecer", size=50), T(48.9, 50.7, "22 séculos", size=56), T(51.2, 54.2, "Menos que um café", size=50), T(55.6, 57.2, "Hoje tem um jeito", size=48), T(68.3, 71.6, "Ninguém sabe o que tem", size=44), T(72.3, 73.7, "Só uma chance", size=52)]
c.so += [S("toque", .9), S("impacto", 9.8), S("clique", 15.3), S("clique", 16.1), S("subida", 21.7), S("impacto", 37.4), S("impacto", 40.2), S("vento", 42.7, durationMs=3500), S("toque", 51.2), S("clique", 57.6), S("toque", 63.8), S("toque", 65.4), S("toque", 66.7), S("impacto", 72.3)]
pay(c, (3, 37.4)); c.salva()

# 8 ================================================================ a tumba que eles abriram
c = Cap(8, 83.3, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("vale", 4.1, "ding2", *A1), ("ano", 7.6, "ding1", *A4), ("grande", 11.4, "chang2", *A2), ("cautela", 13.9, "chang1", *A1), ("treino", 17.6, "dlplano", *A3), ("wanli", 21.2, "wanli_f", *rt(.45, 1.0)), ("entram", 24.3, "dlporta", (.5, .5, 1.02), (.5, .85, 1.6)), ("objetos", 26.3, "dltorre", *A3), ("coroa", 28.4, "coroa", *A4))
cena(c, "seda", 31.7, [-1.5, 1.7, 5.0], [.1, 1.5, 4.0], [0, 1.15, 0], [parede("#5E5A54"), *veste(-1.45, 1.15, 0, .95, "#3F6FD9", OUROS), *veste(0, 1.15, .1, 1.0, OUROS, "#C9342B"), *veste(1.45, 1.15, 0, .95, "#C9342B", OUROS)], PD, SALA)
seq(c, ("imperatrizes", 34.7, "dltorre2", *A1))
cena(c, "ar", 39.3, [1.7, 1.8, 6.0], [-.2, 1.6, 4.9], [0, 1.15, 0], [parede("#4A4640"), *bau(-1.5, -.3, .9), *bau(1.5, -.3, .9), *veste(0, 1.2, -.2, .95), *[bola(.035, [-3.2, round(.6 + (i * 5 % 9) * .2, 2), round(.2 + (i % 3) * .25, 2)], "#CFE4F2", glow=1.0, fromMs=k(34.8 + (i % 9) * .3), moves=[dict(atMs=k(34.8 + (i % 9) * .3), position=[-3.2, round(.6 + (i * 5 % 9) * .2, 2), round(.2 + (i % 3) * .25, 2)]), dict(atMs=k(37.8 + (i % 9) * .3), position=[round(-1.4 + (i * 7 % 13) * .28, 2), round(.7 + (i * 3 % 8) * .18, 2), round(.2 + (i % 3) * .2, 2)])]) for i in range(24)], CARTAZ("AR", -1.55, 2.0, .1, .8, .44, 180, AZUL, fromMs=k(35.0))], PD, BREU)
cena(c, "desfaz", 46.2, [-1.1, 1.6, 4.4], [.1, 1.4, 3.6], [0, 1.1, 0], [parede("#8E867A"), *veste(0, 1.2, 0, 1.05, untilMs=k(41.8)), *veste(0, 1.2, 0, 1.05, "#A5803E", "#7A3A2E", fromMs=k(41.8), untilMs=k(43.6)), *veste(0, 1.2, 0, 1.05, "#5A4630", "#3E2A20", fromMs=k(43.6), untilMs=k(45.0)), *[dict(p, fromMs=k(45.0)) for p in (bloco([1.36, .05, .05], [0, 1.85, 0], "#5A3E2A"), bloco([.3, .5, .05], [-.2, 1.55, 0], "#4A3222"), bloco([.18, .3, .05], [.3, 1.65, 0], "#4A3222"))], *veu(43.4, 2.4, 14)], NT, SALA)
cena(c, "deposito", 49.3, [1.5, 1.8, 5.0], [-.1, 1.5, 4.1], [0, 1.0, 0], [parede("#6E7470"), bloco([11, .1, 3], [0, 2.75, -.2], "#3A3632"), *[bloco([1.0, .5, .7], [x, y, z], c_) for x, y, z in ((-1.3, .27, 0), (-.2, .27, .1), (1.0, .27, 0), (-.8, .78, 0), (.45, .78, .05)) for c_ in ["#7A5A3E"]], *[bloco([.7, .14, .5], [x, y, z], "#5A4630") for x, y, z in ((-.8, 1.1, 0), (.45, 1.1, .05), (1.0, .59, 0))], *[gota(x, 2.6, 1.2, 46.3 + i * .27, .3, .035) for i in range(11) for x in [(-.8, .5, 1.3, -.2)[i % 4]]], cil(.24, .26, .2, [1.75, .15, .8], "#7E9098")], NT, LAB)
seq(c, ("pior", 52.6, "gv5_f", *A1), ("revolucao", 54.8, "gv4", *A1), ("antigo", 57.3, "gv1", (.5, .35, 1.0), (.5, .45, 1.2)))
cena(c, "arrastam", 63.1, [-1.8, 2.0, 6.6], [.2, 1.7, 5.6], [0, .95, 0], [*palacio(0, -1.7, .75), *mov([*bau(-1.6, .3, .85), *bau(0, .45, .85), *bau(1.6, .3, .85), *guarda(-2.45, .55, 1.45), *guarda(-.8, .75, 1.45), *guarda(.8, .75, 1.45), *guarda(2.45, .55, 1.45)], 57.3, 61.0, 0, 0, .35)], PD, DIA)
cena(c, "fogueira", 71.7, [1.7, 2.0, 6.4], [-.2, 1.7, 5.2], [0, 1.0, 0], [*palacio(0, -1.7, .75), *bau(-.55, .3, .75), *bau(.55, .3, .75), *bau(0, .55, .7), *chamas(0, .4, .75, 1.55, 11, 2.0, 64.7, 71.9), *[guarda_ for x, z in ((-2.3, .3), (2.3, .3), (-1.8, 1.2), (1.8, 1.2)) for guarda_ in guarda(x, z, 1.45)]], NT, ALERTA)
seq(c, ("era", 76.1, "chang2", (.5, .6, 1.2), (.5, .5, 1.0)), ("nenhum", 79.1, "dl2", *A4))
cena(c, "regra", 83.3, [-1.5, 1.7, 6.0], [.1, 1.5, 5.0], [0, 1.2, 0], [parede("#3A342E", z=-1.0), *portao(0, -.5, 1.0), *risco(0, 1.2, -.2, 1.7, fromMs=k(79.4)), lz(0, 0, 2.2, 1.6, 5, 4)], PD, TUM)
c.tx = [T(2.4, 4.0, "Já fez", size=58), T(4.4, 6.0, "1956", size=56), T(8.0, 11.2, "O túmulo grande", size=52), T(14.8, 17.2, "Um para treinar", size=52), T(18.0, 20.9, "Imperador Wanli", size=52), T(22.9, 24.2, "Intacto", size=58), T(24.5, 26.2, "3 mil objetos", size=54), T(26.5, 28.2, "Fios de ouro", size=54), T(29.8, 31.5, "Cores acesas", size=54), T(32.9, 34.5, "Duas imperatrizes", size=48), T(40.6, 42.3, "Cada vez pior", size=52), T(44.7, 46.0, "Desfez", size=58, color="secondary"), T(47.6, 49.1, "Goteira", size=56), T(52.8, 54.7, "Revolução Cultural", size=48), T(64.8, 66.0, "Queimaram", size=58, color="secondary"), T(66.4, 68.4, "Mais de 300 anos", size=50), T(71.9, 73.4, "Só o treino", size=54), T(73.8, 75.9, "Nunca aberto", size=54), T(80.3, 82.8, "Só em perigo", size=54)]
c.so += [S("toque", 4.4), S("toque", 18.0), S("impacto", 22.9), S("clique", 26.5), S("toque", 28.6), S("vento", 34.8, durationMs=4500), S("impacto", 41.8), S("impacto", 45.0), *[S("clique", 46.8 + i * .8, volume=.5) for i in range(3)], S("impacto", 52.8), S("passagem", 57.4), S("impacto", 64.8), S("vento", 65.0, durationMs=6500), S("impacto", 79.4)]
c.salva()

# 9 ================================================================ olhar de fora
c = Cap(9, 64.1, dict(already=4, alreadyPaid=[1, 2, 3]))
fl(c, ("drone", 4.9, "g_drone", *PQ), ("sensor", 8.4, "gx_escuro3d", *PQ))
cena(c, "medida", 13.8, [1.9, 2.4, 7.4], [-.1, 1.8, 6.0], [0, 1.0, 0], [*monte(0, -.4, 1.0, .75, corte=True), bloco([5.4, .75, 1.9], [0, .38, -.6], "#7A5A3A"), *camara(0, .1, .55, 2.9, .95, rios=False), bloco([2.9, .03, .03], [0, 1.22, 1.0], OUROS, glow=1.5, fromMs=k(11.5)), CARTAZ("80 m", 0, 1.45, 1.0, .9, .34, 150, AZUL, fromMs=k(11.5)), CARTAZ("x 50 m", 1.95, .6, 1.0, 1.0, .34, 150, AZUL, fromMs=k(12.8))], GR, DIA)
cena(c, "represa", 22.0, [-2.0, 3.4, 5.8], [.2, 2.6, 5.0], [0, .4, 0], [bloco([5.6, .3, 3.4], [0, .15, 0], "#7A5A3A"), bloco([1.5, .5, .9], [0, .5, 0], "#2A1D16"), bloco([1.2, .1, .6], [0, .78, 0], "#FFB56A", glow=.8), *[bloco(s_, p_, "#CFC6B4", fromMs=k(14.9)) for s_, p_ in (([2.6, .55, .14], [0, .55, -.9]), ([2.6, .55, .14], [0, .55, .9]), ([.14, .55, 1.9], [-1.3, .55, 0]), ([.14, .55, 1.9], [1.3, .55, 0]))], bloco([.3, .75, 2.9], [-2.0, .6, 0], "#5E6B78", fromMs=k(16.0)), *[p for q in range(3) for i, p in enumerate(rio3([(-2.7, -1.5 + q * .25), (-2.45, -.8 + q * .3), (-2.4, 0 + q * .4), (-2.0 + q * .1, 1.55), (0, 1.55), (2.6, 1.5)][0:6], .33 + q * .004, "#3F8FC8", .13, fromMs=k(17.4 + q * .3)))]], bx(7.0, 4.4, "#5A7A42"), DIA)
fl(c, ("metal", 24.2, "gx_termico2", *PQ), ("inteira", 26.3, "n_rioshg", *PQ, 0, 6))
seq(c, ("general", 32.0, "epfogo", *A1), ("fogo", 35.7, "xa31", *A3))
fl(c, ("morro", 39.5, "n_complexo", *PQ, 5))
cena(c, "tudo", 46.9, [1.9, 1.9, 6.4], [-.3, 1.6, 4.6], [0, 1.0, -.2], [*salao(42.4), *[dict(p, fromMs=k(44.4)) for p in rio3([(-2.6, .2), (-1.6, .35), (-.8, .25), (.2, .4), (1.4, .25), (2.6, .4)], .05)], *[dict(p, fromMs=k(45.7)) for p in (bloco([1.1, .34, .5], [0, .2, -.15], "#B0702E"), bloco([1.2, .07, .58], [0, .41, -.15], OUROS, glow=.4))], lz(0, 0, 1.5, 1.2, 6, 4)], NT, TUM)
fl(c, ("bestas", 52.1, "nx_ataque", *PQ))
seq(c, ("preocupa", 55.3, "hg2", *A1))
cena(c, "robo", 64.1, [-1.7, 1.6, 5.4], [.3, 1.3, 4.4], [0, .75, 0], [parede("#2A2220", z=-1.1), bloco([7, .1, 2.0], [0, .05, 0], "#4A3A30"), *[bloco([.2, 2.0, .25], [x, 1.0, -.9], "#4F3A2C") for x in (-2.8, -1.4, 0, 1.4, 2.8)], *sold(1.6, -.3, 1.3), *sold(2.5, -.3, 1.3), *bau(2.1, .6, .5), *anda(robo(-1.7, .1, .45, 1.15), (57.6, -.25, 0, 0), (60.2, 0, 0, 0), (60.6, .1, 0, 0), (64.3, 2.3, 0, 0)), *anda([lz(0, -1.0, .8, .6, 7, 3, "#CFF0FF")], (57.6, -.25, 0, 0), (60.2, 0, 0, 0), (60.6, .1, 0, 0), (64.3, 2.3, 0, 0))], NT, BREU)
c.tx = [T(2.7, 4.7, "Olhar de fora", size=54), T(5.1, 8.2, "Através da terra", size=52), T(14.8, 15.9, "Um muro", size=54), T(16.1, 18.0, "Uma represa", size=54), T(20.2, 21.8, "Não alagou?", size=54), T(22.3, 24.0, "Muito metal", size=54), T(24.4, 26.1, "Parece inteira", size=52), T(27.6, 30.4, "Um saque?", size=56), T(33.6, 35.5, "Marca de fogo", size=52), T(37.2, 39.4, "Sem grande destruição", size=46), T(40.6, 42.2, "Tudo lá?", size=56), T(48.6, 51.6, "Difícil disparar", size=52), T(52.5, 55.0, "O pior é o mercúrio", size=48), T(57.7, 59.8, "Um robô", size=58)]
c.so += [S("motor", .3, durationMs=3500, volume=.3), S("toque", 5.1), S("clique", 11.5), S("clique", 12.8), S("impacto", 14.9), S("impacto", 16.0), S("impacto", 27.6), S("toque", 42.4), S("toque", 44.4), S("impacto", 45.7), S("impacto", 52.5), S("motor", 57.7, durationMs=6000, volume=.3)]
c.salva()

# 10 =============================================================== a porta fechada
c = Cap(10, 56.4, dict(already=4, alreadyPaid=[1, 2, 3]))
fl(c, ("geracoes", 2.9, "g_estatua2", *PQ))
cena(c, "carta", 6.3, [1.3, 1.8, 5.0], [-.1, 1.6, 4.1], [0, 1.1, 0], [*tribunal(), *homem(-.7, .1, "#3F6FB8", 1.75), *coque(-.7, .1, 1.75, .02), *corte_(1.0, .1, 1.65, "#3A3A44"), *bambu(.1, 1.0, .45, .8), CARTAZ("FALSA", .1, 1.55, .5, .9, .34, 150, VM, fromMs=k(4.9))], MD, SALA)
cena(c, "queda", 11.7, [-1.5, 1.9, 5.6], [.1, 1.6, 4.6], [0, 1.05, 0], [*tribunal(), bloco([.9, 1.3, .12], [0, .95, -1.05], OUROS), bloco([.8, .3, .5], [0, .47, -.8], "#7A2E26"), *[dict(p, untilMs=k(10.2)) for p in imp1(0, -.7, 1.35, .6, barba=False)], *[dict(p, fromMs=k(10.2)) for p in (bloco([.3, .14, .3], [.3, .1, .6], "#26222C"), bloco([.34, .035, .6], [.3, .2, .6], "#121014"))], CARTAZ("4 ANOS", 0, 1.93, -.2, 1.5, .46, 170, VM, fromMs=k(8.8))], MD, SALA)
fl(c, ("poco", 14.5, "dx_yang", *PQ, 6.5), ("terreno", 18.6, "dx_galpao", *PQ, 6.5))
seq(c, ("loja", 21.8, "yang11", *rt(.4, 1.0, .5)), ("autografa", 26.7, "yang", *A3))
fl(c, ("exercito", 30.0, "gx_corredor", *PQ), ("mundo", 33.7, "nx_visita", *PQ))
cena(c, "porta", 38.8, [1.5, 1.7, 6.2], [-.1, 1.5, 5.2], [0, 1.2, 0], [parede("#3A342E", z=-1.0), *portao(0, -.5, 1.0), lz(0, 0, 2.2, 1.6, 5, 4)], PD, TUM)
cena(c, "wanli", 44.0, [-1.0, 1.6, 4.6], [.1, 1.4, 3.8], [0, 1.1, 0], [parede("#8E867A"), *veste(0, 1.2, 0, 1.05, untilMs=k(41.2)), *veste(0, 1.2, 0, 1.05, "#5A4630", "#3E2A20", fromMs=k(41.2), untilMs=k(42.2)), *[dict(p, fromMs=k(42.2)) for p in (bloco([1.36, .05, .05], [0, 1.85, 0], "#5A3E2A"), bloco([.3, .5, .05], [-.2, 1.55, 0], "#4A3222"), bloco([.18, .3, .05], [.3, 1.65, 0], "#4A3222"))], *veu(41.2, 2.0, 14)], NT, SALA)
fl(c, ("coragem", 47.1, "g_estrada2", *PQ, 0, 4))
cena(c, "existe", 50.8, [-1.7, 2.2, 7.4], [.1, 1.8, 6.4], [0, 1.05, 0], [*monte(0, -.4, 1.0, .75, corte=True), bloco([5.4, .75, 1.9], [0, .38, -.6], "#7A5A3A"), *camara(0, .1, .55, 2.7, .95), lz(0, 0, .9, 1.4, 5, 3, "#FFC98A")], GR, BREU)
fl(c, ("fica", 56.4, "g_morroar", *PQ))
c.tx = [T(.3, 2.6, "Dez mil gerações", size=52), T(12.6, 14.3, "E Yang?", size=58), T(16.5, 18.4, "Teve de sair", size=54), T(19.0, 21.6, "Loja do museu", size=54), T(24.2, 26.4, "Autografando", size=54), T(31.0, 33.4, "O mundo olhou", size=54), T(36.4, 38.4, "Sem maldição", size=52)]
c.so += [S("toque", .3), S("carimbo", 4.9), S("impacto", 8.8), S("clique", 10.2), S("toque", 12.6), S("passagem", 26.8), S("impacto", 33.9), S("vento", 41.2, durationMs=3500), S("vento", 47.2, durationMs=8500, volume=.6)]
c.salva()
