#!/usr/bin/env python3
"""Monta os storyboards de chernobyl-c01..c11 (python3 episodes/chernobyl/build_storyboards.py). Kit em kit.py, peças em pecas.py."""
from pecas import *
PRI, FOR, MOS, KIE = [30.06, 51.4], [18.17, 60.4], [37.6, 55.75], [30.5, 50.45]
V = dict(look="vivo"); R = dict(reconstruction=True)
CH = "#3A4A44"

# 1 ================================================================ gancho
c = Cap(1, 43.8, dict(lightAt=[13200, 16400, 19300, 22400]))
c.foto("sala", 5.7, "sala3", (.5, .5, 1.02), (.35, .55, 1.3), **V)
c.maq("aperta", 9.9, [1.5, 2.1, 3.7], [.1, 1.7, 2.4], [0, .95, 0], [*parede(), bloco([6, .6, 1.8], [0, .3, 0], "#A9B8AE"), *botao(0, .6, .1, 1.0, aperta=8.7), *mao(0, 1.0, .1, 7.7, 8.65)], bx(6.8, 4, CH), LAB, **R, **F31)
c.foto("explode", 13.0, "iaea1", (.5, .75, 1.0), (.5, .42, 1.45), **V)
c.foto("q_teste", 16.3, "i35", (.5, .5, 1.02), (.45, .55, 1.25), **V)
c.maq("q_botao", 19.2, [-1.1, 1.7, 2.7], [.1, 1.45, 2.0], [0, .9, 0], [*parede(), bloco([6, .6, 1.8], [0, .3, 0], "#A9B8AE"), *botao(0, .6, .1, 1.05)], bx(6.8, 4, CH), ALERTA, **R, **F31)
c.maq("q_sapato", 22.2, [-1.4, 1.2, 3.2], [.1, 1.0, 2.4], [0, .62, 0], [cil(.95, .3, .95, [0, .17, 0], "#2A3A33"), *sapato(0, .33, 0, 1.15, brilha=19.6), bloco([6, 3, .1], [0, 1.5, -1.4], "#223029"), lz(0, .5, 1.7, 1.2, 6, 4, "#E9FFD0")], bx(5, 3), LAB, **R, **F31)
c.foto("pior", 26.8, "iaea2", (.4, .5, 1.02), (.5, .4, 1.3), **V)
c.motion("anos", 28.9, P("Rolagem", .5, .48, 1.5, valores=["1986", "1983"], em=[0, c.r(27.2)], rotulo="o erro mais velho", tamanho=190, cor=VM))
c.foto("versao", 34.3, "i12", (.4, .5, 1.02), (.55, .5, 1.25), **V)
c.maq("culpa", 37.7, [-1.8, 1.5, 5.0], [.2, 1.3, 4.0], [0, .95, 0], [*parede(), *operador(-1.1, .2), *operador(0, .2, pele=0), *operador(1.1, .2, touca=False), CARTAZ("CULPADOS", 0, .32, .75, 2.0, .42, 170, fromMs=k(34.5))], bx(6.8, 4, CH), ALERTA, **R, **F31)
c.maq("gaveta", 43.8, [1.9, 1.7, 4.4], [.2, 1.6, 3.5], [0, 1.1, 0], [*gaveta(fecha=42.0, rotulo="ARQUIVO", papel="URGENTE"), bloco([6, 3.2, .1], [0, 1.6, -1.2], "#2B3A44")], bx(5, 3.4), FRIO, **R, **F31)
c.tx = [T(.4, 3.3, "26 de abril de 1986", size=50), T(3.7, 5.6, "1h23 da madrugada", size=50), T(7.6, 9.7, "Desligar", size=58, color="secondary"), T(13.3, 16.1, "Um teste de segurança?", size=46), T(16.6, 19.0, "Por que piorou?", size=52, position="top"), T(19.5, 22.0, "Um sapato?", size=56, position="top"), T(23.6, 26.6, "O pior erro", size=56, color="secondary"), T(30.4, 34.0, "A versão oficial", size=52), T(38.2, 40.6, "Faltava uma coisa", size=50)]
c.so += [S("impacto", .1), S("clique", 8.7), S("impacto", 9.9), S("toque", 13.2), S("toque", 16.4), S("toque", 19.3), S("subida", 22.4, durationMs=1200), S("impacto", 27.2, volume=.7), S("carimbo", 34.5), S("clique", 42.6)]
c.salva()

# 2 ================================================================ a cidade do futuro
c = Cap(2, 62.6, dict(already=4))
c.foto("antes", 4.3, "roda", (.5, .3, 1.05), (.5, .4, 1.3), **V)
c.globo("onde", 10.7, gc((0, 34, 48, 1.4, 0), (5.0, 31.5, 50.6, .5, 0), (11, 30.3, 51.3, .29, 0)), (60, 20), pins=[pin(PRI, "Pripyat", 4.6), pin(KIE, "Kiev", 8.0)])
c.foto("nova", 16.5, "i26", (.4, .5, 1.02), (.55, .5, 1.25), **V)
CID = dict(cores=("#D9D3C2", "#C7D3D8", "#E2CFB4", "#C9D6C4"), acesa="#BFE0EE")
c.maq("gente", 21.7, [-2.4, 1.6, 6.4], [.3, 1.4, 5.2], [0, .95, 0], [*predios(-1.8, 21, 10, **CID), *[p for i, x in enumerate((-2.4, -1.6, -.8, 0, .8, 1.6, 2.4)) for p in civil(x, .3 + .3 * (i % 2), ("#D3342B", "#4C8FD6", "#F2C230", "#3FA35B", "#F08DB0", "#F3EEE2", "#8E6F45")[i], 1.35 if i % 3 else 1.0, i)], *[modelo("lp.tree_oak", [x, .02, -.8], 1.0) for x in (-2.9, 2.9)]], bx(7.4, 4.6, "#7D9A62"), DIA, **R, **F31)
c.foto("piscina", 24.0, "pis1", (.5, .55, 1.02), (.5, .5, 1.25), **V)
c.foto("criancas", 25.8, "i29", (.5, .45, 1.02), (.5, .4, 1.15), **V)
c.maq("roda", 30.0, [-1.8, 1.5, 6.6], [.3, 1.7, 5.6], [0, 1.65, 0], [*roda_gigante(0, -.3, 1.0), *predios(-2.6, 22, 10, **CID), *civil(-1.7, .9, "#D3342B", 1.0), *civil(1.7, .8, "#4C8FD6", 1.3, 1), *civil(2.1, .9, "#F2C230", .9, 2)], bx(7.4, 5, "#7D9A62"), dict(DIA, focus=[0, 1.5, 0]), **R, **F31)
c.motion("maio", 35.4, P("Calendario", .5, .5, 1.25, folhas=["26", "27", "28", "29", "30", "1"], durMs=3600, faixa="ABRIL → MAIO", tamanho=380))
c.foto("quatro", 40.5, "view", (.45, .5, 1.05), (.55, .45, 1.45), **V)
dom = [cil(1.75, 1.9, 1.75, [0, .97, -.9], "#D9DED6"), bola(1.74, [0, 1.75, -.9], "#C9D0C8")]
c.maq("casca", 47.3, [-2.2, 1.8, 7.4], [.2, 1.7, 6.6], [0, 1.4, 0], [*[dict(i, position=[i["position"][0], i["position"][1], i["position"][2] - .2]) for i in dom], *predios(-3.4, 23, 11, **CID), CARTAZ("CONTENÇÃO", 0, 1.2, 1.0, 2.2, .5, 170, "#26332E"), *operador(-2.2, .9, 1.2), *operador(2.2, .9, 1.2, pele=1)], bx(7.8, 6, "#7D9A62"), dict(DIA, focus=[0, 1.3, 0]), **R, **F31)
c.maq("semcasca", 54.0, [2.0, 1.9, 6.8], [-.2, 1.7, 6.2], [0, 1.35, 0], [*reator(0, -.4, 1.0, pot=((0, 1), (51.5, 2))), CARTAZ("PREÇO x2", -1.95, 1.5, .3, 1.35, .42, 150, fromMs=k(48.6)), *ate(risco(-1.95, 1.5, .45, .8), 51.6), *operador(2.2, .4, 1.4)], bx(7.4, 4.8, CH), dict(LAB, focus=[0, 1.2, 0]), **R, **F31)
c.maq("carro", 58.2, [-1.8, 1.5, 5.4], [.2, 1.2, 4.3], [0, .75, 0], [modelo("lp.sedan", [-.4, .02, 0], 1.0, .5), CARTAZ("SEM AIRBAG", -.4, 1.4, -.3, 1.9, .42, 160), host("cientista", [1.45, .02, .5], (0, "parado"), (55.6, "em_panico"), scale=.95, lit=.4, rotationY=-.4)], bx(6, 3.8, "#4A5056"), DIA, **R, **F31)
c.motion("manual", 62.6, P("Dossie", .5, .5, 1.1, codigo="MANUAL DO REATOR", linhas=[dict(rotulo="Como ligar", valor="página 1"), dict(rotulo="Riscos", valor="ver projetista", tarja=True), dict(rotulo="Se der errado", valor="não consta")], carimbo="INCOMPLETO", carimboMs=c.r(60.2)), **R)
c.tx = [T(.3, 4.0, "Antes", size=58), T(12.2, 16.2, "Nasceu em 1970", size=52), T(16.8, 18.8, "49 mil moradores", size=50), T(19.2, 21.5, "Idade média: 26", size=50, color="secondary"), T(27.0, 29.8, "O parque novinho", size=50), T(33.5, 35.2, "Faltavam 5 dias", size=50, color="secondary"), T(35.8, 40.2, "Quatro reatores", size=52), T(52.0, 53.8, "Saiu sem a casca", size=48, color="secondary")]
c.so += [S("vento", .3, durationMs=2600, volume=.5), S("toque", 12.3), S("passagem", 30.4), S("impacto", 33.4, volume=.6), S("carimbo", 48.6), S("impacto", 51.6, volume=.6), S("carimbo", 60.2)]
c.salva()

