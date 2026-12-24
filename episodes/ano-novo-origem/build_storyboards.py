#!/usr/bin/env python3
"""Monta os storyboards de ano-novo-origem-c01..c09 (python3 episodes/ano-novo-origem/build_storyboards.py). Kit em kit.py."""
from kit import *
from doc_kit import casa as casinha, muralha

MES = "JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ".split()
AZ, VM, VD, OC, TINTA = "#2B4A6B", "#8E2B2B", "#0F4A2C", "#8E5A1C", "#0D1117"
ROMA, SEGEDA, NUMANCIA, VENEZA, FLOR, PISA, PARIS = [12.48, 41.9], [-1.5, 41.35], [-2.44, 41.81], [12.33, 45.44], [11.25, 43.77], [10.4, 43.72], [2.35, 48.86]
ALEX = [29.9, 31.2]
XS = [-2.42 + i * .44 for i in range(12)]
def pay(c, *p): c.layers["pay"] = [dict(layer=l, atMs=k(a)) for l, a in p]
def imp(c, f, w, h, leg=None, presa="fita", **z): return dict(largura=w, altura=h, presa=presa, children=c.fig(f, **z), **({"legenda": leg} if leg else {}))
def mini(c, f, x=.5, y=.5, zoom=1): return grupo(P("FotoImpressa", 132 / 1280, 142 / 720, **imp(c, f, 216, 140, None, "nada", x=x, y=y, zoom=zoom)))
def cubos(xs, nomes, y=.02, h=.42, cor=AZ, z=0., **a):
    return [o for x, n in zip(xs, nomes) for o in (bloco([.4, h, .5], [x, y + h / 2, z], cor if isinstance(cor, str) else cor(n), **a), placa(n, [x, y + .06, z + .27], .37, .28, 92, TINTA, glow=.45, **a))]
def ALDEIA(): return [o for x, z, h, r in [(-.8, -.3, .42, .2), (-.15, -.75, .5, -.1), (.55, -.4, .4, .3), (.9, .25, .38, -.3), (.1, .1, .55, .1), (-.55, .5, .36, -.2)] for o in casinha(x, z, h, r=r)]
def ESTRADA(): return [bloco([5.6, .03, 1.1], [0, .04, .55], "#7A6648"), *[bloco([.34, .01, .06], [-2.4 + i * .8, .065, .55], "#CDBE9C") for i in range(7)], modelo("lp.tree_oak", [-2.0, .02, -.8], 1.7), modelo("lp.tree_pine", [2.3, .02, -.9], 1.9), modelo("lp.rock_small", [.3, .02, -.5], .3)]
def SETA(ano): return [cil(.05, 1.5, .06, [1.15, .77, -.1], "#5A3E22"), placa("ANO PASSADO", [1.15, 1.32, .0], 1.7, .46, 58, VD, glow=.4), placa(ano, [1.15, .82, .0], 1.0, .4, 80, TINTA, glow=.6)]
def ELEF(x, z, e=1.0, d=1, cor="#8D8F96"):
    """elefante de blocos; d=1 olha para a direita, -1 para a esquerda"""
    esc = "#74767D"
    return [bloco([1.0 * e, .62 * e, .56 * e], [x, .02 + .72 * e, z], cor), bloco([.86 * e, .1 * e, .6 * e], [x, .02 + 1.05 * e, z], "#9E3B2E"),
            *[cil(.11 * e, .46 * e, .12 * e, [x + dx * e, .02 + .22 * e, z + dz * e], esc) for dx in (-.34, .34) for dz in (-.17, .17)],
            bloco([.42 * e, .46 * e, .44 * e], [x + d * .66 * e, .02 + .92 * e, z], cor), *[bloco([.08 * e, .42 * e, .26 * e], [x + d * .56 * e, .02 + .92 * e, z + s * .32 * e], esc) for s in (-1, 1)],
            *[cil(.08 * e - i * .008 * e, .16 * e, .075 * e, [x + d * (.9 + i * .025) * e, .02 + (.82 - i * .15) * e, z], esc) for i in range(5)],
            *[bloco([.26 * e, .05 * e, .05 * e], [x + d * .94 * e, .02 + .74 * e, z + s * .15 * e], "#F0E8D2") for s in (-1, 1)], *[bola(.03 * e, [x + d * .8 * e, .02 + 1.02 * e, z + s * .2 * e], "#15181E") for s in (-1, 1)]]
def SOLD(x, z, *poses, e=.6, flip=False, **a): return host("soldado_romano", [x, .02, z], *(poses or ((0, "parado"),)), scale=e, lit=.14, flip=flip, **a)
TERRA, GRAMA = "#5A4A34", "#33402E"
CLARO = dict(ambient=.48, beam=.12, focus=[0, .5, 0], angle=.66)
FORTE = dict(ambient=.5, key="#FFC98A", focus=[0, .5, 0], angle=.64)

# 1 ================================================================ gancho
c = Cap(1, 56.6, dict(lightAt=[13800, 17500, 20500, 24000]))
c.foto("cesar", 5.4, "cesar", (.5, .2, 1.3), (.5, .17, 1.7), look="contraste")
c.foto("roma", 8.4, "forum2", (.42, .5, 1.05), (.6, .45, 1.2))
c.motion("conta", 13.6, P("Barras3D", .5, .53, 1.25, altura=300, dados=[dict(v=365, rotulo="ano comum", texto="365", cor="#4C8FD6"), dict(v=445, rotulo="46 a.C.", texto="445", cor="#FF5A50")]))
c.motion("q_dez", 17.3, P("Calendario", .5, .56, 1.3, folhas=["SET", "OUT", "NOV", "DEZ"], durMs=c.r(15.6), faixa="MÊS 12"))
c.foto("q_muro", 20.3, "avila", (.4, .4, 1.1), (.55, .38, 1.35))
c.foto("q_menino", 23.8, "carlos", (.5, .3, 1.12), (.5, .27, 1.4))
c.maq("promessa", 28.0, [-1.9, 1.5, 7.4], [.4, 1.6, 6.2], [.2, 1.0, 0], [*ESTRADA(), *SETA("1244"), host("explorador", [-.55, .06, .45], (0, "andando"), (25.8, "apontando"), scale=.82, lit=.14, moves=mv((23.6, -2.1, .06, .5), (25.8, -.55, .06, .45)))], bx(6, 3.4, GRAMA), dict(ambient=.45, beam=.2, focus=[.2, 1, 0], angle=.6), fov=31, blur=1.4)
c.foto("cavalo", 29.8, "cavaleiro", (.55, .32, 1.05), (.55, .3, 1.25))
c.motion("contagem", 32.6, P("Contagem", numeros=["10", "3", "2", "1", "0"], em=[c.r(30.0), c.r(30.9), c.r(31.35), c.r(31.8), c.r(32.2)], tamanho=420))
c.foto("abraco", 39.3, "copa8", (.5, .75, 1.5), (.5, .45, 1.08), look="vivo")
c.globo("silencio", 46.0, gc((39, -60, 5, 1.5, .05), (46.2, 5, 14, 2.0, .05)), [(-20, -23, 39), (30, -23, 46)], clouds=lv((0, .45)), exposure=1.05)
c.foto("escolha", 49.1, "lua", (.5, .45, 1.05), (.5, .42, 1.3))
c.motion("quem", 52.3, P("Suspeitos", qtd=5, texto="QUEM ESCOLHEU?"))
c.pag("parede", 56.6, "cal_frances", [.6, .5, 2.9], [-.1, -.2, 2.1], [.05, .1, 0], [0, -.15, 0])
c.tx = [T(.4, 3.8, "{n} dias", eyebrow="Um ano só", size=64, counter=dict(**{"from": 355, "to": 445}, startMs=k(.5), endMs=k(2.4))), T(5.8, 8.2, "46 a.C.", eyebrow="Roma", size=56), T(9.2, 11.7, "+80 dias", position="top", size=48, color="primary"), T(13.8, 17.1, "Por que dezembro é dez?", position="top", size=38), T(17.5, 20.1, "O que um muro fez?", position="top", size=38), T(20.5, 23.6, "Por que um menino?", position="top", size=38),
        T(41.8, 45.7, "Lá em cima, nada muda", size=42), T(46.4, 48.9, "Natureza ou escolha?", size=44), T(52.6, 56.2, "Pista nº 1", eyebrow="Calendário de 1816", size=48)]
