#!/usr/bin/env python3
"""Monta os storyboards de guerra-da-lagosta-c01..c09. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def zo(x, y, a=1.2, b=1.45): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.08), (.58, .5, 1.2)], [(.6, .5, 1.2), (.42, .5, 1.08)]
PM, PT = bx(8.0, 4.4, "#5E564C"), bx(8.0, 4.6, "#4A2E22")
RIO, REC, NAT, FOR, NOR, DAK, PAR, CAM, BSB, CFR = [-43.2, -22.9], [-34.9, -8.05], [-35.2, -5.8], [-38.5, -3.7], [-32.4, -3.85], [-17.4, 14.7], [2.35, 48.86], [-4.6, 48.3], [-47.9, -15.8], [-42.0, -22.9]
def cena(c, i, b, p, q, t, o, base=PM, mood=QUENTE, **x): c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
def mar(c, i, b, p, q, t, o, mood=DIA, **x): cena(c, i, b, p, q, t, [bloco([16, 7, .1], [0, 2.6, -3.0], "#16384C" if mood is DIA else "#3A464E" if mood is NEVOA else "#0C1626"), *ondas(), *o], MAR, mood, **x)
def imp_(c, i, b, f, h=450, x=.5, leg=None):
    w = round(h * aspecto(f)); w, h = (900, round(900 / aspecto(f))) if w > 900 else (w, h)
    c.motion(i, b, P("FotoImpressa", x, .42, 1.0, largura=w, altura=h, presa="nada", children=c.fig(f)))

# 1 ================================================================ gancho
c = Cap(1, 32.2, dict(lightAt=[16800, 19200, 22600, 24900]))
mar(c, "capa", 3.0, [2.2, 1.7, 6.2], [1.0, 1.4, 5.0], [0, .75, 0], [*navio(-1.0, -.9, 1.25, "D636"), *lag(1.0, .02, .9, 1.45, -1)])
seq(c, ("carnaval", 4.9, "camiseta", *zo(.55, .42, 1.0, 1.15)))
c.globo("rumo", 8.5, gc((4.8, -20, 8, 1.7, 0), (8.6, -30, 1, .9, .2)), (-20, 5), routes=[rota(5.2, 8.0, DAK, [-34.0, -4.6], cor=RED)], pins=[pin([-38.5, -8.5], "NORDESTE", 5.4, side="left"), pin(DAK, "ÁFRICA", 5.0)])
seq(c, ("tartu", 10.6, "tartu", *A2), ("lagosta", 12.0, "espinhosa", *zo(.4, .55, 1.05, 1.2)), ("marinha", 14.4, "fila", *A1))
c.motion("trinta", 16.8, P("Relogio", .5, .43, .88, de=600, ate=630, durMs=1700))
seq(c, ("q1", 19.2, "canguru", (.5, .45, 1.0), (.5, .4, 1.15)), ("q2", 22.6, "parana", *A1), ("q3", 24.9, "tartualto", *zo(.5, .5, 1.05, 1.25)))
c.motion("frase", 29.4, P("Baloes", .5, .5, 1.2, itens=[dict(texto="O Brasil não é um país sério", lado="e", emMs=c.r(26.2))], largura=760, corpo=52), fundo="papel")
seq(c, ("quem", 32.2, "degaulle", (.6, .165, 1.0), (.62, .165, 1.07)))
c.tx = [T(.3, 2.8, "Fevereiro de 1963", size=54), T(3.2, 4.7, "Véspera de Carnaval", size=52), T(8.7, 10.4, "Missão: proteger a pesca", size=46), T(10.6, 11.9, "da lagosta", size=56), T(14.6, 16.5, "Munição: 30 minutos", size=52), T(16.8, 19.0, "Um canguru?", size=54), T(19.3, 22.4, "Os EUA mandaram voltar?", size=48), T(22.7, 24.7, "Por que foram embora?", size=50), T(29.5, 31.8, "Quem disse isso?", size=54)]
c.so += [S("impacto", .3), S("vento", .2, durationMs=2600, volume=.4), S("toque", 5.2), S("impacto", 10.7), S("clique", 14.6), S("toque", 16.8), S("toque", 19.2), S("toque", 22.6), S("impacto", 24.9), S("subida", 28.0)]
c.salva()

# 2 ================================================================ três barcos e uma pesquisa
c = Cap(2, 57.3, dict(already=4))
seq(c, ("franceses", 3.4, "franceses", (.5, .1, 1.0), (.5, .1, 1.07)))
c.globo("africa", 9.4, gc((3.3, -8, 34, 1.5, 0), (9.5, -14, 17, .75, .2)), (-10, 20), routes=[rota(3.7, 7.0, CAM, [-13, 40], [-15, 26], [-18.6, 15.5])], pins=[pin(CAM, "BRETANHA", 3.6), pin(DAK, "SENEGAL", 6.4)])
seq(c, ("sobra", 14.4, "dupla", (.5, .1, 1.0), (.5, .8, 1.03)), ("jangada", 17.2, "jangada", *A1), ("porto", 21.4, "bretanha", *zo(.5, .55, 1.0, 1.2)))
mar(c, "tres", 25.4, [-1.8, 1.8, 6.0], [.2, 1.5, 4.8], [0, .6, 0], [*pesq(-1.9, -.4, 1.15, "#2F6FA8"), *pesq(.1, .5, 1.15, "#C22A24"), *pesq(1.9, -.6, 1.15, "#3F7A4A")])
c.motion("autoriza", 29.0, P("Carimbo", .5, .48, 1.5, texto="AUTORIZADO", cor="#2F7A46"), fundo="papel")
cena(c, "fiscais", 31.0, [1.4, 1.5, 4.4], [.2, 1.3, 3.6], [0, .9, 0], [bloco([12, 5, .1], [0, 2.4, -2.2], "#16384C"), bloco([7, .3, 2.4], [0, .1, 0], "#7A5A3E"), bloco([7, .1, .08], [0, .85, -1.1], "#F2EFE8"), *pescf(-1.2, 0, 1.55, .25), *marujo(.1, .1, 1.55, .25, 1), *marujo(1.2, -.1, 1.55, .25, 0)], MAR, DIA)
mar(c, "quatro", 35.4, [-1.6, 1.9, 6.2], [.3, 1.6, 5.2], [0, .6, 0], [*pesq(-2.6, -.4, 1.05, "#2F6FA8"), *pesq(-.9, .5, 1.05, "#C22A24"), *pesq(.9, -.6, 1.05, "#3F7A4A"), *[dict(i, fromMs=k(34.0)) for i in pesq(2.5, .4, 1.05, "#D98A2E")]])
seq(c, ("pescando", 39.2, "lagosteiro", *zo(.5, .5, 1.0, 1.2)))
cena(c, "arrasto", 41.2, [-1.6, 1.4, 5.0], [.6, 1.2, 4.0], [0, .7, 0], [*fundom(), *anda([*[bloco([.03, 1.0, .05], [-3.65 + i * .22, .75, .02], "#7A5A3E") for i in range(7)], *[bloco([1.5, .03, .05], [-3.0, .35 + i * .2, .02], "#7A5A3E") for i in range(5)]], (39.2, 0, 0, 0), (41.3, 3.0, 0, 0)), *lag(.9, .02, .3, .8), *lag(2.0, .02, -.3, .8)], bx(9, 5, "#A8936A"), FUNDO_MAR)
c.motion("cancela", 43.0, P("Carimbo", .5, .48, 1.5, texto="CANCELADA", cor="#B5302A"), fundo="papel")
seq(c, ("volta", 46.1, "bretanha2", *A2), ("denovo", 49.7, "barcof", *zo(.5, .5, 1.0, 1.15)))
cena(c, "fabrica", 55.5, [1.7, 1.8, 5.6], [.2, 1.5, 4.6], [0, .9, 0], [bloco([12, 5, .1], [0, 2.4, -2.2], "#16384C"), bloco([7.4, .3, 2.6], [0, .1, 0], "#7A5A3E"), *[bloco([1.3, 1.5, .9], [-1.9, 1.0, -.4], "#E9EEF1"), bloco([.06, .5, .06], [-1.4, 1.0, .08], CINZA2), CARTAZ("FRIO", -1.95, 1.45, .08, .8, .26, 110, "#2F6FA8")], *[bloco([2.2, .75, 1.1], [1.2, .62, 0], "#5FA8C0", opacity=.55) if False else bloco([2.3, .1, 1.2], [1.2, .3, 0], "#5E6A72"), bloco([2.3, .7, .05], [1.2, .65, -.58], "#5FA8C0"), *[bloco([.05, .7, 1.2], [1.2 + d * 1.15, .65, 0], "#9ACBDA") for d in (-1, 1)]], *lag(.75, .34, .05, .62, fromMs=k(53.0)), *lag(1.7, .34, .25, .62, -1, fromMs=k(53.3)), *lag(1.3, .34, -.25, .55, fromMs=k(53.6))], MAR, DIA)
mar(c, "contra", 57.3, [-1.6, 1.8, 6.2], [0, 1.4, 5.2], [0, .7, 0], [*pesq(1.3, -.7, 2.0, "#2F6FA8", -1), *jang(-1.7, .6, .85)])
c.tx = [T(.4, 3.2, "A lagosta acabou", size=54), T(4.5, 7.3, "Anos raspando a costa", size=48), T(9.7, 14.1, "No Nordeste, de sobra", size=50), T(17.4, 21.2, "1961: a França pede licença", size=44), T(21.6, 25.1, "Três barcos. Só pesquisa.", size=46), T(29.2, 30.8, "Fiscais a bordo", size=52), T(33.0, 35.2, "Não são três: quatro", size=50), T(35.6, 39.0, "Ninguém pesquisa nada", size=48), T(46.3, 49.4, "Novembro: eles voltam", size=48), T(49.9, 55.2, "Fábrica flutuante", size=54), T(55.6, 57.1, "x jangada", size=58)]
c.so += [S("toque", 3.7), S("clique", 21.8), S("clique", 22.2), S("clique", 22.6), S("carimbo", 25.7), S("impacto", 34.1), S("carimbo", 41.5), S("motor", 49.8, durationMs=2500, volume=.35), S("impacto", 55.6)]
c.salva()

# 3 ================================================================ lagosta é peixe?
c = Cap(3, 65.2, dict(already=4))
seq(c, ("corveta", 3.2, "corveta", *A1))
c.globo("milhas", 7.7, gc((3.1, -36, -6, .9, 0), (7.8, -35.4, -6.2, .4, .2)), (-35, -10), pins=[pin([-35.1, -5.6], "A 10 MILHAS DA COSTA", 4.0), pin(NAT, "NATAL", 5.8, side="left")])
seq(c, ("mais4", 10.2, "barcof", *zo(.5, .5, 1.1, 1.3)))
c.motion("papel", 15.5, P("Janela", .5, .48, 1.0, titulo="Compromisso", largura=760, altura=300, children=txt("Prometo não voltar", 62, "#2A2A2E") if False else P("Carimbo", 0, 0, .9, texto="NÃO VOLTO MAIS", cor="#22408E")) if False else P("Carimbo", .5, .48, 1.4, texto="NÃO VOLTO MAIS", cor="#22408E"), fundo="papel")
seq(c, ("voltam", 16.7, "lagosteiro", *zo(.5, .5, 1.1, 1.18)))
def mesad(extra=(), **x): return [parede("#4A3A30"), bloco([11, .1, .12], [0, .55, -1.43], "#2E2119"), *mesa(0, .2, 3.4, 1.0, .68), *bande(-2.3, 1.0, -1.0, "br", 1.1), *bande(2.3, 1.0, -1.0, "fr", 1.1), *extra]
cena(c, "mesa", 23.0, [-1.8, 1.9, 5.8], [.1, 1.6, 4.4], [0, 1.0, 0], mesad([*homem(-1.35, -.45, "#2F4A3E", 1.8, 1, .02, "#2A1C14", "#E2B84A"), *homem(1.35, -.45, "#26324E", 1.8, 1, .02, "#6A4A2E", "#C22A24"), *lag(0, .71, .25, .95)]), PT)
cena(c, "anda", 25.2, [.5, 1.2, 4.4], [-.2, 1.0, 3.6], [0, .75, 0], [*fundom(), *anda(lag(-.6, .02, .3, 1.5), (22.9, 0, 0, 0), (23.3, .15, .04, 0), (23.7, .3, 0, 0), (24.1, .45, .5, 0), (25.2, .8, .75, 0))], bx(9, 5, "#A8936A"), FUNDO_MAR)
seq(c, ("fortuna", 28.0, "venda", (.4, .4, 1.0), (.4, .45, 1.2)))
c.motion("regra", 34.2, P("Balanca", .5, .47, 1.05, esquerda=txt("ANDA", 50, "#7FE3F2"), direita=txt("NADA", 50, "#FFB35C"), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(29.6), peso=-.7), dict(atMs=c.r(32.4), peso=.7), dict(atMs=c.r(34.0), peso=0)]))
seq(c, ("nossa", 39.4, "pescador", *zo(.4, .4, 1.0, 1.2)))
cena(c, "salta", 42.4, [1.4, 1.5, 5.2], [.2, 1.3, 4.4], [0, .9, 0], [*fundom(), *anda(lag(-1.2, .02, .3, 1.3), (40.5, 0, 0, 0), (40.8, .3, .9, 0), (41.1, .6, 0, 0), (41.4, .9, .9, 0), (41.7, 1.2, 0, 0), (42.0, 1.5, .9, 0), (42.4, 1.9, .3, 0))], bx(9, 5, "#A8936A"), FUNDO_MAR)
c.motion("logica", 46.9, P("Passos", .5, .5, 1.25, itens=[dict(texto="Salta", emMs=c.r(42.5)), dict(texto="Sai do chão", emMs=c.r(43.3)), dict(texto="É peixe", emMs=c.r(45.6))], corpo=44))
cena(c, "ocean", 51.5, [-1.6, 1.8, 4.8], [-.4, 1.6, 3.6], [-.3, 1.1, 0], mesad([*almir(-1.1, -.45, 1.65), *homem(1.4, -.45, "#26324E", 1.8, 1, .02, "#6A4A2E", "#C22A24"), *lag(.3, .71, .25, .8)]), PT)
cena(c, "canguru", 55.4, [1.9, 1.9, 5.6], [.4, 1.5, 4.0], [0, .95, 0], [parede("#C9A06A"), *deserto(), *anda(cang(-.1, .2, 1.15, ave=53.9), (51.5, -1.6, 0, 0), (51.9, -1.2, .5, 0), (52.3, -.8, 0, 0), (52.7, -.4, .5, 0), (53.1, 0, 0, 0), (54.0, 0, 0, 0), (54.4, 0, .35, 0), (54.8, 0, .1, 0), (55.3, 0, .45, 0))], bx(13, 7, AREIA), SOL)
seq(c, ("viva", 59.1, "espinhosa", (.3, .6, 1.1), (.55, .5, 1.3)))
cena(c, "fila", 65.2, [-1.9, 1.3, 5.6], [.6, 1.1, 4.6], [0, .6, 0], [*fundom(), *[p for j in range(6) for p in anda(lag(-3.6 + j * 1.05, .02, .25, .72), *[(59.0 + t * .5, .12 * t, .03 * (t % 2), 0) for t in range(13)])]], bx(12, 5, "#A8936A"), FUNDO_MAR)
pay(c, (1, 53.6))
c.tx = [T(.3, 3.0, "2 de janeiro de 1962", size=52), T(8.0, 10.0, "Mais quatro", size=54), T(15.6, 16.6, "E voltam", size=58), T(17.9, 22.8, "Briga de diplomatas", size=50), T(23.0, 25.0, "Anda... ou nada?", size=56), T(28.2, 32.0, "Do fundo: é do país", size=48), T(32.3, 34.1, "Nada: é de quem pescar", size=46), T(35.4, 39.2, "Brasil: ela anda", size=52), T(40.7, 42.3, "França: ela salta", size=52), T(48.8, 51.3, "Paulo Moreira da Silva", size=46), T(53.6, 55.2, "Então isso é uma ave", size=50), T(60.7, 63.2, "Em fila, a pé", size=54)]
c.so += [S("motor", .3, durationMs=2500, volume=.35), S("carimbo", 10.8), S("clique", 23.0), S("toque", 29.6), S("toque", 32.4), S("clique", 40.8), S("clique", 41.4), S("clique", 42.0), S("clique", 43.3), S("impacto", 45.6), S("impacto", 53.9), S("clique", 60.7)]
c.salva()

# 4 ================================================================ a paciência acaba
c = Cap(4, 68.8, dict(already=4, alreadyPaid=[1]))
cena(c, "delega", 6.3, [1.8, 1.9, 5.6], [.2, 1.6, 4.6], [0, 1.0, 0], mesad([*homem(-1.35, -.45, "#2F4A3E", 1.8, 1, .02, "#2A1C14", "#E2B84A"), *homem(1.2, -.45, "#26324E", 1.8, 1, .02, "#6A4A2E", "#C22A24"), *homem(2.0, -.5, "#3A3F4C", 1.5, 1, .02, "#B9B4AC", "#22408E"), *folha(0, 1.05, .1, .5, .62, 4)]), PT)
seq(c, ("caminho", 10.3, "lagosteiro", *A1), ("tres", 13.2, "corveta", *zo(.45, .5, 1.05, 1.2)))
mar(c, "nao", 16.8, [-1.7, 1.8, 6.0], [.1, 1.5, 5.0], [0, .8, 0], [*navio(-1.6, -.9, 1.1, "V18"), *pesq(1.0, .5, 1.05, "#2F6FA8"), *pesq(2.4, -.4, 1.0, "#C22A24"), *pesq(1.9, 1.3, .95, "#3F7A4A"), CARTAZ("NÃO", 1.3, 1.5, .9, .9, .42, 150, VM, fromMs=k(15.4))])
mar(c, "alarme", 21.7, [1.9, 1.7, 5.2], [.6, 1.4, 4.0], [0, .9, 0], [bloco([7.5, .3, 2.4], [0, .1, 0], CINZA), bloco([1.9, .9, 1.0], [-2.0, .75, -.5], CINZA2), bloco([.9, .5, .8], [1.2, .55, -.2], CINZA), *[bloco([1.4, .1, .1], [2.2, .7, -.2 + q], "#4A5158", tilt=[dict(atMs=k(18.5), value=0), dict(atMs=k(20.6), value=.3)]) for q in (-.15, .15)], *mov(marujo(-2.4, .6, 1.4, .25, 0), 17.6, 20.0, 2.2), *mov(marujo(-1.6, .8, 1.4, .25, 1), 17.9, 20.6, 1.9), *giro(17.0, 21.6, -1.2, 1.7, .3)], ALERTA)
seq(c, ("entendem", 25.2, "encontro", *zo(.7, .5, 1.0, 1.25)), ("jango", 30.9, "goulart", (.5, .35, 1.0), (.5, .28, 1.2)), ("revolta", 33.9, "camiseta", *zo(.55, .4, 1.05, 1.25)))
seq(c, ("franca", 36.6, "degaulle", (.6, .165, 1.0), (.62, .165, 1.07)))
c.motion("data", 40.1, P("CartaoData", .5, .48, 1.2, semana="Qui", dia="21", mes="Fev"), fundo="papel")
seq(c, ("tartu", 46.5, "tartu2", (.6, .5, 1.0), (.55, .5, 1.25)))
c.globo("frota", 50.9, gc((46.4, -18, 8, 1.2, 0), (51.0, -17, 10, .8, .2)), (-20, 10), pins=[pin(DAK, "A FROTA", 48.4)], routes=[])
seq(c, ("porta", 52.0, "clemenceau", *A2))
mar(c, "mais9", 54.3, [-2.2, 2.4, 7.0], [.2, 2.0, 5.8], [0, .6, 0], [*navio(0, 1.0, .9, None), *[p for j, (x, z) in enumerate(((-2.9, .2), (2.9, .2), (-1.5, -.8), (1.6, -.8), (-3.0, -1.7), (.1, -1.9), (3.1, -1.7))) for p in navio(x, z, .5, None)]])
c.globo("dias", 56.3, gc((54.2, -25, 4, 1.1, 0), (56.4, -27, 2, .95, .1)), (-20, 10), routes=[rota(54.3, 55.9, DAK, [-34.5, -5.2], cor=RED)], pins=[pin([-27.5, 6.5], "3 DIAS", 54.6, color="#FF8A7A")])
cena(c, "audiencia", 63.4, [-1.7, 1.8, 5.6], [.1, 1.6, 4.4], [0, 1.05, 0], [parede("#5E3A3A"), bloco([11, .1, .12], [0, .55, -1.43], "#C9A24B"), *janela(-2.2, 1.9, -1.42, False, 1.1), *bande(2.4, 1.0, -1.0, "fr", 1.1), *mesa(.9, .1, 2.0, .9, .68), *homem(1.0, -.55, "#22283A", 1.85, 1, .02, "#6A625A", "#1B1D22"), bloco([.05, .09, .1], [1.0, 1.25, -.33], "#F0C6A6"), *homem(-1.1, .2, "#4A5A4E", 1.55, 1, .02, "#B9B4AC", "#E2B84A"), CARTAZ("NÃO", -.1, 1.6, -.2, .9, .4, 150, VM, fromMs=k(61.8))], PT)
c.motion("nome", 68.8, P("FichaFatos", .5, .48, 1.1, itens=[dict(valor="1", texto="Carlos Alves de Souza, embaixador", emMs=c.r(64.8)), dict(valor="2", texto="Ele ainda vai falar demais", emMs=c.r(66.7))], largura=1000))
c.tx = [T(.4, 2.7, "Janeiro de 1963", size=54), T(3.1, 6.1, "Vieram negociar a paz", size=48), T(7.2, 10.1, "Com mais barcos a caminho", size=46), T(10.6, 13.0, "Uma corveta contra três", size=48), T(17.0, 19.0, "Postos de combate!", size=54), T(19.2, 21.5, "Todos aos canhões", size=52), T(23.6, 25.0, "Entendem português", size=50), T(25.6, 28.0, "João Goulart", eyebrow="presidente do Brasil", size=54), T(28.2, 30.7, "Libera seis barcos", size=50), T(31.1, 32.1, "O Nordeste se revolta", size=46), T(32.3, 33.8, "Goulart volta atrás", size=50), T(41.9, 44.5, "Um navio de guerra", size=52), T(44.8, 46.4, "Tartu", size=56, color="secondary"), T(50.9, 51.9, "Um porta-aviões", size=52), T(52.1, 54.1, "e mais dez navios", size=52), T(56.5, 59.6, "Audiência com De Gaulle", size=46), T(59.9, 61.9, "De Gaulle não cede", size=50)]
c.so += [S("carimbo", 15.4), S("impacto", 17.0), S("subida", 18.6), S("toque", 25.6), S("clique", 37.0), S("impacto", 44.8), S("motor", 50.9, durationMs=3000, volume=.4), S("carimbo", 61.8), S("toque", 64.8)]
c.salva()

# 5 ================================================================ trinta minutos
c = Cap(5, 60.8, dict(already=4, alreadyPaid=[1]))
c.globo("ordem", 3.0, gc((-.2, -44, -17, .9, 0), (3.1, -44, -18, .55, .2)), (-45, -15), routes=[rota(.6, 2.4, BSB, RIO)], pins=[pin(BSB, "BRASÍLIA", .3, side="left"), pin(RIO, "RIO", 1.8)])
cena(c, "carnaval", 6.1, [-1.8, 1.8, 5.6], [.2, 1.5, 4.4], [0, .9, 0], [parede("#5A2A5E"), *[bola(.09, [-3.2 + i * .64, 2.35 + .12 * (i % 2), -1.2], co, glow=2) for i, co in enumerate(("#F2C230", "#FF5A50", "#7FE3F2", "#8FE07A", "#F08DB0") * 2)], *[p for j, (x, z, co) in enumerate(((-2.0, -.3, "#F2C230"), (-1.0, .3, "#F08DB0"), (0, -.2, "#4C8FD6"), (1.0, .35, "#3FA35B"), (2.0, -.2, "#FF8A3A"))) for p in anda(homem(x, z, co, 1.5, j), *[(2.9 + t * .4, .06 * (-1) ** (t + j), .14 * ((t + j) % 2), 0) for t in range(9)])], *[bloco([.09, .02, .09], [round(-3 + (i * 1.7) % 6, 2), round(.6 + (i * .53) % 1.7, 2), round(-.6 + (i * .37) % 1.4, 2)], co) for i, co in enumerate(("#F2C230", "#FF5A50", "#7FE3F2", "#F4EEDD") * 6)]], PM, QUENTE)
cena(c, "ferias", 12.4, [1.7, 1.7, 5.4], [.2, 1.4, 4.2], [0, .85, 0], [bloco([12, 5, .1], [0, 2.4, -2.2], "#5FA8C8"), modelo("lp.tree_palm", [-2.2, .02, -.9], 2.4), *cad(-.9, .3, "#C22A24"), *homem(-.9, .35, "#F2C230", 1.35, 0), *fone(.9, .62, .1, 1.1), *mesa(.9, .1, .9, .6, .6), *marujo(2.1, .1, 1.5, .02, 1), CARTAZ("VOLTA!", .9, 1.5, .1, 1.2, .42, 140, VM, fromMs=k(9.2))], bx(8, 4.6, "#D9BE8A"), SOL)
seq(c, ("nossa", 16.1, "camiseta", (.55, .4, 1.05), (.55, .5, 1.35)), ("navios", 18.9, "acre", *A1))
cena(c, "reuniao", 22.8, [-1.7, 1.8, 5.4], [.1, 1.5, 4.2], [0, 1.0, 0], [parede("#3A4450"), *mesa(0, .2, 3.6, 1.1, .68), *almir(-1.5, -.45, 1.6), *almir(0, -.6, 1.65), *almir(1.5, -.45, 1.6), *deitada(-.7, .72, .2), *deitada(.6, .72, .35), bola(.09, [0, 2.45, .1], "#FFD27A", glow=2.5)], PT)
c.motion("oito", 33.7, P("ListaRiscada", .5, .5, 1.05, itens=[dict(texto="3 fora da água", emMs=c.r(24.7), riscaMs=c.r(26.2)), dict(texto="2 indo para conserto", emMs=c.r(27.4), riscaMs=c.r(28.7)), dict(texto="2 com eixo ruim", emMs=c.r(29.6), riscaMs=c.r(30.7)), dict(texto="1 não pode correr", emMs=c.r(31.6), riscaMs=c.r(32.8))], largura=760), fundo="papel")
seq(c, ("barroso", 36.9, "barroso", *A2))
cena(c, "vazio", 38.9, [1.2, 1.4, 4.2], [.2, 1.2, 3.2], [0, .75, 0], [parede("#2E3640"), bloco([3.0, .1, .9], [0, .55, -.2], CINZA2), *[cil(.05, .55, .05, [x, .28, z], CINZA2) for x in (-1.4, 1.4) for z in (-.55, .15)], *[disco(.16, .03, [-1.15 + i * .46, .62, -.1], "#1C2126") for i in range(6)], CARTAZ("BALAS: 0", 0, 1.16, -.9, 1.9, .5, 160, VM)], PM, LAB)
seq(c, ("subm", 41.9, "riachuelo", *A1))
cena(c, "treino", 45.4, [-1.3, 1.5, 4.6], [.1, 1.2, 3.6], [0, .8, 0], [parede("#2E3640"), *torp(0, .85, .1, 1.5), *[bloco([.14, .7, .5], [x, .36, .1], "#7A5A3E") for x in (-.7, .7)], CARTAZ("TREINO", 0, 1.4, -.6, 1.6, .44, 150, AZUL, fromMs=k(43.0))], PM, LAB)
cena(c, "encher", 48.2, [1.6, 1.8, 5.2], [.2, 1.5, 4.2], [0, .8, 0], [parede("#2E3640"), *[p for i in range(9) for p in [dict(q, fromMs=k(45.5 + i * .2)) for q in (deitado(.13, .7, [-1.4 + (i % 3) * 1.1, .2 + (i // 3) * .32, 0], "#9AA3AB"), bola(.13, [-1.05 + (i % 3) * 1.1, .2 + (i // 3) * .32, 0], "#C22A24"))]], *marujo(2.0, .2, 1.5, .02, 1), *marujo(-2.2, .1, 1.5, .02, 0)], PM, LAB)
seq(c, ("quatro", 51.0, "d27", *A1))
c.motion("minutos", 55.1, P("Contador", .5, .48, 1.3, valor=30, rotulo="minutos de combate", durMs=1600))
cena(c, "duelo", 59.4, [-1.5, 1.6, 5.4], [.5, 1.3, 4.0], [.2, .95, 0], [bloco([16, 7, .1], [0, 2.6, -3.0], "#C98A5A"), *deserto(), *homem(-1.6, .1, "#5A3A2E", 1.6, 1), *homem(1.7, .1, "#2E3A4E", 1.6, 1), *[p for x, d in ((-1.35, 1), (1.45, -1)) for p in (bloco([.34, .07, .06], [x, .9, .25], "#3A3F46"), bloco([.07, .16, .06], [x - d * .12, .82, .25], "#7A5A3E"))], CARTAZ("ARMA EMPRESTADA", -.5, 1.75, .2, 2.0, .3, 120, VM, fromMs=k(57.6))], bx(13, 7, AREIA), OCASO)
seq(c, ("era", 60.8, "parana", *zo(.4, .5, 1.1, 1.18)))
c.tx = [T(.4, 2.8, "Mandar a esquadra", size=52), T(4.7, 5.9, "É Carnaval", size=56, color="secondary"), T(6.3, 8.8, "A maioria de férias", size=50), T(13.3, 15.9, "A lagosta é nossa", size=52), T(17.4, 18.7, "Os navios", size=56), T(19.1, 22.5, "A portas fechadas", size=52), T(22.9, 24.6, "Oito navios de escolta", size=48), T(34.0, 36.7, "Barroso: 15 canhões", size=50), T(39.1, 41.7, "Este não sai do lugar", size=48), T(45.6, 47.9, "Nove, às pressas", size=52), T(48.4, 50.8, "Sobram quatro", size=54), T(55.3, 57.2, "Um duelo...", size=52), T(59.5, 60.6, "E era mesmo", size=56)]
c.so += [S("toque", .6), S("impacto", 4.7), S("toque", 9.2), S("carimbo", 26.2), S("carimbo", 28.7), S("carimbo", 30.7), S("carimbo", 32.8), S("impacto", 37.0), S("clique", 43.0), S("clique", 45.6), S("clique", 46.4), S("impacto", 54.0), S("vento", 55.2, durationMs=3500, volume=.4), S("impacto", 59.4)]
c.salva()

# 6 ================================================================ a visita da madrugada
c = Cap(6, 65.9, dict(already=4, alreadyPaid=[1]))
c.motion("hora", 3.5, P("Relogio", .5, .43, .88, de=180, ate=207, durMs=1600))
mar(c, "saem", 6.1, [2.2, 1.6, 6.0], [.4, 1.4, 5.0], [0, .8, 0], [*mov(navio(-1.2, .3, 1.2, "D29"), 3.3, 6.4, .9), *mov(navio(-2.6, -1.4, 1.0, "D30"), 3.3, 6.4, .8), bola(.3, [2.6, 3.0, -2.8], "#F4F0DC", glow=1.2)], NOTURNO)
c.motion("cinco", 10.7, P("Gente", .5, .46, 1.5, total=5, acesos=2, colunas=5, acendeMs=c.r(8.8), durMs=900) if False else P("ListaRiscada", .5, .43, .85, itens=[dict(texto=f"Navio {i + 1}", emMs=c.r(6.3 + i * .3), **({"riscaMs": c.r(8.8 + i * .25)} if i > 1 else {})) for i in range(5)], largura=520), fundo="papel")
cena(c, "telefone", 15.0, [-1.4, 1.6, 4.8], [.1, 1.3, 3.6], [0, .85, 0], [parede("#22283A"), *janela(2.0, 1.8, -1.42), *camav(-1.3, -.3, 1.2), bola(.17, [-1.85, .78, -.3], "#F0C6A6"), *mesa(1.0, .2, .9, .6, .62), *fone(1.0, .65, .2, 1.2), *[bola(.05, [1.0 + d * .5, 1.15 + .1 * abs(d), .2], "#FFD27A", glow=2.5, fromMs=k(11.9)) for d in (-1, 1)], lz(0, 1.0, 1.4, .9, 4, 4)], PT, BREU)
cena(c, "adido", 20.5, [1.6, 1.7, 5.2], [.2, 1.5, 4.0], [0, 1.05, 0], [parede("#3A4450"), *janela(-2.2, 1.9, -1.42), *mesa(-.8, .1, 1.7, .8, .68), *almir(-.9, -.5, 1.65), *homem(1.0, .1, "#1E2A44", 1.7, 1, .02, "#C9A05A", "#C9A24B"), cil(.2, .06, .18, [1.0, 1.42, .1], "#F2F1EC"), CARTAZ("EUA", 1.0, 1.74, .1, .8, .36, 140, "#22408E")], PT, NOITE)
seq(c, ("voltem", 25.7, "costado", *zo(.4, .45, 1.0, 1.2)), ("americanos", 29.2, "tamandare", *A1))
c.motion("emprestimo", 35.5, P("FichaFatos", .5, .48, 1.1, itens=[dict(valor="5", texto="anos de empréstimo", emMs=c.r(29.4)), dict(valor="PROIBIDO", texto="usar contra um aliado", emMs=c.r(32.6))], largura=1000))
seq(c, ("aliada", 37.3, "degaulle", (.6, .165, 1.0), (.62, .165, 1.07)))
cena(c, "aula", 41.4, [-1.7, 1.7, 5.0], [0, 1.5, 3.8], [0, 1.15, 0], [parede("#3A4450"), bloco([2.6, 1.4, .06], [.6, 1.65, -1.36], "#23443A"), bloco([2.75, .08, .1], [.6, .92, -1.33], "#8E6440"), CARTAZ("AULA DE HISTÓRIA", .6, 1.75, -1.3, 2.2, .4, 110, "#23443A"), *almir(-1.0, .1, 1.7), bloco([.9, .03, .03], [-.35, 1.2, .1], "#8E6440", tilt=[dict(atMs=0, value=.45)]), *homem(1.9, .4, "#1E2A44", 1.45, 1, .02, "#C9A05A", "#C9A24B")], PT)
seq(c, ("pearl", 45.6, "pearl", *zo(.55, .55, 1.0, 1.25)), ("pearl2", 49.8, "pearl2", *A2))
c.globo("ameaca", 52.6, gc((49.7, -26, 2, 1.1, 0), (52.7, -30, -2, .8, .2)), (-20, 5), routes=[rota(49.9, 52.0, DAK, [-34.0, -5.0], cor=RED)], pins=[pin(REC, "BRASIL", 50.0, side="left"), pin(DAK, "FROTA FRANCESA", 50.4)])
cena(c, "palavra", 59.2, [1.7, 1.8, 5.2], [.1, 1.5, 3.8], [0, 1.1, 0], [parede("#3A4450"), *mesa(-.8, .1, 1.7, .8, .68), *almir(-.9, -.5, 1.65), *homem(1.0, .1, "#1E2A44", 1.7, 1, .02, "#C9A05A", "#C9A24B"), *folha(.0, .88, .3, .42, .52, 3), CARTAZ("GUERRA À FRANÇA?", .1, 1.72, -.6, 2.3, .4, 120, VM, fromMs=k(55.4))], PT, NOITE)
cena(c, "retira", 60.7, [-.6, 1.5, 4.4], [.2, 1.4, 4.0], [.2, 1.0, 0], [parede("#3A4450"), bloco([1.2, 2.2, .06], [1.6, 1.1, -1.38], "#FFD9A0", glow=.7), bloco([1.4, .1, .1], [1.6, 2.25, -1.34], "#6B4830"), *almir(-1.1, 0, 1.65), *mov(homem(.6, -.2, "#1E2A44", 1.65, 1, .02, "#C9A05A", "#C9A24B"), 59.0, 60.7, .8, 0, -.7)], PT, NOITE)
seq(c, ("ninguem", 63.0, "proa", *A1), ("seguem", 65.9, "parana", (.35, .5, 1.05), (.6, .5, 1.25)))
pay(c, (2, 35.6))
c.tx = [T(.3, 3.2, "Domingo de Carnaval, 3h27", size=46), T(6.3, 8.4, "O plano: cinco navios", size=48), T(8.7, 10.5, "Só dois saem", size=54), T(12.1, 14.7, "Toca o telefone", size=52), T(17.8, 20.3, "Uma audiência. Agora.", size=48), T(21.9, 25.4, "Mandem voltar", size=56, color="secondary"), T(25.9, 29.0, "Os melhores eram americanos", size=44), T(35.6, 37.1, "E a França era aliada", size=48), T(38.0, 41.2, "A resposta: uma aula", size=48), T(43.4, 45.4, "Pearl Harbor, 1941", size=50), T(45.8, 49.5, "O Brasil ajudou os EUA", size=48), T(49.9, 52.3, "Agora é a vez deles", size=48), T(59.3, 60.6, "Pode se retirar", size=54), T(64.4, 65.7, "Não voltaram", size=56)]
c.so += [S("clique", 1.6), S("motor", 3.6, durationMs=2400, volume=.35), S("clique", 8.8), S("clique", 9.05), S("clique", 9.3), S("toque", 11.9), S("toque", 12.6), S("impacto", 24.1), S("carimbo", 32.6), S("impacto", 35.6), S("impacto", 41.6), S("impacto", 55.4), S("clique", 59.2), S("impacto", 64.4)]
c.salva()

# 7 ================================================================ o encontro no nevoeiro
c = Cap(7, 66.1, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("procura", 3.0, "p15", (.66, .72, 1.25), (.6, .62, 1.05)))
c.motion("radar1", 6.1, P("Radar", .5, .48, 1.15, alvos=[dict(ang=40, dist=.62, rotulo="?", aPartirMs=c.r(4.4))]))
c.globo("noronha", 8.0, gc((6.0, -32, -3, .8, 0), (8.1, -32.4, -3.6, .5, .2)), (-30, 0), pins=[pin(NOR, "FERNANDO DE NORONHA", 6.3), pin(REC, "RECIFE", 6.6, side="left")])
seq(c, ("b17", 14.0, "b17", (.5, .5, 1.0), (.55, .55, 1.25)))
seq(c, ("trackers", 17.2, "tracker", *A1))
mar(c, "rasante", 23.4, [-2.2, 1.6, 6.0], [.2, 1.3, 4.8], [.3, .9, 0], [*navio(1.4, -1.0, 1.1, None, -1), *mov(aviao(-2.4, .75, .6, .75), 17.0, 23.6, 1.7), *mov(aviao(-3.4, 1.2, -.4, .65), 17.0, 23.6, 1.7)], BREU)
mar(c, "acendem", 25.5, [1.6, 1.7, 5.4], [.6, 1.5, 4.6], [.3, 1.1, 0], [*navio(.6, -.9, 1.25, "D636", -1), *mov(aviao(-1.4, 1.95, .5, .8, luz_=23.45), 23.3, 25.6, 1.6, .15), *mov(aviao(.6, 2.35, -.4, .7, luz_=23.7), 23.3, 25.6, 1.4, .15)], NOTURNO)
seq(c, ("conves", 28.7, "tartuar", *zo(.4, .55, 1.05, 1.35)))
mar(c, "neblina", 32.6, [1.6, 1.5, 6.0], [.3, 1.3, 5.2], [0, .8, 0], [*navio(-.4, .1, 1.2, "D29"), *nuvem(-2.4, .9, 1.0, 1.0), *nuvem(2.5, 1.2, .8, .9), *nuvem(1.0, 1.9, -1.2, 1.2), *nuvem(-1.6, 2.2, -1.4, 1.1)], NEVOA)
seq(c, ("instr", 34.8, "ponte", *zo(.5, .45, 1.0, 1.15)))
c.motion("radar2", 36.5, P("Radar", .5, .48, 1.15, alvos=[dict(ang=70, dist=.7, aPartirMs=c.r(35.0))]))
seq(c, ("observa", 40.1, "marujos", *zo(.5, .4, 1.0, 1.2)))
mar(c, "sai", 45.3, [-1.9, 1.7, 6.4], [.1, 1.4, 5.0], [0, .8, 0], [*mov(navio(.2, -1.1, 1.3, "D636", -1), 40.2, 42.6, -.7, 0, .8), *[p for j, (x, z) in enumerate(((-2.8, .5), (2.7, .3), (-1.7, 1.5), (1.4, 1.5), (3.4, -.9), (-3.4, -.8))) for p in [dict(q, fromMs=k(41.9 + j * .15)) for q in pesq(x, z, .7, ("#2F6FA8", "#C22A24", "#3F7A4A")[j % 3])]], *nuvem(-2.6, 1.7, -1.6, 1.1), *nuvem(2.6, 1.9, -1.7, 1.1), *[dict(q, untilMs=k(41.8)) for q in nuvem(.3, .9, .7, 1.2)]], NEVOA)
seq(c, ("iguala", 47.8, "tartu", *A1), ("igualb", 50.5, "parana", *A2))
c.globo("bastava", 54.6, gc((50.4, -24, 4, 1.1, 0), (54.7, -29, -1, .75, .2)), (-20, 0), routes=[rota(51.7, 54.2, DAK, [-32.0, -3.5], cor=RED)], pins=[pin(DAK, "A FROTA", 50.8), pin([-31.5, -4.5], "TARTU", 51.0)])
seq(c, ("ninguem", 58.7, "encontro", *A2), ("turnos", 61.2, "proa", *zo(.35, .5, 1.05, 1.2)))
mar(c, "segredo", 66.1, [1.8, 1.8, 6.0], [.2, 1.5, 4.8], [0, .8, 0], [*navio(-.3, -.2, 1.25, "D17"), *[bola(r, [-.75 + dx, y, -.2], "#4A4E54") for dx, y, r in ((0, 1.5, .22), (-.25, 1.85, .3), (-.6, 2.25, .38))], *giro(63.2, 66.0, .9, 1.6, .5), CARTAZ("ENGUIÇO", 1.5, 1.4, .2, 1.4, .4, 140, VM, fromMs=k(64.4))], DIA)
c.tx = [T(.8, 2.8, "A FAB procura o Tartu", size=48), T(8.2, 11.2, "Um B-17 tira a foto", size=50), T(12.8, 13.8, "É ele", size=56, color="secondary"), T(17.4, 20.1, "Sem luz. Sem rádio.", size=50), T(20.4, 23.0, "A 30 metros da água", size=50), T(26.6, 28.4, "Correria no convés", size=50), T(28.9, 32.3, "28 de fevereiro", size=54), T(32.6, 34.7, "No radar do Paraná", size=48), T(35.0, 36.3, "Um ponto", size=54), T(38.4, 39.9, "13 quilômetros", size=52), T(41.3, 45.0, "Tartu e seis barcos", size=50), T(45.5, 47.6, "Tartu, da França", size=50), T(47.9, 50.3, "Paraná, do Brasil", size=50), T(54.7, 56.2, "Ninguém atira", size=56), T(61.4, 64.2, "Um segredo", size=52)]
c.so += [S("motor", .3, durationMs=2500, volume=.35), S("toque", 4.5), S("impacto", 12.8), S("vento", 17.3, durationMs=5500, volume=.4), S("impacto", 23.4), S("toque", 35.0), S("impacto", 41.3), S("subida", 50.6), S("impacto", 64.4)]
c.salva()

# 8 ================================================================ quem piscou primeiro
c = Cap(8, 81.8, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("reforcos", 2.7, "fila", *A1))
c.globo("cabofrio", 5.1, gc((2.6, -42, -23, .8, 0), (5.2, -42, -22.8, .4, .2)), (-42, -20), routes=[rota(2.8, 4.4, [-43.1, -23.1], [-41.8, -23.2])], pins=[pin(CFR, "CABO FRIO", 3.4)])
mar(c, "reboque", 9.6, [-1.9, 1.7, 6.0], [.2, 1.4, 5.0], [0, .7, 0], [*mov(navio(-1.4, .1, 1.05, None), 5.0, 9.7, .5), *mov([*pesq(2.0, .1, .9, "#8E2A2A"), bloco([1.4, .025, .025], [.75, .5, .1], "#C9B28A")], 5.0, 9.7, .5), bloco([1.0, .05, .4], [0, -2, 0], CINZA)], NOTURNO)
seq(c, ("barroso", 14.7, "barroso", *zo(.5, .5, 1.0, 1.2)))
seq(c, ("impressao", 20.3, "tamandare", *A2))
seq(c, ("vai", 24.8, "tartu2", (.55, .5, 1.25), (.5, .5, 1.0)), ("goffeny", 30.3, "goffeny", *A1))
mar(c, "torpedo", 39.4, [1.8, 1.9, 6.0], [.2, 1.6, 4.8], [0, .9, 0], [bloco([3.6, .9, 1.6], [-2.6, .45, .2], "#6E655A"), bloco([.1, 2.6, .1], [-1.2, 1.9, -.4], "#C9A24B"), bloco([2.0, .1, .1], [-.3, 3.1, -.4], "#C9A24B"), *navio(2.2, -1.2, .95, None, -1), *[bloco([.02, .9, .02], [.5, 2.6, -.4], "#D9D4C6", untilMs=k(37.6))], *anda(torp(.5, 2.05, -.35, .85), (30.3, 0, 0, 0), (37.4, 0, 0, 0), (37.9, 0, -1.9, .3), (39.4, 0, -2.4, .3)), *[bola(.14, [.5 + dx, h, .1], "#DDEEF4", fromMs=k(37.9), untilMs=k(38.8)) for dx, h in ((-.4, .5), (0, .8), (.4, .5), (-.2, .3), (.2, .3))], *[p for i in range(6) for p in homem(-4.0 + i * .5, .5 + .25 * (i % 2), ("#C22A24", "#F2C230", "#4C8FD6", "#F2EFE8")[i % 4], 1.0, i, .9)]], NOTURNO)
seq(c, ("pescadores", 43.9, "franceses", (.4, .1, 1.05), (.6, .1, 1.1)))
c.motion("conta", 46.9, P("Balanca", .5, .47, 1.05, esquerda=txt("CANHÃO", 40, "#E9EEF1"), direita=txt("CONTA", 44, "#FFB35C"), pesos=[dict(atMs=0, peso=0), dict(atMs=c.r(45.4), peso=0), dict(atMs=c.r(45.9), peso=.9)]))
seq(c, ("vigiados", 49.5, "encontro", *A1))
c.motion("semanas", 53.2, P("GraficoPapel", .5, .5, 1, ate=-100, durMs=3200) if False else P("Ampulheta", .5, .48, 1.2, durMs=4200))
c.motion("dez", 55.6, P("CartaoData", .5, .48, 1.2, semana="Dom", dia="10", mes="Mar"), fundo="papel")
c.globo("somem", 58.6, gc((55.5, -30, 0, .8, 0), (58.7, -24, 8, 1.2, .1)), (-20, 0), routes=[rota(55.8, 58.2, [-33.5, -4.5], DAK)], pins=[pin(DAK, "DACAR", 56.4)])
seq(c, ("frota", 61.1, "clemenceau", *zo(.55, .45, 1.0, 1.15)))
mar(c, "adeus", 66.7, [-1.6, 1.7, 5.8], [.2, 1.4, 4.8], [0, .9, 0], [*navio(-1.0, .2, 1.25, "D29"), *mov([*pesq(1.9, -.9, .8, "#2F6FA8"), *pesq(3.0, -1.6, .7, "#C22A24")], 61.0, 66.8, .7, 0, -.5), *[bola(.1, [-.4, 1.85, .4], "#FFF3CE", glow=4, fromMs=k(a), untilMs=k(a + .22)) for a in (62.6, 63.1, 63.5, 64.1, 64.6)], CARTAZ("BOA VIAGEM", 1.2, 1.7, .1, 2.0, .42, 130, AZUL, fromMs=k(63.8))], dict(OCASO, background="#1A1018"))
seq(c, ("nenhum", 69.0, "costado", *A1), ("contrato", 72.1, "limpeza", *zo(.5, .4, 1.0, 1.15)))
c.globo("duzentas", 79.0, gc((72.0, -42, -12, 1.3, 0), (79.1, -38, -12, .95, .1)), (-40, -10), routes=[rota(75.8, 78.6, [-47.0, 5.5], [-37.5, .8], [-31.5, -5.5], [-33.0, -13.0], [-35.5, -20.0], [-40.0, -26.0], [-48.0, -33.0], cor=CY)], pins=[pin([-34.0, -12.5], "200 MILHAS", 76.4, color="#7FE3F2")])
seq(c, ("nossa", 81.8, "dupla", (.5, .12, 1.0), (.5, .12, 1.05)))
pay(c, (3, 45.6))
c.tx = [T(2.9, 4.9, "Leme quebrado", size=52), T(7.0, 9.3, "Este apagou no mar", size=50), T(9.8, 12.7, "Barroso: quase uma semana", size=46), T(12.9, 14.5, "Esgoto entupido", size=52), T(16.4, 20.0, "De longe: uma esquadra", size=48), T(20.5, 24.5, "2 de março: o Tartu sai", size=48), T(24.9, 27.5, "Fica um mais fraco", size=50), T(32.6, 35.2, "Recife: torpedos a bordo", size=48), T(37.5, 39.2, "Um cai na água", size=52), T(45.5, 46.8, "Foi a conta", size=56, color="secondary"), T(49.7, 53.0, "Semanas sem pescar", size=50), T(58.8, 61.0, "A frota nunca veio", size=50), T(65.4, 68.8, "Nenhum morto", size=54), T(69.2, 71.9, "A pesca virou contrato", size=48), T(73.0, 75.9, "1970", size=56), T(76.2, 78.8, "Mar de 200 milhas", size=52), T(80.0, 81.5, "A lagosta é nossa", size=50)]
c.so += [S("clique", 3.4), S("motor", 5.1, durationMs=1800, volume=.35), S("impacto", 7.0), S("toque", 16.4), S("impacto", 23.2), S("impacto", 37.9), S("impacto", 45.6), S("clique", 54.6), S("toque", 62.6), S("toque", 63.5), S("toque", 64.6), S("subida", 74.0), S("impacto", 76.4)]
c.salva()

# 9 ================================================================ quem disse a frase
c = Cap(9, 61.0, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("ofensa", 4.2, "degaulle", (.6, .165, 1.0), (.62, .165, 1.07)))
c.motion("dizem", 9.2, P("Baloes", .5, .5, 1.2, itens=[dict(texto="O Brasil não é um país sério", lado="e", emMs=c.r(5.4)), dict(texto="Foi o De Gaulle!", lado="d", emMs=c.r(6.6))], largura=760, corpo=50), fundo="papel")
c.motion("ano", 10.9, P("Rolagem", .5, .48, 1.4, valores=["1963", "1979"], em=[0, 700]))
cena(c, "livro", 14.3, [-1.5, 1.7, 4.8], [.1, 1.4, 3.6], [0, 1.0, 0], [parede("#4A3A30"), *[bloco([.16, .62, .4], [-3.0 + i * .2, 2.05, -1.25], co) for i, co in enumerate(("#8E2A32", "#2F4A3E", "#26324E", "#C9A24B") * 4)], bloco([3.6, .06, .5], [-1.5, 1.7, -1.25], "#6B4830"), *mesa(.2, .2, 2.4, .9, .68), *homem(.2, -.5, "#4A5A4E", 1.6, 1, .02, "#C9C4BC", "#8E2A32"), *[bloco([.5, .03, .62], [.0 + d * .26, .74, .3], "#F1EBD8", tilt=[dict(atMs=0, value=d * .08)]) for d in (-1, 1)]], PT)
cena(c, "autor", 17.9, [1.4, 1.6, 4.0], [.3, 1.4, 3.0], [.1, 1.15, 0], [parede("#4A3A30"), *mesa(.2, .2, 2.4, .9, .68), *homem(.2, -.5, "#4A5A4E", 1.75, 1, .02, "#C9C4BC", "#8E2A32"), CARTAZ("FUI EU", 1.0, 1.45, -.4, 1.2, .42, 150, VM, fromMs=k(14.5))], PT)
cena(c, "ficha", 19.8, [-.9, 1.5, 3.4], [.1, 1.4, 2.8], [.1, 1.15, 0], [parede("#26324E"), *bande(1.3, 1.15, -.8, "br", 1.3), *homem(-.1, 0, "#4A5A4E", 1.75, 1, .02, "#C9C4BC", "#8E2A32")], PT)
cena(c, "conversa", 24.1, [-1.7, 1.7, 5.2], [.1, 1.4, 4.0], [0, 1.0, 0], [parede("#5A4A3A"), *janela(0, 1.9, -1.42, False, 1.2), *mesa(0, .2, 1.3, .8, .62), *homem(-1.1, .1, "#4A5A4E", 1.6, 1, .02, "#8E867C", "#8E2A32"), *homem(1.1, .1, "#C9B28A", 1.6, 0, .02, "#2A1C14"), *[p for x in (-.3, .3) for p in (cil(.07, .09, .06, [x, .7, .25], "#F2EFE8"),)], bloco([.24, .02, .32], [.72, 1.0, .35], "#F4EEDD")], PT)
c.motion("edgar", 26.9, P("Baloes", .5, .5, 1.2, itens=[dict(texto="Edgar, o Brasil não é um país sério", lado="d", emMs=c.r(24.3))], largura=760, corpo=50), fundo="papel")
c.globo("viaja", 31.0, gc((26.8, 0, 38, 1.3, 0), (31.1, -32, 6, 1.4, .1)), (-10, 10), routes=[rota(27.0, 30.2, PAR, RIO)], pins=[pin(PAR, "PARIS", 27.0), pin(RIO, "BRASIL", 29.6)])
c.motion("ano97", 32.7, P("Rolagem", .5, .48, 1.4, valores=["1979", "1997"], em=[0, 600]))
cena(c, "chirac", 39.1, [1.7, 1.7, 5.2], [.1, 1.45, 3.8], [0, 1.1, 0], [parede("#26324E"), *bande(-1.7, 1.2, -.9, "fr", 1.4), *bande(1.7, 1.2, -.9, "br", 1.4), bloco([1.2, 1.0, .6], [0, .52, .2], "#5B3B26"), bloco([1.35, .06, .7], [0, 1.03, .2], "#8E6440"), *homem(0, -.35, "#22283A", 1.95, 1, .02, "#5A4A3A", "#C22A24"), *[p for x in (-.48, .48) for p in (cil(.015, .3, .015, [x, 1.2, .3], CINZA2), bola(.05, [x, 1.37, .3], PRETO))], CARTAZ("JAMAIS DISSE ISSO", 0, 1.9, -.9, 2.4, .4, 120, AZUL, fromMs=k(36.9))], PT)
seq(c, ("insulto", 42.3, "degaulle", (.6, .165, 1.0), (.62, .165, 1.07)))
cena(c, "brasileiro", 44.3, [-1.2, 1.6, 4.0], [-.1, 1.5, 3.2], [0, 1.15, 0], [parede("#4A3A30"), *homem(0, 0, "#4A5A4E", 1.8, 1, .02, "#C9C4BC", "#8E2A32"), *bande(1.5, 1.1, -.8, "br", 1.3)], PT)
seq(c, ("carnaval", 47.2, "camiseta", *zo(.55, .42, 1.0, 1.15)), ("municao", 49.5, "proa", *A1), ("emprestado", 51.2, "parana", *A2), ("treino", 52.9, "riachuelo", *A1))
mar(c, "nevoeiro", 57.4, [2.0, 1.7, 6.4], [.4, 1.4, 5.2], [0, .8, 0], [*navio(-1.9, .5, 1.1, "D29"), *navio(2.0, -1.3, 1.1, "D636", -1), *nuvem(.2, 1.9, -1.6, 1.2), *nuvem(-2.8, 1.8, -1.7, 1.0)], NEVOA)
mar(c, "fim", 61.0, [-1.2, 1.4, 5.0], [.6, 1.2, 4.2], [0, .75, 0], [*lag(-.2, .02, .4, 1.7), *navio(1.6, -1.6, .8, None)], OCASO)
c.tx = [T(3.0, 4.1, "A frase", size=56), T(11.0, 13.3, "Um livro de memórias", size=50), T(14.5, 17.6, "A frase era dele", size=54, color="secondary"), T(18.0, 19.7, "Alves de Souza", eyebrow="embaixador em Paris", size=52), T(20.0, 22.4, "Conversa com um jornalista", size=46), T(28.0, 30.8, "Ganhou outro dono", size=50), T(33.8, 36.6, "Jacques Chirac", eyebrow="presidente da França", size=54), T(39.3, 42.1, "O insulto mais famoso", size=50), T(42.4, 44.2, "é brasileiro", size=56, color="secondary")]
c.so += [S("toque", 5.4), S("toque", 6.6), S("clique", 11.6), S("impacto", 14.4), S("toque", 24.3), S("clique", 33.3), S("impacto", 36.9), S("impacto", 42.4), S("vento", 53.0, durationMs=4500, volume=.4)]
c.salva()