# 3 ================================================================ a prova que ninguém passava
c = Cap(3, 71.0, dict(already=4))
c.foto("luz", 6.5, "smol", (.5, .5, 1.05), (.5, .45, 1.35), **V)
def circuito(a=None, b=None, on=True, **x): return [*reator(-.7, -.4, .95, pot=((0, 1),)), *bomba(1.5, .1, 1.1, on), *bomba(2.4, .1, 1.1, on)] + (gotas([(2.4, .35, .5), (.9, .35, .5), (.45, .35, .3), (.45, 1.75, .3), (1.5, 1.9, .3), (2.4, 1.2, .4)], a, b, 9, .42) if a is not None else [])
c.maq("agua", 13.6, [-2.4, 1.7, 6.8], [.5, 1.5, 5.8], [.4, 1.1, 0], circuito(6.6, 13.6), bx(7.6, 4.6, CH), LAB, **R, **F31)
c.maq("diesel", 20.6, [2.0, 1.5, 5.4], [-.1, 1.3, 4.4], [0, .8, 0], [modelo("lp.generator_large", [-.7, .02, 0], 1.25, .3), modelo("lp.barrel", [.8, .02, .3], .6), modelo("lp.barrel", [1.35, .02, 0], .6), CARTAZ("DIESEL", .95, 1.35, -.5, 1.4, .42, 150, "#8E5A1C"), bloco([6, 3, .1], [0, 1.5, -1.3], "#4A5056"), *operador(2.1, .3, 1.4, pele=1)], bx(6, 3.4, CH), SALA, **R, **F31)
c.motion("minuto", 23.4, P("Rolagem", .5, .48, 1.5, valores=["0 s", "60 s"], em=[0, 700], rotulo="até a força total", tamanho=190, cor=OCRE))
c.maq("turbina", 29.1, [-1.6, 1.5, 5.2], [.2, 1.4, 4.1], [0, 1.25, 0], [*turbina(0, 0, 1.0, ((23.4, 0), (29.4, 14))), bloco([6.4, 3, .1], [0, 1.5, -1.5], "#4F6660"), *operador(1.9, .3, 1.5)], bx(6.4, 3.8, CH), LAB, **R, **F31)
vent = lambda a, b: [cil(.3, .06, .34, [0, .06, 0], "#3E5C86"), cil(.05, 1.1, .05, [0, .6, 0], "#C9CCD2"), disco(.62, .04, [0, 1.55, -.1], "#26324A"), *[bloco([.2, 1.08, .03], [0, 1.55, 0], "#7FC8E8", tilt=[dict(atMs=k(a), value=round(i * math.pi / 3, 3)), dict(atMs=k(a + 1.4), value=round(i * math.pi / 3 + 9, 3)), dict(atMs=k(b), value=round(i * math.pi / 3 + 13, 3))]) for i in range(3)], disco(.12, .1, [0, 1.55, .03], OURO)]
c.maq("ventilador", 32.0, [1.3, 1.5, 4.3], [-.1, 1.4, 3.4], [.2, 1.2, 0], [*vent(29.1, 32.2), host("explorador", [1.25, .02, .2], (0, "apontando"), scale=1.0, lit=.45, flip=True), bloco([5.4, 3, .1], [0, 1.5, -1.2], "#7A5C48")], bx(5, 3), SALA, **R, **F31)
c.motion("embalo", 35.8, P("Fluxo", .5, .5, 1.15, nos=[dict(id="a", x=150, y=170, texto="turbina no embalo", emMs=100, cor=OURO), dict(id="b", x=480, y=170, texto="bombas", emMs=900, cor="#7FC8E8"), dict(id="c", x=780, y=170, texto="água no reator?", emMs=1800, cor=RED)], ligacoes=[["a", "b"], ["b", "c"]], largura=930, altura=340))
c.motion("provas", 45.1, P("ListaRiscada", .5, .5, 1.45, itens=[dict(texto="1982", emMs=c.r(36.0), riscaMs=c.r(38.2)), dict(texto="1984", emMs=c.r(39.6), riscaMs=c.r(41.4)), dict(texto="1985", emMs=c.r(42.8), riscaMs=c.r(43.9))]))
c.motion("data", 52.7, P("CartaoData", .5, .5, 1.35, semana="Sex", dia="25", mes="abr", eventos=[dict(titulo="Teste da turbina", hora="14h15", cor=VM)], abreMs=2600))
c.maq("telefone", 57.3, [1.4, 1.5, 3.7], [-.1, 1.25, 2.8], [0, .95, 0], [*mesa(0, 0, 2.4, 1.1, .56, "#8E9A94"), bloco([.75, .2, .5], [0, .7, .1], VM), disco(.16, .05, [0, .72, .37], CREME), *anda([bloco([.9, .12, .16], [0, .88, .1], "#8E1F1A"), bola(.11, [-.4, .84, .1], "#8E1F1A"), bola(.11, [.4, .84, .1], "#8E1F1A")], (52.8, 0, 0, 0), (52.95, 0, .07, 0), (53.1, 0, 0, 0), (53.25, 0, .07, 0), (53.4, 0, 0, 0), (54.3, 0, .07, 0), (54.45, 0, 0, 0)), *parede(), lz(0, .4, 2.0, 1.4, 5, 4, "#FFD9A0")], bx(6.8, 3.4, CH), LAB, **R, **F31)
c.foto("kiev", 63.0, "i14", (.5, .5, 1.02), (.45, .5, 1.3), **V)
c.motion("horas", 67.7, P("Relogio", .5, .5, 1.25, de=840, ate=1390, durMs=3600, tamanho=430))
c.foto("noite", 71.0, "len2", (.5, .5, 1.05), (.4, .5, 1.3), **V)
c.tx = [T(3.2, 6.2, "E se faltar luz?", size=52), T(8.9, 10.3, "Até desligado", size=48, position="top"), T(11.0, 13.4, "Bombas elétricas", size=48, position="top", color="secondary"), T(26.0, 28.8, "Gira no embalo", size=50), T(49.4, 52.4, "Equipe preparada", size=48), T(57.6, 60.6, "Kiev precisa de luz", size=48), T(61.0, 62.8, "Espera", size=58, color="secondary"), T(63.4, 65.0, "9 horas", size=54), T(68.0, 70.7, "Turno da madrugada", size=48, color="secondary")]
c.so += [S("toque", 3.2), S("motor", 13.8, durationMs=3500, volume=.6), S("impacto", 21.2, volume=.6), S("motor", 23.6, durationMs=3500, volume=.5), S("impacto", 38.2, volume=.6), S("impacto", 41.4, volume=.6), S("impacto", 43.9, volume=.6), S("clique", 52.9), S("clique", 54.3), S("impacto", 60.9, volume=.6)]
c.salva()