c.so += [S("impacto", 0), S("subida", .7, durationMs=1700), S("impacto", 2.4), S("impacto", 9.2, volume=.6), S("toque", 13.8), S("toque", 17.5), S("toque", 20.5), S("subida", 22.3, durationMs=1700), S("impacto", 24.0), *[S("clique", a) for a in (30.0, 30.9, 31.35, 31.8)], S("impacto", 32.4), S("vento", 39.4, durationMs=6500, volume=.7), S("impacto", 49.2, volume=.7), S("clique", 52.6)]
c.salva()

# 2 ================================================================ o mês dez que é doze
CORM = lambda n: OC if n in MES[8:] else AZ
def NUM(ts): return [placa(str(7 + i), [XS[8 + i], .74, .1], .4, .42, 96, VM, glow=.5, **({"fromMs": k(t)} if t else {})) for i, t in enumerate(ts)]
c = Cap(2, 74.3, dict(already=4)); pay(c, (1, 13.7))
c.pag("nomes", 2.9, "cal_frances", [-.7, -.6, 1.7], [.7, -.65, 1.6], [-.5, -.55, 0], [.5, -.6, 0])
c.maq("meses", 11.3, [2.6, 1.3, 5.6], [1.2, 1.4, 5.2], [1.1, .5, 0], [*cubos(XS, MES, cor=CORM), *NUM([3.8, 6.0, 8.1, 10.2])], bx(5.8, 2.0), CLARO, fov=30, blur=1.0)
c.maq("comeco", 15.9, [-3.0, 1.6, 6.6], [-1.4, 1.6, 6.0], [-.7, .6, 0], [*cubos(XS, MES, cor=CORM), *NUM([0, 0, 0, 0]), placa("INÍCIO", [0, 0, 0], .95, .36, 74, VD, glow=.6, moves=mv((11, XS[2], .76, .1), (13.9, XS[2], .76, .1), (14.7, XS[0], .76, .1)))], bx(5.8, 2.0), CLARO, fov=31, blur=1.0)
c.foto("marte", 22.2, "marte", (.5, .3, 1.02), (.5, .26, 1.3))
c.foto("exercito", 25.9, "luta", (.35, .5, 1.1), (.65, .45, 1.3))
c.motion("somem", 32.0, P("ListaRiscada", y=.5, s=1.4, largura=520, itens=[dict(texto="Janeiro", emMs=c.r(26.3), riscaMs=c.r(30.4)), dict(texto="Fevereiro", emMs=c.r(26.9), riscaMs=c.r(31.0)), dict(texto="Março", emMs=c.r(27.7))]), fundo="papel")
c.foto("inverno", 35.4, "campo_holanda", (.4, .6, 1.05), (.55, .7, 1.25))
c.foto("semnome", 38.8, "floresta_jan", (.6, .55, 1.2), (.45, .5, 1.05))
c.maq("limbo", 45.4, [2.3, 1.6, 6.8], [-.7, 1.5, 5.8], [.0, .8, 0], [modelo("furn.loungeSofa", [-.3, .02, -.4], 1.0), host("padrao", [-.35, .32, .15], (0, "segurando"), (41.2, "em_panico"), (43.3, "parado"), scale=.64, lit=.2), modelo("furn.tableCoffee", [1.35, .02, .6], .42), modelo("lp.cake", [1.2, .44, .6], .32), modelo("lp.watermelon", [1.65, .44, .55], .18), modelo("lp.tree_pine", [-2.0, .02, -.5], 1.8), modelo("furn.lampRoundFloor", [1.0, .02, -.8], 1.5), luz([-1.8, 1.3, .5], "#FFB35C", 4)], rd(2.9, GRAMA), dict(ambient=.45, focus=[0, .7, 0]), fov=31, blur=1.4)
c.foto("fila", 49.1, "janeiro_grav", (.35, .55, 1.05), (.55, .5, 1.25))
c.foto("pedra", 54.1, "inscricao", (.45, .45, 1.1), (.55, .5, 1.35))
c.foto("consules", 59.6, "senadores", (.5, .72, 1.3), (.5, .66, 1.08))
c.motion("posse", 62.3, P("Calendario", .5, .52, 1.35, folhas=["12", "13", "14", "15"], durMs=c.r(61.2), faixa="MARÇO"))
c.motion("troca", 69.8, P("Fluxo", y=.5, s=1.45, largura=860, altura=220, nos=[dict(id="a", x=130, y=110, texto="Nova posse", emMs=c.r(63.0)), dict(id="b", x=430, y=110, texto="Novo chefe", emMs=c.r(63.8)), dict(id="c", x=730, y=110, texto="Novo ano", emMs=c.r(64.6), cor=OURO)], ligacoes=[["a", "b"], ["b", "c"]]))
c.globo("viagem", 74.3, gc((69.5, 12, 42, .9, .1), (74.5, 0, 41, .6, .3)), (20, 5), clouds=lv((0, .15)), exposure=1.1, pins=[pin(ROMA, "Roma", 69.9)], routes=[rota(70.6, 73.6, ROMA, [5, 42.6], SEGEDA)])
c.tx = [T(16.2, 21.9, "Março", eyebrow="O mês de Marte", size=56), T(23.7, 25.7, "Temporada de guerra", size=44), T(35.6, 38.6, "≈ 60 dias", eyebrow="Fora do calendário", size=54), T(41.4, 45.1, "Que dia é hoje?", position="top", size=44), T(46.6, 48.9, "Janeiro", eyebrow="Gravura do século 17", size=48), T(55.3, 59.3, "Os cônsules", eyebrow="Gravura de Mantegna", size=46), T(66.0, 69.5, "Só mudar uma data", position="top", size=42), T(71.6, 74.0, "Destino: Espanha", position="top", size=44)]
c.so += [*[S("impacto", a, volume=.55) for a in (3.8, 6.0, 8.1, 10.2)], S("passagem", 13.8), S("impacto", 14.7), S("impacto", 19.7, volume=.6), S("clique", 30.4), S("clique", 31.0), S("vento", 32.1, durationMs=6500, volume=.8), *[S("clique", a) for a in (60.0, 60.6, 61.2)], *[S("toque", a) for a in (63.0, 63.8, 64.6)], S("vento", 69.9, durationMs=4000, volume=.6)]
c.salva()

