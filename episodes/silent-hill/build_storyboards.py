#!/usr/bin/env python3
"""Monta os storyboards de silent-hill-c01..c12 (python3 episodes/silent-hill/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="vivo"); R = dict(reconstruction=True)
TOQ, SHZ, CHI, USA = [139.7, 35.7], [138.38, 34.97], [-87.65, 41.88], [-98, 39]
AS = "#4A464E"
def FI(c, f, w=460, h=460, leg=None, presa="fita", x=.5, y=.48, e=1.15, **z): return P("FotoImpressa", x, y, e, largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def seq(c, *itens):
    """fotos em sequência: (id, fim, imagem, de, até)"""
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
A1, A2, A3, A4 = [(.42, .5, 1.05), (.58, .5, 1.22)], [(.5, .45, 1.3), (.5, .5, 1.04)], [(.58, .5, 1.06), (.44, .48, 1.26)], [(.5, .55, 1.04), (.5, .42, 1.3)]
OD = lambda c, o, h, t, b: P("AntesDepois", camadas=[dict(conteudo=c.fig(o), rotulo="2001"), dict(conteudo=c.fig(h), rotulo="2012")], cortes=[caminho((c.r(t), 1), (c.r(b), .06))])

# 1 ================================================================ gancho
c = Cap(1, 41.1, dict(lightAt=[15400, 19600, 23000, 27200]))
estr = [bloco([12, .03, 2.4], [0, .03, 0], "#2A2B30"), *[bloco([.6, .02, .07], [x, .05, 0], "#E2C24A") for x in (-5, -3.6, -2.2, -.8, .6, 2, 3.4, 4.8)], *[modelo("lp.tree_pine", [x, .02, -1.9], 2.0) for x in (-4.6, -3.2, -1.7, -.2, 1.4, 3.0, 4.4)]]
c.maq("estrada", 4.0, [2.6, 1.6, 6.4], [2.0, 1.3, 5.2], [.3, .6, 0], [*estr, dict(modelo("lp.sedan", [-3.4, .04, .55], 1.0, 0), moves=mv((0, -3.4, .04, .55), (2.45, 1.3, .04, .55), (2.7, 1.45, .04, .3))), lz(0, 2.6, .7, .6, 9, 4, "#FFE2A8", untilMs=k(2.5)), *cacos_(1.9, .6, .6, 2.45)], bx(12, 5, "#1E241F"), BREU, u=[1.0, .5, 0], **R, **F31)
seq(c, ("acorda", 5.2, "c_harry2", *A2), ("filha", 6.6, "c_cheryl", (.5, .45, 1.1), (.5, .42, 1.3)), ("neve", 8.0, "s1_26", *A1), ("nevoa", 10.4, "s1_28", (.5, .5, 1.25), (.5, .5, 1.0)))
c.motion("capa", 15.2, FI(c, "capa", 470, 470, "1999", x=.5, e=1.15), fundo="escuro")
seq(c, ("q_nevoa", 19.4, "s1_01", (.5, .55, 1.0), (.5, .55, 1.35)), ("q_comedia", 22.9, "arnold2", (.45, .4, 1.1), (.55, .38, 1.45)))
c.motion("q_ps4", 27.1, FI(c, "ps4", 560, 340, None, x=.29, e=.95), P("ListaRiscada", .76, .48, 1.0, itens=[dict(texto="grátis", emMs=c.r(23.3), riscaMs=c.r(25.0)), dict(texto="mil dólares", emMs=c.r(25.2))]))
seq(c, ("promessa", 29.2, "s2a_05", *A1))
c.motion("tirou", 31.7, OD(c, "orua", "hrua", 29.6, 31.3))
FAC = [(-2.3, "#A9927A"), (-.8, "#8E9A94"), (.8, "#B98A6A"), (2.3, "#8A8F99")]
c.maq("desmorona", 33.8, [-1.4, 1.6, 6.6], [.2, 1.4, 5.8], [0, 1.0, 0], [p for i, (x, cor) in enumerate(FAC) for p in anda(fachada(x, -.4, 1.35, 1.9 + .25 * (i % 2), cor), (31.9 + i * .25, 0, 0, 0), (32.7 + i * .25, .1, -1.9, .3))], bx(8, 4, RUA), NEVOA, **R, **F31)
seq(c, ("equipe", 37.3, "eq98", (.5, .5, 1.0), (.5, .45, 1.3)), ("empresa", 38.9, "konami", (.5, .3, 1.0), (.5, .25, 1.2)), ("diretor", 41.1, "eq99", (.5, .4, 1.5), (.5, .38, 2.0)))
c.tx = [T(4.2, 5.1, "Acordou", size=52), T(5.4, 6.5, "A filha sumiu", size=52), T(8.3, 10.2, "A rua termina", size=52), T(15.6, 19.0, "Escondendo o quê?", size=52), T(19.8, 22.6, "O que ele faz aqui?", size=50), T(27.5, 29.0, "Um dia...", size=50, color="secondary"), T(34.2, 37.0, "Quase ninguém acreditava", size=46), T(39.1, 40.9, "Nem o diretor", size=52, color="secondary")]
c.so += [S("motor", .1, durationMs=2300), S("impacto", 2.5, volume=1), S("vento", 6.6, durationMs=3500), S("impacto", 10.4), S("toque", 15.4), S("toque", 19.6), S("toque", 23.0), S("impacto", 25.2), S("subida", 27.2, durationMs=1200), S("impacto", 32.2)]
c.salva()

# 2 ================================================================ façam um jogo de terror
c = Cap(2, 87.0, dict(already=4))
c.globo("toquio", 6.9, gc((0, 139.7, 30, .6, 0), (3.6, 139.7, 35, .34, 0), (7, 170, 40, 1.2, 0)), (100, 10), pins=[pin(TOQ, "Konami, Tóquio", .8)])
c.globo("eua", 9.5, gc((6.9, -140, 38, 1.4, 0), (9.6, -100, 39, .9, 0)), (-100, 10), pins=[pin(USA, "Estados Unidos", 7.2)])
zumbi = lambda x, z, *ch: anda([*civil(x, z, "#5B6B4A", 1.5, 0), bloco([.1, .1, .5], [x - .12, 1.0, z + .3], "#7A9A5E"), bloco([.1, .1, .5], [x + .12, 1.0, z + .3], "#7A9A5E")], *ch)
c.maq("zumbis", 15.2, [-1.8, 1.6, 6.2], [.3, 1.4, 5.0], [0, .95, 0], [*[p for i, x in enumerate((-2.2, -1.1, .1, 1.2)) for p in zumbi(x, -.6 + .25 * (i % 2), (9.5, 0, 0, 0), (15.2, .1, 0, 1.0))], *predios(-2.0, 5, 10), CARTAZ("1996", 1.5, 1.85, -.6, 1.2, .5, 190), host("jornalista", [1.8, .02, 1.0], (0, "parado"), (11.6, "em_panico"), scale=1.0, lit=.45, rotationY=-.5)], bx(7.4, 4.6, AS), BREU | dict(ambient=.8), **R, **F31)
c.motion("ordem", 18.8, P("Dossie", .5, .5, 1.12, codigo="PEDIDO DA EMPRESA", linhas=[dict(rotulo="O quê", valor="jogo de terror"), dict(rotulo="Para quem", valor="Estados Unidos")], carimbo="ORDEM", carimboMs=c.r(16.8)), **R)
seq(c, ("equipe", 24.0, "eq98", (.4, .5, 1.05), (.6, .45, 1.35)), ("toyama", 29.3, "eq99", (.5, .4, 1.15), (.5, .38, 1.8)))
sofa = [bloco([2.4, .5, .8], [-.2, .28, .3], "#7A3A34"), bloco([2.4, .5, .22], [-.2, .75, -.05], "#8E4A40")]
c.maq("medroso", 36.2, [2.0, 1.6, 5.4], [.2, 1.4, 4.3], [0, .95, 0], [*sofa, *mesa(2.0, .2, .9, .6, .45), *tv(2.0, .48, .2, .75, "#FF5A3A"), host("padrao", [-.3, .32, -.55], (0, "em_panico"), scale=1.05, lit=.5), bloco([6.4, 3, .1], [0, 1.5, -1.5], "#4F4A5E"), CARTAZ("BU!", 1.45, 1.75, .2, .8, .4, 170, fromMs=k(30.6))], bx(6.4, 3.8, "#5A4A44"), SALA, **R, **F31)
nave = anda([cil(.3, .12, 1.0, [0, 2.0, 0], "#B9C3CC"), cil(1.0, .12, .4, [0, 1.88, 0], "#8E9AA6"), bola(.36, [0, 2.12, 0], "#8FE3D0", glow=.5), *[bola(.06, [round(.8 * math.cos(q), 2), 1.94, round(.8 * math.sin(q), 2)], "#FFD27A", glow=2) for q in (0, .7, 1.4, 2.1, 2.8, 3.5)]], (36.2, -1.6, .3, 0), (38.7, .4, 0, 0))
c.maq("ovni", 38.6, [-1.0, 1.4, 5.8], [.2, 1.4, 5.0], [0, 1.4, 0], [*nave, *[modelo("lp.tree_pine", [x, .02, -1.0], 1.2) for x in (-2.6, -1.7, 1.8, 2.7)], *casa(0, -.6, .8)], bx(7, 4, "#26382C"), NOITE, **R, **F31)
seq(c, ("lynch", 41.5, "lynch", (.5, .4, 1.0), (.5, .36, 1.1)))
grelha = [bloco([2.6, .6, 1.0], [-1.1, .32, 0], "#6E3A2C"), bloco([2.4, .06, .8], [-1.1, .64, 0], "#FF6A2A", glow=1.2), *[p for x in (-2.0, -1.4, -.8, -.2) for p in (bloco([.04, .04, 1.4], [x, .85, .1], "#C9CCD2"), bloco([.26, .22, .7], [x, .87, 0], "#8E3A24"))]]
c.maq("churrasco", 49.0, [-1.7, 1.7, 5.4], [.3, 1.5, 4.4], [.1, 1.0, 0], [*grelha, host("explorador", [1.2, .02, .2], (0, "parado"), (43.2, "segurando"), scale=1.1, lit=.5), bola(.24, [1.45, .92, .62], "#6FBF4A", fromMs=k(43.2)), bola(.17, [1.33, 1.04, .7], "#A9D86E", fromMs=k(43.2)), CARTAZ("RODÍZIO", -1.1, 1.72, -1.2, 2.0, .5, 180), bloco([6.6, 3, .1], [0, 1.5, -1.5], "#8A5A44"), lz(0, -1.1, 1.2, .8, 6, 4, "#FF8A3A")], bx(6.6, 4, "#6A5648"), SALA, **R, **F31)
seq(c, ("king", 52.6, "king", (.5, .4, 1.0), (.5, .36, 1.08)))
c.maq("nevoeiro", 59.2, [-2.2, 1.5, 6.6], [.3, 1.3, 5.3], [0, 1.0, 0], [*casa(-2.0, -.6, 1.1), *casa(0, -.9, 1.2, "#C9D3C6"), *casa(2.0, -.6, 1.1, "#D8C6A8"), *anda([cil(.12, 2.6, .2, [-1.0, 1.5, -2.4], "#4A4552"), cil(.12, 2.4, .2, [1.1, 1.4, -2.4], "#4A4552"), bola(.55, [0, 2.7, -2.5], "#4A4552"), *[bola(.07, [d, 2.75, -1.98], "#FFD27A", glow=1.5) for d in (-.2, .2)]], (54.0, 0, -2.6, 0), (55.8, 0, -.45, 0)), *civil(-.3, 1.0, "#D3342B", 1.1), *civil(.4, 1.1, "#4C8FD6", 1.1, 1)], bx(7.6, 5.4, RUA), NEVOA, **R, **F31)
seq(c, ("ficou", 61.0, "s1_02", *A4))
c.globo("shizuoka", 65.8, gc((61, 139.7, 36, .7, 0), (65.8, 138.4, 35.2, .3, 0)), (120, 15), pins=[pin(SHZ, "Shizuoka", 64.3)])
c.motion("nome", 71.6, P("Fluxo", .5, .5, 1.25, nos=[dict(id="a", x=170, y=110, texto="shizu", emMs=100, cor=OURO), dict(id="b", x=620, y=110, texto="silenciosa", emMs=c.r(68.6), cor="#7FC8E8"), dict(id="c", x=170, y=300, texto="oka", emMs=500, cor=OURO), dict(id="d", x=620, y=300, texto="colina", emMs=c.r(68.6), cor="#7FC8E8")], ligacoes=[["a", "b"], ["c", "d"]], largura=800, altura=410))
seq(c, ("titulo", 73.4, "s1menu98", (.5, .4, 1.0), (.5, .4, 1.15)))
c.maq("semfe", 80.6, [1.9, 1.7, 6.0], [-.2, 1.5, 4.9], [0, .95, 0], [*[p for i, x in enumerate((-1.9, -.65, .6, 1.85)) for p in pc(x, .3, 0, 1.0, 73.4 + i * .1)], *[p for i, x in enumerate((-1.9, -.65, .6, 1.85)) for p in civil(x, -.35, ("#4C8FD6", "#3FA35B", "#F2C230", "#D3342B")[i], 1.6, 3)], bloco([6.8, 3, .1], [0, 1.5, -1.5], "#4A5262"), CARTAZ("SEM FUTURO?", 0, 1.98, -1.4, 2.5, .5, 160, fromMs=k(75.2))], bx(6.8, 4, "#4A4640"), FRIO, **R, **F31)
c.motion("jeito", 87.0, P("ListaRiscada", .5, .5, 1.35, itens=[dict(texto="filme de ação", emMs=c.r(81.0), riscaMs=c.r(83.2)), dict(texto="cópia de zumbi", emMs=c.r(81.6), riscaMs=c.r(83.8)), dict(texto="do nosso jeito", emMs=c.r(84.7))]))
c.tx = [T(.9, 3.6, "Setembro de 1996", size=50), T(19.2, 22.8, "15 pessoas", size=54), T(24.3, 27.0, "Keiichiro Toyama", eyebrow="26 anos", size=48), T(27.4, 29.1, "Primeiro jogo como diretor", size=42), T(31.0, 33.4, "Ele era medroso", size=50, color="secondary"), T(39.0, 41.3, "David Lynch", eyebrow="Cineasta", size=48), T(49.4, 52.4, "Stephen King", eyebrow="O Nevoeiro", size=48), T(59.4, 60.8, "A névoa ficou", size=54, color="secondary"), T(77.7, 80.4, "Cada vez mais de fora", size=46)]
c.so += [S("toque", .8), S("passagem", 7.0), S("carimbo", 16.9), S("impacto", 30.6), S("passagem", 36.4), S("toque", 43.2), S("impacto", 55.6, volume=.7), S("impacto", 59.4, volume=.7), S("toque", 68.6), S("impacto", 71.7), S("impacto", 75.2, volume=.6), S("clique", 83.2), S("clique", 83.8), S("toque", 84.7)]
c.salva()

# 3 ================================================================ o homem que morava no escritório
c = Cap(3, 83.2, dict(already=4))
seq(c, ("filme1", 3.0, "c_dahlia", (.5, .4, 1.05), (.5, .38, 1.35)), ("filme2", 5.9, "c_lisa", *A2), ("quantas", 9.4, "c_cybil", (.5, .42, 1.05), (.5, .38, 1.4)), ("sato", 15.4, "eq99", (.7, .36, 1.3), (.8, .3, 1.8)))
janela = [bloco([6.6, 3, .1], [0, 1.5, -1.4], "#3A4152"), bloco([1.6, 1.1, .04], [-1.7, 1.9, -1.33], "#0C1428"), *[bloco([.06, .08, .02], [round(-2.3 + (i * .37) % 1.3, 2), round(1.5 + (i * .29) % .8, 2), -1.3], "#FFD27A", glow=1.2) for i in range(12)]]
c.maq("madrugada", 20.4, [-1.7, 1.6, 4.8], [.2, 1.4, 3.8], [.1, .95, 0], [*janela, *pc(0, .2, 0, 1.4, 15.5), host("padrao", [1.15, .02, .1], (0, "apontando"), scale=1.05, lit=.45, flip=True), CARTAZ("00:30", -.1, 1.68, -1.3, 1.1, .42, 170, fromMs=k(18.7)), lz(0, 0, 1.1, 1.1, 5, 3, "#8FE3D0")], bx(6.4, 3.6, "#3E3A36"), FRIO, **R, **F31)
seq(c, ("indy", 25.0, "indy", (.5, .5, 1.02), (.5, .42, 1.3)))
deg = [("COLEGA", -1.7, .5, "#4C8FD6"), ("CHEFE", 0, 1.0, "#F2C230"), ("DIRETORES", 1.7, 1.5, "#D3342B")]
fita = anda([cil(.2, .07, .2, [-1.7, 1.75, .5], PRETO, tilt=[dict(atMs=0, value=P2)]), disco(.11, .09, [-1.7, 1.75, .52], "#FFE2A8", glow=.8)], (27.1, 0, 0, 0), (29.0, .6, .9, 0), (30.2, 1.7, 1.15, 0), (32.4, 3.4, 1.05, 0))
c.maq("escada", 33.1, [-1.6, 2.0, 6.8], [.3, 1.8, 5.8], [0, 1.4, 0], [*[bloco([1.55, h, 1.2], [x, .02 + h / 2, 0], "#6B7888") for _, x, h, _ in deg], *[CARTAZ(t, x, .02 + h - .24, .64, 1.45, .32, 110, "#26332E") for t, x, h, _ in deg], *[p for t, x, h, cor in deg for p in dict_y(civil(x, 0, cor, 1.3, 3), h)], *fita, bloco([7, 3.6, .1], [0, 1.8, -1.4], "#4F5A66")], bx(7, 3.8, "#4A4640"), SALA | dict(focus=[0, 1.4, 0]), **R, **F31)
c.motion("ultimato", 38.3, P("Baloes", .5, .5, 1.3, itens=[dict(texto="Quero trabalhar com 3D", lado="e", emMs=c.r(33.4)), dict(texto="E se a gente não deixar?", lado="d", emMs=c.r(35.2)), dict(texto="Não ensino mais ninguém", lado="e", emMs=c.r(36.3))], largura=640, corpo=34), **R)
seq(c, ("funcionou", 43.3, "eq01", (.5, .3, 1.0), (.4, .26, 1.15)))
c.motion("promessa", 49.8, P("Dossie", .5, .5, 1.12, codigo="PROMESSA DE SATO", linhas=[dict(rotulo="Filmes do jogo", valor="todos"), dict(rotulo="Equipe", valor="1 pessoa")], carimbo="SOZINHO", carimboMs=c.r(48.4)), **R)
c.motion("horas", 54.5, P("Contador", .5, .5, 1.3, valor=4, rotulo="horas por segundo de filme", durMs=2600, largura=640))
c.maq("maquinas", 61.3, [-3.0, 2.5, 7.4], [.4, 2.1, 6.0], [0, .8, -.4], [*[p for l in range(4) for i in range(6) for p in pc(-2.75 + i * 1.1, 1.2 - l * 1.0, 0, .9, 56.2 + (l * 6 + i) * .15)], host("padrao", [.05, .02, 2.0], (0, "parado"), (57.2, "apontando"), scale=.9, lit=.45)], bx(8, 6.4, "#3E3A36"), FRIO | dict(focus=[0, .7, -.4]), **R, fov=33, blur=.8)
seq(c, ("morando", 65.6, "c_moto", *A1), ("atlanta", 70.9, "gwcc", *A3), ("konami", 74.9, "konami", (.5, .3, 1.0), (.5, .22, 1.3)), ("problema", 79.8, "s1_44", (.5, .5, 1.0), (.5, .5, 1.3)), ("metros", 83.2, "s1_20", (.5, .5, 1.3), (.5, .4, 1.05)))
c.tx = [T(6.2, 8.2, "Quantas pessoas?", size=52), T(8.35, 9.35, "Uma", size=56, color="secondary"), T(9.8, 11.8, "Takayoshi Sato", eyebrow="Desenhista", size=48), T(12.1, 15.0, "Letras e arquivos", size=50), T(20.7, 22.8, "O computador da época", size=44), T(23.1, 24.8, "Sem crédito nenhum", size=48, color="secondary"), T(27.3, 29.0, "4 segundos de filme", size=46, position="top"), T(40.1, 43.0, "Queriam um supervisor", size=44), T(59.4, 61.1, "150 computadores", size=52, color="secondary"), T(61.6, 65.2, "Mais de 2 anos", size=52), T(65.9, 68.8, "Atlanta, 1998", size=52), T(69.0, 70.7, "Aplausos", size=56, color="secondary"), T(72.3, 74.7, "Agora acreditam", size=50), T(80.0, 82.9, "A poucos metros dali", size=46)]
c.so += [S("impacto", 8.4, volume=.7), S("clique", 15.6), S("toque", 18.7), S("passagem", 28.0), S("passagem", 31.2), S("clique", 33.4), S("clique", 35.2), S("clique", 36.3), S("carimbo", 48.4), S("impacto", 51.9, volume=.7), S("subida", 56.2, durationMs=2500), S("toque", 69.0), S("vento", 79.9, durationMs=2800)]
c.salva()

# 4 ================================================================ dez metros de luz
c = Cap(4, 92.7, dict(already=4)); pay(c, (1, 53.8))
painel = [bloco([4.4, 2.5, .08], [0, 1.45, -.9], "#C9B48A"), bloco([4.1, 2.2, .04], [0, 1.45, -.84], "#3E4A66"), bloco([1.1, 1.5, .03], [-1.1, 1.12, -.81], "#8A5A44"), bloco([.9, 1.1, .03], [.2, .92, -.81], "#6E7A5A"), bloco([1.0, 1.7, .03], [1.35, 1.2, -.81], "#7A6A8E"), bola(.2, [1.6, 2.3, -.82], "#FFE9B0", glow=.7), *[bloco([.18, .22, .02], [x, y, -.78], "#FFD27A", glow=.7) for x, y in ((-1.3, 1.4), (-.9, 1.4), (.2, 1.1), (1.15, 1.6), (1.55, 1.6))]]
anda_h = dict(moves=mv((0, -1.5, .02, .2), (5.8, 1.2, .02, .2)))
c.maq("foto_pronta", 6.0, [-1.3, 1.6, 5.4], [.2, 1.4, 4.6], [0, 1.15, 0], [*painel, *[bloco([.08, 2.5, .08], [d * 2.1, 1.25, -1.1], "#8A6A44") for d in (-1, 1)], dict(host("explorador", [-1.5, .02, .2], (0, "parado"), scale=1.0, lit=.5), **anda_h)], bx(6, 3.6, "#5A4E48"), SALA | dict(focus=[0, 1.1, 0]), **R, **F31)
cam3 = [bloco([.5, .36, .7], [1.7, 1.35, 1.0], PRETO), cil(.14, .3, .14, [1.45, 1.35, .7], "#4A5056", tilt=[dict(atMs=0, value=P2)]), *[cil(.03, 1.2, .03, [1.7 + d * .2, .6, 1.0], "#8E9AA6", tilt=[dict(atMs=0, value=d * .2)]) for d in (-1, 0, 1)], bola(.22, [1.7, .24, 1.35], "#3A3F45"), *[bola(.05, [1.7, round(.35 + i * .12, 2), round(1.32 - i * .03, 2)], "#C9CCD2") for i in range(8)]]
c.maq("camera", 12.2, [2.6, 2.0, 5.6], [.9, 1.7, 5.0], [.2, 1.1, 0], [*painel, *cam3, host("explorador", [-.7, .02, .2], (0, "parado"), scale=1.0, lit=.5), CARTAZ("PRESA", 1.7, 1.86, 1.0, .9, .34, 140)], bx(6, 4.2, "#5A4E48"), SALA | dict(focus=[0, 1.1, 0]), **R, **F31)
seq(c, ("cidade", 15.6, "s1_27", *A1), ("cidade2", 18.8, "s1_03", *A3))
c.pag("mapa", 21.9, "mapa", [0, .2, 2.0], [.1, .05, 1.4], [0, .1, 0])
seq(c, ("ps1", 27.5, "ps1", (.5, .5, 1.0), (.5, .5, 1.3)))
brota = [p for i, (x, cor) in enumerate([(-2.4, "#A9927A"), (-1.2, "#8E9A94"), (0, "#B98A6A"), (1.2, "#8A8F99"), (2.4, "#A08A9E")]) for p in anda([bloco([1.05, 1.7 + .3 * (i % 3), .8], [x, .87 + .15 * (i % 3), -1.0], cor), *[bloco([.18, .24, .02], [x + q, h, -.58], "#FFD27A", glow=.6) for q in (-.25, .25) for h in (.6, 1.1, 1.5)]], (27.6 + i * .7, 0, -2.6, 0), (27.9 + i * .7, 0, .12, 0), (28.05 + i * .7, 0, 0, 0))]
c.maq("brota", 35.4, [-2.0, 1.6, 6.6], [.3, 1.4, 5.4], [0, 1.0, 0], [*brota, host("jornalista", [.2, .02, 1.0], (0, "parado"), (28.8, "em_panico"), (32.8, "parado"), scale=1.0, lit=.45), bloco([7.6, .03, 1.4], [0, .03, .9], "#3A3F46")], bx(7.8, 4.6, RUA), NEVOA, **R, **F31)
c.maq("lanterna", 41.9, [-2.6, 1.9, 7.2], [-.2, 1.6, 6.3], [.1, .85, 0], [host("explorador", [-2.0, .02, 0], (0, "apontando"), scale=1.0, lit=.45, rotationY=.6), *[bloco([.5, .02, 1.6], [round(-1.5 + i * .55, 2), .04, 0], c_, glow=g) for i, (c_, g) in enumerate([("#FFF1C4", .9), ("#F2DDA0", .7), ("#C9B47A", .5), ("#8A7A50", .3), ("#4A4430", .1)])], CARTAZ("10 m", 1.2, 1.1, -.5, 1.1, .46, 180, "#8E5A1C", fromMs=k(39.1)), lz(0, -1.2, .9, .6, 7, 3, "#FFE9B0"), *piramide(2.75, -.4, .95)], bx(7.6, 3.4, "#24242A"), BREU, **R, **F31)
seq(c, ("dia", 46.0, "s1_26", *A1), ("noite", 48.3, "s1_39", *A2), ("esconde", 52.2, "s1_04", *A3), ("limite", 56.3, "s1_01", (.5, .55, 1.4), (.5, .5, 1.0)), ("presente", 61.8, "c_harry", (.5, .42, 1.05), (.5, .38, 1.35)), ("textura", 66.5, "s1tex", (.5, .22, 1.25), (.5, .3, 1.0)), ("comum", 70.1, "s1enfer", *A1), ("naove", 73.3, "s1_28", (.5, .5, 1.0), (.5, .5, 1.45)))
c.maq("radio", 81.2, [-1.6, 1.6, 4.9], [.2, 1.4, 3.9], [.1, 1.25, 0], [*radio(0, .1, .2, 1.05, (76.6, 81.0)), lz(0, 0, 1.7, 1.4, 7, 4, "#FF7A5A", fromMs=k(76.6)), *[dict(i, fromMs=k(79.4)) for i in anda([cil(.3, 1.9, .5, [2.0, 1.0, -1.5], "#4A4552"), bola(.34, [2.0, 2.1, -1.5], "#4A4552")], (79.4, .8, 0, -.6), (81.4, 0, 0, 0))]], bx(6, 4.4, RUA), NEVOA | dict(focus=[0, 1.2, 0]), **R, **F31)
seq(c, ("vem", 83.1, "s1grey", (.5, .55, 1.0), (.6, .6, 1.35)))
c.maq("alarme", 88.4, [1.7, 1.8, 6.0], [-.1, 1.5, 5.0], [0, .9, 0], [bloco([1.3, .34, 2.0], [-1.4, .2, .1], "#8A6A4E"), bloco([1.2, .16, 1.9], [-1.4, .44, .1], "#E9E4D4"), bloco([1.3, 1.0, .1], [-1.4, .6, -.95], "#6B4830"), bloco([.8, .14, .4], [-1.4, .58, -.65], "#FFFFFF"), host("padrao", [-1.4, .5, .2], (0, "em_panico"), scale=.85, lit=.4), bloco([.12, 2.6, 2.4], [.2, 1.3, -.3], "#5A5262"), modelo("lp.sedan", [1.9, .02, 0], .85, .3), CARTAZ("3:00", -1.4, 2.1, -1.2, 1.0, .42, 170), *giro_(83.3, 88.2, 1.9, 1.2, .5), bloco([6.8, 3, .1], [0, 1.5, -1.5], "#2E3446")], bx(6.8, 4, "#3A3840"), FRIO, **R, **F31)
seq(c, ("lembre", 92.7, "s1_02", (.5, .55, 1.35), (.5, .5, 1.0)))
c.tx = [T(3.6, 5.8, "Uma foto pronta", size=50, position="top"), T(14.2, 16.4, "Uma cidade inteira", size=50), T(19.1, 21.7, "“Um desafio perigoso”", size=46), T(22.1, 24.4, "Não aguentava", size=54), T(24.8, 27.2, "Só o que está perto", size=48, color="secondary"), T(44.4, 45.9, "De dia: névoa", size=52), T(46.3, 48.1, "De noite: escuridão", size=48), T(53.9, 56.1, "Limite da máquina", size=52, color="secondary"), T(62.3, 66.2, "“Névoa”, em japonês", eyebrow="Imagem guardada na demo", size=46), T(66.8, 69.8, "O monstro que você vê", size=46), T(71.0, 73.1, "O que você não vê", size=48, color="secondary"), T(75.4, 78.4, "O rádio de bolso", size=48, position="top"), T(90.3, 92.4, "Alguém vai tirar", size=50, color="secondary")]
c.so += [S("toque", 3.5), S("passagem", 14.0), S("clique", 27.8), S("clique", 28.5), S("clique", 29.2), S("clique", 29.9), S("clique", 30.6), S("clique", 35.6), S("impacto", 46.2, volume=.6), S("impacto", 53.8), S("vento", 70.3, durationMs=2800), S("impacto", 79.5, volume=.7), S("toque", 83.3), S("vento", 88.6, durationMs=3500)]
c.salva()

# 5 ================================================================ a música que parecia defeito
c = Cap(5, 64.4, dict(already=4, alreadyPaid=[1]))
seq(c, ("yamaoka", 7.7, "yama", (.4, .4, 1.0), (.42, .36, 1.4)))
caixa = lambda x, z, e=1.0: [bloco([.7 * e, 1.5 * e, .6 * e], [x, .02 + .75 * e, z], "#2A2B30"), disco(.24 * e, .05, [x, .5 * e, z + .31 * e], "#8E9AA6"), disco(.14 * e, .05, [x, 1.1 * e, z + .31 * e], "#8E9AA6")]
c.maq("noescuro", 13.4, [-1.8, 1.6, 5.4], [.2, 1.4, 4.3], [0, 1.0, 0], [*caixa(-2.1, -.4, 1.2), *caixa(2.1, -.4, 1.2), *mesa(0, .5, 2.0, .7, .55, "#3E4A56"), *[bloco([.14, .03, .3], [round(-.8 + i * .16, 2), .6, .55], "#F4F0E4") for i in range(11)], host("padrao", [0, .02, -.2], (0, "parado"), scale=1.1, lit=.35), *tv(1.0, 1.35, -1.1, .7, untilMs=k(7.9)), *risco(1.0, 1.75, -.7), bloco([6.8, 3, .1], [0, 1.5, -1.55], "#2E3040")], bx(6.8, 4, "#2A2B30"), BREU | dict(ambient=.7), **R, **F31)
seq(c, ("fabrica", 17.5, "esc1", *A4))
c.motion("metal", 20.6, P("Espectro", .5, .5, 1.5, barras=36, largura=760, altura=300, cor="#D98A4A"))
seq(c, ("mostrou", 24.6, "eq03b", (.5, .22, 1.0), (.45, .18, 1.15)))
c.motion("defeito", 27.1, P("CascataErros", texto="O som está com defeito?", titulo="ERRO", qtd=10))
c.motion("explica", 32.9, P("Baloes", .5, .5, 1.4, itens=[dict(texto="Isso é defeito?", lado="e", emMs=200), dict(texto="Isso é a música", lado="d", emMs=c.r(29.3))], largura=600, corpo=38), **R)
seq(c, ("escreveu", 37.0, "yama2", (.5, .5, 1.0), (.5, .42, 1.3)), ("lugar", 41.2, "s1_57", *A1), ("silencio", 46.9, "s1_22", (.5, .4, 1.0), (.5, .3, 1.35)), ("ferrugem", 52.1, "s1_32", *A3), ("tango", 54.9, "tango2", (.4, .6, 1.05), (.35, .65, 1.4)), ("baires", 57.2, "tango", *A1), ("nadamais", 60.1, "s1ave", *A2), ("aula", 64.4, "s1_16", (.5, .5, 1.0), (.5, .42, 1.4)))
c.tx = [T(.4, 2.6, "Sem músico", size=54), T(4.1, 7.4, "Akira Yamaoka", eyebrow="Técnico de som", size=50), T(10.2, 13.0, "Sem ver as cenas", size=48), T(14.6, 17.2, "Frio. Enferrujado.", size=52), T(23.1, 24.5, "Ninguém elogiou", size=50), T(33.8, 36.8, "Sem música de fundo", size=48), T(37.4, 40.9, "O som do lugar", size=52, color="secondary"), T(45.5, 46.7, "O silêncio", size=56, color="secondary"), T(52.2, 54.7, "Um tango", size=56, color="secondary"), T(55.2, 57.0, "Buenos Aires", size=54), T(60.4, 63.4, "Uma coisa na escola", size=50)]
c.so += [S("clique", 7.9), S("motor", 13.6, durationMs=3500, volume=.6), S("impacto", 17.6, volume=.6), S("impacto", 18.9, volume=.6), S("impacto", 24.8), S("clique", 29.3), S("impacto", 52.2), S("toque", 60.4)]
c.salva()

# 6 ================================================================ a escola do schwarzenegger
c = Cap(6, 92.3, dict(already=4, alreadyPaid=[1])); pay(c, (2, 46.9))
c.pag("mapa", 3.6, "mapa", [.1, .1, 1.1], [-.05, .15, 1.5], [0, .1, 0])
c.globo("mundo", 9.5, gc((3.6, 139.7, 36, .9, 0), (6.0, 180, 45, 1.5, 0), (9.6, 230, 45, 1.4, 0)), (-170, 10), pins=[pin(TOQ, "Tóquio", 3.8)])
c.globo("chicago", 15.1, gc((9.5, -110, 42, 1.0, 0), (13, -88, 41.5, .34, 0), (15.2, -87.6, 41.8, .3, 0)), (-95, 15), pins=[pin(CHI, "Chicago", 12.4)])
fitas = [p for i in range(24) for p in (bloco([.7, .13, .42], [round(-2.0 + (i % 4) * .78 + (.06 if i // 4 % 2 else 0), 2), round(.09 + (i // 4) * .15, 2), .2], ("#D3342B", "#26332E", "#4C8FD6", "#F2C230", "#8E5CFF", "#E9E4D4")[(i * 5) % 6]),)]
c.maq("filmes", 18.5, [-1.6, 1.5, 5.0], [.2, 1.3, 4.0], [.1, .85, 0], [*fitas, *mesa(1.8, .1, 1.2, .8, .45), *tv(1.8, .48, .1, .9, "#FFC98A"), bloco([6.4, 3, .1], [0, 1.5, -1.3], "#5A4A5E"), CARTAZ("FILMES", -.85, 1.55, -.3, 1.7, .44, 160)], bx(6.4, 3.4, "#4A3E44"), SALA, **R, **F31)
seq(c, ("ruas", 21.0, "s1policia", *A1), ("bares", 24.0, "s1_08", *A3))
c.pag("mapaesc", 26.8, "mapaesc", [.1, .15, 2.3], [0, .05, 1.7], [0, .05, 0])
seq(c, ("midwich", 30.2, "s1_14", *A4), ("choro", 33.7, "s1_24", (.5, .5, 1.0), (.55, .55, 1.4)))
c.motion("iguais", 42.1, P("ListaRiscada", .5, .5, 1.25, itens=[dict(texto="a recepção", emMs=c.r(35.5)), dict(texto="a enfermaria", emMs=c.r(36.6)), dict(texto="os cartazes", emMs=c.r(37.6)), dict(texto="o cachorro branco", emMs=c.r(40.2))]))
seq(c, ("filme90", 46.9, "arnold2", (.5, .4, 1.0), (.55, .38, 1.5)))
CLARA = dict(key="#FFE9C0", rim="#BFE0FF", background="#3A3020", ambient=1.0, angle=.9, beam=.02, focus=[0, .9, 0])
c.maq("jardim", 53.5, [-1.9, 1.9, 7.0], [.3, 1.7, 6.2], [0, 1.25, 0], [*sala_aula(True), *civil(0, -.4, "#5B6B7A", 2.5, 3)], bx(6.8, 4.4, "#C79A5E"), CLARA, **R, **F31)
seq(c, ("astoria", 59.6, "astoria", (.55, .6, 1.05), (.6, .55, 1.5)), ("nunca", 62.0, "s1_16", *A2))
c.maq("vazia", 67.3, [-1.9, 1.7, 6.2], [.3, 1.5, 5.0], [0, 1.0, 0], [*sala_aula(False), lz(0, .8, 1.4, .8, 5, 4, "#FF6A4A")], bx(6.8, 4.4, "#3A2E28"), BREU, **R, **F31)
seq(c, ("sonho", 71.2, "s1_10", *A1), ("olson", 74.7, "olson", *A3))
c.motion("vendas", 78.0, FI(c, "disco", 400, 400, None, x=.3, e=1.05), P("Contador", .7, .5, 1.05, valor=2, rotulo="milhões de cópias", durMs=1200, largura=460))
seq(c, ("surpreso", 84.2, "eq99", (.5, .4, 1.2), (.5, .37, 2.0)), ("saiu", 87.5, "eq98", *A2), ("ficaram", 92.3, "eq01", (.5, .3, 1.15), (.5, .28, 1.0)))
c.tx = [T(3.8, 5.6, "Feita no Japão", size=50), T(18.8, 20.9, "A América do cinema", size=46), T(26.9, 30.0, "Escola Midwich", size=52), T(42.4, 44.1, "Está em outro lugar", size=48), T(44.4, 46.7, "Um filme de 1990", size=50), T(47.0, 49.0, "Um Tira no Jardim de Infância", size=40, position="top", color="secondary"), T(53.8, 57.2, "Astoria, Oregon", eyebrow="Onde o filme foi gravado", size=48), T(59.8, 61.8, "Nunca explicaram", size=50), T(64.7, 67.0, "Sem as crianças", size=50, position="top", color="secondary"), T(71.4, 74.4, "Esta casa existe", eyebrow="Maine, Estados Unidos", size=48), T(79.6, 82.2, "Surpreso", size=56), T(82.5, 84.0, "E saiu", size=56, color="secondary"), T(87.8, 91.8, "Os outros ficaram", size=52)]
c.so += [S("passagem", 5.9), S("toque", 12.4), S("clique", 35.5), S("clique", 36.6), S("clique", 37.6), S("clique", 40.2), S("impacto", 46.9), S("impacto", 63.4), S("vento", 64.0, durationMs=3000), S("toque", 74.9), S("impacto", 82.5, volume=.6)]
c.salva()

# 7 ================================================================ a carta da esposa morta
c = Cap(7, 80.9, dict(already=4, alreadyPaid=[1, 2]))
c.motion("aviso", 7.0, P("Carimbo", .5, .42, 1.6, texto="SPOILER", cor=VM, corpo=110, giro=-6), P("Faixa", .5, .74, 1.0, titulo="FINAL DO SEGUNDO JOGO", largura=760))
seq(c, ("james", 10.0, "r9", (.5, .5, 1.0), (.5, .45, 1.25)))
c.motion("carta", 16.2, P("Trecho", .5, .5, 1.1, antes="No meu sonho, vejo aquela cidade.", frase="Estou esperando por você.", depois="", marcaMs=c.r(13.4), corpo=44), **R)
seq(c, ("mary", 19.3, "a_mary", (.5, .42, 1.0), (.5, .38, 1.3)))
c.motion("livro", 26.0, FI(c, "crime", 400, 560, "Crime e Castigo, em russo", e=1.0, zoom=1.0))
seq(c, ("dosto", 31.5, "dosto", (.5, .35, 1.1), (.5, .28, 1.6)), ("seita", 36.1, "s1_17", *A2))
c.motion("olho", 39.0, P("Olho", .5, .5, 1.8, pisca=[900, 2100], tamanho=360, cor="#B7C6CF"))
seq(c, ("constroi", 43.0, "s2_16", *A4), ("cadaum", 46.5, "s2_17", *A1), ("carrega", 49.3, "a_espelho", *A3))
c.motion("fita", 54.3, P("Fita", estado="PLAY", canto="SP 0:00:14", children=c.fig("s2_47", .5, .45, 1.1)))
seq(c, ("doenca", 56.5, "a_mary", (.5, .4, 1.3), (.5, .36, 1.7)), ("foiele", 58.0, "r1", (.55, .45, 1.0), (.6, .42, 1.3)), ("tudo", 61.0, "s2_43", *A2), ("monstros", 65.1, "s2a_08", (.5, .5, 1.0), (.5, .5, 1.25)), ("verdade", 67.1, "s2a_07", (.6, .45, 1.0), (.65, .42, 1.3)))
c.motion("raro", 70.5, FI(c, "capa2", 400, 500, "2001", e=1.05))
andar = [p for i in range(4) for p in (bloco([2.2, .08, 1.2], [-1.2, .06 + i * .62, -.3], "#8E9AA6"), bloco([2.2, .56, .06], [-1.2, .36 + i * .62, -.88], "#4A4E62"), bloco([.06, .56, 1.2], [-2.3, .36 + i * .62, -.3], "#4A4E62"))]
c.maq("vilao", 75.2, [2.2, 1.8, 6.6], [.6, 1.4, 5.0], [.1, 1.2, 0], [*andar, CARTAZ("VAZIO", -1.2, 2.24, .2, 1.1, .34, 130, fromMs=k(71.6)), *mesa(.5, .2, .8, .6, .45), *tv(.5, .48, .2, .7, "#A9B4C0"), host("padrao", [1.75, .02, .5], (0, "segurando"), scale=1.1, lit=.5, flip=True), bloco([.34, .1, .2], [1.75, .78, .98], "#C9CCD2"), lz(0, 1.75, 1.8, 1.2, 8, 3, "#FF5A3A", fromMs=k(73.0)), bloco([7, 3.4, .1], [0, 1.7, -1.5], "#3A3C4E")], bx(7, 4, "#3E3A40"), SALA, **R, **F31)
seq(c, ("castigo", 80.9, "r18", (.5, .45, 1.0), (.55, .4, 1.4)))
c.tx = [T(7.4, 9.7, "Silent Hill 2", eyebrow="2001", size=50), T(16.4, 19.0, "Morta há 3 anos", size=52, color="secondary"), T(26.3, 28.8, "Dostoiévski", eyebrow="Crime e Castigo", size=50), T(29.2, 31.3, "A culpa", size=56, color="secondary"), T(32.7, 35.8, "O mal vinha de fora", size=48), T(41.1, 42.8, "Ela constrói", size=52), T(43.8, 46.3, "Uma cidade para cada um", size=44), T(46.7, 49.0, "O que ele carrega?", size=50), T(54.5, 56.3, "Não foi a doença", size=50), T(56.7, 57.9, "Foi ele", size=56, color="secondary"), T(65.3, 66.9, "Eles eram a verdade", size=48, color="secondary"), T(77.2, 80.3, "Só para ele", size=54)]
c.so += [S("carimbo", .3), S("toque", 13.4), S("impacto", 17.1, volume=.7), S("impacto", 29.1, volume=.6), S("clique", 51.5), S("impacto", 56.7), S("impacto", 65.3, volume=.7), S("impacto", 73.1), S("subida", 75.6, durationMs=2500)]
c.salva()

# 8 ================================================================ o carrasco
c = Cap(8, 86.4, dict(already=4, alreadyPaid=[1, 2]))
c.motion("ito", 5.4, P("Dossie", .5, .5, 1.12, codigo="TEAM SILENT", foto=c.fig("ito", .5, .45, 1.0), linhas=[dict(rotulo="Nome", valor="Masahiro Ito"), dict(rotulo="Função", valor="criar os monstros")], carimbo="CRIATURAS"), **R)
masc = lambda x, cor: [*civil(x, 0, "#5E5A66", 2.0, 3), bloco([.36, .42, .1], [x, 1.42, .26], cor), *[bola(.035, [x + d, 1.46, .32], PRETO) for d in (-.08, .08)]]
c.maq("mascaras", 8.7, [-1.6, 1.6, 5.4], [.2, 1.4, 4.4], [0, 1.1, 0], [*masc(-1.5, "#E9E4D4"), *masc(0, "#C9A24B"), *masc(1.5, "#9FB4A8"), *[p for i, x in enumerate((-1.5, 0, 1.5)) for p in risco(x, 1.4, .6, .8, fromMs=k(6.6 + i * .5))], bloco([6.4, 3, .1], [0, 1.5, -1.3], "#4A4656")], bx(6.2, 3.4, "#3A363C"), SALA, **R, **F31)
c.maq("capacete", 13.0, [-1.8, 1.9, 5.0], [.4, 1.7, 3.9], [0, 1.55, 0], [*piramide(-.2, 0, 1.3), bloco([6.4, 3.6, .1], [0, 1.8, -1.4], "#5A4038")], bx(6, 3.6, "#3A2E28"), dict(SALA, ambient=.9, focus=[0, 1.6, 0]), **R, **F31)
seq(c, ("ph1", 15.9, "r41", (.6, .4, 1.0), (.62, .35, 1.35)), ("tiger", 21.5, "tiger", (.45, .5, 1.0), (.4, .45, 1.5)), ("tiger2", 23.7, "tiger2", *A3), ("nome", 27.2, "phcos", (.5, .25, 1.0), (.5, .2, 1.35)), ("mundo", 31.6, "r21", *A1), ("carrasco", 35.8, "r8", (.5, .5, 1.0), (.5, .4, 1.25)), ("quadro", 39.0, "s2_30", (.55, .35, 1.1), (.6, .28, 1.5)), ("punir", 41.4, "s2_37", *A4))
c.maq("some", 46.5, [2.0, 1.7, 6.0], [-.1, 1.5, 4.9], [0, 1.1, 0], [*piramide(.9, -.2, 1.15, untilMs=k(45.0)), host("explorador", [-1.1, .02, .2], (0, "em_panico"), (42.8, "parado"), scale=1.05, lit=.45), bloco([6.8, 3.2, .1], [0, 1.6, -1.6], "#4A3A34"), lz(0, .9, 2.4, 1.0, 9, 5, "#FF6A4A", untilMs=k(45.0))], bx(6.6, 4, "#3A2E28"), dict(BREU, ambient=.75), **R, **F31)
seq(c, ("umhomem", 51.2, "a_james", (.55, .42, 1.0), (.6, .38, 1.35)))
c.motion("frase", 55.7, P("Trecho", .5, .5, 1.15, antes="Masahiro Ito, sobre a criatura:", frase="eu desenhei só para o James", depois="", marcaMs=c.r(53.6), corpo=48), **R)
seq(c, ("boneco", 60.2, "phman", (.5, .35, 1.0), (.5, .3, 1.12)), ("jogos", 62.9, "r18", *A2), ("filmes", 65.0, "yama3", (.45, .45, 1.0), (.42, .42, 1.5)))
c.maq("kart", 71.8, [-1.8, 1.5, 6.2], [.4, 1.2, 5.0], [.1, .9, 0], [*kart(0, 0, 1.25, (65.0, -4.6, 0, 0), (67.0, -.4, 0, 0), (70.4, .3, 0, 0), (71.9, 4.0, 0, 0)), *[bloco([.5, .04, .16], [round(-3.4 + i * 1.0, 2), .04, 1.0], "#F4F0E4" if i % 2 else VM) for i in range(8)], *[bloco([.5, .04, .16], [round(-3.4 + i * 1.0, 2), .04, -1.0], VM if i % 2 else "#F4F0E4") for i in range(8)], *[modelo("lp.tree_oak", [x, .02, -1.8], 1.2) for x in (-3, -1.4, 1.6, 3.1)], *[bola(.15, [x, .95, .2], OURO, glow=.35) for x in (-2.6, 2.5)]], bx(9, 4.8, "#5A8A4E"), DIA, **R, **F31)
c.motion("post", 78.6, P("Celular", .34, .5, .92, altura=620, children=c.fig("ito", .5, .45, 1.0)), P("Baloes", .7, .5, 1.05, itens=[dict(texto="Queria não ter desenhado o Pyramid Head", lado="d", emMs=c.r(73.4)), dict(texto="Por quê?", lado="e", emMs=c.r(76.2)), dict(texto="...", lado="d", emMs=c.r(77.2))], largura=520, corpo=34), **R)
seq(c, ("guardou", 82.4, "r41", (.62, .35, 1.4), (.6, .4, 1.0)), ("maos", 86.4, "konami", (.5, .35, 1.0), (.5, .22, 1.35)))
c.tx = [T(13.2, 15.7, "Parece doer", size=52), T(18.7, 21.3, "Tiger II", eyebrow="Tanque alemão", size=50), T(21.7, 23.5, "O capacete", size=52, color="secondary"), T(25.2, 27.0, "Coisa Pirâmide Vermelha", size=42), T(27.4, 31.3, "Pyramid Head", size=54), T(32.7, 35.5, "Um carrasco", size=54), T(39.2, 41.2, "Alguém para puni-lo", size=48, color="secondary"), T(48.6, 51.0, "Só para um homem", size=50), T(58.7, 60.0, "Virou boneco", size=54), T(60.4, 62.7, "Outros jogos", size=52), T(63.1, 64.8, "Filmes", size=56), T(68.9, 70.8, "Um kart", size=56, color="secondary"), T(79.4, 82.1, "Ele não contou", size=50), T(83.2, 86.0, "Já tinha outro dono", size=48, color="secondary")]
c.so += [S("carimbo", .5), S("clique", 6.6), S("clique", 7.1), S("clique", 7.6), S("impacto", 11.0), S("motor", 16.0, durationMs=4500, volume=.6), S("impacto", 27.2), S("impacto", 45.0), S("toque", 53.6), S("motor", 65.1, durationMs=6000), S("clique", 73.4), S("clique", 76.2)]
c.salva()

# 9 ================================================================ a cidade muda de dono
c = Cap(9, 74.3, dict(already=4, alreadyPaid=[1, 2]))
seq(c, ("lembra", 3.8, "r5", (.5, .5, 1.0), (.5, .5, 1.3)), ("sh4", 6.7, "sh4b", *A2), ("desfez", 11.2, "eq04", (.5, .45, 1.0), (.5, .4, 1.3)))
c.globo("paises", 15.8, gc((11.2, -20, 46, 1.7, 0), (15.9, -32, 46, 1.9, 0)), (-30, 10), pins=[pin([-1.5, 52.5], "Inglaterra", 12.0), pin([-95, 39], "Estados Unidos", 12.9), pin([16.6, 49.2], "Rep. Tcheca", 13.8)])
seq(c, ("gans", 22.6, "gans", (.5, .16, 1.0), (.5, .14, 1.12)))
c.motion("video", 28.4, P("Fita", estado="REC", canto="37 min", children=c.fig("gans", .5, .14, 1.0)))
seq(c, ("filme", 30.9, "yama3", (.5, .45, 1.0), (.45, .42, 1.35)), ("avary", 33.3, "avary", (.5, .35, 1.0), (.5, .3, 1.25)))
c.globo("centralia", 36.0, gc((33.3, -80, 41, .55, 0), (36.1, -76.4, 40.8, .3, 0)), (-80, 15), pins=[pin([-76.34, 40.8], "Centralia", 33.5)])
r = random.Random(3); mina = [bloco([7, 1.5, 1.6], [0, .77, -.2], "#4A3A30"), bloco([7, .3, 1.62], [0, .62, -.19], "#17181C"), bloco([7, .1, 1.7], [0, 1.57, -.2], "#6E8A52"), *[bola(round(r.uniform(.08, .16), 2), [round(-2.9 + i * .36, 2), round(.62 + r.uniform(-.1, .1), 2), .62], "#FF6A1E", glow=1.6) for i in range(17)], *[dict(p, position=[p["position"][0], p["position"][1] + 1.6, p["position"][2]]) for x in (-2.2, 0, 2.2) for p in casa(x, -.2, .8)], *[lz(0, x, .7, 1.4, 6, 3, "#FF7A2A") for x in (-1.8, 1.8)]]
c.maq("mina", 40.1, [-2.0, 1.7, 6.8], [.3, 1.5, 5.6], [0, 1.1, 0], [*mina, CARTAZ("1962", 0, 1.25, .66, 1.1, .34, 140)], bx(7.6, 4, "#3A3230"), dict(NOITE, focus=[0, 1.1, 0]), **R, **F31)
seq(c, ("racha", 41.3, "cent4", *A1), ("fumaca", 43.0, "cent1", *A3), ("foram", 45.3, "cent6", *A2), ("jura", 50.0, "cent5", (.5, .5, 1.0), (.5, .42, 1.35)), ("dofilme", 53.0, "cent3", (.5, .4, 1.0), (.5, .35, 1.35)))
c.motion("anos", 55.5, P("Rolagem", .5, .48, 1.5, valores=["2006", "1999"], em=[0, c.r(53.8)], rotulo="o jogo veio antes", tamanho=190, cor=OCRE))
c.motion("bilheteria", 59.0, P("Contador", .5, .5, 1.3, valor=100, rotulo="milhões de dólares", durMs=1800, largura=560))
seq(c, ("menos", 63.0, "sh3b", *A2), ("loja", 69.3, "ps4", (.5, .5, 1.02), (.5, .5, 1.3)), ("porta", 74.3, "ptb1", (.5, .5, 1.0), (.5, .42, 1.6)))
c.tx = [T(.4, 3.4, "Alguém ia tirar a névoa", size=46), T(8.3, 10.9, "2004: a equipe se desfaz", size=44), T(18.0, 20.8, "Christophe Gans", eyebrow="Cineasta francês", size=48), T(21.0, 22.4, "Sem resposta", size=52, color="secondary"), T(28.6, 30.7, "2006: o filme", size=50), T(31.1, 33.1, "Roger Avary", eyebrow="Roteirista", size=48), T(43.2, 45.1, "Quase todos foram embora", size=42), T(47.6, 49.8, "A verdadeira?", size=52), T(51.7, 52.9, "Só do filme", size=54, color="secondary"), T(59.3, 62.7, "Cada vez menos interesse", size=44), T(63.9, 66.0, "Agosto de 2014", size=50), T(66.5, 69.0, "Um jogo grátis", size=54, color="secondary"), T(72.1, 74.0, "Duas letras", size=54)]
c.so += [S("toque", 12.0), S("toque", 12.9), S("toque", 13.8), S("clique", 22.7), S("impacto", 27.1, volume=.7), S("vento", 36.2, durationMs=3500), S("impacto", 40.2), S("impacto", 51.7, volume=.6), S("passagem", 53.8), S("impacto", 69.5, volume=.6), S("subida", 71.5, durationMs=2400)]
c.salva()

# 10 =============================================================== duas letras
c = Cap(10, 84.6, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 68.0))
seq(c, ("pt", 2.7, "pta3", (.5, .5, 1.0), (.5, .48, 1.3)), ("corredor", 6.1, "pta2", (.5, .5, 1.0), (.5, .48, 1.4)))
PAR = "#B9AD94"
ele = [bloco([4.6, 1.0, .08], [0, .52, -1.2], PAR), bloco([3.5, 1.0, .08], [-.55, .52, -.1], PAR), bloco([.08, 1.0, 3.2], [2.3, .52, .4], PAR), bloco([.08, 1.0, 2.1], [1.2, .52, .95], PAR), bloco([4.6, .04, 1.1], [0, .05, -.65], "#5E3A2C"), bloco([1.1, .04, 2.1], [1.75, .05, .95], "#5E3A2C"), bloco([.08, .9, .9], [-2.28, .48, -.65], "#7FA3C8", glow=.4), bloco([.95, .9, .08], [1.75, .48, 1.98], "#FF5A3A", glow=.4)]
volta = [(6.2, -2.0, .02, -.65), (8.0, 1.75, .02, -.65), (9.2, 1.75, .02, 1.7), (9.25, -2.0, .02, -.65), (11.0, 1.75, .02, -.65), (12.2, 1.75, .02, 1.7), (12.25, -2.0, .02, -.65), (13.0, -.6, .02, -.65)]
c.maq("volta", 13.0, [-1.6, 5.6, 5.2], [.5, 5.2, 4.9], [.35, .3, .35], [*ele, dict(host("padrao", [-2.0, .02, -.65], (0, "parado"), scale=.62, lit=.6), moves=mv(*volta)), lz(0, 0, 1.8, -.6, 7, 4, "#FFE2A8"), lz(0, 1.75, 1.6, 1.2, 6, 3, "#FF7A5A")], bx(6, 5, "#26242A"), dict(SALA, ambient=.9, focus=[0, .3, .2]), **R, **F31)
seq(c, ("semarma", 16.2, "ptb21", *A4), ("radio", 17.8, "ptb12", *A1), ("lisa", 19.9, "lisa35", (.5, .45, 1.0), (.5, .4, 1.3)))
c.motion("abriu", 23.8, P("Terminal", .5, .5, 1.25, titulo="por dentro do jogo", linhas=[dict(texto="$ mover camera para tras", emMs=c.r(20.8)), dict(texto="✕ Lisa: 1 passo atras do jogador", emMs=c.r(22.4))], largura=820, altura=330, corpo=30), **R)
seq(c, ("lanterna", 26.1, "ptb2", *A1), ("atras", 29.7, "lisa36", (.5, .45, 1.0), (.62, .42, 1.7)))
c.motion("semana", 36.4, P("ListaRiscada", .5, .48, 1.5, itens=[dict(texto="uma semana", emMs=c.r(31.5), riscaMs=c.r(34.1)), dict(texto="poucas horas", emMs=c.r(34.4))]))
seq(c, ("segredo", 39.1, "pta6", (.6, .45, 1.0), (.6, .4, 1.3)))
c.motion("sigla", 41.6, P("Fluxo", .5, .5, 1.25, nos=[dict(id="a", x=170, y=110, texto="P", emMs=50, cor=OURO), dict(id="b", x=600, y=110, texto="playable · jogável", emMs=400, cor="#7FC8E8"), dict(id="c", x=170, y=300, texto="T", emMs=50, cor=OURO), dict(id="d", x=600, y=300, texto="teaser · prévia", emMs=800, cor="#7FC8E8")], ligacoes=[["a", "b"], ["c", "d"]], largura=820, altura=410))
seq(c, ("kojima", 45.6, "kojima", (.7, .4, 1.0), (.75, .38, 1.4)), ("deltoro", 47.4, "deltoro", (.5, .4, 1.0), (.5, .35, 1.25)))
c.motion("milhao", 51.2, P("Contador", .5, .5, 1.3, valor=1000000, rotulo="downloads", durMs=2200, largura=620))
seq(c, ("acabou", 54.7, "pta8", *A2), ("separa", 59.0, "kojima", (.35, .45, 1.5), (.7, .4, 1.1)))
prat = [bloco([5.4, .08, .7], [0, y, -.4], "#8A6A4E") for y in (.5, 1.35, 2.2)] + [bloco([.08, 2.4, .7], [d * 2.7, 1.2, -.4], "#6B4E38") for d in (-1, 1)] + [bloco([.42, .58, .12], [round(-2.3 + i * .51, 2), y + .34, -.3], ("#4C8FD6", "#D3342B", "#3FA35B", "#F2C230", "#8E5CFF")[(i * 3 + j) % 5]) for j, y in enumerate((.5, 1.35)) for i in range(10) if not (j == 1 and i in (4, 5))]
c.maq("loja", 64.8, [-1.7, 1.7, 6.0], [.2, 1.5, 4.8], [0, 1.25, 0], [*prat, *anda([bloco([.75, .7, .16], [0, 1.75, -.28], PRETO), CARTAZ("P.T.", 0, 1.75, -.18, .7, .4, 170, VM)], (59.6, 0, 0, 0), (60.1, 0, 0, .7), (60.9, 0, -1.5, .9), (61.1, 0, -2.9, .9)), CARTAZ("FORA DO AR", 0, 1.72, -.3, 1.05, .3, 90, "#4A4E56", fromMs=k(61.2)), bloco([7, 3.2, .1], [0, 1.6, -1.0], "#4A5262")], bx(6.6, 4, "#4A4640"), LOJA, **R, **F31)
c.motion("anuncio", 72.9, P("Janela", .31, .5, .92, titulo="usado, com P.T. instalado", largura=640, altura=430, children=c.fig("ps4", .5, .5, 1.0)), P("ListaRiscada", .78, .5, .95, itens=[dict(texto="mil dólares", emMs=c.r(68.0)), dict(texto="mil e quinhentos", emMs=c.r(68.7))]), **R)
seq(c, ("graca", 75.3, "ptb5", *A3), ("morta", 77.4, "pta7", *A1), ("erro", 82.4, "s2_06", *A2), ("tiraram", 84.6, "hrua", (.5, .5, 1.0), (.5, .45, 1.3)))
c.tx = [T(.1, 2.4, "P.T.", size=56, color="secondary"), T(9.4, 12.6, "O mesmo corredor", size=48, position="top"), T(13.2, 15.9, "Sem arma. Sem mapa.", size=50), T(17.9, 19.7, "Lisa", size=56), T(26.3, 27.9, "Está atrás de você", size=50, color="secondary"), T(28.1, 29.5, "O tempo todo", size=54), T(36.8, 38.9, "No fim do corredor", size=48), T(44.0, 45.5, "Hideo Kojima", size=50), T(45.7, 47.2, "Guillermo del Toro", size=48), T(51.7, 54.4, "Abril de 2015", size=52), T(57.1, 58.8, "Cancelado", size=56, color="secondary"), T(62.6, 64.6, "Não baixava de novo", size=46, position="top"), T(73.0, 75.1, "Era de graça", size=56), T(75.5, 77.2, "Parecia morta", size=54), T(79.0, 82.1, "O erro de 3 anos antes", size=46), T(82.5, 84.3, "Tiraram a névoa", size=54, color="secondary")]
c.so += [S("impacto", .1), S("passagem", 9.2), S("passagem", 12.2), S("impacto", 18.0), S("clique", 20.8), S("impacto", 22.4), S("vento", 26.2, durationMs=3200), S("passagem", 34.3), S("toque", 39.2), S("impacto", 57.0), S("impacto", 60.9, volume=.7), S("clique", 68.0), S("impacto", 68.7), S("impacto", 82.5)]
c.salva()

# 11 =============================================================== sem a névoa
c = Cap(11, 98.2, dict(already=4, alreadyPaid=[1, 2, 3]))
c.motion("hd", 6.6, FI(c, "hdcapa", 420, 520, "março de 2012", e=1.0))
c.maq("limpa", 13.4, [-1.5, 1.7, 6.2], [.5, 1.5, 5.5], [.4, 1.15, 0], [*mesa(0, 0, 2.2, 1.0, .5), *tv(0, .52, 0, 1.5, "#A9B4C0"), host("cientista", [1.65, .02, .6], (0, "apontando"), scale=1.05, lit=.5, flip=True), dict(bloco([.34, .2, .12], [.5, 1.5, .75], "#F2C230"), moves=mv(*[(6.8 + i * .5, .35 if i % 2 else -.55, 1.45 - .06 * (i % 3), .75) for i in range(13)])), bloco([6.6, 3.2, .1], [0, 1.6, -1.5], "#5A6A7A")], bx(6.4, 3.8, "#5A5048"), SALA, **R, **F31)
c.maq("arquivo", 21.2, [1.9, 1.7, 5.0], [.2, 1.6, 4.1], [0, 1.2, 0], [*gaveta(abre=13.6, rotulo="JOGO FINAL", papel="INACABADO"), bloco([6, 3.2, .1], [0, 1.6, -1.2], "#4A5262")], bx(5, 3.6, "#4A4640"), FRIO, **R, **F31)
c.motion("codigo", 29.0, P("Editor", .5, .5, 1.12, arquivo="versao_velha", codigo="nevoa = 0.2\nsom.atraso = 14\nparede.fim = aberto\nplaca.fonte = ???", msLetra=45, largura=860, altura=420, corpo=32, erro=dict(linha=3, emMs=c.r(26.4), texto="isso já não estava consertado?")), **R)
c.motion("duvida", 32.2, P("Baloes", .5, .5, 1.4, itens=[dict(texto="Isso é defeito?", lado="e", emMs=150), dict(texto="Ou é de propósito?", lado="d", emMs=c.r(30.4))], largura=620, corpo=38), **R)
c.motion("some", 38.6, OD(c, "orua", "hrua", 33.2, 36.0))
c.motion("textura", 41.0, OD(c, "oesc", "hesc", 38.8, 40.2))
c.motion("placa", 46.8, OD(c, "oplaca", "hplaca", 41.8, 43.4))
seq(c, ("borda", 53.6, "hborda", (.3, .6, 1.0), (.0, .7, 1.45)))
FC = [p for i, (x, cor) in enumerate(FAC) for p in fachada(x, 0, 1.35, 1.9 + .25 * (i % 2), cor)]
c.maq("cenario", 59.3, [-1.0, 1.5, 6.6], [2.6, 2.4, -7.6], [0, 1.0, 0], [*FC, *[bloco([.5, .06, .5], [x, .3, -1.0], "#C79A5E") for x in (-1.5, 1.5)], modelo("lp.barrel", [.2, .02, -1.1], .6), CARTAZ("SILENT HILL", 0, 2.5, 0, 2.6, .44, 150, "#26332E")], bx(8, 5, RUA), dict(NEVOA, ambient=1.5), **R, **F31)
seq(c, ("nitida", 63.5, "hd28", *A1), ("menosmedo", 67.6, "hpoco", *A2), ("segredo", 72.7, "s1_01", (.5, .55, 1.35), (.5, .5, 1.0)))
c.motion("resto", 79.8, P("Fluxo", .5, .5, 1.3, nos=[dict(id="n", x=170, y=230, texto="A NÉVOA", emMs=200, cor=OURO), *[dict(id=x, x=640, y=y, texto=x, emMs=c.r(q), cor="#7FC8E8") for x, y, q in (("rádio", 50, 76.2), ("lanterna", 170, 76.9), ("som", 290, 77.8), ("dúvida", 410, 78.4))]], ligacoes=[["n", x] for x in ("rádio", "lanterna", "som", "dúvida")], largura=820, altura=460))
seq(c, ("apagar", 83.9, "s2_16", (.5, .5, 1.35), (.5, .45, 1.0)))
c.motion("conserto", 91.7, P("ListaRiscada", .5, .5, 1.3, itens=[dict(texto="PlayStation 3: corrigido", emMs=c.r(84.4)), dict(texto="Xbox 360: corrigido", emMs=c.r(87.4), riscaMs=c.r(88.2)), dict(texto="quer trocar por outro?", emMs=c.r(89.2))], largura=700))
seq(c, ("chance", 95.0, "r7", *A4), ("lembrava", 98.2, "eq14", (.5, .45, 1.2), (.5, .42, 1.0)))
c.tx = [T(9.9, 11.3, "Só limpar", size=54), T(13.8, 16.6, "Ninguém guardou", size=52, color="secondary"), T(36.5, 38.4, "O que ela escondia", size=48), T(41.4, 44.2, "Comic Sans", size=56, color="secondary"), T(48.9, 51.2, "A borda do mapa", size=52), T(51.5, 53.4, "O fim do mundo", size=54, color="secondary"), T(54.8, 57.0, "Não era uma cidade", size=48, position="top"), T(61.8, 63.3, "Mais nítida", size=54), T(65.8, 67.4, "Menos medo", size=56, color="secondary"), T(70.3, 72.5, "Nasceu de um defeito", size=48), T(80.2, 82.2, "Não era limpar", size=54), T(82.4, 83.7, "Era apagar", size=56, color="secondary"), T(91.9, 94.6, "Dez anos depois", size=52)]
c.so += [S("passagem", 6.8), S("clique", 14.4), S("impacto", 14.8, volume=.6), S("clique", 26.4), S("vento", 32.6, durationMs=3500), S("impacto", 36.3), S("impacto", 41.6, volume=.6), S("impacto", 51.4), S("passagem", 56.0), S("impacto", 66.0, volume=.6), S("toque", 76.2), S("toque", 76.9), S("toque", 77.8), S("toque", 78.4), S("impacto", 82.4), S("clique", 88.2)]
c.salva()

# 12 =============================================================== de volta à névoa
c = Cap(12, 65.5, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("volta", 4.3, "r9", *A4))
c.globo("polonia", 8.7, gc((4.3, 10, 48, .8, 0), (8.8, 19.9, 50.0, .3, 0)), (15, 15), pins=[pin([19.94, 50.06], "Cracóvia", 6.7)])
seq(c, ("nariz", 10.9, "r26", *A1), ("nomes", 13.4, "eq14", (.5, .45, 1.15), (.5, .42, 1.0)), ("yama", 16.8, "yama", (.4, .4, 1.0), (.42, .36, 1.35)), ("carrasco", 19.4, "r21", *A3), ("saiu", 22.6, "r10", *A1))
c.motion("vendas", 28.4, P("Contador", .5, .5, 1.4, valor=6, rotulo="milhões de cópias", durMs=3600, largura=560))
seq(c, ("f1", 31.2, "f4", *A1), ("f2", 33.8, "f2", *A3), ("f3", 36.0, "f14", *A2), ("primeiro", 39.9, "c_harry", (.5, .42, 1.0), (.5, .38, 1.3)), ("fama", 44.6, "strong", *A4), ("refeito", 47.0, "s1_25", *A1), ("hoje", 51.4, "r7", (.5, .5, 1.0), (.5, .45, 1.2)), ("janela", 56.0, "r34", (.5, .5, 1.2), (.5, .5, 1.0)), ("frente", 58.4, "r24", (.6, .5, 1.0), (.6, .5, 1.15)), ("nevoa", 65.5, "r5", (.5, .5, 1.25), (.5, .5, 1.0)))
c.tx = [T(.4, 3.0, "2022: a volta", size=52), T(8.9, 10.7, "Quase ninguém confiou", size=44), T(13.6, 16.5, "O do defeito", eyebrow="Akira Yamaoka", size=50), T(17.0, 19.1, "O do carrasco", eyebrow="Masahiro Ito", size=50), T(19.7, 22.4, "Outubro de 2024", size=50), T(29.6, 32.4, "Silent Hill f", eyebrow="2025", size=52), T(34.0, 35.8, "1 milhão em um dia", size=46, color="secondary"), T(40.0, 43.6, "Hall da Fama, 2026", size=50)]
c.so += [S("toque", 6.7), S("impacto", 13.4, volume=.6), S("impacto", 17.0, volume=.6), S("passagem", 26.2), S("toque", 41.4), S("vento", 51.6, durationMs=4000), S("impacto", 58.5), S("vento", 59.0, durationMs=5500)]
c.salva()