# 4 ================================================================ o reator que não queria acordar
c = Cap(4, 84.1, dict(already=4)); pay(c, (1, 77.5))
c.foto("turno", 6.4, "i35", (.4, .5, 1.02), (.5, .45, 1.3), **V)
c.foto("akimov", 10.3, "akim", (.5, .4, 1.0), (.5, .36, 1.15), **V)
c.motion("dyatlov", 14.8, P("Dossie", .5, .5, 1.12, codigo="CHEFE DO TESTE", foto=c.fig("dyat", .5, .42, 1.0), linhas=[dict(rotulo="Nome", valor="Anatoly Dyatlov"), dict(rotulo="Cargo", valor="vice-engenheiro-chefe")], carimbo="TURNO DA NOITE"), **R)
c.motion("queda", 22.5, P("Rolagem", .5, .48, 1.5, valores=["1600", "700", "30"], em=[0, c.r(17.4), c.r(21.0)], rotulo="megawatts", tamanho=200, cor=VM))
c.maq("apagado", 26.6, [2.0, 1.7, 6.2], [.1, 1.5, 5.2], [0, 1.25, 0], [*reator(0, -.4, 1.05, pot=((0, 1), (22.9, 0)), barras=((0, .7),)), *operador(-2.1, .4, 1.4), *operador(2.1, .4, 1.4, pele=0)], bx(7, 4.6, CH), dict(FRIO, focus=[0, 1.2, 0]), **R, **F31)
def xe(a, b, n=16, sem=2, some=None):
    r = random.Random(sem); return [bola(.085, [round(r.uniform(-1.05, 1.05), 2), round(r.uniform(.5, 1.8), 2), round(r.uniform(-.1, .25), 2)], "#8E5CFF", glow=.35, fromMs=k(a + i * (b - a) / n), **({"untilMs": k(some + (i % 4) * .15)} if some else {})) for i in range(n)]
c.maq("xenonio", 32.3, [-1.7, 1.6, 5.4], [.2, 1.35, 4.1], [0, 1.15, 0], [*reator(0, -.4, 1.05, pot=((0, 1),), barras=((0, .7),)), *xe(26.8, 31.0)], bx(7, 4.6, CH), dict(LAB, focus=[0, 1.2, 0]), **R, **F31)
c.maq("acumula", 38.7, [1.6, 1.5, 4.9], [-.1, 1.35, 4.2], [0, 1.15, 0], [*reator(0, -.4, 1.05, pot=((0, 3), (35.8, 0)), barras=((0, .3), (35.8, .7))), *xe(32.4, 33.0, 8, 5, 33.9), *xe(36.0, 38.4, 26, 6)], bx(7, 4.6, CH), dict(LAB, focus=[0, 1.2, 0]), **R, **F31)
fre = lambda x: [modelo("lp.sedan", [-.3, .02, 0], 1.1, P2), bloco([.5, .1, .1], [1.3, .1, .5], VM), host("jornalista", [1.75, .02, .4], (0, "parado"), (44.4, "em_panico"), scale=.95, lit=.4, rotationY=-.3)]
c.maq("freio", 47.7, [-1.9, 1.5, 5.4], [.3, 1.2, 4.4], [.2, .75, 0], [*fre(0), CARTAZ("FREIO PUXADO", -.3, 1.42, -.4, 2.2, .42, 160), *predios(-2.0, 24, 9)], bx(7, 4, "#4A5056"), DIA, **R, **F31)
c.maq("barras", 58.3, [-2.0, 1.9, 6.4], [.2, 1.8, 5.4], [0, 1.45, 0], [*reator(0, -.4, 1.05, pot=((0, 1), (54.6, 0), (56.9, 2)), barras=((49.5, .2), (53.8, .2), (54.8, 1), (56.0, 1), (57.0, 0)))], bx(7, 4.6, CH), dict(LAB, focus=[0, 1.4, 0]), **R, **F31)
c.foto("subindo", 62.6, "kur2", (.5, .5, 1.02), (.5, .5, 1.3), **V)
c.foto("duzentos", 69.4, "kur1", (.4, .5, 1.02), (.6, .5, 1.3), **V)
c.maq("minimo", 77.3, [-1.7, 1.5, 5.8], [.2, 1.3, 4.9], [0, .95, 0], [*[cil(.075, 1.35, .075, [round(-2.1 + i * .3, 2), .72, 0], "#7FC8E8", glow=.9, **({"untilMs": k(74.6 + (14 - i) * .1)} if i > 7 else {})) for i in range(15)], *[cil(.072, 1.33, .072, [round(-2.1 + i * .3, 2), .72, 0], "#2A3036", fromMs=k(74.6 + (14 - i) * .1)) for i in range(8, 15)], bloco([4.8, .1, .6], [0, .06, 0], "#8E9A94"), CARTAZ("O MÍNIMO", 0, 1.8, -.2, 2.0, .42, 160, "#26332E"), bloco([6.4, 3, .1], [0, 1.5, -1.2], "#4F6660")], bx(6.4, 3.4, CH), LAB, **R, **F31)
c.foto("painel", 80.1, "sala3", (.2, .5, 1.15), (.4, .5, 1.45), **V)
c.foto("comeca", 84.1, "leni", (.5, .45, 1.02), (.5, .5, 1.35), **V)
c.tx = [T(.2, 1.5, "Meia-noite", size=54), T(4.5, 6.2, "Leonid Toptunov", eyebrow="25 anos", size=48), T(8.6, 10.1, "Aleksandr Akimov", eyebrow="Chefe do turno", size=46), T(26.9, 28.6, "Xenônio", size=58, color="secondary"), T(30.5, 32.1, "Freia a reação", size=50), T(37.0, 38.5, "Acumula", size=56, color="secondary", position="top"), T(52.0, 53.6, "Mais de 200 barras", size=48, position="top"), T(54.6, 55.9, "Desce: freia", size=48, position="top"), T(56.7, 58.1, "Sobe: solta", size=48, position="top"), T(62.9, 66.6, "200 megawatts", size=54), T(67.2, 69.2, "Seguem assim mesmo", size=48, color="secondary"), T(77.5, 79.9, "Ninguém viu", size=54, color="secondary"), T(80.4, 83.7, "1h23: começa", size=54)]
c.so += [S("impacto", .2, volume=.6), S("toque", 6.6), S("toque", 10.5), S("impacto", 21.0), S("subida", 26.8, durationMs=1500, volume=.6), S("motor", 42.5, durationMs=1500, volume=.6), S("passagem", 54.6), S("passagem", 56.8), S("impacto", 74.6, volume=.6), S("impacto", 77.5), S("subida", 81.0, durationMs=2400)]
c.salva()