# 3 ================================================================ o muro
c = Cap(3, 75.7, dict(already=4, alreadyPaid=[1])); pay(c, (2, 54.2))
c.globo("segeda", 10.6, gc((-2, 6, 40, 1.5, .1), (4, 0, 41, .8, .2), (10.9, -1.4, 41.3, .25, .45)), (20, 5), clouds=lv((0, .2)), exposure=1.1, countries=["Spain"], pins=[pin(SEGEDA, "Segeda", 8.7, size=24)])
c.maq("muro", 16.5, [-3.2, 2.6, 6.2], [1.8, 2.3, 5.8], [0, .4, 0], [*ALDEIA(), *muralha(22, 1.85, k(12.8), 130, falta=(19, 20, 21))], rd(2.7, TERRA), FORTE, fov=31, blur=1.2, reconstruction=True)
c.foto("para", 18.2, "relief", (.5, .35, 1.1), (.5, .32, 1.25))
c.ficha("tratado", 21.6, ["Tratado com Roma", "Hispânia"], "Proibido", [(x, 19.5 + i * .09) for i, x in enumerate("CIDADE NOVA")], "inscricao", size=88)
c.maq("brecha", 28.2, [2.4, 1.6, 6.6], [-.6, 1.5, 5.8], [.0, 1.0, 0], [*[bloco([.6, .5, .4], [-2.1 + i * .62, .27, -.7], PEDRA if i % 2 else "#B9AF9B") for i in range(6)], *[bloco([.6, .5, .4], [-1.8 + i * .62, .78, -.7], "#B9AF9B" if i % 2 else PEDRA) for i in range(4)], host("explorador", [-.85, .02, .3], (0, "parado"), (22.8, "apontando"), (26.2, "pulando"), scale=.8, lit=.16), SOLD(1.15, .3, (0, "apontando"), (24.6, "parado"), e=.84, flip=True), modelo("lp.rock_small", [2.0, .02, .8], .3)], rd(2.8, TERRA), dict(FORTE, focus=[0, .8, 0]), fov=31, blur=1.4, reconstruction=True)
c.maq("sindico", 35.0, [-2.6, 1.5, 7.0], [.6, 1.8, 7.0], [.1, 1.0, 0], [modelo("lp.building_c", [-2.2, .02, -1.3], 2.6), modelo("lp.building_e", [2.4, .02, -1.6], 2.4), host("padrao", [-1.2, .02, .5], (0, "segurando"), (29.6, "apontando"), (33.7, "em_panico"), scale=.76, lit=.18), placa("CONVENÇÃO", [-2.1, .5, .9], 1.05, .4, 62, VD, glow=.3), SOLD(.75, .5, e=.8, flip=True), placa("SÍNDICO", [.75, .02, 1.05], .85, .32, 74, TINTA, glow=.5), *[SOLD(x, z, e=.72, flip=True, fromMs=k(33.4) + i * 130) for i, (x, z) in enumerate([(1.35, -.25), (1.95, .15), (.45, -.65), (1.1, -.95), (1.8, -.75), (2.45, -.35)])]], rd(3.0, "#2F3A33"), dict(ambient=.45, focus=[0, .8, 0], angle=.6), fov=31, blur=1.3)
c.foto("senado", 39.4, "senador", (.5, .22, 1.05), (.5, .2, 1.35), look="contraste")
c.motion("agenda", 46.7, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=6, lat=42, graus=34), dict(atMs=7300, lon=4, lat=41.6, graus=26)], pinos=[dict(em=ROMA, texto="Roma", sub="posse: 15 de março", emMs=300), dict(em=SEGEDA, texto="Segeda", sub="guerra na primavera", emMs=c.r(42.8), lado="esquerda")], rotas=[dict(de=ROMA, ate=SEGEDA, curva=.2, emMs=c.r(41.6), durMs=3600)]))
c.foto("esperar", 50.7, "forum_lorrain", (.5, .5, 1.04), (.6, .5, 1.25))
c.maq("adianta", 55.5, [2.4, 1.6, 6.2], [-1.0, 1.5, 5.0], [-1.0, .6, 0], [*cubos(XS, MES, cor=lambda n: OC if n in ("JAN", "MAR") else AZ), placa("POSSE", [0, 0, 0], .95, .38, 78, VM, glow=.6, moves=mv((50, XS[2], .76, .1), (53.3, XS[2], .76, .1), (54.2, XS[0], .76, .1)))], bx(5.8, 2.0), CLARO, fov=30, blur=1.0)
c.foto("jano", 63.5, "jano_prata", (.5, .5, 1.02), (.5, .47, 1.2))
c.foto("astronomos", 68.0, "astronomos", (.35, .4, 1.05), (.6, .45, 1.3))
c.maq("legioes", 72.8, [-3.0, 1.9, 6.8], [1.0, 1.6, 6.2], [0, .7, 0], [*[SOLD(-2.2 + q * .88 + (f % 2) * .4, .1 - f * .75, (0, "andando"), e=.56 - f * .02) for f in range(3) for q in range(5 + (f == 0))], SOLD(0, 1.05, (0, "andando"), (70.4, "apontando"), e=.78)], bx(6.4, 3.8, TERRA), dict(FORTE, focus=[0, .7, 0]), fov=32, blur=1.3, reconstruction=True)
c.foto("valeu", 75.7, "elefante", (.12, .35, 1.9), (.4, .4, 1.4))
c.tx = [T(4.2, 8.3, "154 a.C.", eyebrow="Espanha", size=56), T(12.6, 16.2, "7 km de muro", position="top", size=44), T(16.8, 18.0, "Parem.", color="primary", size=50), T(25.0, 27.9, "A brecha", position="top", size=46), T(35.4, 39.1, "Guerra", eyebrow="Decisão do Senado", color="primary", size=58), T(47.0, 50.4, "Ou mudar a data?", size=44), T(50.9, 54.0, "153 a.C.", position="top", size=50), T(56.0, 59.4, "Jano", eyebrow="O deus das portas", size=54), T(59.7, 61.5, "O que passou", position="free", x=90, y=330, size=38), T(61.9, 63.3, "O que vem", position="free", x=960, y=330, size=38), T(63.9, 67.8, "Nenhum astro consultado", size=42)]
c.so += [S("vento", .1, durationMs=8000, volume=.6), S("impacto", 8.7), *[S("clique", 12.8 + i * .39, volume=.6) for i in range(8)], S("impacto", 16.7), S("carimbo", 19.5), S("clique", 24.8), S("impacto", 33.5), S("impacto", 35.4), S("vento", 41.6, durationMs=3600, volume=.5), S("subida", 52.4, durationMs=1700), S("impacto", 54.2), S("clique", 59.7), S("clique", 61.9), S("vento", 68.1, durationMs=4500, volume=.5), S("subida", 73.0, durationMs=1800)]
c.salva()

