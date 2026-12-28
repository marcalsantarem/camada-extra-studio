#!/usr/bin/env python3
"""Monta os storyboards de pompeia-c01..c10 (python3 episodes/pompeia/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
POM, VES, MIS, NAP, ROM = [14.49, 40.75], [14.43, 40.82], [14.08, 40.78], [14.25, 40.85], [12.5, 41.9]
PISO, PEDR, MURO = "#9A7A5A", "#8E8272", "#C98A4A"
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.48, e=1.15, **z): return P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def seq(c, *itens):
    """fotos em sequência: (id, fim, imagem, de, até)"""
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
CEU = dict(POMPA, background="#4E86B4", ambient=1.0)
B = bx(6.8, 4.2, PISO)
def vesuvio(z=-1.9, x=0, e=1.0, lava=False): return vulcao(x, z, e, lava)

# 1 ================================================================ gancho
c = Cap(1, 36.6, dict(lightAt=[22400, 25200, 28400, 32100]))
c.maq("pote", 3.1, [-.6, 2.7, 4.3], [-.2, 2.35, 3.0], [-.15, 1.0, 0], [*balcao(0, -.1, 1.25), cil(.19, .06, .19, [-.4, 1.33, -.08], "#5A3420"), *osso(-.4, 1.47, -.05, .55), modelo("lp.barrel", [-2.4, .02, -1.0], .9), *anfora(2.2, -.5, 1.6)], B, SALA, **R, **F31)
seq(c, ("balcao", 6.6, "snack15", (.35, .5, 1.05), (.6, .5, 1.3)), ("cidade", 8.2, "aer", (.5, .6, 1.0), (.5, .5, 1.2)))
c.maq("manha", 13.6, [-2.2, 1.7, 6.0], [1.0, 1.5, 5.0], [0, .85, -.2], [*rua(), *vesuvio(-3.3, 1.5, 1.5), *balcao(-1.9, -.7, .7), *civil(-1.9, .1, "#C9553C", 1.5, 3), *civil(.5, .5, "#4C7FB0", 1.6, 1), *civil(1.5, .5, "#5E8E5A", 1.6, 2), CARTAZ("!!", 1.0, 1.75, .5, .5, .36, 150, fromMs=k(11.9)), *cao(-.7, 1.1, 1.1), *anfora(2.6, -.6, 1.3)], bx(7.4, 4.4, PISO), CEU, **R, **F31)
c.maq("noite", 17.8, [1.6, 1.9, 6.2], [-.4, 1.7, 5.2], [0, 1.2, -.4], [*vesuvio(-1.9, 0, 1.15, True), *coluna_cinza(0, -1.9, 2.1, 13.6, 22, e=1.2), *bolas_caindo(13.6, 18.0, 30), *rua(z=-.7, h=(.9, 1.1, .8, 1.05, .85), portas=False), *camadas([(14.4, .1), (15.4, .2), (16.4, .32)], 6.6, 2.4, 0, -.1)], bx(7.4, 4.4, "#4A3E38"), FOGO, **R, **F31)
seq(c, ("cinza", 20.0, "fug", (.5, .32, 1.0), (.5, .4, 1.15)), ("esconder", 22.4, "padaria5", *A2), ("q_almoco", 25.2, "snack11", (.6, .7, 1.05), (.35, .7, 1.4)))
seq(c, ("q_fugir", 28.4, "casts9", (.75, .5, 1.05), (.92, .52, 1.6)))
c.motion("q_carvao", 32.1, FI(c, "carvao1", 640, 440, "Escrito a carvão numa parede", x=.5, e=1.05, y=.46))
seq(c, ("promessa", 36.6, "casts6", (.55, .5, 1.0), (.62, .5, 1.3)))
c.tx = [T(3.5, 6.3, "Quase 2.000 anos", size=54), T(6.9, 8.0, "Pompeia", size=56), T(8.6, 11.4, "Um dia comum", size=52), T(14.0, 16.8, "Um dia depois", size=54, color="secondary"), T(20.3, 22.2, "Até o que escondiam", size=50), T(22.8, 25.0, "O que tinha hoje?", size=52), T(25.5, 28.2, "Por que ficaram?", size=54), T(33.0, 36.2, "Nunca foi uma família", size=50, color="secondary")]
c.so += [S("impacto", .2, volume=.7), S("toque", 6.7), S("toque", 11.9), S("impacto", 13.7), S("vento", 14.0, durationMs=3600), S("toque", 22.5), S("toque", 25.2), S("toque", 28.5), S("impacto", 32.2)]
c.salva()

# 2 ================================================================ cidade em obras
c = Cap(2, 44.4, dict(already=4))
c.globo("italia", 4.0, gc((0, 13, 42.5, 1.2, 0), (1.6, 14.3, 41.0, .42, 0), (4.2, 14.4, 40.85, .27, 0)), (10, 30), pins=[pin(POM, "Pompeia", 1.0, size=30), pin(ROM, "Roma", .5)])
seq(c, ("teatro", 5.0, "teat", *A1), ("arena", 6.4, "briga", (.5, .3, 1.0), (.5, .3, 1.3)), ("padarias", 8.7, "pist", *A3))
c.maq("obra", 11.9, [-1.8, 1.8, 5.6], [.3, 1.5, 4.6], [0, .85, 0], [parede("#B8623C"), bloco([3.0, 1.6, .06], [-.6, 1.3, -1.42], "#E2C79A"), *telhas(-1.9, .4, 8), *telhas(-1.3, .5, 5), *monte(.3, .5, .42), *civil(1.0, .2, "#8A6A4A", 1.7, 2), *civil(-.5, -.4, "#6E7E5A", 1.7, 1), *[bloco([.05, 2.2, .05], [x, 1.1, -.9], "#7A5236") for x in (1.4, 2.6)], bloco([1.4, .06, .5], [2.0, 1.35, -.9], "#8F6343"), *civil(2.0, -.9, "#4C7FB0", 1.2, 3, 1.38), CARTAZ("EM OBRAS", -.6, 1.72, -1.36, 1.6, .42, 160)], B, POMPA, **R, **F31)
c.motion("relevo", 16.8, dict(FI(c, "aval", 860, 420, "Terremoto do ano 62 (relevo da época)", x=.5, e=1.0, y=.46)))
seq(c, ("reforma", 20.3, "obra12", (.5, .6, 1.0), (.5, .55, 1.25)), ("pedreiros", 24.5, "obra8", (.4, .5, 1.02), (.6, .6, 1.4)), ("telhas", 27.0, "obra9", (.4, .35, 1.1), (.5, .75, 1.3)))
c.maq("ferramentas", 29.1, [-1.2, 1.7, 4.0], [.2, 1.5, 3.2], [0, .3, 0], [bloco([5.0, .04, 3.0], [0, .04, 0], "#8E8272"), *monte(-1.3, -.5, .5), *monte(1.6, -.7, .45), cil(.03, 1.3, .03, [-.1, .14, .3], "#8F6343", tilt=[dict(atMs=0, value=P2)]), bloco([.26, .05, .3], [.55, .14, .3], "#5A6270"), cil(.09, .22, .0, [-.9, .2, .7], "#6A6E78"), cil(.012, .7, .012, [-.9, .6, .7], "#E6DCC4"), *telhas(1.2, .5, 4)], bx(5.6, 3.6, PISO), POMPA, **R, **F31)
c.motion("conta", 33.3, FI(c, "obra5", 420, 560, "Contas a carvão na parede", x=.35, e=1.0, y=.47, zoom=1.0), FI(c, "obra4", 380, 520, None, x=.72, e=.95, y=.48))
c.maq("multa", 38.6, [1.7, 1.7, 5.4], [-.3, 1.5, 4.5], [0, .95, 0], [parede("#E2C79A"), *telhas(-2.2, .2, 6), *monte(2.4, -.2, .42), host("padrao", [-1.75, .02, .1], (0, "parado"), (36.1, "apontando"), scale=1.05, lit=.5), *civil(1.0, .1, "#8A6A4A", 1.8, 2), CARTAZ("PRONTO EM 2 SEMANAS", .55, 1.92, -1.38, 3.2, .44, 150, "#2E7E8E"), CARTAZ("ATRASO: 1.900 ANOS", .55, 1.42, -1.36, 3.0, .42, 150, fromMs=k(35.0))], B, POMPA, **R, **F31)
seq(c, ("esquina", 44.4, "rua", (.5, .55, 1.0), (.42, .5, 1.45)))
c.tx = [T(6.6, 8.6, "Mais de 30 padarias", size=50), T(17.2, 20.0, "Casa em reforma", size=52), T(20.8, 24.0, "Do jeito que ficou", size=50), T(24.8, 26.0, "Telhas", size=54), T(40.7, 42.6, "Siga o cheiro", size=54)]
c.so += [S("toque", 1.0), S("toque", 8.8), S("impacto", 13.6), S("motor", 13.6, durationMs=2400, volume=.6), S("clique", 24.5), S("clique", 26.2), S("clique", 27.0), S("toque", 30.3), S("carimbo", 35.0), S("vento", 42.0, durationMs=2200, volume=.6)]
c.salva()

# 3 ================================================================ o balcão (paga 1)
c = Cap(3, 71.8, dict(already=4))
seq(c, ("cem", 3.1, "veto", *A1))
c.maq("avo", 9.6, [-2.0, 1.8, 5.6], [.4, 1.5, 4.4], [0, .8, 0], [parede("#B8623C"), *balcao(-.2, .1, 1.05), *civil(-.7, -.9, "#C9553C", 1.9, 3), *civil(1.9, .5, "#4C7FB0", 1.7, 1), *cao(2.2, 1.2, .9), *anfora(-2.4, -.7, 1.7), *anfora(-2.0, -.9, 1.5), CARTAZ("LANCHONETE", .9, 1.72, -1.38, 2.2, .46, 170, "#2E7E8E", fromMs=k(7.6))], B, POMPA, **R, **F31)
seq(c, ("rua", 11.0, "abb", *A3))
c.maq("aperto", 14.0, [1.5, 1.7, 5.0], [-.2, 1.5, 4.0], [0, .85, 0], [parede("#8E7A66", 4.4), bloco([.1, 2.2, 2.4], [-2.0, 1.1, -.3], "#7E6A58"), bloco([.1, 2.2, 2.4], [2.0, 1.1, -.3], "#7E6A58"), *cama(-1.0, -.7, .8), *cama(1.0, -.7, .8), *civil(-.5, .4, "#C9A24B", 1.5, 0), *civil(.3, .5, "#8A5A9E", 1.5, 3), *civil(1.0, .4, "#5E8E5A", 1.4, 1), CARTAZ("COZINHA: NÃO TEM", 0, 1.68, -1.38, 2.6, .4, 150)], bx(4.8, 3.6, PISO), SALA, **R, **F31)
seq(c, ("inteiro", 17.1, "snack3", *A1), ("patos", 21.5, "snack8", (.4, .5, 1.05), (.08, .55, 1.8)), ("osso", 25.4, "snack20", *A4), ("lab", 27.9, "snack13", *A2))
IT = [("Porco", 27.9), ("Cabra", 29.1), ("Peixe", 30.3), ("Caracol", 31.5)]
c.motion("lista", 33.0, P("Fluxo", .5, .47, 1.12, nos=[dict(id="e", texto="ENSOPADO", x=550, y=440, emMs=0), *[dict(id=t, texto=t.upper(), x=130 + i * 280, y=130, emMs=c.r(a)) for i, (t, a) in enumerate(IT)]], ligacoes=[[t, "e"] for t, _ in IT]))
BIC = [bola(.1, [.0, 0, 0], "#E8A08A")]
c.maq("panela", 36.5, [-1.0, 2.2, 3.6], [.3, 1.8, 2.8], [0, .8, 0], [parede("#5A3A2A"), *pote(0, 0, 1.1), *[bola(.09, [-.2 + i * .14, 1.02, .05 * (-1) ** i], ("#E8A08A", "#D9C9A8", "#9AB4C4", "#8A5A34")[i % 4]) for i in range(4)], *civil(-1.6, -.5, "#C9553C", 1.9, 3), host("explorador", [1.6, .02, -.3], (0, "em_panico"), scale=1.05, lit=.5, flip=True)], bx(5.6, 4, PISO), SALA, **R, **F31)
seq(c, ("vinho", 41.2, "snack7", (.4, .5, 1.0), (.55, .45, 1.35)))
seq(c, ("resposta", 47.4, "bar", (.5, .3, 1.0), (.5, .7, 1.3)))
seq(c, ("bravo", 52.1, "cave", *A1), ("deverdade", 56.4, "snack14", (.4, .55, 1.0), (.35, .6, 1.35)))
c.maq("caozinho", 59.6, [-1.3, 1.3, 4.4], [.2, 1.0, 3.4], [0, .55, 0], [parede("#B8623C"), host("jornalista", [1.3, .02, -.1], (0, "apontando"), scale=1.0, lit=.5, flip=True), *cao(-.2, .5, 1.1), bloco([.05, .42, .04], [-.75, .24, .5], "#F2C230"), *[bloco([.14, .02, .05], [-.72, .05 + i * .1, .51], "#26332E") for i in range(5)], CARTAZ("20 cm", -.95, .72, .5, .7, .34, 150, "#2E7E8E")], bx(5.6, 4, PISO), POMPA, **R, **F31)
seq(c, ("ficou", 66.3, "lara18", (.35, .5, 1.02), (.6, .5, 1.3)), ("pao", 71.8, "elle10", (.35, .5, 1.05), (.6, .5, 1.35)))
c.tx = [T(.4, 2.9, "Quase 100 na cidade", size=50), T(14.4, 16.9, "Achado em 2020", size=54), T(18.0, 21.2, "O cardápio, pintado", size=50), T(22.1, 25.0, "Tinha pato mesmo", size=52), T(37.0, 40.9, "Fava no vinho", size=54), T(41.6, 43.3, "Pergunta 1", size=54, color="secondary"), T(43.8, 47.0, "Ensopado com caracol", size=50), T(47.8, 51.8, "Cuidado com o cão", size=52), T(60.0, 63.9, "Alguém ficou", size=54), T(66.7, 69.0, "Quem fez o pão?", size=52, color="secondary")]
c.so += [S("toque", 7.6), S("clique", 27.9), S("clique", 29.1), S("clique", 30.3), S("clique", 31.5), S("impacto", 43.5), S("toque", 53.6), S("toque", 57.2), S("impacto", 64.5, volume=.6), S("subida", 69.0, durationMs=2400, volume=.6)]
pay(c, (1, 44.8)); c.salva()

# 4 ================================================================ a padaria-prisão
c = Cap(4, 53.3, dict(already=4, alreadyPaid=[1]))
seq(c, ("cima", 5.0, "padaria2", *A2))
c.maq("saida", 8.2, [-1.6, 2.6, 5.4], [.2, 2.3, 4.6], [0, .6, 0], [bloco([5.4, 1.4, .1], [0, .7, -1.5], "#8E7A66"), bloco([.1, 1.4, 3.0], [-2.7, .7, 0], "#8E7A66"), bloco([.1, 1.4, 3.0], [2.7, .7, 0], "#E2A32E"), *moinho(-1.2, .2, .8), *moinho(.3, -.5, .8), bloco([.06, 1.0, .6], [2.64, .5, .3], "#2A1C16"), CARTAZ("CASA DO DONO", 1.65, 1.02, -1.38, 1.7, .4, 150, "#2E7E8E"), *civil(1.4, .5, "#8A7A6A", 1.3, 2)], bx(5.8, 3.4, "#4A4238"), dict(SALA, ambient=.7), **R, **F31)
c.maq("grade", 12.2, [-.9, 1.1, 4.4], [.15, 1.3, 3.4], [0, 1.35, 0], [parede("#5E5248", 5.4, 2.9, -.8), bloco([1.0, .7, .06], [0, 1.95, -.74], "#C9DCE8", glow=1.2), *[cil(.03, .74, .03, [-.4 + i * .16, 1.95, -.66], "#1C1E22") for i in range(6)], *[bloco([1.0, .04, .04], [0, 1.78 + i * .32, -.66], "#1C1E22") for i in range(2)], *civil(-.7, .3, "#8A7A6A", 1.5, 2), *civil(.6, .2, "#7A6A5E", 1.5, 0), lz(0, 0, 2.2, .3, 7, 4, "#CFE4F4")], bx(5.6, 3.2, "#3A342E"), dict(FRIO, ambient=.5), **R, **F31)
seq(c, ("prisao", 15.1, "padaria3", *A3))
def dupla(cor): return lambda x, z: civil(x, z, cor, 1.35, 2)
c.maq("circulos", 23.4, [-2.2, 2.9, 5.4], [.6, 2.3, 4.6], [0, .55, 0], [bloco([5.4, 2.0, .1], [0, 1.0, -1.7], "#6E5E50"), *moinho(0, 0, 1.0), bloco([.1, .1, .1], [0, .62, 0], "#7A5236"), *roda_andar(lambda x, z: burro(x, z, 1.1), 15.1, 23.4, 0, 0, 1.55, 8.0, 0), *roda_andar(dupla("#9A8A74"), 15.1, 23.4, 0, 0, 1.55, 8.0, math.pi), *[bloco([.18, .02, .12], [round(1.55 * math.cos(i * .45), 2), .03, round(1.12 * math.sin(i * .45), 2)], "#2A2622") for i in range(14)]], bx(5.8, 4.2, "#4E463E"), dict(SALA, ambient=.6), **R, **F31)
c.motion("trilha", 28.6, FI(c, "padaria6", 420, 560, "As marcas no piso", x=.3, e=1.0, y=.47), FI(c, "padaria5", 440, 380, None, x=.73, e=1.0, y=.48))
c.motion("relogio", 33.8, FI(c, "padv", 860, 470, "Moinhos de uma padaria vizinha", x=.5, e=1.0, y=.46))
seq(c, ("parada", 37.9, "obra13", (.5, .5, 1.0), (.5, .7, 1.25)))
c.maq("tres", 44.2, [1.4, 2.0, 5.0], [-.1, 1.7, 4.1], [0, .5, 0], [parede("#4A4038", 5.4, 2.4), *[p for i, (x, z) in enumerate(((-1.2, .1), (0, -.4), (1.1, .2))) for p in (bloco([.9, .16, .34], [x, .1, z], "#CFC6B4"), bola(.13, [x + .56, .14, z], "#CFC6B4"))], *vela(-.2, .9, .3), lz(0, -.2, .8, 1.1, 5, 4, "#FFC98A")], bx(5.6, 3.8, "#3A332C"), dict(SALA, ambient=.35), **R, **F31)
c.maq("sala", 47.8, [-1.6, 1.6, 5.4], [1.2, 1.5, 5.0], [0, .9, 0], [bloco([.12, 2.4, 3.4], [0, 1.2, -.1], "#5A4A3E"), bloco([3.1, 2.4, .1], [-1.6, 1.2, -1.6], VERMP), *[bloco([.6, .9, .04], [-2.5 + i * .9, 1.3, -1.53], OCREP) for i in range(3)], *civil(-1.8, .2, "#F2EFE8", 1.7, 3), *anfora(-2.7, -.6, 1.4), modelo("furn.loungeChairRelax", [-1.0, .02, -.6], .7), bloco([3.1, 2.4, .1], [1.6, 1.2, -1.6], "#4A433C"), *moinho(1.6, -.5, .85), *civil(1.0, .4, "#7A6A5E", 1.5, 2), *civil(2.4, .3, "#8A7A6A", 1.5, 0)], bx(6.6, 4, PISO), dict(SALA, ambient=.55), **R, **F31)
seq(c, ("mascara", 49.9, "elle6", *A2), ("escrito", 53.3, "graf", *A4))
c.tx = [T(.6, 4.6, "Sem porta para a rua", size=50), T(12.6, 14.8, "Padaria-prisão", size=54, color="secondary"), T(34.2, 37.4, "Em reforma, parada", size=50), T(48.2, 49.7, "E nos fundos...", size=50), T(50.4, 52.9, "Deixaram por escrito", size=50)]
c.so += [S("carimbo", 12.3), S("motor", 15.4, durationMs=7600, volume=.7), S("toque", 23.5), S("impacto", 39.6, volume=.7), S("impacto", 48.0, volume=.6)]
c.salva()

# 5 ================================================================ as paredes falavam
c = Cap(5, 54.5, dict(already=4, alreadyPaid=[1]))
c.motion("onze", 4.2, P("Contador", .5, .48, 1.35, valor=11000, rotulo="escritos nas paredes", durMs=2300, largura=760))
c.maq("rede", 13.1, [-2.0, 1.6, 5.8], [.7, 1.4, 4.8], [0, 1.05, 0], [parede("#E2C79A", 7.0), bloco([7.0, .7, .06], [0, .36, -1.42], VERMP), placa("VOTE EM MIM", [-1.9, 1.85, -1.4], 1.9, .42, 150, "#A83226", border=False, fromMs=k(7.8)), placa("AMO VOCÊ", [.4, 2.1, -1.4], 1.6, .4, 150, "#7A4A6E", border=False, fromMs=k(9.4)), placa("ME DEVE 5", [2.1, 1.55, -1.4], 1.5, .4, 150, "#3E5A4A", border=False, fromMs=k(10.7)), placa("SEU TROUXA", [-1.75, 1.36, -1.4], 1.7, .4, 150, "#3E4A66", border=False, fromMs=k(11.7)), *civil(-1.8, .2, "#C9553C", 1.6, 3), *civil(1.7, .1, "#4C7FB0", 1.6, 1), host("padrao", [.45, .02, .7], (0, "segurando"), scale=.9, lit=.5), *cao(-2.8, .9, .9)], bx(7.2, 4, PISO), POMPA, **R, **F31)
seq(c, ("cachorro", 17.4, "snack10", (.55, .5, 1.05), (.8, .65, 1.6)), ("nicias", 21.1, "snack17", (.5, .5, 1.0), (.5, .75, 1.35)))
seq(c, ("bancofoto", 25.5, "banco6", (.5, .5, 1.02), (.55, .55, 1.3)))
c.maq("espera", 30.4, [1.8, 1.6, 5.4], [-.3, 1.4, 4.5], [0, .85, 0], [parede("#C98A4A"), bloco([.9, 1.8, .06], [2.0, .9, -1.42], "#4A2E1E"), bloco([3.4, .42, .6], [-.6, .23, -1.0], "#B8A98C"), *[p for i, x in enumerate((-1.8, -.9, 0, .8)) for p in civil(x, -.9, ("#8A6A4A", "#5E8E5A", "#C9A24B", "#7A6AA0")[i], 1.35, i, .4)], CARTAZ("SENHA 79", -.5, 1.75, -1.38, 1.5, .42, 160, fromMs=k(27.1)), *[bloco([.03, .3, .02], [-2.6 + i * .09, 1.35, -1.43], "#3A2A1C", fromMs=k(28.6 + i * .2)) for i in range(6)]], B, POMPA, **R, **F31)
c.motion("vettii", 38.9, FI(c, "vet1", 760, 520, "Casa dos Vettii (aquarela de 1895)", x=.5, e=1.0, y=.47))
c.maq("moedas", 43.6, [-1.2, 1.7, 4.8], [.2, 1.4, 3.8], [0, .9, 0], [parede(VERMP), bloco([1.7, 2.0, .05], [0, 1.4, -1.42], OCREP), *civil(-.45, -.7, "#5E8E5A", 2.0, 3), cil(.3, .5, .2, [.6, .3, -.3], "#C9A24B"), *[cil(.09, .03, .09, [round(.35 + (i % 4) * .17, 2), .6 + .04 * (i // 4), -.25 + .08 * (i % 3)], OURO, glow=.4) for i in range(12)], *col(-2.0, -.8, 2.3, .15), *col(2.0, -.8, 2.3, .15)], bx(5.6, 4, PISO), POMPA, **R, **F31)
seq(c, ("vida", 46.2, "fest", (.5, .4, 1.0), (.5, .4, 1.2)))
TR = lambda o, a, n: [dict(i, moves=mv(*[(a + j * .09, i["position"][0] + (.03 if j % 2 else -.03), i["position"][1], i["position"][2]) for j in range(n)], (a + n * .09, *i["position"]))) for i in o]
c.maq("treme", 54.5, [-1.9, 1.7, 5.8], [.4, 1.5, 4.7], [0, .9, -.2], [*vesuvio(-3.1, 0, 1.6), *TR(balcao(-1.4, -.3, .9), 48.0, 22), *TR(anfora(.6, -.6, 1.5) + anfora(1.0, -.5, 1.3), 48.0, 22), *civil(-1.4, -1.1, "#C9553C", 1.6, 3), *civil(1.8, .3, "#4C7FB0", 1.7, 1), *civil(.1, .6, "#5E8E5A", 1.6, 2), CARTAZ("NORMAL", .9, 1.95, -.9, 1.3, .42, 170, "#2E8E4E", fromMs=k(50.0))], bx(7.4, 4.4, PISO), CEU, **R, **F31)
c.tx = [T(31.0, 33.0, "Riqueza nova", size=50), T(4.5, 7.4, "A rede social de pedra", size=48), T(14.8, 17.1, "Xingaram o dono?", size=50), T(17.9, 20.8, "Nícias", size=60), T(21.5, 25.1, "Banco de espera", size=52), T(46.6, 49.8, "A terra tremia", size=52, color="secondary")]
c.so += [S("subida", .1, durationMs=2300), S("impacto", 2.4, volume=.7), S("clique", 7.8), S("clique", 9.4), S("clique", 10.7), S("clique", 11.7), S("toque", 14.6), S("toque", 27.1), S("motor", 48.0, durationMs=2200), S("toque", 50.0)]
c.salva()

# 6 ================================================================ a nuvem em forma de pinheiro
c = Cap(6, 65.6, dict(already=4, alreadyPaid=[1]))
c.maq("abre", 3.1, [1.6, 1.6, 6.2], [-.2, 1.9, 5.4], [0, 1.5, -.4], [*vesuvio(-1.4, 0, 1.3, True), *coluna_cinza(0, -1.4, 2.4, 1.3, 20, e=1.4), *villa(-2.3, .7, .55), *villa(2.3, .8, .5)], bx(7.4, 4.4, "#5E7A4A"), CEU, **R, **F31)
seq(c, ("baia", 7.4, "baia", *A3))
c.maq("pinheiro", 15.8, [-2.0, 1.5, 6.4], [.2, 1.8, 5.6], [.2, 1.5, -.3], [*mar("#1E5A82"), *vesuvio(-1.9, 1.0, 1.0), *coluna_cinza(1.0, -1.9, 1.9, 7.4, 12, 5, 1.1), *[bola(round(.34 + .05 * (i % 3), 2), [round(1.0 + (i - 3) * .42, 2), round(3.05 + .13 * (i % 2), 2), -1.9], ("#7D7470", "#6B625E")[i % 2], fromMs=k(11.5 + i * .12)) for i in range(7)], bloco([2.6, .5, 1.6], [-2.1, .3, .7], "#7E8E5A"), *civil(-1.45, .6, "#F2EFE8", 1.5, 3, .55)], B, CEU, **R, **F31)
c.motion("altura", 22.1, P("CompararTamanho", .5, .5, 1.0, itens=[dict(nome="Avião em voo", metros=11000, forma="bloco", emMs=0), dict(nome="A nuvem", metros=30000, forma="bloco", emMs=c.r(17.6), cor="#9A8A80")]))
seq(c, ("vento", 24.9, "ann", (.3, .4, 1.05), (.35, .45, 1.35)))
c.maq("chove", 32.3, [-1.8, 1.7, 5.8], [.5, 1.5, 4.8], [0, .85, 0], [*rua(z=-1.4), *bolas_caindo(24.9, 32.4, 46, 6.6, -.9, 1.5), *civil(-1.2, .4, "#C9553C", 1.6, 3), *civil(.7, .5, "#4C7FB0", 1.6, 1), bloco([.5, .06, .4], [.7, 1.45, .5], "#8A5A34"), *camadas([(26.5, .07), (29.5, .15)], 6.8, 2.6, 0, .4)], bx(7.2, 4.2, PISO), CEUCINZA, **R, **F31)
_g = [p for i in range(6) for p in anda(civil(-2.6 + i * .8, .5 + .25 * (i % 2), ("#C9553C", "#4C7FB0", "#5E8E5A", "#C9A24B", "#8A5A9E", "#8A6A4A")[i], 1.4, i % 4), (32.3, 0, 0, 0), (39.4, 2.4, 0, .2))]
c.maq("fuga", 39.2, [1.9, 1.7, 6.2], [-.3, 1.5, 5.2], [.4, .8, 0], [*rua(z=-1.5), *_g, *bolas_caindo(32.3, 39.4, 34, 7.0, -.9, 1.5), *camadas([(32.3, .1)], 7.4, 2.6, 0, .4), CARTAZ("SAÍDA", 2.3, 1.78, -.95, 1.1, .42, 170, "#2E8E4E")], bx(7.8, 4.4, PISO), CEUCINZA, **R, **F31)
c.motion("comando", 41.7, FI(c, "plin", 520, 470, "Peça de cavalaria com o nome do tio", x=.5, e=1.05, y=.47))
c.maq("frota", 47.6, [-2.0, 1.8, 6.4], [.4, 1.6, 5.4], [0, .9, -.2], [*mar("#1A3E56"), *vesuvio(-2.0, 1.6, 1.1, True), *coluna_cinza(1.6, -2.0, 2.0, 0, 20, e=1.2), *[p for i, (x, z) in enumerate(((-2.6, .9), (-1.9, -.2))) for p in navio2(x, z, .62, (41.7, 0, 0, 0), (47.6, 2.0, 0, -.2))], *bolas_caindo(44.1, 47.8, 20, 6.0)], B, CEUCINZA, **R, **F31)
c.maq("travesseiro", 52.4, [1.4, 1.5, 5.0], [-.1, 1.35, 4.1], [0, .95, 0], [bloco([6.6, .1, 1.6], [0, .06, 1.0], "#8E7E62"), bloco([6.6, .08, 2.2], [0, .05, -.9], "#1A3E56"), *[p for i, x in enumerate((-1.2, 0, 1.2)) for p in civil(x, .5 - .2 * (i % 2), ("#F2EFE8", "#C9553C", "#4C7FB0")[i], 1.7, i + 1) + [bloco([.56, .16, .42], [x, 1.42, .5 - .2 * (i % 2)], "#F4EEDD"), bloco([.05, .5, .04], [x - .2, 1.2, .72 - .2 * (i % 2)], "#C9A24B")]], *bolas_caindo(47.6, 52.5, 30, 5.6, -.8, 1.3)], bx(6.8, 4, "#6E5E4A"), CEUCINZA, **R, **F31)
seq(c, ("tio", 54.2, "wri", *A4))
c.maq("sobem", 61.6, [-1.6, 1.6, 5.4], [.2, 1.4, 4.5], [0, .8, 0], [*rua(("#D9A05A", "#B85A3A", "#E2C79A"), -1.2, (2.2, 2.4, 2.1), 2.0), *[bloco([.5, .5, .05], [x, 1.35, -.77], "#2A1C16") for x in (-2.4, -.4, 1.6)], *civil(.2, .3, "#4C7FB0", 1.9, 1), *camadas([(54.6, .1), (57.0, .3), (58.7, .55), (60.1, 1.1)], 6.0, 2.4, 0, .25), *bolas_caindo(54.2, 61.8, 34, 5.8, -.6, 1.4)], bx(6.4, 4, PISO), CEUCINZA, **R, **F31)
seq(c, ("porta", 65.6, "bazp", (.5, .35, 1.0), (.5, .4, 1.2)))
c.tx = [T(.5, 2.9, "Uma da tarde", size=56), T(16.3, 19.0, "30 km de altura", size=54), T(22.5, 24.6, "Vento para Pompeia", size=50, color="secondary"), T(27.4, 30.2, "Pedra-pomes", size=52), T(33.0, 35.8, "18 horas", size=60), T(52.7, 54.0, "Não voltou", size=54), T(4.6, 7.1, "Plínio, 17 anos", size=52), T(42.4, 45.2, "Rumo ao vulcão", size=52), T(55.4, 56.8, "As pedras sobem", size=50), T(62.1, 65.2, "Por que trancar?", size=52, color="secondary")]
c.so += [S("impacto", 1.2), S("motor", 1.3, durationMs=2600), S("toque", 4.9), S("impacto", 19.5, volume=.7), S("vento", 22.2, durationMs=2600), S("clique", 25.4), S("motor", 25.0, durationMs=7000, volume=.4), S("toque", 32.4), S("vento", 41.8, durationMs=5600, volume=.7), S("impacto", 52.6, volume=.8), S("clique", 57.0), S("clique", 58.7), S("clique", 60.1), S("impacto", 63.4, volume=.7)]
c.salva()

# 7 ================================================================ a cama na porta (paga 2)
c = Cap(7, 58.0, dict(already=4, alreadyPaid=[1]))
_c = [dict(i, tilt=[dict(atMs=0, value=0)]) for i in cama(0, 0, 1.0)]
c.maq("arrasta", 6.7, [-1.8, 1.9, 5.4], [.2, 1.6, 4.4], [.3, .8, -.2], [parede("#E2A32E", 6.4, 2.8), bloco([6.4, .9, .06], [0, .46, -1.42], "#A83226"), bloco([1.0, 1.9, .06], [1.2, .96, -1.4], "#2A1C16"), *anda(cama(-.6, .1, 1.0), (.9, 0, 0, 0), (3.2, 1.7, 0, -.9)), *anda(civil(-1.9, .3, "#C9553C", 1.8, 3), (.9, 0, 0, 0), (3.2, 1.6, 0, -.6)), *anda(civil(-1.2, .9, "#4C7FB0", 1.7, 1), (.9, 0, 0, 0), (3.2, 1.6, 0, -.8)), *civil(-2.5, -.6, "#C9A24B", 1.1, 0), *bolas_caindo(0, 6.8, 12, 1.0, -2.3, -1.7)], B, SALA, **R, **F31)
seq(c, ("vazio", 10.5, "elle16", *A3), ("volta", 14.0, "elle3", (.5, .5, 1.05), (.45, .45, 1.45)), ("quatro", 16.9, "elle15", (.5, .5, 1.0), (.5, .6, 1.25)), ("crianca", 18.7, "elle5", (.45, .5, 1.05), (.4, .5, 1.4)))
c.maq("quartinho", 25.0, [1.5, 2.1, 5.0], [-.2, 1.8, 4.0], [0, .75, -.2], [parede("#6E8E9E", 4.2, 2.4), bloco([.1, 2.4, 2.8], [-2.1, 1.2, -.1], "#5E7E8E"), bloco([.1, 2.4, 2.8], [2.1, 1.2, -.1], "#5E7E8E"), *cama(.7, -.7, 1.0), *civil(.8, -.7, "#C9553C", 1.5, 3, .52), *civil(-.7, .1, "#5E8E5A", 1.7, 1), *mesa(-1.5, -.9, .7, .6, .5, "#D8D2C2"), *vela(-1.5, -.9, .22, .53), modelo("lp.chest", [1.5, .02, .5], .45), lz(0, -.6, 1.6, .6, 5, 4, "#FFC98A")], bx(4.6, 3.4, PISO), dict(SALA, ambient=.45), **R, **F31)
c.motion("tesouro", 28.8, FI(c, "duas1", 640, 470, "A mulher do quartinho, na escavação", x=.5, e=1.05, y=.47))
c.maq("encheu", 37.0, [-1.8, 1.9, 6.2], [.3, 1.7, 5.2], [0, 1.0, 0], [bloco([.14, 2.6, 3.4], [0, 1.3, -.1], "#8E7A66"), bloco([.18, 1.6, .8], [0, .82, .6], "#5A3420"), bloco([3.2, 2.6, .1], [-1.7, 1.3, -1.7], "#6E8E9E"), bloco([3.2, 2.6, .1], [1.7, 1.3, -1.7], "#A83226"), *civil(-1.2, .3, "#5E8E5A", 1.7, 1), *civil(-2.1, -.1, "#C9553C", 1.6, 3), *camadas([(28.8, .3), (30.6, .7), (32.4, 1.2), (33.6, 1.75)], 3.0, 3.1, 1.65, -.05), *[dict(i, position=[i["position"][0] + 1.7, *i["position"][1:]], moves=[dict(m, position=[m["position"][0] + 1.7, *m["position"][1:]]) for m in i["moves"]]) for i in bolas_caindo(28.8, 35.0, 22, 2.6, -1.3, 1.2)], CARTAZ("NÃO ABRE", -1.6, 2.05, -1.55, 1.6, .44, 170, fromMs=k(34.9))], bx(6.8, 4, PISO), dict(SALA, ambient=.75), **R, **F31)
seq(c, ("ali", 41.2, "castos9", *A1))
c.maq("seguro", 49.5, [-1.7, 1.8, 6.0], [.4, 1.5, 4.9], [0, .95, 0], [bloco([2.8, .12, 2.4], [-1.2, 2.0, -.3], "#A5532E"), bloco([2.6, 2.0, .1], [-1.2, 1.0, -1.4], "#E2C79A"), bloco([.1, 2.0, 2.2], [-2.5, 1.0, -.3], "#E2C79A"), *civil(-1.8, -.4, "#C9553C", 1.5, 3), *civil(-1.1, -.2, "#4C7FB0", 1.5, 1), *civil(-.5, -.5, "#C9A24B", 1.0, 0), *vela(-1.4, .4, .28), lz(0, -1.3, 1.4, .3, 6, 3, "#FFC98A"), *[dict(i, position=[i["position"][0] + 1.8, *i["position"][1:]], moves=[dict(m, position=[m["position"][0] + 1.8, *m["position"][1:]]) for m in i["moves"]]) for i in bolas_caindo(41.2, 49.6, 40, 3.0, -1.2, 1.3)], *camadas([(41.2, .25)], 3.0, 3.2, 1.7, 0)], bx(6.8, 4, PISO), dict(NOITE, ambient=.55), **R, **F31)
c.motion("balanca", 52.1, FI(c, "castos7", 620, 480, "Vítimas da Casa dos Castos Amantes", x=.5, e=1.05, y=.47))
c.maq("desaba", 58.0, [1.7, 1.7, 6.4], [-.2, 1.5, 5.6], [0, 1.4, -.4], [*vesuvio(-1.8, 0, 1.25, True), *coluna_cinza(0, -1.8, 2.3, 0, 22, e=1.3), *nuvem(56.4, 58.0, 0, 2.2, 0, .5, .4, 40), *rua(z=.2, h=(.5, .62, .45, .58, .5), w=1.2, portas=False), *camadas([(0, .16)], 6.8, 2.2, 0, .9)], bx(7.4, 4.4, "#4A3E38"), FOGO, **R, **F31)
c.tx = [T(10.9, 13.7, "A cama voltou", size=54), T(14.5, 16.6, "Pelo menos 4 pessoas", size=48), T(17.1, 18.5, "Uma criança", size=52), T(37.5, 39.0, "Os dois ficaram", size=50), T(39.4, 41.0, "Pergunta 2", size=54, color="secondary"), T(29.2, 32.0, "O quarto protegeu", size=50), T(45.2, 47.4, "Lá fora: pedra e escuro", size=46), T(42.0, 44.9, "Parecia mais seguro", size=50), T(52.6, 55.8, "Na manhã seguinte", size=52)]
c.so += [S("motor", 1.0, durationMs=2200, volume=.7), S("impacto", 3.3), S("toque", 12.3), S("clique", 28.8), S("clique", 30.6), S("clique", 32.4), S("impacto", 34.9), S("impacto", 41.3, volume=.8), S("subida", 53.9, durationMs=2700), S("impacto", 56.6)]
pay(c, (2, 41.6)); c.salva()

# 8 ================================================================ o carvão (paga 3)
c = Cap(8, 70.2, dict(already=4, alreadyPaid=[1, 2]))
c.maq("nuvem", 6.9, [-2.2, 1.6, 6.4], [.4, 1.4, 5.4], [0, .9, -.2], [*vesuvio(-2.0, -1.6, 1.15, True), *nuvem(.4, 4.6, -1.2, 1.9, .6, .4, .1, 60), *nuvem(1.6, 6.4, -1.2, 1.7, 1.8, .5, .5, 40, 5), *villa(1.6, .2, .6), *villa(.4, 1.0, .5), *villa(2.6, 1.0, .5)], bx(7.4, 4.4, "#4A3E38"), FOGO, **R, **F31)
seq(c, ("pintura", 12.4, "brul", (.45, .5, 1.05), (.6, .5, 1.35)))
c.motion("agosto", 18.1, P("Decifra", .5, .47, 1.0, texto="24 DE AGOSTO?", durMs=3000, corpo=130))
c.motion("carta", 20.5, P("Trecho", .5, .5, 1.0, antes="Carta de Plínio, livro 6, carta 16:", frase="Nonum kal. Septembres", depois="hora fere septima... (24 de agosto, nas cópias mais usadas)"), **R)
c.maq("outono", 30.1, [-1.6, 1.8, 6.2], [.2, 1.6, 5.2], [.2, .95, 0], [parede("#B85A3A"), *mesa(0, .2, 3.6, 1.1, .6, "#7A5236"), cil(.3, .24, .22, [-1.4, .76, .2], "#5A4A3A", fromMs=k(23.5)), *[dict(p, position=[p["position"][0] - 1.4, p["position"][1] + .82, p["position"][2] + .2], fromMs=k(23.5)) for p in [bola(.07, [d, .02, 0], "#FF7A2A", glow=2) for d in (-.12, 0, .12)]], *[dict(bola(.09, [-.5 + (i % 3) * .15, .7 + .1 * (i // 3), .25 + .1 * (i % 2)], "#5A2E1C"), fromMs=k(25.1)) for i in range(6)], *[dict(bola(.14, [.45 + i * .27, .77, .25], "#B8322B"), fromMs=k(26.5)) for i in range(2)], *[dict(bola(.055, [round(1.2 + (i % 4) * .1, 2), .66 + .07 * (i // 4), .15 + .07 * (i % 3)], "#5E2A5E"), fromMs=k(27.7)) for i in range(12)], CARTAZ("VERÃO?", 0, 1.8, -1.38, 1.5, .46, 170), *risco(0, 1.8, -1.3, .9, fromMs=k(28.6)), host("cientista", [2.4, .02, -.4], (0, "apontando"), scale=1.0, lit=.5, flip=True)], B, POMPA, **R, **F31)
c.motion("rabisco", 38.2, FI(c, "carvao1", 760, 540, "A inscrição achada em 2018", x=.5, e=1.0, y=.47))
c.motion("semano", 42.0, P("Decifra", .5, .44, 1.0, texto="17 DE OUTUBRO DE ??", durMs=1500, corpo=104))
c.motion("logica", 48.6, P("Fluxo", .5, .48, 1.5, nos=[dict(id="a", texto="ESCRITO EM OUTUBRO", x=290, y=280, emMs=0), dict(id="b", texto="VULCÃO DEPOIS", x=810, y=280, emMs=c.r(44.0))], ligacoes=[["a", "b"]]))
c.maq("teste", 55.8, [1.5, 1.6, 4.8], [-.2, 1.5, 3.8], [0, 1.1, 0], [parede("#C9A078"), CARTAZ("XVI K NOV", -.7, 1.75, -1.4, 1.9, .46, 180, "#3A302A"), host("cientista", [1.2, .02, -.2], (0, "apontando"), scale=1.1, lit=.5, flip=True), *anda([bloco([.06, .2, .06], [.55, 1.3, .1], "#1C1A1B")], (51.3, 0, 0, 0), (52.0, .06, .06, 0), (52.7, 0, 0, 0)), CARTAZ("10 MESES DEPOIS: LEGÍVEL", -.95, 1.15, -1.38, 2.6, .36, 130, "#2E8E4E", fromMs=k(53.0))], bx(6, 4, PISO), POMPA, **R, **F31)
c.maq("congresso", 63.8, [-1.8, 1.8, 5.8], [.3, 1.6, 4.8], [0, 1.05, 0], [parede("#3E4A66"), *[p for i, x in enumerate((-1.9, -.95, .95, 1.9)) for p in civil(x, .1 + .15 * (i % 2), ("#6E7E9E", "#8A5A4A", "#5E7E6A", "#8A7A5A")[i], 1.7, i)], *mesa(0, .7, 4.4, .6, .5, "#6B4830"), CARTAZ("AGOSTO", -1.4, 2.0, -1.38, 1.5, .44, 170, "#C9842E"), CARTAZ("OUTUBRO", 1.4, 2.0, -1.38, 1.7, .44, 170, "#8A3E5E"), CARTAZ("X", 0, 2.0, -1.38, .4, .44, 170, "#3E4A66")], B, FRIO, **R, **F31)
seq(c, ("terceira", 70.2, "snack9", (.35, .5, 1.05), (.6, .5, 1.35)))
c.tx = [T(.6, 4.4, "Não era lava", size=56), T(7.4, 9.1, "Mais de 200 graus", size=52, color="secondary"), T(48.9, 50.0, "Caso resolvido? Não", size=48), T(64.2, 65.4, "Pergunta 3", size=54, color="secondary"), T(31.0, 33.4, "2018", size=56), T(56.2, 59.6, "Vários países, uma dúvida", size=46), T(20.9, 23.2, "Coisa de outono", size=50), T(65.9, 69.6, "Dia certo: ninguém sabe", size=48)]
c.so += [S("motor", .3, durationMs=5600), S("impacto", 6.9, volume=.7), S("subida", 12.4, durationMs=2800), S("clique", 23.5), S("clique", 25.1), S("clique", 26.5), S("clique", 27.7), S("carimbo", 28.6), S("impacto", 36.3), S("clique", 44.0), S("toque", 53.0), S("impacto", 64.3)]
pay(c, (3, 65.8)); c.salva()

# 9 ================================================================ a família que não era (promessa)
c = Cap(9, 68.0, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("fiorelli", 6.7, FI(c, "fior", 400, 520, "Giuseppe Fiorelli", x=.5, e=1.0, y=.47))
_corpo = lambda y, cor: [cil(.22, 1.3, .16, [0, y, 0], cor, tilt=[dict(atMs=0, value=P2)]), bola(.2, [-.9, y + .02, 0], cor), cil(.08, .7, .07, [-.3, y + .18, .12], cor, tilt=[dict(atMs=0, value=1.1)]), cil(.1, .8, .08, [1.0, y - .03, .1], cor, tilt=[dict(atMs=0, value=1.35)])]
c.maq("gesso", 13.8, [-1.3, 1.6, 5.0], [.2, 1.4, 4.0], [0, .8, 0], [bloco([3.6, 1.5, .1], [0, .78, -.3], "#8C857C"), bloco([3.6, .3, .7], [0, .18, 0], "#7A7268"), *[dict(p, color="#2A2622", untilMs=k(10.6)) for p in _corpo(.75, "#2A2622")], *[dict(p, fromMs=k(10.6)) for p in _corpo(.75, "#EFEAE0")], cil(.05, .9, .05, [0, 1.35, 0], "#F4F0E6", fromMs=k(9.4), untilMs=k(11.4)), cil(.18, .3, .12, [0, 1.95, 0], "#A8623C", fromMs=k(9.2), untilMs=k(11.6)), *civil(-2.2, .2, "#3E4A66", 1.8, 3), *civil(2.2, .1, "#5E4A3E", 1.8, 1)], bx(5.8, 3.8, "#5E564C"), POMPA, **R, **F31)
seq(c, ("dobra", 17.5, "vit", *A1), ("mao", 19.1, "casts9", (.9, .5, 1.6), (.93, .5, 2.1)))
seq(c, ("sala", 22.8, "casts4", *A3))
_nicho = [bloco([5.6, 2.8, .1], [0, 1.4, -1.5], "#8E7A66"), *[bloco([.42, .14, 1.5], [-1.9 + i * .42, 1.1 + i * .17, -.7], "#B8A98C") for i in range(9)], bloco([.1, 1.1, 1.5], [-2.1, .57, -.7], "#7E6A58")]
_quatro = [*civil(-.6, .1, "#C9553C", 1.6, 1), *civil(-.32, .4, "#F2EFE8", .85, 3, .5), cil(.215, .05, .225, [-.6, .56, .1], OURO, glow=.8), *civil(.7, -.1, "#4C7FB0", 1.6, 2), *civil(1.35, .3, "#C9A24B", 1.0, 0)]
c.maq("escada", 31.6, [-1.8, 1.7, 5.6], [.2, 1.5, 4.5], [0, .9, -.1], [*_nicho, *_quatro, *vela(1.9, .6, .26), lz(0, .2, 1.6, .8, 5, 4, "#FFC98A")], bx(6, 3.8, PISO), dict(SALA, ambient=.5), **R, **F31)
c.maq("rotulos", 38.0, [1.4, 1.6, 5.4], [-.1, 1.5, 4.6], [0, 1.0, -.1], [*_nicho[:1], *_quatro, CARTAZ("MÃE", -.75, 1.6, .1, .8, .36, 150, "#A83226", fromMs=k(33.5)), CARTAZ("PAI", .7, 1.6, -.1, .8, .36, 150, "#2E5E8E", fromMs=k(33.9)), CARTAZ("FILHOS", 1.6, 1.05, .5, .9, .34, 140, "#8A6A1E", fromMs=k(34.4))], bx(6, 3.8, PISO), dict(SALA, ambient=.6), **R, **F31)
c.motion("dna", 41.5, P("DNA", .5, .5, 1.1, comprimento=900))
c.maq("naoera", 49.0, [-1.4, 1.6, 5.4], [.1, 1.5, 4.5], [0, 1.0, -.1], [*_nicho[:1], *_quatro, CARTAZ("MÃE", -.75, 1.6, .1, .8, .36, 150, "#A83226", untilMs=k(42.2)), CARTAZ("HOMEM", -.75, 1.6, .1, 1.1, .38, 150, "#A83226", fromMs=k(42.2)), CARTAZ("PAI", .7, 1.6, -.1, .8, .36, 150, "#2E5E8E", untilMs=k(46.3)), CARTAZ("?", .7, 1.6, -.1, .4, .38, 170, "#4A4A50", fromMs=k(46.3)), CARTAZ("FILHOS", 1.6, 1.05, .5, .9, .34, 140, "#8A6A1E", untilMs=k(46.3)), CARTAZ("?", 1.5, 1.05, .5, .4, .36, 170, "#4A4A50", fromMs=k(46.3))], bx(6, 3.8, PISO), dict(FRIO, ambient=.9), **R, **F31)
seq(c, ("quem", 53.9, "neo", (.5, .35, 1.0), (.5, .35, 1.12)), ("abrigo", 58.6, "casts7", *A1))
c.maq("colo", 68.0, [1.3, 1.5, 4.8], [-.1, 1.35, 3.6], [-.4, .95, 0], [*_nicho[:1], *civil(-.6, .1, "#C9553C", 1.8, 1), *civil(-.22, .36, "#F2EFE8", .9, 3, .62), cil(.235, .05, .245, [-.6, .64, .1], OURO, glow=.8), *vela(.8, .4, .26), lz(0, .3, 1.5, .9, 5, 4, "#FFC98A")], bx(5.8, 3.8, "#4A3E34"), dict(SALA, ambient=.4), **R, **F31)
c.tx = [T(14.2, 17.2, "Apareceram pessoas", size=50), T(19.5, 22.4, "E inventaram histórias", size=48, color="secondary"), T(49.4, 53.5, "Quem eram?", size=56), T(54.3, 58.2, "Ninguém sabe", size=54), T(23.1, 25.8, "Embaixo da escada", size=50), T(38.4, 41.0, "Exame de DNA, 2024", size=48), T(60.0, 62.0, "O que sobrou", size=52)]
c.so += [S("toque", 2.2), S("vento", 9.4, durationMs=1900, volume=.5), S("impacto", 13.9, volume=.7), S("clique", 33.5), S("clique", 33.9), S("clique", 34.4), S("subida", 38.2, durationMs=3200), S("impacto", 42.2), S("carimbo", 46.3), S("impacto", 62.3, volume=.6)]
c.salva()

# 10 =============================================================== a cidade que continuou
c = Cap(10, 62.1, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("nao", 4.5, "volta12", *A2), ("voltou", 9.9, "volta4", *A1), ("sinais", 13.4, "volta5", *A3))
_soter = [*camadas([(0, .9)], 5.4, 2.6, 0, .1), *[p for i, x in enumerate((-1.7, 0, 1.7)) for p in (bloco([1.5, 1.0, 1.2], [x, 1.35, -.6], ("#D9A05A", "#B85A3A", "#E2C79A")[i]), bloco([.4, .5, .04], [x, 1.3, .02], "#2A1C16"))]]
c.maq("andar", 18.3, [-1.9, 2.2, 5.6], [.3, 1.9, 4.7], [0, 1.0, 0], [*_soter, *civil(-.9, .7, "#8A6A4A", 1.0, 1, .92), *civil(1.0, .8, "#5E8E5A", 1.0, 3, .92), modelo("lp.bush", [2.2, .9, .8], .35), modelo("lp.tree_autumn", [-2.3, .9, .5], .9)], bx(6, 3.8, "#5E564C"), CEU, **R, **F31)
c.maq("porao", 25.0, [1.6, 1.7, 5.0], [-.2, 1.5, 4.0], [0, .8, 0], [bloco([5.2, 2.2, .1], [0, 1.1, -1.4], "#7E6A58"), bloco([5.2, .3, 2.6], [0, 2.35, -.2], "#8C857C"), bloco([.9, .7, .7], [-1.5, .37, -.7], "#9A6A4A"), bloco([.4, .3, .05], [-1.5, .34, -.33], "#FF7A2A", glow=2.2), *moinho(1.4, -.4, .7), *civil(-.4, .1, "#8A6A4A", 1.5, 1), *civil(.4, -.3, "#5E8E5A", 1.5, 3), *anfora(2.2, .4, 1.2), lz(0, -1.4, .9, .2, 5, 4, "#FF9A4A")], bx(5.6, 3.4, "#5E564C"), dict(SALA, ambient=.95), **R, **F31)
c.motion("seculos", 32.7, P("LinhaDoTempo", .5, .5, 1.0, paradas=[dict(ano=79, titulo="A erupção", emMs=0), dict(ano=450, titulo="Gente nas ruínas", emMs=1900), dict(ano=1748, titulo="Redescoberta", emMs=c.r(29.6))], pxPorAno=1.1, passo=200))
seq(c, ("vitimas", 36.5, "castos6", *A4))
c.motion("mapa", 42.0, FI(c, "mapa", 760, 580, "Pontilhado: ainda enterrado", x=.5, e=1.0, y=.47))
seq(c, ("futuro", 47.4, "castos7", *A1), ("fechadas", 49.9, "volta7", (.5, .5, 1.0), (.5, .55, 1.15)), ("recados", 52.5, "obra14", *A1), ("fim", 62.1, "snack15", (.45, .5, 1.3), (.5, .5, 1.02)))
c.tx = [T(.6, 4.0, "Teve quem voltasse", size=50), T(18.7, 21.2, "Térreo virou porão", size=50), T(33.1, 36.1, "Umas 1.300 vítimas", size=50)]
c.so += [S("toque", 4.6), S("subida", 27.0, durationMs=2600, volume=.6), S("impacto", 29.7, volume=.7), S("toque", 36.6), S("toque", 54.9, volume=.6)]
c.salva()