# 5 ================================================================ AZ-5
c = Cap(5, 92.6, dict(already=4, alreadyPaid=[1])); pay(c, (2, 61.5))
c.foto("hora", 2.9, "i43", (.5, .35, 1.0), (.5, .45, 1.2), **V)
c.maq("devagar", 9.5, [-1.6, 1.5, 5.4], [.3, 1.4, 4.4], [.1, 1.2, 0], [*turbina(-.5, 0, 1.0, ((2.9, 0), (4.4, 7), (6.6, 11), (9.8, 12.6))), *bomba(1.45, .2, 1.2), *bomba(2.3, 0, 1.2), bloco([6.6, 3, .1], [0, 1.5, -1.5], "#4F6660")], bx(6.6, 3.8, CH), LAB, **R, **F31)
c.maq("comparar", 17.2, [-1.6, 1.7, 7.4], [.3, 1.6, 6.5], [0, 1.2, 0], [*reator(-1.6, -.4, .9, pot=((0, 1), (13.4, 0)), n=5), *reator(1.6, -.4, .9, pot=((0, 1), (16.0, 2)), n=5), CARTAZ("COMUM", -1.6, .3, .75, 1.4, .36, 140, "#26332E"), CARTAZ("ESTE", 1.6, .3, .75, 1.4, .36, 140)], bx(8, 4.6, CH), dict(LAB, focus=[0, 1.1, 0]), **R, **F31)
c.motion("ciclo", 24.8, P("Fluxo", .5, .5, 1.2, nos=[dict(id="a", x=170, y=110, texto="água vira vapor", emMs=100, cor="#7FC8E8"), dict(id="b", x=690, y=110, texto="potência sobe", emMs=c.r(18.9), cor=OURO), dict(id="c", x=430, y=330, texto="mais vapor", emMs=c.r(20.7), cor=RED)], ligacoes=[["a", "b"], ["b", "c"], ["c", "a"]], largura=860, altura=440))
c.maq("azcinco", 32.3, [1.4, 2.0, 3.5], [.1, 1.6, 2.3], [0, .95, 0], [*parede(), bloco([6, .6, 1.8], [0, .3, 0], "#A9B8AE"), *botao(0, .6, .1, 1.05, aperta=27.3), *mao(0, 1.03, .1, 25.4, 27.2)], bx(6.8, 4, CH), ALERTA, **R, **F31)
c.foto("quem", 36.4, "i35", (.5, .5, 1.3), (.5, .45, 1.02), **V)
c.motion("fala", 40.3, P("Dossie", .5, .5, 1.12, codigo="VERSÃO DE DYATLOV", foto=c.fig("dyat", .5, .42, 1.0), linhas=[dict(rotulo="Foi susto?", valor="não"), dict(rotulo="Então o quê?", valor="fim do teste")], carimbo="DEPOIMENTO"), **R)
c.foto("certo", 45.4, "len2", (.4, .5, 1.05), (.6, .5, 1.3), **V)
c.maq("vinte", 49.5, [1.8, 1.8, 6.2], [0, 1.7, 5.6], [0, 1.45, 0], [*reator(0, -.4, 1.05, pot=((0, 1),), barras=((45.5, 0), (49.6, .28)))], bx(7, 4.6, CH), dict(LAB, focus=[0, 1.4, 0]), **R, **F31)
c.maq("ponta", 55.7, [-1.4, 1.6, 4.9], [.1, 1.4, 4.1], [.2, 1.2, 0], [cil(.2, 1.3, .2, [0, 1.75, 0], "#7FC8E8", glow=.35), cil(.23, .9, .23, [0, .62, 0], "#101215"), cil(.235, .04, .235, [0, 1.08, 0], OURO), CARTAZ("FREIO", 1.0, 1.85, 0, 1.1, .36, 140, "#1F5E86"), CARTAZ("GRAFITE", 1.05, .62, 0, 1.3, .36, 140, VM, fromMs=k(53.1)), bloco([5.4, 3.2, .1], [0, 1.6, -1.1], "#4F6660")], bx(5, 3, CH), LAB, **R, **F31)
c.maq("acelera", 62.8, [1.5, 1.6, 5.6], [0, 1.4, 4.3], [0, 1.2, 0], [*reator(0, -.4, 1.05, pot=((0, 1), (59.6, 2), (61.4, 3)), barras=((57.0, 0), (62.8, .42))), lz(0, 0, .6, .8, 12, 4, "#FF8A2A", fromMs=k(61.4))], bx(7, 4.6, CH), dict(ALERTA, focus=[0, 1.2, 0]), **R, **F31)
c.motion("dispara", 72.3, P("Rolagem", .5, .48, 1.5, valores=["200", "30.000"], em=[0, c.r(65.0)], rotulo="megawatts", tamanho=190, cor=VM), P("Brasas", qtd=60))
c.maq("travam", 75.0, [-1.0, 1.7, 4.4], [.1, 1.6, 3.7], [0, 1.5, 0], [*reator(0, -.4, 1.05, pot=((0, 3),), barras=[((72.3, .42), (72.6, .46 + .04 * (i % 2)), (75, .46 + .04 * (i % 2))) for i in range(5)]), lz(0, 0, .8, .8, 14, 4, "#FF8A2A")], bx(7, 4.6, CH), dict(ALERTA, focus=[0, 1.4, 0]), **R, **F31)
c.maq("explosao", 80.6, [-2.4, 1.6, 7.6], [.3, 1.5, 6.4], [.2, 1.4, 0], [*ate(usina(0, -.8, 1.05), None, 78.4), *ate(usina(0, -.8, 1.05, aberta=True), 78.4), *cacos(1.0, 1.0, -.4, 78.4, 26, 5, 1.2), lz(0, 1.0, 1.6, .6, 9, 4, "#FF8A2A", fromMs=k(75.2), untilMs=k(76.0)), lz(0, 1.0, 2.0, .8, 20, 7, "#FF8A2A", fromMs=k(78.4))], bx(8, 5, "#2B3A34"), dict(NOITE, focus=[0, 1.3, 0]), **R, **F31)
c.maq("tampa", 85.5, [1.8, 1.3, 6.2], [0, 2.0, 6.6], [0, 1.6, 0], [*reator(0, -.4, 1.0, pot=((0, 3),), barras=((0, .45),), tampa=False), *anda([cil(1.3, .22, 1.3, [0, 2.2, -.4], "#8A9196"), *[cil(.05, .4, .05, [round(x, 2), 2.45, -.4], "#6E767B") for x in (-.9, -.45, 0, .45, .9)]], (81.6, 0, 0, 0), (82.6, .1, 1.1, 0), (85.6, .35, 1.35, .1)), *cacos(0, 1.9, -.2, 81.6, 18, 8, 1.1), lz(0, 0, 1.8, .8, 16, 5, "#FFB35C")], bx(7, 4.6, CH), dict(ALERTA, focus=[0, 1.5, 0]), u=[0, 2.1, 0], **R, **F31)
c.foto("ninguem", 92.6, "iaea1", (.5, .3, 1.3), (.5, .5, 1.0), **V)
c.tx = [T(.3, 2.7, "1h23min04", size=56), T(9.7, 11.2, "Menos água", size=50, position="top"), T(15.9, 17.0, "Ao contrário", size=50, color="secondary", position="top"), T(28.5, 32.0, "Desce tudo de uma vez", size=46, position="top"), T(32.7, 36.1, "Qual dos dois?", size=50), T(41.7, 45.1, "Era o certo a fazer", size=48), T(46.0, 49.2, "Quase 20 segundos", size=48, position="top"), T(60.0, 61.4, "Deviam frear", size=50, position="top"), T(61.7, 62.7, "Aceleram", size=58, color="secondary", position="top"), T(72.6, 74.8, "Travadas", size=56, color="secondary", position="top"), T(82.2, 85.2, "Mais de 1.000 toneladas", size=44), T(88.3, 90.4, "O maior susto", size=52), T(90.9, 92.3, "Ninguém acreditou", size=52, color="secondary")]
c.so += [S("impacto", .2, volume=.6), S("motor", 3.1, durationMs=4000, volume=.6), S("clique", 27.3), S("impacto", 27.4, volume=.7), S("impacto", 53.1, volume=.7), S("subida", 59.0, durationMs=2400), S("impacto", 61.5), S("impacto", 65.0), S("impacto", 72.5, volume=.7), S("impacto", 75.2, volume=.8), S("impacto", 78.4, volume=1), S("impacto", 81.6, volume=.7), S("impacto", 90.9, volume=.6)]
c.salva()