# 4 ================================================================ elefantes
c = Cap(4, 74.9, dict(already=4, alreadyPaid=[1, 2]))
c.foto("nobilior", 2.7, "relief", (.5, .4, 1.3), (.45, .32, 1.1), look="contraste")
c.motion("volta", 7.7, P("Rolagem", .5, .5, 1.5, valores=["1º JAN", "15 MAR ?"], em=[200, c.r(6.2)], rotulo="dia da posse", tamanho=150))
c.foto("tropa", 10.9, "triunfo", (.5, .75, 1.15), (.5, .6, 1.4))
c.motion("fuga", 17.4, P("Mapa", tema="satelite", inclina=22, camera=[dict(atMs=0, lon=-1.8, lat=41.4, graus=5), dict(atMs=6500, lon=-2.1, lat=41.65, graus=3.2)], pinos=[dict(em=SEGEDA, texto="Segeda", emMs=100), dict(em=NUMANCIA, texto="Numância", emMs=c.r(13.8), lado="esquerda")], rotas=[dict(de=SEGEDA, ate=NUMANCIA, curva=.2, emMs=c.r(11.6), durMs=2100)]))
c.foto("emboscada", 19.9, "luta", (.65, .5, 1.6), (.45, .5, 1.3), look="contraste")
c.foto("mortos", 24.2, "batalha", (.5, .5, 1.5), (.5, .55, 1.2))
c.foto("dez", 28.7, "elefante", (.3, .35, 1.25), (.5, .5, 1.02))
MIXC = ["#7A5236", "#8E5A1C", "#4E5A3A"]
MURO = [bloco([.7, .62, .7], [2.5, .33 + j * .64, -1.0 + i * .72], PEDRA if (i + j) % 2 else "#B9AF9B") for j in range(3) for i in range(4)]
c.maq("esconde", 34.4, [-3.0, 1.9, 7.4], [1.2, 1.8, 6.6], [0, .8, 0], [*MURO, *[o for x, z in ((-2.3, -.9), (-1.0, -1.1), (.3, -.9)) for o in anda(ELEF(x, z, 1.05), (31.2, 0, 0, 0), (34.4, .5, 0, .5))], *[SOLD(-2.3 + i * .72, .85, (0, "parado"), (31.6, "andando"), e=.6) for i in range(5)], *[i for j in range(5) for i in anda(pessoa(1.0 + j * .22, 1.0 - .5 * (j % 3), MIXC[j % 3], j, .9), (31.4, 0, 0, 0), (33.6, 1.5, 0, -.2))]], bx(7.4, 4.4, TERRA), dict(FORTE, focus=[0, .6, 0]), fov=33, blur=1.2, reconstruction=True)
c.foto("vitoria", 36.1, "elef_triunfo", (.6, .6, 1.1), (.65, .55, 1.3))
PED = dict(modelo("lp.rock_large", [1.5, 3.4, .1], .62), moves=mv((36.0, 1.9, 3.4, .1), (37.6, 1.8, 3.4, .1), (39.2, 1.25, 1.35, .1), (39.8, 1.9, .3, .9)))
c.maq("pedra", 45.1, [-2.2, 1.5, 6.6], [.9, 1.4, 5.0], [.6, 1.1, 0], [*MURO, PED, *anda(ELEF(.45, .1, 1.35), (36, 0, 0, 0), (39.2, 0, 0, 0), (39.35, 0, -.12, 0), (39.6, 0, 0, 0), *[(41.2 + i * .3, (-.07 if i % 2 else .05), .05 * (i % 2), 0) for i in range(13)]), *[o for j, (x, z) in enumerate(((-1.4, -1.0), (-2.6, .3))) for o in anda(ELEF(x, z, 1.05), (36, 0, 0, 0), (43.0, 0, 0, 0), *[(43.2 + i * .3, (-.08 if i % 2 else .04) - i * .03, .04 * (i % 2), 0) for i in range(7)])], luz([1.2, 1.9, 1.0], "#FF5A3C", 8, 3, fromMs=k(39.2), untilMs=k(42.5))], bx(7.4, 4.4, TERRA), dict(FORTE, focus=[.4, .8, 0]), fov=33, blur=1.3, reconstruction=True)
c.maq("estouro", 50.2, [2.8, 1.7, 7.2], [-.8, 1.6, 6.2], [-.3, .8, 0], [*[o for j, (x, z) in enumerate(((.6, .1), (1.9, -.8), (2.6, .7), (3.6, -.1))) for o in anda(ELEF(x, z, 1.15, -1), *[(45.0 + i * .35, -i * .42, .07 * (i % 2), 0) for i in range(16)])], *[SOLD(-2.9 + i * .62, .9 - .8 * (i % 2), (0, "parado"), (45.9, "em_panico"), e=.62, moves=mv((46.2, -2.9 + i * .62, .02, .9 - .8 * (i % 2)), (49.8, -4.6 + i * .4, .02, 1.3 - .9 * (i % 2)))) for i in range(5)]], bx(8.2, 4.4, TERRA), dict(FORTE, focus=[0, .7, 0]), fov=33, blur=1.3, reconstruction=True)
c.foto("desastre", 53.9, "zama", (.4, .6, 1.4), (.55, .45, 1.08))
c.motion("costume", 63.0, P("Passos", .5, .5, 1.35, corpo=42, cor=OURO, itens=[dict(texto="153 a.C. · 1º de janeiro", emMs=200), dict(texto="152 a.C. · 1º de janeiro", emMs=c.r(55.6)), dict(texto="151 a.C. · 1º de janeiro", emMs=c.r(58.3))]), fundo="escuro")
c.foto("encerrado", 66.2, "coliseu", (.4, .5, 1.05), (.6, .5, 1.25))
c.foto("apagada", 69.9, "ruina_noite", (.5, .5, 1.05), (.45, .42, 1.3), look="escuro")
def cai(i, x): t = 71.6 + (i * 5 % 12) * .13; return dict(tilt=lv((70, 0), (t, 0), (t + .5, (-1) ** i * .5)), moves=mv((70, x, .52, .1), (t, x, .52, .1), (t + .55, x + (-1) ** i * .12, .18, .55 + .09 * (i % 4))))
c.maq("quebra", 74.9, [-2.2, 1.5, 6.4], [1.2, 1.4, 5.6], [0, .4, 0], [bloco([5.4, .26, .6], [0, .15, 0], MAD), *[dict(placa(n, [0, 0, 0], .4, .44, 84, AZ if i % 2 else OC, glow=.4), **cai(i, XS[i])) for i, n in enumerate(MES)]], bx(5.9, 2.8), dict(ambient=.4, focus=[0, .4, 0], angle=.62), fov=31, blur=1.0)
c.tx = [T(.5, 2.5, "O apressado", eyebrow="Cônsul em 153 a.C.", size=44), T(8.1, 10.7, "≈ 30 mil homens", size=48), T(17.7, 19.7, "Emboscada", color="primary", size=50), T(20.2, 24.0, "6 mil mortos", eyebrow="Conta de Apiano", size=50), T(26.6, 28.5, "{n} elefantes", size=54, counter=dict(**{"from": 1, "to": 10}, startMs=k(26.7), endMs=k(27.7))), T(29.2, 31.4, "Surpresa guardada", position="top", size=42), T(50.6, 53.6, "Campanha perdida", eyebrow="Batalha com elefantes, séc. 16", size=44), T(66.6, 69.6, "Idade Média", size=48)]
c.so += [S("impacto", .2, volume=.7), S("impacto", 6.2, volume=.7), S("vento", 11.0, durationMs=5000, volume=.5), S("impacto", 17.7), S("impacto", 20.2, volume=.6), S("subida", 25.2, durationMs=1700), S("impacto", 27.0), S("vento", 31.4, durationMs=2800, volume=.5), S("impacto", 37.6), S("impacto", 39.2), S("impacto", 41.3, volume=.6), S("vento", 45.2, durationMs=4600, volume=1.2), S("clique", 54.2), S("clique", 55.6), S("clique", 58.3), *[S("clique", 71.7 + i * .2, volume=.8) for i in range(7)], S("impacto", 73.0)]
c.salva()

