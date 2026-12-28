#!/usr/bin/env python3
"""Monta os storyboards de jogo-enterrado-c01..c09. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, i, b, v, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), **x): c.filme(i, b, v, de, ate, **V, **x)
def zo(x, y, a=1.2, b=1.45): return [(x, y, a), (x, y, b)]
def rt(cy, z=1.0, cx=.5): return [(cx, cy, z), (cx, cy, z + .12)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PA, PM, PN, PC = bx(13.0, 7.0, AREIA), bx(7.0, 4.2, "#6B4A34"), bx(8.0, 4.4, "#2E2A2C"), bx(8.0, 4.4, "#7A6E62")
ALA, ELP, ROS, TRI, SUN, JAP = [-105.96, 32.9], [-106.49, 31.76], [-104.52, 33.39], [-106.475, 33.677], [-122.02, 37.38], [135.75, 35.0]
def cena(c, i, b, p, q, t, o, base=PM, mood=SALA, ceu=None, **x):
    if ceu: o = [*o, ceu]
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def ped(x=0, z=0, w=1.0, h=.5): return [bloco([w, h, w * .8], [x, h / 2, z], "#4A4038"), bloco([w * 1.12, .06, w * .92], [x, h, z], "#6E6054")]

# 1 ================================================================ gancho
c = Cap(1, 37.9, dict(lightAt=[21600, 24900, 27700, 30900]))
seq(c, ("deserto", 1.6, "deserto", *A1), ("duna", 4.4, "duna", *zo(.5, .5, 1.05, 1.25)))
cena(c, "carretas", 9.1, [-2.0, 1.9, 7.6], [.3, 1.6, 6.0], [0, .85, 0], [*deserto(), *mov(carreta(-2.6, .3, .95), 4.4, 8.8, 3.2), *mov(carreta(-6.4, .1, .95, "#3F6FA8"), 4.4, 9.0, 3.6)], PA, SOL, CEUD)
cena(c, "trazem", 10.9, [1.2, 1.6, 4.4], [-.1, 1.3, 3.4], [0, .6, 0], [*deserto(), *monte(0, 0, 46, 1.4, .9, .62, 3, 9.1, 1.2)], PA, SOL, CEUD)
cena(c, "trator", 13.0, [1.6, 1.5, 5.6], [.2, 1.25, 4.6], [0, .6, 0], [*deserto(), *monte(1.1, 0, 30, .9, .5, .6), *mov(trator(-2.6, 0, 1.05), 10.9, 13.0, 2.7)], PA, SOL, CEUD)
seq(c, ("terra", 15.2, "d_pa", *zo(.6, .4, 1.05, 1.2)), ("concreto", 17.6, "concreto", (.4, .55, 1.0), (.36, .68, 1.3)))
seq(c, ("et", 21.4, "cartucho", *zo(.5, .6, 1.0, 1.25)))
fl(c, "q1", 24.7, "v_alegre", corta=1.6)
seq(c, ("q2", 27.5, "concreto", (.62, .4, 1.5), (.52, .5, 1.25)))
seq(c, ("q3", 30.6, "jornal", (.42, .15, 1.1), (.42, .19, 1.45)))
seq(c, ("achado", 34.7, "achado", (.5, .5, 1.0), (.33, .5, 1.45)), ("resto", 37.9, "d_pilha", *A1))
c.tx = [T(.2, 1.5, "Novo México", size=54), T(1.9, 4.2, "Setembro de 1983", size=54), T(9.3, 10.8, "Videogames", size=56), T(16.4, 17.5, "Concreto", size=60), T(21.7, 24.5, "Mais jogos que aparelhos?", size=46), T(25.0, 27.3, "Concreto em brinquedo?", size=48), T(27.8, 30.4, "Era mentira?", size=56), T(33.4, 34.6, "Ele estava lá", size=54), T(35.6, 37.4, "Mas não só ele", size=52)]
c.so += [S("vento", .1, durationMs=4000, volume=.5), S("motor", 4.5, durationMs=4200, volume=.5), S("impacto", 9.2), S("motor", 10.9, durationMs=2000, volume=.6), S("impacto", 16.4), S("toque", 21.6), S("toque", 24.9), S("toque", 27.7), S("impacto", 30.9), S("subida", 34.8)]
c.salva()

# 2 ================================================================ doze milhões de Pac-Man
c = Cap(2, 66.3, dict(already=4))
fl(c, "outro", 5.0, "v_fant", corta=1)
fl(c, "oitenta", 9.1, "v_atari", (.5, .5, 1.02), (.5, .5, 1.12))
c.motion("fatia", 12.9, P("Gente", .5, .41, .95, total=100, acesos=80, colunas=20, durMs=1800))
c.motion("preco", 17.3, P("Rolagem", .5, .48, 1.5, valores=["US$ 28 milhões", "US$ 2 bilhões"], em=[c.r(12.9), c.r(16.0)], rotulo="valor da Atari"))
fl(c, "febre", 20.6, "v_fant", desde=3)
fl(c, "pac", 21.9, "v_desenho", (.5, .36, 1.35), (.5, .36, 1.42))
cena(c, "dez", 25.1, [-1.6, 1.9, 5.6], [.1, 1.6, 4.6], [0, .8, 0], [parede("#3A4A5E"), *[p for i, x in enumerate((-1.7, 0, 1.7)) for p in consoleat(x, .02, .1, .95, False)], CARTAZ("10 MILHÕES DE APARELHOS", 0, 1.75, -1.36, 3.6, .42, 130, "#2F5C8E", fromMs=k(23.2))], PC, LAB)
cena(c, "doze", 28.4, [1.4, 1.9, 5.4], [-.1, 1.6, 4.4], [0, .85, 0], [parede("#3A4A5E"), *monte(0, 0, 64, 1.6, 1.0, .6, 5, 25.1, 1.8), CARTAZ("12 MILHÕES DE JOGOS", 0, 1.6, -1.36, 3.2, .42, 140, VM, fromMs=k(26.5))], PC, LAB)
cena(c, "conta", 33.8, [-1.2, 1.8, 6.0], [.4, 1.5, 5.2], [.3, .85, 0], [parede("#3A4A5E"), *[p for i, x in enumerate((-1.5, -.5, .5)) for p in (*consoleat(x, .02, .2, .72, False), *anda(cart(x, .2, .06, .5, ROT[i]), (30.0 + i * .3, 0, 1.6, 0), (30.5 + i * .3, 0, 0, 0)))], *[p for i, x in enumerate((1.3, 1.75, 2.2)) for p in cart(x, .02, .35, .85, "#D8433A", fromMs=k(31.6 + i * .25))], CARTAZ("SOBRAM 2 MILHÕES", .95, 1.65, -1.36, 2.7, .4, 140, VM, fromMs=k(31.6))], PC, LAB)
cena(c, "convites", 38.9, [1.7, 1.8, 5.8], [-.1, 1.5, 4.8], [0, .9, 0], [parede("#4A3A52"), *mesa(-.35, .3, 2.6, .8, .6, "#A9834E"), *[p for i in range(9) for p in envelope(round(-1.35 + (i % 5) * .5, 2), .84 + (i // 5) * .4, .3, .85, fromMs=k(33.9 + i * .16))], *homem(-2.15, .1, "#8E2A32", 1.5, 1, .02, CAB), *[p for i, x in enumerate((1.6, 2.25)) for p in cad(x, .3, "#C98A1E", 1.0)], CARTAZ("CADEIRAS VAZIAS", 1.75, 1.75, -1.36, 1.7, .3, 100, "#5A5F6E", fromMs=k(37.4))], PC, SALA)
fl(c, "aposta", 44.7, "v_alegre")
fl(c, "piscam", 50.2, "p_joga", (.5, .45, 1.0), (.42, .5, 1.5), desde=2)
fl(c, "vende", 54.9, "p_joga2", (.5, .5, 1.05), (.6, .5, 1.3))
cena(c, "sobra", 60.4, [-1.5, 2.0, 6.0], [.1, 1.6, 4.8], [0, .85, 0], [parede("#3A2E2A"), *monte(0, 0, 80, 1.6, 1.1, .55, 8), *homem(-2.2, .4, "#2A3A52", 1.4, 1, .02, CAB, "#8E2A32"), CARTAZ("SOBRAM 5 MILHÕES", 0, 1.85, -1.36, 2.9, .42, 140, VM, fromMs=k(55.4))], PN, SALA)
fl(c, "ninguem", 62.9, "v_menina", (.5, .45, 1.05), (.5, .42, 1.2))
fl(c, "cinema", 66.3, "v_rua", desde=3)
pay(c, (1, 32.0))
c.tx = [T(3.2, 4.8, "Vendeu muito bem", size=52), T(5.3, 7.2, "1982", size=56), T(9.4, 12.6, "80% do mercado", size=52, color="secondary"), T(13.2, 15.6, "Comprada por", size=52), T(15.9, 17.1, "Agora vale", size=52), T(19.5, 20.5, "A febre", size=56), T(20.8, 21.8, "Pac-Man", size=58, color="secondary"), T(34.2, 37.2, "Mais convites que gente", size=48), T(40.4, 44.4, "Comprariam o aparelho?", size=48), T(46.8, 48.4, "Os fantasmas piscam", size=50), T(48.7, 50.1, "A crítica detesta", size=52), T(51.2, 52.8, "7 milhões vendidos", size=52, color="secondary"), T(53.1, 54.8, "O campeão", size=56), T(60.7, 62.2, "Ninguém se assusta", size=50), T(64.2, 66.0, "Um extraterrestre", size=54)]
c.so += [S("toque", 5.2), S("impacto", 9.4), S("subida", 15.0), S("clique", 23.2), S("impacto", 26.4), S("clique", 30.4), S("clique", 30.7), S("clique", 31.0), S("impacto", 31.7), S("toque", 37.4), S("clique", 46.9), S("impacto", 55.4), S("subida", 63.2)]
c.salva()

# 3 ================================================================ cinco semanas
ESC = [parede("#4A4238"), *janela(2.0, 1.75, -1.42, False)]
def hsw(x, z, e=1.5, **a): return [*homem(x, z, "#3E7A8E", e, 1, .02, "#3A2618", **a), *[dict(p, **a) for p in (bola(.07 * e, [x, .02 + .625 * e, z + .06 * e], "#3A2618"),)]]
def chefe(x, z, e=1.5, **a): return homem(x, z, "#2A3246", e, 1, .02, "#8A8478", "#8E2A32", **a)
c = Cap(3, 71.1, dict(already=4, alreadyPaid=[1]))
c.motion("data", 1.8, P("CartaoData", .5, .48, 1.2, semana="Ter", dia="27", mes="jul"))
cena(c, "telefone", 4.1, [1.0, 1.3, 3.2], [-.1, 1.05, 2.4], [0, .75, 0], [*ESC, *mesa(0, 0, 1.8, .8, .5), *anda(fone(0, .52, 0, 1.2), *[(1.8 + j * .09, .012 if j % 2 else -.012, .01 if j % 2 else 0, 0) for j in range(18)])], PM, SALA)
seq(c, ("warshaw", 7.9, "hsw", (.5, .45, 1.0), (.53, .4, 1.3)))
cena(c, "presidente", 10.7, [-1.4, 1.8, 5.4], [.1, 1.55, 4.4], [0, 1.0, 0], [*ESC, *mesa(-1.0, .35, 1.3, .7, .5), *chefe(-1.0, -.2, 1.6), *fone(-1.35, .52, .4, .7), *mesa(1.2, .35, 1.3, .7, .5), *hsw(1.2, -.2, 1.6), *codigo(1.6, .5, .3, .55), bloco([.06, 2.8, 2.6], [.1, 1.4, -.2], "#2E2A2C")], PM, SALA)
seq(c, ("direitos", 13.2, "caixa", *zo(.5, .72, 1.0, 1.2)))
c.motion("preco", 16.7, P("Contador", .5, .48, 1.3, valor=25, rotulo="milhões de dólares, dizem", durMs=1600))
fl(c, "natal", 20.0, "v_menino", (.5, .45, 1.02), (.5, .42, 1.15))
c.motion("prazo", 26.4, P("Calendario", .5, .47, 1.15, folhas=["27 jul", "3 ago", "10 ago", "17 ago", "24 ago", "31 ago", "1º set"], durMs=3400, faixa="1982"))
c.motion("compara", 31.9, P("CartoesNumero", .5, .46, 1.6, itens=["6 meses", "7 meses", "5 semanas"], em=[c.r(27.3), c.r(30.6), c.r(31.3)], rotulo="para fazer cada jogo"))
seq(c, ("pediu", 36.3, "hsw2", *zo(.48, .4, 1.0, 1.15)))
cena(c, "jatinho", 40.6, [-1.6, 1.6, 6.4], [.2, 1.5, 5.4], [0, 1.4, 0], [*mov(jato(-1.4, 1.45, 0, 1.15), 36.3, 40.6, 2.2, .3), *[p for i, (x, y, z) in enumerate(((-2.2, 2.2, -2), (1.8, 2.5, -2.2), (.2, .7, -1.8), (3.0, .9, -1.6), (-2.9, .6, -1.2))) for p in mov(nuvem(x, y, z, .9), 36.3, 40.7, -.9)]], dict(shape="none"), dict(SOL, background="#7FB2D6"), CEUJ)
fl(c, "mundo", 44.1, "g_pouso", (.5, .5, 1.05), (.5, .5, 1.25))
fl(c, "viloes", 45.6, "g_agente", (.42, .55, 1.4), (.42, .55, 1.5))
fl(c, "pedacos", 49.1, "g_acha", (.5, .5, 1.1), (.42, .58, 1.5))
cena(c, "spielberg", 54.8, [1.5, 1.8, 5.4], [-.1, 1.55, 4.3], [0, 1.0, 0], [parede("#5A4236"), *mesa(0, .5, 1.5, .7, .5), *hsw(-1.15, .1, 1.6), *homem(1.15, .1, "#4A5A3A", 1.6, 1, .02, "#4A3020"), bola(.12, [1.15, 1.04, .12], "#4A3020"), cil(.2, .05, .22, [1.15, 1.32, .02], "#22283A"), bloco([.24, .03, .2], [1.15, 1.3, .22], "#22283A"), CARTAZ("ALGO TIPO PAC-MAN?", .5, 1.62, -1.36, 2.5, .36, 120, "#C98A1E", fromMs=k(51.9))], PM, SALA)
cena(c, "programa", 59.2, [-1.3, 1.6, 4.4], [.1, 1.35, 3.4], [0, .95, 0], [*ESC, *mesa(0, .4, 2.0, .8, .5), *codigo(.45, .52, .35, .95), *hsw(-.5, -.15, 1.6), *copo(-.75, .53, .5, 1.1), *copo(-.55, .53, .62, 1.1)], PM, BREU)
c.motion("etapas", 65.2, P("ListaRiscada", .5, .47, 1.2, itens=[dict(texto="Programar", emMs=c.r(59.3)), dict(texto="Testar com o público", emMs=c.r(60.4), riscaMs=c.r(62.2)), dict(texto="Mandar para a fábrica", emMs=c.r(63.8))]), fundo="papel")
fl(c, "crianca", 71.1, "v_casa", (.5, .5, 1.02), (.5, .5, 1.14), corta=2.5)
c.tx = [T(.5, 1.7, "1982", size=56), T(4.4, 7.7, "Howard Scott Warshaw", size=48, color="secondary"), T(10.9, 13.0, "Direitos do E.T.", size=52), T(17.0, 19.8, "Natal nas lojas", size=52), T(26.8, 28.8, "Indiana Jones", size=52), T(29.0, 30.9, "O outro sucesso", size=52), T(31.05, 32.0, "O E.T.", size=56, color="secondary"), T(36.6, 39.6, "Até Spielberg, de jatinho", size=48), T(32.25, 35.9, "Escolhido por Spielberg", size=50), T(42.0, 44.2, "O plano do jogo", size=50), T(46.2, 48.9, "Montar o telefone", size=50), T(57.1, 59.0, "Volta e programa", size=50), T(65.5, 67.5, "O teste que faltou", size=50), T(68.6, 70.8, "Um minuto bastava?", size=50)]
c.so += [S("toque", .2), S("clique", 1.9), S("clique", 2.5), S("impacto", 15.4), S("clique", 21.0), S("clique", 22.0), S("impacto", 23.2), S("clique", 27.3), S("clique", 30.6), S("impacto", 31.3), S("motor", 36.4, durationMs=4000, volume=.5), S("toque", 51.9), S("clique", 57.6), S("impacto", 62.2), S("subida", 67.8)]
c.salva()

# 4 ================================================================ o jogo do buraco
c = Cap(4, 63.3, dict(already=4, alreadyPaid=[1]))
fl(c, "buraco", 5.6, "g_poco1", (.5, .5, 1.0), (.55, .6, 1.35))
fl(c, "entra", 11.4, "g_cai2", (.5, .5, 1.05), (.5, .5, 1.2))
fl(c, "sai", 15.5, "g_sobe", (.5, .5, 1.1), (.5, .5, 1.15), desde=0, corta=3)
c.motion("sobedesce", 20.0, P("Rolagem", .5, .45, 1.35, valores=["SOBE", "CAI", "SOBE", "CAI"], em=[c.r(15.6), c.r(16.7), c.r(17.8), c.r(19.0)], rotulo="no jogo do E.T."))
fl(c, "energia", 22.0, "g_fim", (.5, .86, 1.5), (.5, .86, 1.8), desde=2)
fl(c, "agente", 27.6, "g_agente", (.45, .55, 1.15), (.4, .55, 1.5))
fl(c, "cientista", 30.3, "g_cientista", (.55, .5, 1.1), (.7, .45, 1.45))
cena(c, "lado", 38.3, [-1.5, 1.7, 5.0], [.1, 1.45, 3.9], [0, .95, 0], [*ESC, *mesa(-.9, .4, 1.4, .7, .5), *hsw(-1.2, -.1, 1.55), *codigo(-.6, .52, .35, .8), *mesa(1.1, .4, 1.4, .7, .5), *homem(1.4, -.1, "#8E6AA8", 1.55, 1, .02, "#C98A3A"), *[p for i in range(3) for p in folha(.75 + i * .02, .56 + i * .0, .4 + i * .02, .4, .5, 4)], CARTAZ("NO PRAZO", 0, 1.85, -1.36, 1.8, .42, 160, "#2E7A46", fromMs=k(34.8))], PM, SALA)
fl(c, "critica", 40.8, "g_cidade", (.5, .5, 1.05), (.5, .5, 1.2))
fl(c, "conta", 44.8, "v_voa", (.5, .5, 1.02), (.55, .5, 1.15))
c.motion("vendeu", 48.8, P("Contador", .5, .48, 1.35, valor=2600000, rotulo="cópias", durMs=2400))
fl(c, "natal", 51.4, "v_tvet")
cena(c, "avos", 58.3, [1.5, 1.8, 5.8], [-.1, 1.5, 4.6], [0, .95, 0], [parede("#4E6A6E"), *prat(-.2, -1.1, 3.6, 3, 8, .75, 4), *balcao(1.6, .3, 1.4), *homem(1.75, -.25, "#C98A1E", 1.6, 1, .02, CAB), *[p for i, (x, z, cc) in enumerate(((-1.9, .5, "#8E6AA8"), (-1.05, .8, "#B0596E"), (-.2, .55, "#5E8A6E"))) for p in anda(avo(x, z, cc, 1.45), (51.4 + i * .4, -1.4, 0, 0), (53.4 + i * .4, 0, 0, 0))]], PC, SALA)
fl(c, "criancas", 60.1, "v_menina", (.5, .45, 1.02), (.5, .42, 1.15))
cena(c, "volta", 63.3, [-1.5, 1.7, 5.6], [.2, 1.45, 4.6], [0, .85, 0], [parede("#4E6A6E"), *balcao(1.3, .2, 1.8), *homem(1.4, -.3, "#C98A1E", 1.6, 1, .02, CAB), *[p for i, x in enumerate((-2.0, -1.2, -.4)) for p in anda([*crianca(x, .5, ROT[i], 1.2), *cart(x + .2, .42, .72, .55, "#D8433A")], (60.1, -.8, 0, 0), (62.4, 0, 0, 0))]], PC, SALA)
c.tx = [T(.9, 2.2, "Um buraco", size=60), T(2.6, 5.4, "Telefone nos poços", size=50), T(9.6, 11.2, "Levita devagar", size=52), T(14.1, 15.4, "Cai de novo", size=56, color="secondary"), T(20.2, 21.9, "Gasta energia", size=52), T(23.5, 25.5, "Agente do FBI", size=52), T(27.9, 30.1, "Ou o cientista", size=52), T(31.0, 33.6, "Uma dupla fez tudo", size=50), T(36.2, 38.0, "Com começo e fim", size=50), T(38.6, 40.6, "Alguns gostaram", size=52), T(42.9, 44.7, "No começo, vendeu", size=50), T(45.2, 48.6, "Até o fim de 1982", size=50), T(49.0, 51.2, "Entre os mais vendidos", size=48), T(52.0, 54.6, "Quem comprava?", size=52), T(55.4, 58.0, "As avós", size=56, color="secondary"), T(58.5, 59.9, "As crianças jogaram", size=52), T(61.8, 63.0, "Começou a volta", size=52)]
c.so += [S("impacto", 1.0), S("impacto", 14.1), S("toque", 15.6), S("impacto", 16.7), S("toque", 17.8), S("impacto", 19.0), S("toque", 23.5), S("clique", 34.8), S("subida", 45.0), S("impacto", 47.3), S("toque", 55.5), S("impacto", 61.8)]
c.salva()

# 5 ================================================================ a volta dos cartuchos
c = Cap(5, 63.8, dict(already=4, alreadyPaid=[1]))
cena(c, "fila", 5.8, [-1.8, 1.8, 6.4], [.2, 1.5, 5.0], [0, .9, 0], [parede("#5E5A6E"), *balcao(2.0, .1, 1.6), *homem(2.1, -.35, "#C98A1E", 1.6, 1, .02, CAB), *[p for i, x in enumerate((-2.9, -2.1, -1.3, -.5, .3, 1.0)) for p in anda([*(avo if i in (1, 4) else crianca)(x, .5 if i % 2 else .3, ROT[i], 1.45 if i in (1, 4) else 1.2), *cart(x + .2, .42, .74, .5, "#D8433A")], (0, -.5, 0, 0), (4.5, 0, 0, 0))], CARTAZ("DEVOLUÇÕES", 1.7, 1.95, -1.36, 2.0, .42, 140, VM, fromMs=k(4.4))], PC, SALA)
seq(c, ("batem", 11.0, "cartucho", *zo(.5, .5, 1.0, 1.25)))
c.motion("voltaram", 19.0, P("Balanca", .5, .5, 1.15, esquerda=txt("4 mi", 30), direita=txt("3,5 mi", 30), pesos=[dict(atMs=c.r(12.7), peso=-.6), dict(atMs=c.r(14.6), peso=-.08)]))
seq(c, ("susto", 21.0, "d_star", *zo(.5, .5, 1.05, 1.25)))
c.motion("dezembro", 26.5, P("CartaoData", .5, .48, 1.2, semana="Ter", dia="7", mes="dez"))
c.motion("bolsa", 30.0, P("NumeroNoticia", .5, .5, 1.1, ate=33, texto="% de queda em um dia", durMs=1400))
cena(c, "entupida", 37.3, [1.8, 1.9, 6.2], [-.2, 1.6, 4.8], [0, 1.0, 0], [parede("#5E5A6E"), *prat(-1.3, -1.0, 2.4, 3, 6, 1, 2), *prat(1.3, -1.0, 2.4, 3, 6, 1, 7), *monte(-1.4, .6, 26, .7, .5, .5, 4), *monte(1.5, .7, 26, .7, .5, .5, 9), *homem(0, .3, "#C98A1E", 1.55, 1, .02, CAB)], PC, SALA)
cena(c, "cesto", 41.0, [-1.2, 1.8, 5.2], [.1, 1.55, 4.4], [0, .95, 0], [parede("#5E5A6E"), *cesto(0, 0, 1.3), *monte(0, 0, 24, .42, .45, .55, 6, y=.6), CARTAZ("US$ 35", -.8, 1.75, -1.36, 1.1, .4, 150, "#5A5F6E"), *risco(-.8, 1.75, -1.28, 1.0, fromMs=k(39.4)), CARTAZ("US$ 5", .8, 1.75, -1.36, 1.1, .4, 150, VM, fromMs=k(39.8))], PC, SALA)
cena(c, "ano", 49.8, [1.7, 1.9, 6.2], [-.1, 1.55, 5.0], [0, .9, 0], [parede("#4A4A52"), *mov(carreta(1.6, .2, .85, "#3F6FA8"), 41.0, 49.6, -2.2), *anda([p for i in range(3) for p in monte(-2.6 + i * .7, .9, 12, .35, .35, .45, i + 1)], (45.6, 0, 0, 0), (49.0, 1.2, 0, 0)), CARTAZ("PEDIDO: O ANO TODO", -.4, 2.0, -1.36, 3.0, .4, 130, "#2F5C8E", fromMs=k(42.6), untilMs=k(45.6)), CARTAZ("DEVOLVIDO", -.4, 2.0, -1.36, 2.2, .42, 150, VM, fromMs=k(46.3))], PN, SALA)
c.motion("prejuizo", 55.1, P("Contador", .5, .48, 1.35, valor=536, rotulo="milhões de dólares", durMs=2200))
c.globo("elp", 58.1, gc((54.6, -99, 34, 2.2, 0), (58.3, -106.3, 31.9, .55, 0.2)), (-105, 20), pins=[pin(ELP, "EL PASO", 56.6)])
seq(c, ("elpaso", 59.6, "elpaso", *zo(.55, .72, 1.1, 1.3)))
cena(c, "deposito", 63.8, [-1.8, 1.9, 6.6], [.2, 1.6, 5.2], [0, 1.0, 0], [parede("#3A3630"), *[bloco([.12, 2.6, .12], [x, 1.3, -1.2], "#6E6A60") for x in (-3, -1, 1, 3)], *monte(-.2, -.1, 110, 2.3, 1.7, .6, 12), *homem(2.4, .6, "#4A5A3A", 1.35, 3, .02, CAB)], PN, BREU)
c.tx = [T(6.1, 7.9, "A conta não bate", size=52), T(8.3, 10.8, "Loja não é criança", size=50), T(12.0, 13.8, "4 milhões feitos", size=52), T(14.0, 18.6, "3,5 milhões de volta", size=50), T(19.3, 20.9, "O susto veio antes", size=50), T(27.0, 29.8, "Ações da Warner", size=50), T(23.0, 26.2, "Dezembro de 1982", size=50), T(32.4, 34.7, "Lojas entupidas", size=52), T(34.9, 37.1, "O dobro da procura", size=50), T(50.6, 54.6, "Prejuízo em 1983", size=52), T(58.3, 59.5, "El Paso, Texas", size=52), T(61.8, 63.3, "Sumir com ela", size=52)]
c.so += [S("impacto", 4.4), S("toque", 14.5), S("toque", 21.3), S("impacto", 28.9), S("clique", 39.4), S("impacto", 39.9), S("clique", 42.6), S("impacto", 46.3), S("subida", 50.0), S("impacto", 53.4), S("subida", 60.0)]
c.salva()

# 6 ================================================================ bichos mortos
c = Cap(6, 77.4, dict(already=4, alreadyPaid=[1]))
c.globo("rota", 6.4, gc((-1.7, -106.4, 31.8, .5, 0.1), (6.6, -106.1, 32.4, .42, 0.24)), (-105, 20), pins=[pin(ELP, "EL PASO", .2, side="left"), pin(ALA, "ALAMOGORDO", 4.2)], routes=[rota(2.3, 5.0, ELP, ALA)])
seq(c, ("logica", 8.7, "duna2", *A1))
cena(c, "noite", 14.1, [-1.8, 1.7, 6.0], [.2, 1.4, 4.9], [0, .7, 0], [*deserto("#6E5A48"), *monte(1.2, .1, 34, .9, .5, .6, 3), *mov(trator(-2.4, .1, 1.05), 10.8, 13.8, 2.8), CARTAZ("PROIBIDO CATAR", -1.7, 1.75, -1.36, 2.2, .4, 130, VM, fromMs=k(8.9), untilMs=k(10.8)), *estrelas_(1)], bx(13, 7, "#6E5640"), BREU, CEUN)
cena(c, "comboio", 16.8, [2.0, 2.0, 8.2], [-.2, 1.7, 6.6], [0, .85, 0], [*deserto(), *[p for i in range(4) for p in mov(carreta(-1.2 - i * 3.6, .4 - i * .12, .85, ("#C8452E", "#3F6FA8", "#57764A", "#C98A1E")[i]), 14.1, 16.9, 2.8)], CARTAZ("10 A 20 CARRETAS", 0, 2.5, -1.6, 3.0, .42, 140, "#2F5C8E", fromMs=k(14.4))], PA, SOL, CEUD)
c.pag("jornal", 19.0, "jornal", [-.12, .75, 1.5], [-.1, .7, 1.15], [-.1, .68, 0])
seq(c, ("quebrado", 21.9, "d_verm", *zo(.5, .62, 1.05, 1.3)))
fl(c, "criancas", 24.5, "v_aluno", (.5, .5, 1.15), (.5, .48, 1.35), desde=6)
cena(c, "tesouro", 28.3, [-1.6, 1.6, 5.6], [.1, 1.3, 4.4], [0, .7, 0], [*deserto(), *monte(.3, -.2, 50, 1.4, .8, .62, 7), *[p for i, (x, z) in enumerate(((-1.7, .7), (1.8, .6), (-.5, 1.1))) for p in anda(crianca(x, z, ROT[i + 1], 1.15), (24.5, -1.6 if x < 1 else 1.6, 0, .2), (26.6, 0, 0, 0), (27.2, .05, .1, 0), (27.6, 0, 0, 0))]], PA, OCASO, CEUO)
seq(c, ("saem", 30.9, "d_raiders", *zo(.52, .5, 1.05, 1.4)), ("defender", 32.2, "d_def", *zo(.55, .52, 1.2, 1.4)))
cena(c, "menino", 39.5, [1.5, 1.5, 4.6], [-.1, 1.25, 3.6], [0, .8, 0], [*deserto(), *crianca(-1.0, .3, "#3F8FC9", 1.55), *[p for i in range(4) for p in cartd(-1.35 + (i % 2) * .5, .02 + (i // 2) * .1, .95, .55, ROT[i + 1])], *crianca(1.0, .3, "#57A773", 1.5, 3, "#17130F"), *anda(cart(-.62, .55, .55, .62, "#D8433A"), (37.0, 0, 0, 0), (37.8, .1, .15, 0), (38.8, 1.2, 0, 0))], PA, OCASO, CEUO)
seq(c, ("depraca", 45.0, "kit", *zo(.42, .6, 1.05, 1.35)))
seq(c, ("concreto", 48.4, "concreto", (.3, .75, 1.6), (.42, .5, 1.05)))
cena(c, "camada", 52.7, [-1.6, 1.9, 6.0], [.1, 1.6, 4.9], [0, 1.15, 0], [bloco([6.0, 1.3, 1.0], [0, .67, -.2], "#5E3E28"), *[p for i in range(26) for p in cart(round(-2.7 + (i % 13) * .45, 2), .12 + (i // 13) * .55, .32, .8, ROT[(i * 5) % 6])], bloco([6.0, .3, 1.1], [0, 1.5, -.2], "#B4B6B2", fromMs=k(48.6), moves=[dict(atMs=k(48.6), position=[-5.2, 1.5, -.2]), dict(atMs=k(50.6), position=[0, 1.5, -.2])]), CARTAZ("29 DE SETEMBRO", 0, 2.2, -1.36, 2.6, .4, 140, "#5A5F6E", fromMs=k(48.4))], PM, SALA)
cena(c, "bichos", 61.2, [1.4, 1.7, 4.8], [-.1, 1.4, 3.7], [0, .95, 0], [parede("#2A2E36"), *homem(0, 0, "#4A5A6E", 1.7, 1, .02, CAB), bloco([.42, .1, .06], [0, 1.18, .19], "#0A0A0C"), CARTAZ("“BICHOS MORTOS”", 0, 1.75, -1.36, 2.6, .42, 140, VM, fromMs=k(55.8)), *[lz(0, 0, 1.7, 1.8, 4, 4)]], PN, ALERTA)
fl(c, "estranho", 65.1, "v_lixo", (.5, .5, 1.05), (.5, .5, 1.25), desde=8)
seq(c, ("versoes", 69.0, "concreto", (.7, .35, 1.7), (.6, .4, 1.4)))
cena(c, "recado", 74.1, [-1.4, 1.7, 5.2], [.1, 1.45, 4.2], [0, .95, 0], [*deserto(), bloco([4.2, .16, 2.0], [0, .1, .2], "#B4B6B2"), cil(.05, 1.3, .05, [0, .78, .1], "#7A5A3E"), CARTAZ("NÃO CAVE", 0, 1.35, .16, 2.0, .5, 170, VM)], PA, OCASO, CEUO)
seq(c, ("trinta", 77.4, "deserto", *zo(.5, .4, 1.1, 1.3)))
pay(c, (2, 67.6))
c.tx = [T(6.7, 8.4, "Por que ali?", size=54), T(12.1, 13.9, "Enterrado toda noite", size=50), T(17.0, 18.8, "O jornal descobre", size=50), T(19.4, 21.7, "“Material quebrado”", size=50), T(28.6, 30.7, "Caçadores da Arca", size=50), T(31.1, 32.1, "Defender", size=54), T(32.6, 35.5, "Pegou os bons", size=52), T(37.0, 39.3, "Deu o E.T.", size=56, color="secondary"), T(40.6, 44.8, "De graça. E passou adiante", size=44), T(45.3, 48.2, "Aí vem o concreto", size=52), T(58.2, 61.0, "Nenhuma criança cavando", size=46), T(63.1, 65.0, "Com videogame?", size=52), T(66.9, 68.8, "Contra os saques", size=52, color="secondary"), T(75.9, 77.0, "30 anos", size=56)]
c.so += [S("toque", 2.3), S("motor", 10.8, durationMs=3000, volume=.6), S("motor", 14.1, durationMs=2700, volume=.5), S("clique", 14.4), S("toque", 24.6), S("toque", 37.8), S("passagem", 48.6), S("impacto", 50.5), S("impacto", 55.8), S("toque", 65.2), S("impacto", 67.5), S("carimbo", 72.6), S("vento", 74.2, durationMs=3000, volume=.5)]
c.salva()

# 7 ================================================================ isso nunca aconteceu
c = Cap(7, 43.3, dict(already=4, alreadyPaid=[1, 2]))
cena(c, "boato", 5.4, [-1.6, 1.7, 5.6], [.1, 1.45, 4.6], [0, .9, 0], [parede("#4A5A4E"), *[p for i, x in enumerate((-2.0, -.7, .7, 2.0)) for p in [*crianca(x, .2, ROT[i], 1.5, (1, 3, 1, 1)[i]), *placaq(x, 1.55 + i * .06, .1, .32 + i * .17, i)]]], PC, SALA)
c.motion("milhoes", 11.6, P("Rolagem", .5, .46, 1.5, valores=["caminhões", "milhões", "3,5 milhões"], em=[c.r(5.6), c.r(5.9), c.r(9.0)], rotulo="cada vez maior"))
c.globo("perto", 18.3, gc((10.5, -106, 32.6, 1.1, 0), (18.4, -105.6, 33.3, .5, 0.28)), (-105, 20), pins=[pin(ALA, "ALAMOGORDO", 13.3), pin(TRI, "TRINITY, 1945", 15.3, side="left"), pin(ROS, "ROSWELL", 17.4)])
seq(c, ("roswell", 23.6, "roswell", (.35, .5, 1.05), (.6, .5, 1.35)))
cena(c, "lenda", 30.2, [1.5, 1.7, 5.2], [-.1, 1.45, 4.2], [0, 1.0, 0], [parede("#3A3E4E"), *homem(-1.1, .1, "#5A5F6E", 1.65, 1, .02, "#8A8478"), *crianca(1.0, .3, "#D8433A", 1.35), *cart(1.25, .5, .6, .55), CARTAZ("LENDA", 0, 1.75, -1.36, 1.8, .5, 190, VM, fromMs=k(26.3))], PC, SALA)
seq(c, ("autor", 38.8, "hsw3", *zo(.5, .4, 1.0, 1.25)))
seq(c, ("resolver", 43.3, "escava", (.5, .5, 1.0), (.62, .42, 1.3)))
pay(c, (3, 27.9))
c.tx = [T(.4, 2.1, "A história cresce", size=52), T(11.9, 13.0, "O lugar ajuda", size=52), T(18.6, 20.3, "Disco voador", size=54), T(20.7, 23.3, "Piada pronta?", size=54), T(27.9, 30.0, "“Ninguém enterra”", size=50), T(30.6, 32.3, "Até o autor", size=54), T(32.8, 35.8, "2004", size=56), T(36.4, 38.6, "Não acreditava", size=52, color="secondary"), T(41.2, 43.0, "Só cavando", size=56), T(13.8, 15.6, "Bomba atômica", size=54)]
c.so += [S("toque", 3.2), S("clique", 5.9), S("impacto", 9.0), S("impacto", 15.4), S("toque", 17.4), S("impacto", 26.4), S("toque", 32.8), S("motor", 39.0, durationMs=4000, volume=.6)]
c.salva()

# 8 ================================================================ o que tinha lá embaixo
c = Cap(8, 72.5, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("dia", 2.5, P("CartaoData", .5, .48, 1.2, semana="Sáb", dia="26", mes="abr"))
seq(c, ("gente", 6.8, "d_dois", *A1), ("cata", 8.9, "d_cata", (.5, .5, 1.05), (.45, .35, 1.3)), ("autor", 13.6, "hsw2", *zo(.48, .4, 1.0, 1.15)))
seq(c, ("procura", 18.2, "d_x1", *A2))
c.motion("fundo", 24.8, P("Profundidade", .5, .5, 1, meio="terra", paradas=[dict(metros=0, rotulo="chão", emMs=0), dict(metros=5.5, rotulo="o plano", emMs=c.r(20.4)), dict(metros=8, rotulo="passam", emMs=c.r(22.4)), dict(metros=9, rotulo="cartuchos", emMs=c.r(23.6))]))
seq(c, ("traz", 27.6, "d_pa", (.5, .5, 1.05), (.7, .3, 1.4)))
seq(c, ("rosto", 30.3, "d_centi", (.7, .5, 1.05), (.52, .72, 1.8)), ("ele", 34.6, "achado", (.45, .5, 1.05), (.32, .5, 1.6)))
cena(c, "contam", 42.3, [-1.6, 1.8, 5.4], [.1, 1.5, 4.2], [0, .85, 0], [parede("#5A6A72"), *mesa(0, .3, 3.0, 1.0, .6, "#B9BEC4"), *[p for i in range(14) for p in cartd(round(-1.25 + (i % 7) * .42, 2), .63, .1 + (i // 7) * .5, .55, ROT[(i * 5) % 6], fromMs=k(35.6 + i * .28))], *capac(-1.3, -.6, "#E07A1E", 1.6), *capac(1.3, -.6, "#C9D23A", 1.6), CARTAZ("1.300", 0, 1.6, -1.36, 1.5, .5, 190, VM, fromMs=k(40.1))], PC, LAB)
c.motion("cinquenta", 44.9, P("Contador", .5, .48, 1.35, valor=59, rotulo="jogos diferentes", durMs=1500))
seq(c, ("centipede", 46.6, "d_centi", (.62, .3, 1.5), (.6, .3, 1.75)), ("aster", 48.2, "asteroids", *zo(.5, .5, 1.0, 1.15)), ("sucesso", 50.9, "d_star", *zo(.5, .55, 1.1, 1.35)))
cena(c, "dezena", 53.8, [-.8, 1.4, 4.6], [.1, 1.2, 4.0], [0, .7, 0], [parede("#5A6A72"), *mesa(0, .1, 4.0, .8, .4, "#B9BEC4"), *[p for i in range(10) for p in cart(round(-1.62 + i * .36, 2), .44, .1, .72, "#D8433A" if i == 0 else "#8A8F99")], *anda([bloco([.36, .05, .2], [-1.62, .47, .3], VM, glow=1.2)], (50.9, 0, 0, 0)), CARTAZ("E.T.: 1 EM CADA 10", 0, 1.5, -1.36, 2.4, .36, 130, VM, fromMs=k(52.2))], PC, LAB)
seq(c, ("chefe", 59.6, "concreto", (.6, .3, 1.25), (.42, .5, 1.05)))
c.motion("numero", 66.4, P("Contador", .5, .48, 1.35, valor=728000, rotulo="cartuchos", durMs=2600))
seq(c, ("tumulo", 69.9, "d_maze", *zo(.5, .55, 1.05, 1.3)), ("faxina", 72.5, "lixo", *A1))
c.tx = [T(.7, 2.3, "2014", size=56), T(2.8, 4.7, "Lixão lotado", size=54), T(7.0, 8.6, "Arqueólogos e cinema", size=48), T(9.1, 10.8, "E o autor", size=56), T(14.0, 16.2, "Fotos antigas", size=52), T(16.6, 18.0, "E memória", size=52), T(25.3, 27.4, "Cartuchos!", size=58), T(31.6, 32.7, "O E.T.", size=56, color="secondary"), T(33.0, 34.5, "Era verdade", size=56), T(35.2, 38.6, "Contando os cartuchos", size=48), T(45.1, 46.5, "Centipede", size=54), T(46.8, 48.1, "Asteroids", size=54), T(48.4, 50.8, "Sucesso com fracasso", size=48), T(54.2, 56.7, "Quem mandou enterrar", size=48), T(57.1, 59.4, "Ele mandou pôr concreto", size=50), T(63.6, 66.2, "De vários jogos", size=52), T(66.7, 69.6, "Não era o túmulo", size=52), T(70.2, 72.0, "Era a faxina", size=58, color="secondary")]
c.so += [S("clique", .3), S("motor", 18.4, durationMs=5500, volume=.5), S("toque", 22.3), S("impacto", 23.4), S("subida", 28.0), S("impacto", 31.7), S("clique", 36.2), S("clique", 37.4), S("impacto", 40.1), S("toque", 43.4), S("impacto", 52.4), S("subida", 60.8), S("impacto", 63.2), S("impacto", 70.2)]
c.salva()

# 9 ================================================================ quem quebrou a Atari
c = Cap(9, 60.7, dict(already=4, alreadyPaid=[1, 2, 3]))
fl(c, "quem", 4.1, "v_atari", (.5, .5, 1.02), (.5, .5, 1.12))
c.motion("lista", 9.8, P("ListaRiscada", .5, .47, 1.2, itens=[dict(texto="Concorrência demais", emMs=c.r(4.3)), dict(texto="Jogo ruim demais", emMs=c.r(5.7)), dict(texto="Computador em casa", emMs=c.r(7.0))]), fundo="papel")
cena(c, "naoexistia", 12.3, [1.5, 1.7, 5.4], [-.1, 1.45, 4.4], [0, .85, 0], [parede("#3A2E2A"), *monte(-1.3, 0, 46, 1.0, 1.1, .55, 5), *[p for x in (.6, 1.3, 2.0) for p in cad(x, 0, "#C98A1E", 1.1)], *consoleat(.9, .02, .8, .6, False)], PN, SALA)
c.motion("queda", 20.1, P("Rolagem", .5, .48, 1.45, valores=["US$ 3 bi", "US$ 100 mi"], em=[c.r(12.6), c.r(18.3)], rotulo="vendas por ano nos EUA"))
c.globo("japao", 23.9, gc((18.3, -150, 38, 2.6, 0), (24.1, 136, 36, 1.0, 0.12)), (150, 10), pins=[pin(JAP, "QUIOTO", 22.3)])
seq(c, ("leilao", 31.0, "kit", (.55, .55, 1.05), (.5, .68, 1.6)))
seq(c, ("museu", 33.3, "cartucho", *zo(.5, .5, 1.0, 1.15)))
cena(c, "embaixo", 37.7, [-1.6, 1.8, 6.0], [.1, 1.5, 5.0], [0, 1.2, 0], [*corte(), *[p for i in range(28) for p in cart(round(-2.9 + (i % 14) * .45, 2), .1 + (i // 14) * .62, .24, .85, ROT[(i * 5) % 6])]], PM, SALA)
seq(c, ("hsw", 43.4, "hsw", *zo(.53, .42, 1.1, 1.35)))
cena(c, "terapeuta", 51.4, [1.5, 1.7, 5.0], [-.1, 1.4, 4.0], [0, .9, 0], [parede("#6E5A4A"), *janela(-1.9, 1.75, -1.42, False), *cad(-1.0, .1, "#5E3E2A", 1.25), *hsw(-1.0, .15, 1.6), bloco([1.7, .3, .7], [1.0, .3, .1], "#5E7A6E"), bloco([1.7, .55, .16], [1.0, .6, -.25], "#4E6A5E"), *homem(1.0, .2, "#8E6AA8", 1.2, 1, .44, "#3A2618"), *mesa(0, .7, .6, .4, .4), *copo(0, .42, .7)], PM, SALA)
fl(c, "gosta", 56.0, "g_titulo", (.5, .5, 1.05), (.5, .5, 1.2))
fl(c, "casa", 60.7, "g_sobe", (.5, .5, 1.05), (.5, .5, 1.2), corta=5)
c.tx = [T(.8, 2.2, "Quem quebrou?", size=54), T(2.5, 3.9, "Não foi um jogo só", size=50), T(10.1, 12.1, "Gente que não existia", size=48), T(20.4, 22.5, "Do Japão", size=52), T(22.8, 23.8, "Nintendo", size=56, color="secondary"), T(24.3, 26.3, "Foram a leilão", size=52), T(28.4, 30.8, "Um E.T.: mais de US$ 1.500", size=46), T(31.2, 33.1, "Smithsonian", size=54), T(43.8, 46.6, "Virou terapeuta", size=54), T(35.9, 37.5, "Taparam de novo", size=50), T(38.0, 39.6, "E Warshaw?", size=54), T(57.4, 60.3, "Só quer voltar para casa", size=46)]
c.so += [S("toque", .8), S("clique", 4.3), S("clique", 5.7), S("clique", 7.0), S("impacto", 10.0), S("impacto", 18.3), S("toque", 22.4), S("clique", 28.4), S("impacto", 36.0), S("toque", 43.6), S("subida", 54.5)]
c.salva()