# 6 ================================================================ o reator está inteiro
c = Cap(6, 84.5, dict(already=4, alreadyPaid=[1, 2]))
c.maq("inteiro", 8.5, [-2.0, 1.6, 5.6], [.3, 1.4, 4.4], [0, 1.0, 0], [*parede(), *bancada(.75, 4.6), *operador(-1.2, -.1, 1.7), *operador(0, -.2, 1.75, pele=0, touca=False), *operador(1.2, -.1, 1.7, pele=1), CARTAZ("INTEIRO", 0, .3, 1.2, 1.7, .4, 160, "#1F5E3A", fromMs=k(2.9)), lz(0, 0, 2.6, .8, 8, 5, "#FF6A4A")], bx(6.8, 4.4, CH), ALERTA, **R, **F31)
c.foto("aprenderam", 15.0, "kur2", (.5, .5, 1.02), (.45, .45, 1.3), **V)
c.foto("aparelho", 18.0, "prad", (.35, .4, 1.05), (.5, .3, 1.5), **V)
c.maq("medidor", 28.0, [-1.4, 1.5, 4.6], [.2, 1.4, 3.7], [0, 1.25, 0], [*medidor(0, 1.3, 0, 1.1, ((18.0, 0), (21.8, .1), (23.6, 1), (28, 1)), "3,6"), bloco([6, 3.2, .1], [0, 1.6, -1.0], "#4F6660"), bloco([4, .3, 1.0], [0, .15, 0], "#8E9A94")], bx(5.4, 3, CH), LAB, **R, **F31)
c.maq("teto", 35.7, [1.0, 1.4, 3.2], [.3, 1.35, 3.0], [.25, 1.25, 0], [*medidor(0, 1.3, 0, 1.1, ((28, 1), (31.4, 1), (31.6, .96), (31.8, 1), (33.7, 1), (33.85, .95), (34.0, 1), (34.2, .95), (34.35, 1)), "MÁX."), bloco([6, 3.2, .1], [0, 1.6, -1.0], "#6E3A36"), bloco([4, .3, 1.0], [0, .15, 0], "#8E9A94")], bx(5.4, 3, CH), ALERTA, **R, **F31)
c.maq("elefante", 42.6, [-1.9, 1.6, 5.6], [.2, 1.3, 4.6], [.1, 1.0, 0], [cil(1.15, .18, 1.2, [0, .13, 0], "#D9DED6"), CARTAZ("150 kg", 0, .16, 1.22, .9, .26, 130, "#26332E", fromMs=k(40.0)), *anda(elefante(0, .22, 0, 1.15), (0, 0, 2.6, 0), (38.7, 0, 2.6, 0), (39.4, 0, 0, 0)), host("cientista", [2.05, .02, .3], (0, "parado"), (39.5, "em_panico"), scale=1.0, lit=.45, rotationY=-.4), bloco([6.6, 3.2, .1], [0, 1.6, -1.6], "#5C8296")], bx(6.4, 4, "#8FA3A8"), DIA, **R, **F31)
c.motion("milhares", 47.4, P("Rolagem", .5, .48, 1.4, valores=["3,6", "20.000"], em=[0, c.r(44.4)], rotulo="roentgens por hora", tamanho=180, cor=VM))
c.foto("caminhoes", 50.7, "mus1", (.35, .55, 1.05), (.45, .5, 1.3), **V)
c.foto("pravyk", 55.7, "prav", (.5, .4, 1.0), (.5, .33, 1.2), **V)
c.maq("bombeiros", 63.6, [-2.6, 1.5, 7.2], [.3, 1.3, 5.9], [.2, 1.2, 0], [*usina(0, -1.2, 1.0, aberta=True), *[p for x in (-2.2, -1.4, -.6, 2.3) for p in bombeiro(x, .9, 1.25)], modelo("lp.truck_flat", [1.3, .02, .5], .8, -P2), bloco([.8, .3, .4], [1.5, .55, .5], VM)], bx(8, 5.4, "#2B3A34"), dict(NOITE, focus=[0, 1.1, 0]), **R, **F31)
c.motion("grafite", 69.2, P("FotoImpressa", .5, .48, 1.1, children=c.fig("graf", .5, .5, 1.0), largura=640, altura=440, legenda="grafite do reator, no chão", presa="fita"), fundo="escuro")
c.foto("telhado", 76.3, "turb", (.5, .5, 1.02), (.45, .4, 1.3), **V)
c.foto("memoria", 79.1, "r4c", (.75, .4, 1.05), (.75, .35, 1.35), **V)
c.foto("sabado", 84.5, "view", (.35, .75, 1.35), (.5, .6, 1.05), **V)
c.tx = [T(9.0, 11.4, "Parece absurdo", size=52), T(12.0, 14.8, "Não explode", eyebrow="Tinham aprendido", size=50), T(15.3, 17.8, "Erro do aparelho?", size=50), T(20.7, 24.8, "O aparelho marcava", size=46, position="top"), T(31.5, 33.5, "Não media", size=50), T(33.8, 35.5, "Batia no teto", size=52, color="secondary"), T(47.7, 50.4, "5 minutos depois", size=50), T(53.6, 55.5, "Volodymyr Pravyk", eyebrow="23 anos", size=46), T(56.0, 58.4, "Ninguém avisa", size=52, position="top"), T(60.1, 63.4, "“A gente não sabia”", size=46, position="top", color="secondary"), T(69.5, 72.6, "5h: fogo apagado", size=50), T(73.0, 76.1, "Salvaram o vizinho", size=50, color="secondary"), T(81.2, 84.2, "Um sábado de sol", size=50)]
c.so += [S("carimbo", 2.9), S("clique", 23.5), S("impacto", 28.2, volume=.6), S("impacto", 33.7, volume=.6), S("impacto", 39.4), S("impacto", 44.4), S("motor", 47.6, durationMs=2500, volume=.6), S("impacto", 64.0, volume=.6), S("toque", 79.2)]
c.salva()

# 7 ================================================================ três dias
c = Cap(7, 68.3, dict(already=4, alreadyPaid=[1, 2]))
c.maq("manha", 5.5, [-2.4, 1.6, 6.6], [.3, 1.4, 5.4], [0, .95, 0], [*predios(-1.8, 25, 10, **CID), *[p for i, x in enumerate((-2.1, -1.2, .2, 1.1, 2.2)) for p in civil(x, .4 + .3 * (i % 2), ("#F2C230", "#4C8FD6", "#D3342B", "#F08DB0", "#3FA35B")[i], (1.35, .95)[i % 2], i)], bola(.12, [.65, .15, .9], VM), *[modelo("lp.tree_oak", [x, .02, -.7], 1.0) for x in (-2.9, 2.9)]], bx(7.4, 4.6, "#7D9A62"), DIA, **R, **F31)
c.foto("exame", 9.9, "i11", (.5, .45, 1.02), (.55, .42, 1.3), **V)
c.foto("legasov", 16.4, "lega", (.5, .45, 1.02), (.5, .4, 1.25), **V)
c.foto("cratera", 24.5, "iaea1", (.5, .5, 1.0), (.5, .4, 1.7), **V)
c.motion("domingo", 29.3, P("CartaoData", .5, .5, 1.35, semana="Dom", dia="27", mes="abr", eventos=[dict(titulo="Sair da cidade", hora="14h", cor=VM)], abreMs=2300))
c.motion("levar", 36.3, P("Passos", .5, .5, 1.3, itens=[dict(texto="documentos", emMs=c.r(30.6)), dict(texto="comida", emMs=c.r(31.9)), dict(texto="só o necessário", emMs=c.r(33.0))], cor=OURO, corpo=48))
c.maq("onibus", 40.6, [-3.0, 1.8, 7.4], [.4, 1.5, 6.0], [0, .75, 0], [*predios(-2.2, 26, 11, **CID), bloco([9, .03, 2.2], [0, .04, .5], "#3A3F46"), *[p for i in range(6) for p in onibus(-4.6 + i * 1.7, .9 if i % 2 else .1, .95, ("#D9A441", "#C9CEC6", "#C25A3A")[i % 3], (36.2, -.9, 0, 0), (40.6, .5, 0, 0))]], bx(9, 5, "#7D9A62"), DIA, **R, **F31)
c.foto("vazia", 43.6, "paban", (.5, .5, 1.02), (.45, .45, 1.3), **V)
c.foto("quarto", 45.6, "g76", (.5, .5, 1.02), (.5, .5, 1.2), **V)
c.foto("brinquedo", 47.7, "pmon", (.5, .5, 1.02), (.55, .5, 1.25), **V)
c.foto("mesa", 51.9, "g79", (.5, .5, 1.02), (.45, .5, 1.25), **V)
c.foto("roda", 58.7, "roda", (.5, .5, 1.0), (.5, .3, 1.3), **V)
c.globo("silencio", 65.6, gc((58, 36, 53, .8, 0), (62, 40, 55, 1.5, 0), (66, 30, 55, 1.9, 0)), (-140, 5), pins=[pin(PRI, "Chernobyl", 59), pin(MOS, "Moscou", 60.2)])
c.maq("sapato", 68.3, [-1.1, 1.1, 3.0], [.1, .95, 2.3], [0, .6, 0], [cil(.95, .3, .95, [0, .17, 0], "#2A3A33"), *sapato(0, .33, 0, 1.15, brilha=66.6), bloco([6, 3, .1], [0, 1.5, -1.4], "#223029"), lz(0, .5, 1.7, 1.2, 6, 4, "#E9FFD0")], bx(5, 3), LAB, **R, **F31)
c.tx = [T(3.0, 5.3, "Nenhum aviso", size=52), T(7.5, 9.7, "Gosto de metal", size=52, color="secondary"), T(13.6, 16.1, "Valery Legasov", eyebrow="Químico", size=50), T(19.9, 21.9, "Não está danificado", size=48), T(22.7, 24.3, "Não está mais lá", size=50, color="secondary"), T(34.4, 36.1, "3 dias", size=60, position="top"), T(36.6, 40.3, "1.200 ônibus", size=52), T(52.3, 55.0, "Nunca inaugurou", size=52), T(55.3, 58.4, "1º de maio", size=54, color="secondary"), T(60.0, 63.6, "Nenhuma palavra", size=50)]
c.so += [S("impacto", 16.6, volume=.6), S("impacto", 22.8), S("impacto", 34.4, volume=.7), S("motor", 36.4, durationMs=3800, volume=.6), S("vento", 41.8, durationMs=4000, volume=.6), S("toque", 45.7), S("toque", 47.8), S("impacto", 56.8, volume=.6), S("subida", 65.6, durationMs=1400)]
c.salva()