# 5 ================================================================ o calendário quebrado
c = Cap(5, 71.8, dict(already=4, alreadyPaid=[1, 2]))
c.foto("relogio", 3.7, "relogio_sol", (.5, .6, 1.05), (.48, .7, 1.5))
def orb(t0, t1, n=24, r=(1.9, 1.35), q=1.0): return [dict(atMs=k(t0 + i * (t1 - t0) / n), position=[r[0] * math.sin(math.tau * q * i / n), .62, r[1] * math.cos(math.tau * q * i / n)]) for i in range(n + 1)]
c.maq("orbita", 10.5, [-1.8, 3.0, 6.4], [1.4, 2.6, 5.8], [0, .5, 0], [bola(.42, [0, .72, 0], "#FFB03A", glow=2.2), luz([0, 1.0, .3], "#FFB35C", 9, 6), cil(1.98, .02, 1.98, [0, .05, 0], "#3B4654"), cil(1.9, .03, 1.9, [0, .05, 0], "#1C222B"), dict(bola(.17, [0, .62, 1.3], "#4C8FD6", glow=.5), moves=orb(3.4, 10.6, q=.97)), dict(type="light", color="#7FE3F2", intensity=2, distance=2, moves=orb(3.4, 10.6, q=.97))], rd(2.7, "#242A33"), dict(ambient=.3, focus=[0, .5, 0], background="#0B0F1A"), fov=31, blur=.8)
c.foto("sacerdotes", 15.3, "inscricao2", (.4, .45, 1.1), (.55, .5, 1.35))
c.foto("politicos", 20.8, "busto_homem", (.5, .3, 1.02), (.5, .28, 1.3), look="contraste")
c.foto("poder", 24.0, "cipiao", (.35, .4, 1.1), (.3, .35, 1.35))
XE = [-2.7 + i * .42 for i in range(13)]
c.maq("elastico", 34.0, [-2.4, 1.6, 6.6], [1.6, 1.6, 6.2], [0, .7, 0], [*cubos(XE[:11], MES[:11]), *cubos(XE[11:12], ["DEZ"], untilMs=k(32.3)), *cubos(XE[12:], ["+1"], cor=VD, fromMs=k(27.6), untilMs=k(29.4)), placa("AMIGO NO CARGO", [-.6, 1.05, -.1], 2.3, .46, 78, VD, glow=.5, fromMs=k(25.6), untilMs=k(29.4)), placa("INIMIGO NO CARGO", [-.6, 1.05, -.1], 2.5, .46, 78, VM, glow=.5, fromMs=k(29.5))], bx(6.2, 2.2), dict(CLARO, focus=[0, .6, 0]), fov=31, blur=1.0)
c.maq("acrescimos", 37.3, [2.0, 1.4, 6.6], [.4, 1.5, 5.6], [0, 1.0, 0], [*[bloco([3.6, .3 + i * .3, .5], [0, .17 + i * .15, -.7 - i * .5], "#39424E") for i in range(3)], *[modelo(f"lp.blocky_{'abcdef'[(i * 5 + j) % 6]}", [-1.4 + i * .56, .32 + j * .3, -.7 - j * .5], .62) for j in range(3) for i in range(6)], host("padrao", [-.6, .02, .5], (0, "pulando"), scale=.76, lit=.2), placa("+23", [.75, .75, .5], .95, .6, 130, TINTA, color="#FF5A50", glow=1.0)], rd(2.8, "#2E5A33"), dict(ambient=.5, focus=[0, .8, 0]), fov=31, blur=1.4)
c.foto("chefe", 41.5, "cesar", (.5, .3, 1.02), (.5, .2, 1.4), look="escuro")
c.globo("longe", 46.6, gc((41.2, 14, 42, 1.3, .1), (46.8, 20, 38, 1.1, .15)), (30, 0), clouds=lv((0, .12)), exposure=1.15, pins=[pin(ROMA, "Roma", 41.7), pin([4.4, 47.5], "Gália", 42.9, side="left"), pin(ALEX, "Egito", 44.6)], routes=[rota(41.9, 43.0, ROMA, [8.5, 45.5], [4.4, 47.5], cor=RED), rota(43.6, 44.8, ROMA, [21, 37], ALEX, cor=RED)])
c.motion("disparou", 51.3, P("Calendario", .5, .56, 1.3, folhas=["SET", "OUT", "NOV", "DEZ"], durMs=c.r(49.4), faixa="ADIANTADO"))
c.motion("campo", 55.3, P("AntesDepois", camadas=[dict(conteudo=c.fig("harv", .5, .5, 1.05), rotulo="NO CALENDÁRIO"), dict(conteudo=c.fig("trigo_vg", .5, .5, 1.05), rotulo="NO CAMPO")], cortes=[caminho((0, .97), (c.r(52.6), .97), (c.r(53.7), .3), (4000, .22))]))
c.foto("natal", 59.6, "preparo", (.4, .5, 1.05), (.35, .55, 1.3))
c.foto("setembro", 62.8, "estrada", (.5, .5, 1.05), (.55, .4, 1.25), look="vivo")
c.foto("volta", 67.6, "cesar_denario", (.5, .5, 1.0), (.5, .48, 1.2))
c.motion("espera", 71.8, P("Relogio", .5, .5, 1.4, de=1290, ate=1438, durMs=2600, tamanho=420))
c.tx = [T(4.4, 7.1, "355 dias", eyebrow="Ano romano", size=54), T(7.4, 10.2, "365 dias", eyebrow="Volta da Terra", size=54), T(12.2, 15.0, "+1 mês", eyebrow="De vez em quando", size=54), T(17.8, 20.5, "Sacerdote e político", size=42), T(21.4, 23.7, "Mais tempo mandando", size=42), T(38.0, 41.2, "O chefe", eyebrow="Pontífice máximo", size=54), T(47.4, 51.0, "+90 dias", position="top", size=48, color="primary"), T(57.4, 59.4, "Natal", eyebrow="Na folhinha", size=54), T(60.0, 62.5, "Setembro", eyebrow="Na janela", size=54), T(63.3, 67.3, "46 a.C.", eyebrow="César de volta", size=54)]
c.so += [S("clique", .4), S("clique", 1.4), S("impacto", 2.5, volume=.6), S("vento", 3.8, durationMs=6400, volume=.6), S("impacto", 12.2, volume=.6), S("clique", 25.6), S("impacto", 27.6), S("clique", 29.5), S("impacto", 32.3), S("impacto", 34.4, volume=.6), S("impacto", 40.0), S("passagem", 42.0), S("passagem", 43.7), *[S("clique", a) for a in (47.6, 48.4, 49.2)], S("passagem", 52.6), S("impacto", 61.0, volume=.6), S("impacto", 63.0, volume=.6), *[S("clique", 67.9 + i * .5, volume=.6) for i in range(5)], S("impacto", 70.4)]
c.salva()

# 6 ================================================================ por decreto
c = Cap(6, 83.2, dict(already=4, alreadyPaid=[1, 2]))
c.motion("areia", 4.3, P("Ampulheta", .5, .5, 1.4, durMs=4200, tamanho=360))
c.foto("sabios", 7.2, "astronomos", (.7, .5, 1.6), (.55, .45, 1.25))
XF = [-2.95 + i * .42 for i in range(15)]
c.maq("conta", 17.4, [-3.0, 1.7, 7.0], [1.6, 1.6, 6.8], [0, .6, 0], [*cubos(XF[:2], MES[:2]), *cubos(XF[2:3], ["+23"], cor=VM, h=.7, fromMs=k(8.6)), *cubos(XF[3:12], MES[2:11]), *cubos(XF[12:14], ["+67", "DIAS"], cor=VM, h=.7, fromMs=k(11.2)), *cubos(XF[14:], ["DEZ"])], bx(6.8, 2.2), dict(CLARO, focus=[0, .5, 0], angle=.72), fov=33, blur=1.0)
c.motion("total", 23.3, P("Rolagem", .5, .5, 1.7, valores=["355", "378", "445"], em=[100, 500, c.r(18.6)], rotulo="dias", tamanho=170, cor="#FF5A50"))
c.maq("promessa", 27.8, [-2.0, 1.5, 6.4], [.5, 1.5, 5.6], [.1, .95, 0], [modelo("lp.barrel", [1.4, .02, -.2], .95), modelo("lp.barrel", [2.1, .02, .1], .8), modelo("lp.barrels", [.6, .02, -1.0], 1.0), host("padrao", [-.6, .02, .4], (0, "parado"), (25.4, "em_panico"), scale=.82, lit=.18), placa("FALTAM 445", [-.6, 1.95, -.3], 1.8, .46, 70, VM, glow=.6, fromMs=k(25.2))], rd(2.6, GRAMA), dict(ambient=.45, focus=[0, .8, 0]), fov=31, blur=1.4)
c.maq("quatro", 33.1, [-1.8, 1.4, 6.2], [1.0, 1.4, 5.6], [0, .7, 0], [o for i in range(4) for o in (bloco([.8, .5 + (.14 if i == 3 else 0), .7], [-1.5 + i, .27 + (.07 if i == 3 else 0), 0], VD if i == 3 else AZ, fromMs=k((28.6, 29.2, 29.8, 31.4)[i])), placa("366" if i == 3 else "365", [-1.5 + i, .14, .38], .7, .36, 100, TINTA, glow=.6, fromMs=k((28.6, 29.2, 29.8, 31.4)[i])))], bx(5, 2.2), CLARO, fov=30, blur=1.0)
c.motion("celular", 38.1, P("Celular", .5, .52, .9, altura=600, durMs=c.r(38.1), giro=[-14, 10], children=grupo(P("Calendario", .5, .5, .62, folhas=["29", "30", "31", "1º"], durMs=c.r(36.6), faixa="JANEIRO"))), fundo="losangos")
c.foto("estreia", 41.9, "cesar_moeda", (.5, .5, 1.02), (.5, .48, 1.3))
c.foto("cicero", 46.6, "cicero", (.5, .45, 1.02), (.5, .4, 1.25))
c.foto("lira", 50.8, "lira", (.55, .5, 1.1), (.75, .55, 1.55))
c.motion("piada", 57.4, P("Trecho", antes="Amanhã nasce a constelação da Lira.", frase="Sim, por decreto.", depois="Resposta de Cícero, segundo Plutarco", marcaMs=c.r(51.5), corpo=54, largura=900), reconstruction=True)
c.foto("ceu", 61.4, "orion", (.6, .35, 1.3), (.5, .45, 1.05))
c.foto("assassinato", 66.7, "assass", (.28, .5, 1.05), (.42, .55, 1.3))
c.motion("idos", 72.7, P("CartaoData", .5, .5, 1.4, semana="44 a.C.", dia="15", mes="MARÇO"), fundo="escuro")
c.foto("ficou", 76.0, "cesar", (.5, .17, 1.6), (.5, .3, 1.05), look="escuro")
c.foto("ruina", 78.9, "colunata", (.35, .5, 1.05), (.5, .5, 1.2))
c.foto("medieval", 83.2, "horas_paris", (.3, .5, 1.05), (.6, .5, 1.3))
c.tx = [T(5.0, 7.0, "Os sábios", size=46), T(13.2, 17.1, "+90 dias", position="top", size=50, color="primary"), T(20.6, 23.0, "O recorde", position="top", size=44), T(38.4, 41.6, "45 a.C.", eyebrow="Entra em vigor", size=56), T(42.4, 46.3, "Cícero", eyebrow="O orador que não engoliu", size=54), T(46.9, 50.5, "A Lira", eyebrow="Mapa do céu, 1824", size=50), T(57.8, 61.1, "Um manda, outro ignora", size=42), T(62.0, 66.4, "44 a.C.", eyebrow="Painel do século 15", size=54), T(69.0, 72.4, "Antiga data da posse", position="top", size=42), T(79.4, 82.9, "Idade Média", size=50)]
c.so += [S("vento", .1, durationMs=4000, volume=.5), S("impacto", 8.6), S("impacto", 11.2), S("impacto", 13.2, volume=.6), S("subida", 16.9, durationMs=1600), S("impacto", 18.6), S("impacto", 25.2, volume=.6), *[S("clique", a) for a in (28.6, 29.2, 29.8)], S("impacto", 31.4, volume=.6), *[S("clique", a) for a in (34.6, 35.6)], S("impacto", 40.2, volume=.7), S("impacto", 51.5), S("vento", 57.5, durationMs=3600, volume=.5), S("impacto", 63.2), S("carimbo", 67.6), S("vento", 76.1, durationMs=6500, volume=.6)]
c.salva()