# 8 ================================================================ o sapato na Suécia
c = Cap(8, 72.7, dict(already=4, alreadyPaid=[1, 2])); pay(c, (3, 21.6))
c.globo("suecia", 6.8, gc((0, 30, 51.4, .6, 0), (3.2, 24, 56, 1.0, 0), (7, 18.6, 60.1, .4, 0)), (30, 15), routes=[rota(.8, 5.0, PRI, FOR)], pins=[pin(PRI, "Chernobyl", 0), pin(FOR, "Forsmark", 4.6)])
c.maq("alarme", 12.0, [-1.8, 1.6, 5.4], [.2, 1.4, 4.4], [0, 1.15, 0], [*portal(0, 0, 1.0, alarme=10.3), *anda(operador(0, .1, 1.7, pele=3, touca=False, cor="#4C8FD6"), (6.8, -1.9, 0, .6), (9.8, 0, 0, 0)), bloco([6.4, 3.2, .1], [0, 1.6, -1.3], "#7FA39A")], bx(6.4, 3.6, CH), LAB, **R, **F31)
c.foto("usina", 17.5, "fors", (.5, .5, 1.02), (.5, .42, 1.3), **V)
c.maq("sapato", 22.9, [-1.3, 1.2, 3.1], [.1, 1.0, 2.2], [0, .62, 0], [cil(.95, .3, .95, [0, .17, 0], "#2A3A33"), *sapato(0, .33, 0, 1.15, brilha=17.9), bloco([6, 3, .1], [0, 1.5, -1.4], "#223029"), lz(0, .5, 1.7, 1.2, 6, 4, "#E9FFD0")], bx(5, 3), LAB, **R, **F31)
def lar(x, z, cor, e=1.3): return [bloco([1.2 * e, .8 * e, .9 * e], [x, .02 + .4 * e, z], cor), cil(.02, .5 * e, .95 * e, [x, .02 + 1.05 * e, z], "#A34A32"), bloco([.26 * e, .5 * e, .04], [x, .27 * e, z + .46 * e], "#5A3018"), bloco([.24 * e, .22 * e, .04], [x + .36 * e, .5 * e, z + .46 * e], "#FFD27A", glow=.9)]
c.maq("vizinho", 30.2, [-1.8, 1.6, 6.8], [.3, 1.4, 5.8], [0, 1.0, 0], [*lar(-1.5, -.2, "#E9E2D3"), bola(.14, [-1.5, 1.9, .3], "#FF2A1E", glow=3, fromMs=k(24.4)), lz(0, -1.5, 1.8, 1.2, 7, 3, "#FF3B30", fromMs=k(24.4)), host("padrao", [-.35, .02, .8], (0, "parado"), (24.5, "em_panico"), scale=.75, lit=.45), *lar(2.2, -1.2, "#8E7F6E", .95), *[bola(r, [2.2 + a, 1.25 + b, -.9], q, glow=2.8, fromMs=k(26.4)) for r, a, b, q in ((.3, 0, .1, "#FF7A22"), (.22, -.3, 0, "#FF5A1E"), (.24, .32, .05, "#FFB03A"), (.16, .05, .45, "#FFD27A"))], lz(0, 2.2, 1.7, -.3, 10, 3.4, "#FF7A22", fromMs=k(26.4))], bx(7.4, 4.6, "#3E5A3A"), dict(NOITE, focus=[0, .9, 0]), **R, **F31)
c.foto("revistam", 34.0, "fors", (.6, .4, 1.5), (.4, .4, 1.7), **V)
c.motion("vento", 37.9, P("Mapa", tema="digital", camera=[dict(atMs=0, lon=25, lat=56, graus=38), dict(atMs=4200, lon=25, lat=56, graus=32)], ataques=[dict(de=[30, 51.8], ate=[19, 60], emMs=300, cor=VM, curva=.2)], pinos=[dict(em=PRI, texto="Chernobyl", emMs=1800), dict(em=FOR, texto="Forsmark", emMs=100)]))
c.motion("pergunta", 43.7, P("Baloes", .5, .5, 1.35, itens=[dict(texto="Aconteceu alguma coisa aí?", lado="e", emMs=c.r(39.5)), dict(texto="Não.", lado="d", emMs=c.r(42.6))], largura=760, corpo=46))
c.foto("pressao", 48.1, "bars", (.5, .45, 1.02), (.42, .35, 1.35), **V)
tv = lambda: [bloco([2.5, 1.75, .9], [0, 1.35, -.3], "#6B4830"), bloco([1.75, 1.35, .05], [-.25, 1.38, .17], "#9FC4C9", glow=.7), bloco([.42, 1.35, .04], [.95, 1.38, .17], "#3A2A1C"), *[disco(.1, .06, [.95, y, .22], CREME) for y in (1.8, 1.5)], *[bloco([.06, .5, .06], [x, .25, 0], "#3A2A1C") for x in (-.9, .9)]]
c.maq("telejornal", 53.0, [1.5, 1.6, 4.8], [-.1, 1.45, 3.6], [-.1, 1.3, 0], [*tv(), *operador(-.55, .3, .8, pele=3, touca=False, cor="#2A2D36", y=.82), bloco([.7, .3, .1], [-.55, .87, .55], "#8E5A1C"), CARTAZ("VREMYA", .1, 1.85, .26, .8, .22, 120), bloco([6, 3.2, .1], [0, 1.6, -1.2], "#7A4A3A")], bx(5.4, 3.2, "#5A3B28"), SALA, **R, **F31)
c.motion("aviso", 60.6, P("Trecho", .5, .5, 1.05, antes="Houve um acidente na usina nuclear de Chernobyl.", frase="Um dos reatores foi danificado.", depois="", marcaMs=c.r(55.9)), **R)
c.foto("rua", 66.5, "demo", (.5, .5, 1.02), (.5, .55, 1.25), **V)
c.foto("satelite", 72.7, "sat1", (.4, .3, 1.0), (.3, .2, 1.9), **V)
c.tx = [T(.4, 2.7, "28 de abril", size=54), T(10.4, 11.8, "Alarme!", size=60, color="secondary", position="top"), T(12.4, 17.2, "Nem chegou perto", size=50), T(17.9, 19.6, "O sapato", size=56, position="top"), T(21.5, 22.8, "Veio da rua", size=54, color="secondary", position="top"), T(28.4, 30.0, "A 1.000 km", size=52, position="top"), T(32.7, 33.9, "Nada", size=58), T(44.1, 47.8, "A ameaça de alerta", size=48), T(50.5, 52.8, "20 segundos", size=52), T(62.5, 66.2, "O maior da história", size=48), T(67.9, 70.0, "Ainda queimava", eyebrow="Foto de satélite, 1º de maio", size=48), T(70.3, 72.4, "Quem chega perto?", size=48, color="secondary")]
c.so += [S("vento", .8, durationMs=3500, volume=.6), S("impacto", 10.3), S("impacto", 21.6), S("impacto", 24.4, volume=.6), S("impacto", 26.4, volume=.7), S("vento", 34.2, durationMs=3200), S("impacto", 42.6, volume=.7), S("clique", 48.3), S("carimbo", 55.9), S("impacto", 60.8, volume=.6)]
c.salva()