# 7 ================================================================ a estrada
c = Cap(7, 93.1, dict(already=4, alreadyPaid=[1, 2]))
c.motion("europa", 4.3, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=8, lat=48, graus=44), dict(atMs=4300, lon=9, lat=46.5, graus=34)], pinos=[dict(em=PARIS, texto="?", emMs=500), dict(em=[-.1, 51.5], texto="?", emMs=900), dict(em=VENEZA, texto="?", emMs=1300), dict(em=FLOR, texto="?", emMs=1700), dict(em=[4.83, 45.76], texto="?", emMs=2100)]))
c.foto("fe", 10.4, "igreja_noite", (.5, .5, 1.25), (.5, .55, 1.6))
c.motion("datas", 21.3, P("Etapas", y=.5, s=1.05, titulo="O ANO VIRA...", passos=[dict(rotulo="no Natal", emMs=c.r(12.9), conteudo=mini(c, "natividade_david", .5, .55, 1.3)), dict(rotulo="25 de março", emMs=c.r(14.3), conteudo=mini(c, "anun_memling", .5, .4, 1.3)), dict(rotulo="na Páscoa", emMs=c.r(18.3), conteudo=mini(c, "ressurreicao", .5, .4, 1.5))]))
c.maq("lembra", 24.2, [2.2, 1.4, 6.6], [.8, 1.5, 5.8], [.3, 1.0, 0], [*ESTRADA(), *SETA("?"), host("explorador", [-.55, .06, .45], (0, "apontando"), scale=.82, lit=.16)], bx(6, 3.4, GRAMA), dict(ambient=.45, beam=.2, focus=[.2, 1, 0], angle=.6), fov=31, blur=1.4)
c.foto("cavalo", 25.9, "cavaleiro", (.45, .3, 1.3), (.55, .4, 1.05))
c.foto("veneza", 30.2, "veneza", (.35, .5, 1.05), (.55, .45, 1.25), look="vivo")
c.foto("veneza2", 35.6, "veneza_rialto", (.5, .5, 1.05), (.45, .45, 1.3))
IT = lambda *cam: dict(tema="satelite", inclina=20, camera=[dict(atMs=a, lon=lo, lat=la, graus=g) for a, lo, la, g in cam])
c.motion("trecho1", 38.9, P("Mapa", **IT((0, 12.0, 44.9, 6), (3300, 11.4, 44.2, 4.2)), pinos=[dict(em=VENEZA, texto="Veneza", sub="1245", emMs=100), dict(em=FLOR, texto="Florença", sub="1244", emMs=c.r(38.0))], rotas=[dict(de=VENEZA, ate=FLOR, curva=.15, emMs=300, durMs=2200)]))
c.foto("florenca", 44.8, "florenca", (.4, .5, 1.05), (.6, .4, 1.3), look="vivo")
c.maq("chegou", 47.8, [-1.6, 1.6, 7.0], [.4, 1.6, 6.0], [.2, 1.0, 0], [*ESTRADA(), *SETA("1244"), host("explorador", [-.45, .06, .45], (0, "em_panico"), scale=.82, lit=.18)], bx(6, 3.4, GRAMA), dict(ambient=.45, beam=.2, focus=[.2, 1, 0], angle=.6), fov=31, blur=1.4)
c.motion("trecho2", 52.2, P("Mapa", **IT((0, 11.2, 43.9, 3.4), (4400, 10.8, 43.75, 2.4)), pinos=[dict(em=FLOR, texto="Florença", sub="1244", emMs=100), dict(em=PISA, texto="Pisa", emMs=c.r(50.7), lado="esquerda")], rotas=[dict(de=FLOR, ate=PISA, curva=.15, emMs=c.r(49.0), durMs=1700)]))
c.foto("pisa", 58.7, "pisa", (.5, .6, 1.05), (.5, .25, 1.35), look="vivo")
c.foto("pisa2", 61.5, "ponte_pisa", (.4, .5, 1.05), (.5, .5, 1.25))
c.motion("franca", 69.9, P("Mapa", **IT((0, 9.0, 44.4, 7), (c.r(65.4), 5.8, 46.6, 14), (8400, 5.6, 46.8, 13)), pinos=[dict(em=PISA, texto="Pisa", sub="1246", emMs=100), dict(em=PARIS, texto="Corte do rei", sub="1244", emMs=c.r(65.6), lado="esquerda")], rotas=[dict(de=PISA, ate=PARIS, curva=.15, emMs=c.r(62.4), durMs=3000)]))
PAR = [("VENEZA", "1245", 69.9), ("FLORENÇA", "1244", 70.3), ("PISA", "1246", 70.7), ("FRANÇA", "1244", 71.1)]
c.maq("paradas", 76.4, [-3.0, 1.6, 7.0], [1.6, 1.6, 6.6], [0, .85, 0], [bloco([6.0, .03, 1.0], [0, .04, .7], "#7A6648"), *[o for i, (n, a, t) in enumerate(PAR) for o in (placa(n, [-2.1 + i * 1.4, 1.75, -.3], 1.2, .34, 56, VD, glow=.4, fromMs=k(t)), placa(a, [-2.1 + i * 1.4, 1.18, -.3], 1.0, .5, 110, VM if a == "1244" else TINTA, glow=.6, fromMs=k(t)), cil(.04, 1.9, .05, [-2.1 + i * 1.4, .97, -.38], "#5A3E22", fromMs=k(t)))], host("explorador", [-2.6, .06, .6], (0, "andando"), (75.4, "segurando"), scale=.55, lit=.18, moves=mv((71.4, -2.6, .06, .6), (75.4, 1.5, .06, .6)))], bx(6.6, 3, GRAMA), dict(ambient=.48, focus=[0, .8, 0], angle=.66), fov=32, blur=1.0)
c.pag("poole", 80.4, "cal_junho", [.7, -.7, 2.8], [.2, .8, 2.3], [.1, -.4, 0], [.15, .5, 0])
c.foto("inventado", 84.7, "cavaleiro", (.55, .25, 1.6), (.5, .45, 1.02), look="contraste")
c.maq("divida", 93.1, [2.4, 1.5, 6.8], [-.4, 1.6, 5.8], [0, 1.0, 0], [bloco([1.5, .75, .7], [0, .4, .1], MAD), placa("DEVO, NÃO NEGO", [0, .55, .47], 1.35, .42, 56, "#EDE3CB", color="#2A1E12", glow=.3), host("padrao", [-1.4, .02, .2], (0, "segurando"), (90.2, "em_panico"), scale=.8, lit=.18), host("jornalista", [1.4, .02, .2], (0, "parado"), (87.2, "apontando"), scale=.8, lit=.18, flip=True), placa("1244", [-1.4, 1.95, -.3], .9, .42, 96, VM, glow=.6, fromMs=k(90.2)), placa("1246", [1.4, 1.95, -.3], .9, .42, 96, TINTA, glow=.6, fromMs=k(90.8))], rd(2.8, "#2A2620"), dict(ambient=.45, focus=[0, .9, 0]), fov=31, blur=1.3)
c.tx = [T(4.7, 7.0, "Festa pagã?", size=46), T(7.4, 10.1, "Data de fé", size=46), T(26.3, 29.9, "Março de 1245", eyebrow="Veneza", size=50), T(33.0, 35.3, "1245", eyebrow="Aqui, já virou", size=72), T(39.3, 42.0, "Florença", eyebrow="Só no dia 25", size=48), T(42.3, 44.5, "1244", color="primary", size=72), T(52.6, 55.0, "Pisa", eyebrow="Também no dia 25", size=48), T(55.3, 58.5, "Conta um ano à frente", size=42), T(58.9, 61.2, "1246", color="secondary", size=72), T(76.9, 80.2, "Reginald Poole", eyebrow="Historiador", size=42), T(80.7, 82.5, "Inventado", position="top", size=44), T(82.8, 84.4, "Calendários reais", position="top", size=44, color="accent")]
c.so += [*[S("toque", .5 + i * .4, volume=.7) for i in range(5)], *[S("clique", a) for a in (12.9, 14.3, 18.3)], S("subida", 22.4, durationMs=1700), S("impacto", 24.3), S("impacto", 33.0, volume=.7), S("vento", 35.7, durationMs=2800, volume=.5), S("subida", 40.6, durationMs=1600), S("impacto", 42.3), S("impacto", 46.3), S("vento", 49.0, durationMs=1800, volume=.5), S("impacto", 58.9, volume=.8), S("vento", 62.4, durationMs=3000, volume=.5), S("impacto", 66.2, volume=.8), *[S("clique", a) for a in (69.9, 70.3, 70.7, 71.1)], S("clique", 80.7), S("clique", 82.8), S("carimbo", 90.2), S("carimbo", 90.8)]
c.salva()

# 8 ================================================================ o rei menino
LYON, VIENNE = [4.83, 45.76], [4.87, 45.52]
c = Cap(8, 92.5, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 27.1))
c.motion("bagunca", 2.7, P("Baloes", .5, .46, 1.5, largura=640, corpo=46, itens=[dict(texto="Que ano é?", lado="e", emMs=100), dict(texto="Depende da cidade.", lado="d", emMs=c.r(1.2))]), fundo="losangos")
c.foto("rei", 7.2, "carlos", (.5, .35, 1.02), (.5, .28, 1.3))
c.motion("reino", 12.6, P("Mapa", tema="antigo", camera=[dict(atMs=0, lon=3, lat=46.8, graus=22), dict(atMs=5400, lon=4.2, lat=46.2, graus=12)], territorios=[dict(paises=["France"], emMs=200, durMs=1200, cor="#4C8FD6", origem=PARIS)], pinos=[dict(em=PARIS, texto="Paris", emMs=300, lado="esquerda")], rotas=[dict(de=PARIS, ate=LYON, curva=.2, emMs=900, durMs=3000)]))
c.foto("lyon", 15.3, "lyon", (.45, .45, 1.05), (.55, .4, 1.25), look="vivo")
c.motion("vienne", 18.9, P("Mapa", **IT((0, 4.85, 45.66, 1.5), (3600, 4.85, 45.62, 1.1)), pinos=[dict(em=LYON, texto="Lyon", sub="vira no Natal", emMs=50), dict(em=VIENNE, texto="Vienne", sub="vira em 25 de março", emMs=c.r(16.1))]))
c.ficha("edito", 25.8, ["Édito de Roussillon", "Agosto de 1564"], "O ano começa em", [(x, 23.6 + i * .09) for i, x in enumerate("1º DE JANEIRO")], "jan_tapete", size=80)
c.foto("idade", 28.6, "carlos", (.5, .25, 1.4), (.5, .24, 1.75))
c.foto("folha", 35.2, "jan_tapete", (.5, .5, 1.1), (.5, .35, 1.5))
c.foto("abril", 41.2, "abril", (.35, .45, 1.35), (.6, .45, 1.15))
c.foto("bobo", 45.5, "bobo", (.5, .15, 1.05), (.5, .4, 1.15))
c.motion("poema", 54.2, P("LinhaDoTempo", paradas=[dict(ano=1561, emMs=c.r(46.9), titulo="O poema", texto="já brinca com 1º de abril"), dict(ano=1564, emMs=c.r(52.3), titulo="A ordem do rei", texto="três anos depois")], pxPorAno=170, passo=1, cor=OURO))
c.motion("mentira", 58.9, P("FotoImpressa", .46, .48, 1.35, **imp(c, "abril", 560, 340, "Primeiro de abril, 1839", "alfinete", y=.45)), P("Carimbo", .7, .68, 1.15, ini=c.r(56.9), texto="MENTIRA?", corpo=66, giro=-10), fundo="papel")
c.foto("londres", 64.9, "westminster", (.4, .5, 1.05), (.6, .45, 1.25))
XI = [-2.2 + i * .44 for i in range(11)]
c.maq("corte", 70.0, [2.6, 1.6, 6.6], [-1.2, 1.5, 6.0], [0, .6, 0], [*cubos(XS[:3], MES[:3], cor=VM, untilMs=k(68.2)), *cubos(XS[3:], MES[3:]), placa("1751", [.4, 1.0, -.2], 1.1, .5, 110, TINTA, glow=.6)], bx(5.8, 2.2), CLARO, fov=31, blur=1.0)
c.motion("placar", 77.1, P("Barras3D", .5, .53, 1.25, altura=300, dados=[dict(v=445, rotulo="Roma, 46 a.C.", texto="445", cor="#FF5A50"), dict(v=282, rotulo="Inglaterra, 1751", texto="282", cor="#4C8FD6")]))
c.foto("imposto", 83.9, "ladyday", (.24, .25, 1.9), (.76, .28, 2.0))
c.motion("empurra", 88.3, P("Calendario", .5, .52, 1.35, folhas=["25/3", "28/3", "31/3", "3/4", "6/4"], durMs=c.r(87.4), faixa="ANO FISCAL"))
c.foto("conta", 92.5, "ladyday", (.76, .72, 2.4), (.76, .75, 1.9))
c.tx = [T(3.1, 6.9, "Carlos IX", eyebrow="França, 1564", size=54), T(12.8, 15.1, "Lyon", eyebrow="Vista de 1890", size=50), T(26.6, 28.4, "14 anos", color="primary", size=64), T(29.0, 34.9, "Janeiro abria a folha", eyebrow="Tapeçaria do mês de janeiro", size=42), T(35.7, 41.0, "A lenda", eyebrow="Gravura de Cruikshank", size=46), T(41.8, 45.2, "Dia da Mentira?", size=44), T(59.3, 64.6, "Inglaterra", eyebrow="Londres, século 18", size=50), T(77.6, 83.6, "6 de abril", eyebrow="Imposto de renda britânico", size=52)]
c.so += [S("clique", .1), S("clique", 1.2), S("impacto", 3.0), S("vento", 7.3, durationMs=5000, volume=.5), S("clique", 12.9), S("clique", 16.1), S("carimbo", 23.6), S("impacto", 27.1), S("passagem", 28.6), S("impacto", 46.9, volume=.6), S("impacto", 52.3, volume=.6), S("carimbo", 56.9), S("impacto", 60.4, volume=.6), S("impacto", 68.2), S("impacto", 72.0, volume=.6), S("impacto", 75.6, volume=.6), *[S("clique", a) for a in (84.6, 85.4, 86.2, 87.2)], S("impacto", 90.2, volume=.7)]
c.salva()

# 9 ================================================================ fechamento
SAMOA, SYD = [-171.8, -13.8], [151.2, -33.9]
c = Cap(9, 80.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("hoje", 4.4, "copa9", (.5, .55, 1.05), (.5, .5, 1.25), look="vivo")
c.foto("brasil", 11.3, "rio", (.35, .5, 1.05), (.6, .45, 1.25))
c.globo("samoa", 20.8, gc((11, 175, -5, 1.6, .05), (16, -175, -14, .9, .1), (21, 172, -24, 1.3, .1)), (170, -20), clouds=lv((0, .3)), exposure=1.15, pins=[pin(SAMOA, "Samoa", 14.9, size=24), pin(SYD, "Austrália", 17.4, side="left")])
c.maq("sexta", 28.7, [-2.0, 1.5, 6.6], [1.4, 1.6, 5.8], [.1, .95, 0], [bloco([4.6, .3, .9], [.4, .17, -.2], MAD), placa("QUI 29", [-.95, .7, -.1], 1.1, .75, 84, AZ, glow=.4), placa("SEX 30", [.4, .7, -.1], 1.1, .75, 84, VM, glow=.5, untilMs=k(23.6)), placa("SÁB 31", [1.75, .7, -.1], 1.1, .75, 84, AZ, glow=.4, fromMs=k(24.6)), host("padrao", [-2.0, .02, .5], (0, "parado"), (24.8, "em_panico"), (27.2, "apontando"), scale=.72, lit=.18)], rd(3.0), dict(ambient=.45, focus=[0, .8, 0]), fov=32, blur=1.2)
c.motion("quem", 32.7, P("Suspeitos", qtd=3, texto="QUEM DECIDIU?"))
c.motion("tres", 44.0, P("ArcoDoTempo", epocas=[dict(valor="153 a.C.", titulo="Um Senado com pressa", foto=c.fig("senadores", .5, .7, 1.2), emMs=100), dict(valor="45 a.C.", titulo="César", foto=c.fig("cesar", .5, .22, 1.3), emMs=c.r(36.0)), dict(valor="1564", titulo="Carlos IX", foto=c.fig("carlos", .5, .28, 1.2), emMs=c.r(40.8))]))
c.globo("ceu", 50.0, gc((43.7, -30, 10, 1.9, .05), (50.3, -46, -8, 1.3, .08)), [(60, -23, 43), (130, -23, 50)], clouds=lv((0, .35)), exposure=1.25)
c.foto("nos", 56.7, "copa8", (.5, .85, 1.7), (.5, .5, 1.08), look="vivo")
c.maq("muro", 63.3, [-1.6, 2.2, 6.6], [.6, 2.0, 6.0], [0, .4, 0], [*ALDEIA(), *muralha(22, 1.85, 0, 0, falta=(13, 14, 15, 16)), luz([0, .9, .2], "#FFB35C", 4, 3)], rd(2.8, "#4A3D2C"), dict(ambient=.4, key="#FF9A5A", focus=[0, .4, 0], angle=.62), fov=31, blur=1.2, reconstruction=True)
c.foto("obra", 67.8, "avila", (.6, .38, 1.4), (.45, .42, 1.08), look="sepia")
c.motion("voce", 73.5, P("Baloes", .5, .46, 1.5, largura=640, corpo=46, itens=[dict(texto="Eu esticava.", lado="e", emMs=c.r(70.7)), dict(texto="Eu encurtava!", lado="d", emMs=c.r(72.2))]), fundo="losangos")
c.foto("branco", 80.4, "guia", (.45, .45, 1.06), (.5, .5, 1.2))
c.tx = [T(5.3, 9.8, "1890", eyebrow="Baía de Guanabara", size=60), T(11.7, 14.6, "Um dia apagado", position="top", size=44), T(21.0, 23.4, "2011", position="top", size=54), T(26.4, 28.4, "Sumiu", position="top", size=48, color="primary"), T(44.6, 49.6, "Nenhum sinal no céu", size=42), T(53.2, 56.4, "Um combinado", size=46), T(57.2, 63.0, "O muro de Segeda", eyebrow="Inacabado", size=44), T(63.6, 67.5, "Muralha de Ávila", eyebrow="Espanha", size=40)]
c.so += [S("impacto", 3.0, volume=.6), S("carimbo", 10.1), S("vento", 11.4, durationMs=9000, volume=.6), S("clique", 14.9), S("clique", 17.4), S("impacto", 23.6), S("impacto", 24.7), S("impacto", 28.9, volume=.6), S("clique", 32.9), S("clique", 36.0), S("clique", 40.8), S("vento", 44.1, durationMs=5800, volume=.6), S("subida", 48.3, durationMs=1700), S("impacto", 50.1), S("impacto", 57.0, volume=.6), S("clique", 70.7), S("clique", 72.2)]
c.salva()
print("9 storyboards")