# 9 ================================================================ noventa segundos
c = Cap(9, 73.6, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("fogo", 3.1, "sat1", (.3, .2, 1.9), (.3, .2, 2.5), **V)
c.foto("helicoptero", 9.9, "i18", (.5, .5, 1.02), (.6, .4, 1.3), **V)
c.maq("corredor", 15.4, [0, 1.5, 6.4], [0, 1.2, 4.4], [0, .95, -1], [*[bloco([.12, 2.6, 7], [d * 1.5, 1.3, -1], "#3E4F48") for d in (-1, 1)], bloco([3.1, .1, 7], [0, 2.6, -1], "#2B3732"), bloco([2.9, .06, 7], [0, .2, -1], "#1F5470", glow=.12), *[deitado(.06, 2.8, [0, 2.35, z], "#8E5A3A") for z in (.6, -1, -2.6)], *[cil(.05, 6.6, .05, [d * 1.35, 2.0, -1], "#6E767B", tilt=[dict(atMs=0, value=P2)], rotationY=P2) for d in (-1, 1)], *anda([p for x, z in ((-.65, .2), (.05, -.6), (.7, .1)) for p in [*soldado(x, z, 1.35, .12, pa=False), bola(.05, [x + .2, .85, z + .3], "#FFF0B0", glow=3)]], (9.9, 0, 0, .8), (15.4, 0, 0, -.6)), lz(0, 0, 1.4, .9, 6, 4, "#FFE9B0")], bx(3.2, 7, "#26332E"), dict(FRIO, focus=[0, .9, -.4]), **R, **F31)
c.motion("mito", 22.8, P("ListaRiscada", .5, .5, 1.35, itens=[dict(texto="morreram em poucos dias", emMs=c.r(17.2), riscaMs=c.r(19.5)), dict(texto="os três sobreviveram", emMs=c.r(21.0))], largura=640))
c.foto("teto", 30.6, "sale", (.45, .5, 1.02), (.48, .42, 1.35), **V)
c.foto("robos", 34.1, "robo", (.5, .5, 1.02), (.5, .5, 1.25), **V)
c.foto("robos2", 37.0, "remo", (.5, .5, 1.02), (.55, .5, 1.25), **V)
c.motion("dez", 40.4, P("AnelBrilho", .5, .5, 1.35, ate=10, durMs=1400, sufixo="%", rotulo="feito por máquina", tamanho=380))
c.foto("gente", 46.1, "i19", (.4, .5, 1.02), (.35, .42, 1.3), **V)
def telhado():
    r = random.Random(9); o = [bloco([7, .3, 3.6], [0, .15, 0], "#5E6B63"), bloco([7, .5, .2], [0, .45, -1.7], "#6E7B73")] + [bloco([s, s * .7, s], [round(r.uniform(-3, 3), 2), .33 + s * .3, round(r.uniform(-1.3, 1.2), 2)], ("#22262A", "#3A3F45")[i % 2], tilt=[dict(atMs=0, value=r.uniform(-.5, .5))]) for i in range(34) for s in [r.uniform(.1, .26)]]
    return o + [cil(.3, 3.2, .36, [1.9, 1.9, -1.4], "#D9DED6"), *[cil(.34, .4, .36, [1.9, .9 + i * .85, -1.4], VM) for i in range(3)]]
c.maq("pa", 53.0, [-2.2, 2.0, 6.0], [.3, 1.7, 4.8], [0, 1.0, 0], [*telhado(), *anda(soldado(0, .2, 1.4, .3), (46.1, -3.0, 0, 0), (47.8, -.4, 0, 0), (49.3, -.4, 0, 0), (50.8, -3.4, 0, .2)), *anda(soldado(1.0, .7, 1.4, .3), (47.0, -4.4, 0, 0), (49.2, 0, 0, 0), (51.0, 0, 0, 0), (52.8, -4.4, 0, .2)), bola(.09, [-.1, .7, .5], "#22262A", fromMs=k(47.9), untilMs=k(49.4), moves=[dict(atMs=k(48.2), position=[-.1, .7, .5]), dict(atMs=k(48.8), position=[.8, 1.6, -.6]), dict(atMs=k(49.4), position=[1.4, .4, -1.9])])], bx(7.4, 4), dict(LAB, focus=[0, .9, 0]), **R, **F31)
c.foto("dose", 57.0, "i30", (.5, .4, 1.02), (.5, .36, 1.2), **V)
c.foto("liquidadores", 61.3, "liq", (.5, .5, 1.02), (.5, .45, 1.2), **V)
c.foto("medalha", 63.9, "meda", (.5, .5, 1.02), (.75, .55, 1.4), **V)
c.foto("sarcofago", 69.9, "bloc", (.5, .55, 1.02), (.5, .4, 1.25), **V)
c.foto("dizer", 73.6, "i55", (.5, .45, 1.02), (.45, .4, 1.2), **V)
c.tx = [T(.3, 2.9, "Até 10 de maio", size=52), T(3.5, 7.0, "5 mil toneladas", size=52), T(7.5, 9.7, "Quase nada acertou", size=48, color="secondary"), T(10.4, 14.9, "Três homens", size=52, position="top"), T(23.1, 27.4, "O telhado", eyebrow="Tenente-coronel Saleev, 1986", size=54), T(28.0, 30.3, "Alguém ia subir", size=50, color="secondary"), T(31.0, 33.8, "60 robôs", size=54), T(34.3, 36.7, "Queimaram", size=54, color="secondary"), T(40.7, 45.8, "O resto foi gente", size=52), T(50.7, 52.8, "40 a 90 segundos", size=48, position="top", color="secondary"), T(55.0, 56.8, "A dose da vida", size=48), T(57.4, 61.0, "600 mil liquidadores", size=48), T(64.3, 67.8, "Aço e concreto", size=50), T(68.3, 69.7, "O sarcófago", size=52, color="secondary"), T(70.2, 73.2, "O que dizer?", size=52)]
c.so += [S("motor", 3.2, durationMs=4500, volume=.7), S("impacto", 19.5, volume=.7), S("toque", 21.0), S("vento", 23.0, durationMs=4000, volume=.6), S("motor", 30.8, durationMs=2000, volume=.5), S("impacto", 34.3, volume=.6), S("impacto", 40.6, volume=.6), S("passagem", 46.4), S("passagem", 49.4), S("impacto", 50.8, volume=.7), S("impacto", 64.8, volume=.7)]
c.salva()

# 10 =============================================================== o erro de três anos
c = Cap(10, 121.4, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("viena", 6.4, "vien", (.5, .5, 1.02), (.5, .45, 1.3), **V)
c.foto("explica", 13.6, "lega", (.45, .4, 1.3), (.5, .4, 1.05), **V)
c.motion("relatorio", 24.8, P("Dossie", .5, .5, 1.12, codigo="RELATÓRIO, AGO 1986", linhas=[dict(rotulo="Operadores", valor="culpados"), dict(rotulo="Treinamento", valor="falhou"), dict(rotulo="Defeitos", valor="os do projeto", tarja=True)], carimbo="CORTADO", carimboMs=c.r(21.0)), **R)
c.maq("duas", 32.0, [-1.6, 1.5, 5.0], [.1, 1.4, 5.2], [0, .95, 0], [bloco([.12, 3, 2.4], [0, 1.5, -.4], "#26332E"), bloco([3, 3, .1], [-1.55, 1.5, -1.4], "#6E3A36"), bloco([3, 3, .1], [1.55, 1.5, -1.4], "#2B4A6B"), *mesa(-1.3, .5, 1.4, .6, .75, "#8E5A1C"), *operador(-1.3, -.1, 1.65, touca=False, cor="#2A2D36"), CARTAZ("EM PÚBLICO", -1.3, .45, .85, 1.5, .34, 130), *operador(1.3, .1, 1.65, touca=False, cor="#2A2D36", fromMs=k(28.4)), CARTAZ("POR DENTRO", 1.3, .3, .85, 1.5, .34, 130, "#1F5E86", fromMs=k(28.4))], bx(6.4, 4, CH), SALA, **R, **F31)
c.maq("tribunal", 39.6, [-2.4, 1.8, 6.6], [.1, 1.6, 6.3], [0, 1.0, 0], [bloco([7, 3.2, .1], [0, 1.6, -1.7], "#7A3A2E"), bloco([3.4, 1.2, .5], [0, .62, -1.1], "#5A3018"), *operador(0, -1.35, 1.6, touca=False, cor="#26282E", y=.5), *[p for i, x in enumerate((-2.25, -1.35, -.45, .45, 1.35, 2.25)) for p in civil(x, .6, ("#4A5056", "#5C6B4A", "#4C5B78")[i % 3], 1.35, 3)], bloco([5.4, .5, .1], [0, .27, 1.0], "#6B4830"), *[CARTAZ("10 ANOS", x, .3, 1.08, .8, .28, 120, fromMs=k(t)) for x, t in ((-2.25, 35.4), (-1.35, 36.6), (-.45, 37.4))]], bx(7, 4.8, "#4A2E22"), SALA, **R, **F31)
c.foto("akimov", 46.0, "akim", (.5, .42, 1.15), (.5, .38, 1.0), **V)
c.foto("nunca", 48.9, "sala3", (.6, .55, 1.4), (.45, .5, 1.15), **V)
c.maq("gaveta", 51.6, [1.8, 1.8, 4.2], [.1, 1.7, 3.1], [0, 1.2, 0], [*gaveta(abre=49.2), bloco([6, 3.2, .1], [0, 1.6, -1.2], "#2B3A44"), lz(0, .3, 2.2, 1.6, 6, 4, "#FFE9B0")], bx(5, 3.4), SALA, **R, **F31)
c.motion("ano", 55.8, P("AnoGigante", ano="1983", frase="três anos antes", foto=c.fig("igna", .5, .5, 1.05)))
c.foto("ignalina", 60.6, "igna", (.5, .5, 1.02), (.5, .6, 1.4), **V)
c.maq("teste83", 68.2, [-1.7, 1.7, 5.8], [.1, 1.5, 4.5], [0, 1.3, 0], [*reator(0, -.4, 1.05, pot=((0, 1), (64.0, 2), (66.0, 3)), barras=((61.8, 0), (64.4, .4))), *operador(-2.0, .5, 1.4), *operador(2.0, .5, 1.4, pele=0), lz(0, 0, .7, .8, 10, 4, "#FF8A2A", fromMs=k(66.0))], bx(7, 4.6, CH), dict(LAB, focus=[0, 1.3, 0]), **R, **F31)
c.foto("outro", 73.8, "i22", (.4, .5, 1.02), (.6, .45, 1.35), **V)
c.foto("quatro", 76.6, "i23", (.5, .45, 1.02), (.5, .4, 1.2), **V)
c.maq("engaveta", 80.3, [-1.6, 1.7, 4.0], [0, 1.6, 3.2], [0, 1.2, 0], [*gaveta(fecha=78.6, rotulo="DEPOIS", papel="AVISO"), bloco([6, 3.2, .1], [0, 1.6, -1.2], "#2B3A44"), lz(0, .3, 2.2, 1.6, 5, 4, "#FFE9B0")], bx(5, 3.4), FRIO, **R, **F31)
c.maq("reuniao", 88.4, [1.9, 1.6, 5.4], [-.2, 1.4, 4.4], [0, .95, 0], [bloco([6.4, 3, .1], [0, 1.5, -1.5], "#5E4A3A"), *mesa(0, .2, 3.6, 1.0, .62, "#8E5A1C"), *[p for i, x in enumerate((-1.4, -.47, .47, 1.4)) for p in operador(x, -.6, 1.6, touca=False, cor=("#26282E", "#4C5B78", "#5A3B28", "#3F4A44")[i], pele=3)], CARTAZ("NUNCA VAI ACONTECER", 0, .42, .78, 2.6, .36, 140, "#26332E", fromMs=k(83.4))], bx(6.4, 3.8, "#4A2E22"), SALA, **R, **F31)
c.motion("ano92", 94.0, P("AnoGigante", ano="1992", frase="a conta refeita", foto=c.fig("vien", .5, .5, 1.05)))
c.motion("conta", 103.8, P("ListaRiscada", .5, .5, 1.3, itens=[dict(texto="tudo culpa deles", emMs=200, riscaMs=c.r(96.6)), dict(texto="eles erraram", emMs=c.r(99.4)), dict(texto="a causa: o projeto", emMs=c.r(101.4))], largura=600))
c.motion("sequencia", 117.0, P("Passos", .5, .5, 1.12, itens=[dict(texto="reator sem casca", emMs=c.r(106.1)), dict(texto="defeito engavetado", emMs=c.r(108.1)), dict(texto="teste atrasado", emMs=c.r(110.1)), dict(texto="equipe sem aviso", emMs=c.r(112.0)), dict(texto="um botão", emMs=c.r(114.0))], cor=VM, corpo=46))
c.foto("antes", 121.4, "len2", (.6, .5, 1.3), (.5, .5, 1.02), **V)
c.tx = [T(.3, 3.4, "Viena, agosto de 1986", size=48), T(9.8, 13.3, "Franqueza rara", size=50), T(39.8, 42.4, "Não foram julgados", size=48), T(42.8, 45.8, "Morreram em maio", size=48, color="secondary"), T(46.3, 48.7, "Nunca souberam", size=52), T(56.0, 60.3, "Usina de Ignalina", eyebrow="Lituânia", size=50), T(62.3, 64.0, "Descem as barras", size=48, position="top"), T(64.3, 66.0, "A potência sobe", size=48, color="secondary", position="top"), T(68.5, 73.3, "E não foi só lá", size=52), T(74.0, 76.4, "Reator 4, Chernobyl", size=50, color="secondary"), T(78.7, 80.2, "Ninguém corrigiu", size=48, position="top"), T(85.6, 88.2, "O aviso não chegou", size=46, position="top"), T(117.3, 121.0, "Antes daquela noite", size=50)]
c.so += [S("impacto", .3, volume=.6), S("carimbo", 21.0), S("carimbo", 35.4, volume=.6), S("carimbo", 36.6, volume=.6), S("carimbo", 37.4, volume=.6), S("passagem", 49.2), S("impacto", 51.7), S("subida", 62.4, durationMs=2200), S("impacto", 66.1, volume=.7), S("impacto", 75.1), S("clique", 79.2), S("impacto", 88.6, volume=.6), S("impacto", 96.6, volume=.6), *[S("impacto", t, volume=.45) for t in (106.1, 108.1, 110.1, 112.0, 114.0)]]
c.salva()

# 11 =============================================================== o que ficou
c = Cap(11, 78.0, dict(already=4, alreadyPaid=[1, 2, 3]))
c.foto("memoria", 9.8, "iwho", (.7, .5, 1.02), (.45, .5, 1.25), **V)
c.motion("conta", 17.6, P("Rolagem", .5, .48, 1.4, valores=["30", "4.000"], em=[0, c.r(14.2)], rotulo="diretas · projeção a longo prazo", tamanho=180, cor=VM))
c.foto("floresta", 22.6, "flor", (.5, .4, 1.0), (.5, .3, 1.25), **V)
c.foto("criancas", 29.4, "urso", (.5, .45, 1.02), (.45, .4, 1.25), **V)
c.foto("trem", 33.2, "i20", (.5, .5, 1.02), (.45, .5, 1.25), **V)
c.foto("continuou", 37.9, "nsc1", (.6, .5, 1.05), (.5, .5, 1.4), **V)
c.motion("desliga", 41.4, P("Chave", .5, .5, 2.0, trocas=[c.r(39.8)], ligada=True, largura=300, cor="#2FA85A"))
c.maq("consertado", 45.4, [-1.3, 1.7, 3.0], [0, 1.45, 2.4], [0, .9, 0], [*parede(), bloco([6, .6, 1.8], [0, .3, 0], "#A9B8AE"), *botao(0, .6, .1, 1.05, cor="#2FA85A")], bx(6.8, 4, CH), LAB, **R, **F31)
c.foto("arco", 51.2, "nsc3", (.5, .5, 1.02), (.45, .45, 1.25), **V)
c.foto("pronto", 53.4, "nsc", (.5, .5, 1.02), (.5, .45, 1.2), **V)
c.foto("drone", 58.4, "fogo", (.5, .35, 1.0), (.4, .25, 1.35), **V)
c.foto("verde", 62.2, "priaer", (.5, .5, 1.05), (.45, .4, 1.4), **V)
c.foto("raposa", 64.1, "rapo", (.5, .45, 1.02), (.45, .45, 1.2), **V)
c.foto("cavalos", 66.0, "cav", (.5, .5, 1.02), (.5, .5, 1.2), **V)
c.foto("roda", 72.4, "roda", (.5, .55, 1.0), (.5, .3, 1.2), **V)
c.foto("fim", 78.0, "p01", (.5, .5, 1.02), (.62, .4, 1.3), **V)
c.tx = [T(2.4, 5.4, "30 mortes diretas", size=50), T(20.4, 22.4, "Ninguém tem certeza", size=46, color="secondary"), T(29.8, 33.0, "350 mil sem casa", size=50), T(35.6, 37.7, "Continuou ligada", size=50, color="secondary"), T(39.8, 41.2, "Ano 2000", size=54, position="top"), T(45.6, 50.9, "Um arco sobre trilhos", eyebrow="2016", size=46), T(53.6, 56.2, "Fevereiro de 2025", size=46), T(72.7, 75.2, "Eram só três dias", size=48)]
c.so += [S("impacto", 2.4, volume=.5), S("clique", 39.9), S("impacto", 40.0, volume=.6), S("motor", 46.7, durationMs=3500, volume=.5), S("impacto", 56.4, volume=.7), S("vento", 58.6, durationMs=5000, volume=.6), S("toque", 72.6)]
c.salva()
