#!/usr/bin/env python3
"""Monta os storyboards de stuxnet-c01..c10. Kit em kit.py, peças em pecas.py."""
from pecas import *
V = dict(look="natural"); R = dict(reconstruction=True)
def seq(c, *itens):
    for i, b, f, *m in itens: c.foto(i, b, f, *(m or [(.5, .5, 1.03), (.5, .47, 1.24)]), **V)
def fl(c, i, b, v, de=(.5, .5, 1.02), ate=(.5, .5, 1.1), **x): c.filme(i, b, v, de, ate, **V, **x)
def zo(x, y, a=1.0, b=1.18): return [(x, y, a), (x, y, b)]
A1, A2 = [(.42, .5, 1.05), (.58, .5, 1.2)], [(.58, .52, 1.2), (.46, .5, 1.05)]
PM, PN, PT = bx(7.6, 4.4, "#7E7468"), bx(9.0, 5.0, "#2A2E38"), bx(8.0, 4.6, "#4A2E22")
PG = bx(9.4, 5.2, "#6E6A60")
LIVRE = ("MENTIRA", "TUDO NORMAL", "NA TELA", "DE VERDADE")
def cena(c, i, b, p, q, t, o, base=PN, mood=USINA, **x):
    """afasta a câmera até as placas do alto caberem no quadro"""
    o = [dict(s, position=[s["position"][0], min(s["position"][1], 2.05), s["position"][2]]) if s.get("text") and s["text"] not in LIVRE and s["position"][2] < -.85 and s["position"][1] > 2.05 else s for s in o]
    if any(isinstance(s.get("size"), list) and len(s["size"]) > 1 and s["size"][1] >= 3 and s["size"][0] >= 3.6 for s in o): o = [dict(s, position=[*s["position"][:2], -1.36]) if s.get("text") and s["text"] not in LIVRE and s["position"][1] > 1.38 and -1.36 < s["position"][2] < -.5 else s for s in o]
    al = [(max(m["position"][1] for m in s.get("moves", [s])), s["position"][2], s.get("height", .4)) for s in o if s.get("type") == "sign" or s.get("text")]
    p, q = list(p), list(q)
    for _ in range(40):
        def cabe(v):
            d = v[2] - t[2]; m = (t[1] - v[1]) / d
            return all(y + h / 2 <= v[1] + m * (v[2] - z) + .222 * (v[2] - z) for y, z, h in al)
        if cabe(q) and cabe(p): break
        for v in (p, q):
            if not cabe(v): v[2] += .1; v[1] += .015
    c.maq(i, b, p, q, t, o, base, mood, **R, **F31, **x)
NAT, WAS, TEL, MIN, TEH, DUB, HOL, PAK, LIB = [51.72, 33.72], [-77.04, 38.9], [34.8, 31.9], [27.56, 53.9], [51.4, 35.7], [55.3, 25.2], [5.3, 52.1], [73.1, 33.6], [13.2, 32.9]
PU, PM2 = bx(8.6, 5.0, "#39424E"), bx(8.0, 4.8, "#4A2E22")
KR = PM2
def operador(c, t="TUDO NORMAL"): return salactl(t)

# 1 ================================================================ gancho
c = Cap(1, 33.4, dict(lightAt=[18300, 20900, 22600, 28100]))
cena(c, "quebra", 4.0, [-1.6, 1.7, 5.2], [.1, 1.5, 4.0], [0, .95, 0], [*paredeu(), *fileira(9, 2), *quebra(-.9, .5, 1.05, 1.0, 2, .1), *quebra(.9, .45, 1.05, 2.6, 4, 1.4)], PU, PERIGO)
cena(c, "enterrada", 6.5, [1.2, 1.9, 6.4], [.1, 1.7, 5.4], [0, 1.35, 0], natcorte(), PG)
seq(c, ("centenas", 10.2, "cascata", *zo(.5, .5, 1.05, 1.28)))
cena(c, "tela", 13.6, [1.5, 1.7, 5.2], [.1, 1.6, 3.9], [0, 1.35, -.6], operador(c), PU)
cena(c, "mente", 15.5, [.7, 1.8, 3.0], [0, 1.75, 2.3], [0, 1.7, -1.2], [*paredeu("#46525E"), *telav(0, 1.75, -1.32, 1.35, untilMs=k(14.3)), *telav(0, 1.75, -1.32, 1.35, "MENTIRA", VM, fromMs=k(14.3))], PU)
c.motion("virus", 18.2, P("ChuvaCodigo", cor="#FF6A5A", children=txt("UM VÍRUS", 120, "#FFFFFF")))
cena(c, "q1", 20.8, [-1.5, 1.6, 5.4], [.3, 1.4, 4.4], [.4, .95, 0], semnet(), PU)
seq(c, ("q2", 22.5, "sala3", *zo(.6, .55, 1.05, 1.25)))
cena(c, "q3", 27.0, [1.5, 1.8, 4.6], [.1, 1.5, 3.1], [0, .85, .2], sitmesa(), KR, SALA)
cena(c, "festa", 33.4, [-1.7, 1.7, 5.8], [.2, 1.5, 4.6], [0, 1.1, -.4], festa_(27.0, 33.4), KR, QUENTE)
c.tx = [T(.3, 2.5, "Irã, 2010", size=56), T(2.8, 6.3, "Uma usina embaixo da terra", size=48), T(6.7, 9.9, "Centenas quebradas", size=52), T(18.4, 20.7, "Como entrou, sem internet?", size=46), T(21.0, 22.4, "Por que ninguém viu?", size=50), T(22.8, 26.8, "Metal na Casa Branca?", size=48), T(28.2, 33.0, "Descoberto numa festa", size=50)]
c.so += [S("impacto", 1.0), S("impacto", 2.6), S("passagem", 4.1), S("toque", 11.4), S("impacto", 14.3), S("impacto", 15.7), S("toque", 18.3), S("toque", 20.9), S("toque", 22.7), S("impacto", 28.2)]
c.salva()

# 2 ================================================================ a fábrica enterrada
c = Cap(2, 52.8, dict(already=4))
c.globo("onde", 3.3, gc((0, 48, 30, 1.6, .1), (3.3, 51.72, 33.5, .5, .3)), (60, 15), pins=[pin(NAT, "NATANZ", 1.0)], countries=["Iran"])
seq(c, ("segredo", 5.7, "natanz", *zo(.55, .55, 1.05, 1.25)))
c.motion("contou", 8.2, P("ListaRiscada", .5, .46, 1.5, itens=[dict(texto="Segredo", emMs=100, riscaMs=c.r(6.4))], largura=520))
cena(c, "saloes", 11.4, [-1.3, 1.9, 6.2], [.1, 1.6, 4.9], [0, 1.25, 0], [*natcorte(), CARTAZ("DOIS SALÕES", 0, .3, .46, 1.7, .3, 140, "#22335C")], PG)
cena(c, "parede", 14.1, [1.6, 1.6, 5.0], [.3, 1.4, 4.1], [0, 1.05, 0], [bloco([1.5, 2.2, 2.2], [.5, 1.12, -.3], CONC), *[bloco([1.52, .02, 2.22], [.5, q, -.3], "#8E8A80") for q in (.6, 1.1, 1.6)], *tecnico(-1.1, .3, 1.25), bloco([1.5, .03, .03], [.5, 2.4, .8], VM, glow=.6), CARTAZ("2,5 METROS", .5, 1.15, .84, 1.35, .36, 140, VM)], PU)
cena(c, "terra", 17.8, [1.4, 2.4, 5.4], [.2, 2.1, 4.3], [0, 1.6, 0], natcorte(15.7), PG)
seq(c, ("tubos", 20.7, "cascata", *A1))
cena(c, "centri", 23.7, [-1.4, 1.6, 4.2], [.1, 1.45, 3.2], [0, 1.0, 0], [*paredeu(), *fileira(9, 2), *centrif(0, .55, 1.0), *gira(0, .55, 1.0, 20.7, 23.8, 1.8), CARTAZ("CENTRÍFUGAS", 0, 2.3, -.9, 2.1, .42, 150, "#22335C", fromMs=k(22.1))], PU)
seq(c, ("po", 26.4, "forno", *zo(.5, .5, 1.05, 1.25)))
fl(c, "dois", 31.2, "e_u", corta=2)
cena(c, "separa", 34.7, [1.3, 1.7, 5.4], [.1, 1.5, 4.7], [0, 1.0, 0], [*separa(31.4, 33.4), CARTAZ("LEVE", 0, .28, .92, .7, .28, 120, "#8A6A1E", fromMs=k(33.2)), *[CARTAZ("PESADO", d * 1.12, .28, .92, .84, .26, 110, "#8E2A2A", fromMs=k(33.2)) for d in (-1, 1)]], PU)
c.motion("voltas", 37.6, P("Contador", .5, .47, 1.35, valor=1000, rotulo="voltas por segundo", durMs=1500, largura=640))
seq(c, ("salada", 39.0, "salada", *zo(.55, .5, 1.05, 1.22)))
cena(c, "radio", 41.2, [-1.2, 1.7, 3.8], [.1, 1.4, 2.8], [0, .65, 0], [*spinner(0, .05, 0, 1.15), *trevo(0, .36, .72, .62)], bx(6, 4, "#8E7A5E"), MUSEU)
fl(c, "combust", 44.5, "e_torre", desde=1.2)
seq(c, ("bomba", 47.1, "metalu", *zo(.5, .45, 1.03, 1.2)))
seq(c, ("energia", 49.5, "ahmad", *zo(.5, .2, 1.0, 1.12)))
c.globo("duvida", 52.8, gc((49.5, 0, 38, 1.9, .1), (52.8, 20, 36, 1.75, .1)), (10, 10), pins=[pin(WAS, "ESTADOS UNIDOS", 49.8), pin(TEL, "ISRAEL", 50.6, side="left"), pin(NAT, "IRÃ", 49.6)], countries=["Iran", "Israel", "United States of America"])
c.tx = [T(3.6, 5.5, "Era segredo", size=56), T(5.9, 8.0, "2002: a oposição conta", size=46), T(18.2, 20.5, "Milhares de tubos", size=52), T(24.0, 26.2, "Urânio", size=60), T(28.3, 31.0, "O leve é o que interessa", size=46), T(35.8, 37.4, "Ou mais", size=54), T(37.9, 38.9, "Igual a isto", size=52), T(39.3, 41.0, "Alface radioativa", size=50), T(41.6, 44.3, "Um pouco: energia", size=50), T(44.9, 47.0, "Muito: bomba", size=56, color="secondary"), T(47.4, 49.3, "Irã: “é só energia”", size=50)]
c.so += [S("toque", 1.0), S("impacto", 6.4), S("impacto", 11.6), S("impacto", 15.7), S("motor", 20.8, durationMs=2800, volume=.35), S("clique", 22.1), S("toque", 26.6), S("clique", 33.2), S("subida", 34.8), S("toque", 39.2), S("impacto", 45.8), S("clique", 49.8), S("clique", 50.6)]
c.salva()

# 3 ================================================================ a mesa da Casa Branca
c = Cap(3, 52.4, dict(already=4))
seq(c, ("casa", 2.6, "casabranca", *zo(.5, .5, 1.03, 1.18)))
c.globo("ataque", 6.1, gc((2.6, 40, 33, .85, .2), (6.1, 45, 33.5, .7, .3)), (45, 10), pins=[pin(TEL, "ISRAEL", 2.8, side="left"), pin(NAT, "NATANZ", 3.2)], routes=[dict(rota(4.5, 6.0, TEL, [43, 34.2], NAT, cor="#FF5A50"), airplane=True)], countries=["Israel", "Iran"])
seq(c, ("guerra", 8.3, "f15b", *zo(.5, .5, 1.05, 1.25)))
cena(c, "ideia", 14.9, [-1.5, 1.7, 5.2], [.1, 1.5, 4.2], [0, 1.1, 0], [*paredeu("#4A5060"), *terno(-1.25, .2, "#26324E", 1.55), CARTAZ("E SE QUEBRASSE SOZINHA?", .1, 2.45, -1.38, 3.3, .42, 140, VM, fromMs=k(10.8)), *quebra(.9, .2, 1.05, 12.2, 3, 11.0)], PU)
c.motion("faz", 20.2, P("ListaRiscada", .5, .46, 1.35, itens=[dict(texto="Apaga arquivo", emMs=c.r(16.0)), dict(texto="Rouba senha", emMs=c.r(17.3))], largura=620))
cena(c, "igual", 25.2, [1.5, 1.6, 4.8], [.1, 1.45, 3.9], [0, 1.0, 0], [*paredeu(), *centrif(-1.0, 0, 1.05), *[dict(i, fromMs=k(21.8)) for i in centrif(1.0, 0, 1.05)], CARTAZ("A DO IRÃ", -1.0, .3, .5, 1.1, .3, 120, "#8E2A2A"), CARTAZ("IGUAL", 1.0, .3, .5, 1.1, .3, 120, "#1E7A4A", fromMs=k(21.8)), CARTAZ("=", 0, 1.2, 0, .4, .4, 220, "#22335C", fromMs=k(21.8))], PU)
c.motion("khan", 28.5, P("FotoImpressa", .6, .44, 1.0, largura=360, altura=480, presa="fita", children=c.fig("khan", .5, .5)))
c.globo("mercado", 33.2, gc((28.5, 45, 38, 1.45, .1), (33.2, 40, 36, 1.35, .15)), (50, 12), pins=[pin(HOL, "HOLANDA", 28.7, side="left"), pin(PAK, "PAQUISTÃO", 29.4), pin(NAT, "IRÃ", 31.0), pin(LIB, "LÍBIA", 32.3, side="left")], routes=[rota(28.6, 29.5, HOL, [38, 48], PAK), rota(30.2, 31.2, PAK, [62, 35.5], NAT, cor="#FF5A50"), rota(31.8, 32.8, PAK, [45, 24], LIB, cor="#FF5A50")])
seq(c, ("libia", 37.1, "libia", *A2))
seq(c, ("bush", 38.9, "bushsaida", *zo(.45, .5, 1.05, 1.22)), ("sala", 40.9, "sit", *zo(.5, .5, 1.03, 1.18)))
cena(c, "mesa", 44.0, [-1.5, 1.8, 4.8], [.1, 1.55, 3.6], [0, .95, .1], [*sitmesa(cacos=False), *[dict(q, fromMs=k(41.2 + .13 * i)) for i, q in enumerate(caco(0, .7, .4, 1.15, 14, 7, 1.7, .7))]], KR, SALA)
cena(c, "perto", 47.5, [1.0, 1.7, 2.5], [.2, 1.45, 1.8], [0, .7, .35], [*sitmesa()], KR, SALA)
cena(c, "nada", 50.1, [-.9, 2.2, 3.2], [0, 1.9, 2.6], [0, .7, .3], [*sitmesa()], KR, SALA)
cena(c, "verde", 52.4, [1.3, 1.7, 5.0], [.1, 1.6, 4.1], [0, 1.1, 0], sitmesa(verde=50.8), KR, dict(SALA, ambient=.4))
pay(c, (3, 44.2))
c.tx = [T(.3, 2.4, "Washington", size=56), T(4.0, 5.9, "O medo: um ataque", size=50), T(6.4, 8.2, "E uma guerra", size=54), T(15.2, 18.4, "O que um vírus faz", size=48), T(18.7, 20.1, "Mas quebrar metal?", size=52, color="secondary"), T(25.5, 28.3, "A. Q. Khan levou o projeto", size=44), T(28.8, 31.0, "Vendido às escondidas", size=48), T(33.6, 36.9, "As da Líbia, nos EUA", size=48), T(37.4, 38.8, "Fim do governo Bush", size=48), T(39.2, 40.8, "Sala de crise", size=54), T(41.3, 43.8, "Pedaços de metal", size=52), T(44.1, 47.3, "Era uma centrífuga", size=52), T(47.6, 50.0, "E nenhuma bomba", size=52), T(50.5, 52.2, "Sinal verde", size=58, color="secondary")]
c.so += [S("motor", 4.5, durationMs=1600, volume=.35), S("impacto", 6.4), S("toque", 10.8), S("impacto", 12.2), S("clique", 16.0), S("clique", 17.3), S("impacto", 18.8), S("clique", 21.8), S("toque", 25.4), S("clique", 29.4), S("clique", 31.0), S("clique", 32.3), S("impacto", 41.2), S("impacto", 44.2), S("impacto", 47.8), S("subida", 50.4)]
c.salva()

# 4 ================================================================ um lugar sem internet
c = Cap(4, 54.7, dict(already=4, alreadyPaid=[3]))
seq(c, ("natanz", 2.0, "natanz22", *zo(.45, .5, 1.03, 1.15)))
cena(c, "semfio", 7.0, [1.5, 1.6, 5.4], [.3, 1.4, 4.3], [.5, .95, 0], semnet(), PU)
cena(c, "perfeita", 9.0, [-1.2, 1.6, 4.4], [0, 1.4, 3.6], [0, 1.0, 0], [*paredeu(), *cofref(0, -.2, 1.05), CARTAZ("SEGURANÇA PERFEITA", 0, 2.35, -1.38, 2.7, .42, 140, "#1E7A4A", fromMs=k(7.3))], PU)
cena(c, "chega", 11.3, [1.3, 1.6, 4.2], [.3, 1.35, 3.0], [.15, 1.0, .2], [*paredeu(), *tecnico(-.45, -.1, 1.55), *mov(pendr(.75, 1.05, .35, 1.25), 9.1, 10.4, -.25, .05, .2)], PU, PERIGO)
seq(c, ("dentro", 13.5, "usb4", *zo(.5, .5, 1.05, 1.25)))
c.motion("pasta", 17.8, P("ListaRiscada", .5, .46, 1.4, itens=[dict(texto="Abrir a pasta", emMs=c.r(13.9)), dict(texto="Clicar no arquivo", emMs=c.r(15.7), riscaMs=c.r(16.6))], largura=600))
cena(c, "pula", 21.9, [-2.4, 1.7, 5.0], [1.6, 1.6, 4.6], [0, .95, 0], rede(17.9, .75), PU)
c.motion("quem", 23.3, P("Suspeitos", qtd=5, texto="Quem levou?"))
c.globo("holanda", 27.1, gc((23.3, 15, 48, 1.3, .1), (27.1, 5.6, 52.0, .4, .2)), (15, 10), pins=[pin(HOL, "HOLANDA", 24.8)], countries=["Netherlands"])
cena(c, "van", 31.0, [-1.4, 1.6, 4.4], [.1, 1.4, 3.3], [0, 1.0, 0], [*paredeu("#5E6A78"), *engen(.45, 0, 1.65), CARTAZ("VAN SABBEN", .45, .55, .5, 1.3, .3, 125, "#22335C", fromMs=k(27.2))], PU, MUSEU)
seq(c, ("vliss", 34.6, "vliss", *A1))
cena(c, "dentro2", 37.5, [1.5, 1.6, 4.8], [.2, 1.45, 3.8], [0, .95, 0], [*paredeu(), *fileira(9, 1, .55, -1.0), *mov(engen(-1.6, .1, 1.5, False), 34.7, 36.2, .9), *mov(caixinha(-1.1, .75, .45, .55), 34.7, 36.4, 1.5, -.12, -.1), *mesa(.6, .3, 1.3, .7, .56, "#7A7468"), CARTAZ("SEGUNDO O JORNAL", 0, 2.4, -1.38, 2.4, .38, 130, "#22335C")], PU)
seq(c, ("hayden", 40.6, "hayden2", *zo(.4, .3, 1.03, 1.18)), ("hayden2", 44.4, "hayden", *zo(.5, .15, 1.0, 1.12)))
cena(c, "vazia", 46.8, [-1.1, 1.6, 4.0], [0, 1.3, 3.1], [0, .75, 0], [*salam("#4E4A44"), *cad(0, -.1, "#5B3B26", 1.5), CARTAZ("VAN SABBEN", 0, 2.0, -1.38, 1.8, .4, 150, "#22335C")], KR, dict(NOTURNO, ambient=.7))
c.globo("dubai", 49.9, gc((46.8, 53.5, 30, .9, .2), (49.9, 55.2, 25.6, .4, .3)), (60, 5), pins=[pin(DUB, "DUBAI", 47.2), pin(NAT, "NATANZ", 47.0)])
seq(c, ("estrada", 51.3, "dubai2", *zo(.5, .6, 1.05, 1.2)))
cena(c, "comeca", 54.7, [-1.5, 1.7, 5.0], [.1, 1.5, 3.9], [0, .95, 0], [*paredeu(), *fileira(9, 2), *quebra(0, .5, 1.05, 53.2, 6, 51.6)], PU, PERIGO)
pay(c, (1, 10.4))
c.tx = [T(2.4, 6.6, "Sem internet", size=60), T(9.3, 11.1, "Um pendrive", size=60), T(11.6, 13.3, "O vírus ia aqui", size=52), T(18.2, 21.6, "Uma máquina passa à outra", size=44), T(22.1, 23.2, "Quem levou?", size=56), T(23.6, 26.9, "2024: um jornal aponta", size=46), T(28.6, 30.8, "Engenheiro", size=54), T(31.4, 34.4, "Serviço secreto holandês", size=44), T(37.8, 40.4, "Michael Hayden, ex-CIA", size=46), T(40.9, 44.1, "“É assunto secreto”", size=50), T(44.8, 46.6, "Não pode responder", size=50), T(48.0, 49.7, "Van Sabben morreu em 2009", size=44), T(50.1, 51.2, "Acidente de moto", size=50), T(51.6, 54.3, "Meses depois", size=54)]
c.so += [S("impacto", 2.2), S("clique", 4.3), S("impacto", 7.3), S("impacto", 10.4), S("toque", 13.9), S("impacto", 16.6), *[S("clique", 17.9 + i * .75) for i in range(5)], S("toque", 24.8), S("clique", 27.2), S("passagem", 34.8), S("toque", 40.8), S("impacto", 47.2, volume=.6), S("impacto", 53.2)]
c.salva()

# 5 ================================================================ o vírus que não faz nada
c = Cap(5, 48.1, dict(already=4, alreadyPaid=[1, 3]))
cena(c, "comum", 3.4, [-1.3, 1.6, 4.8], [.1, 1.45, 3.9], [0, 1.0, 0], [*paredeu("#4A4458"), *masc(0, 0, "#26282E", 1.6), *saco(1.05, .05, .1, 1.1), *chaveo(-1.15, 1.1, .1, 1.2), CARTAZ("SENHA", -1.1, .6, .2, .9, .28, 120, "#8A6A1E")], PU, NOTURNO)
seq(c, ("este", 5.7, "teclado", *zo(.5, .5, 1.03, 1.2)))
c.motion("mundo", 8.6, P("GloboDigital", .5, .5, 1.35, tamanho=420, cor="#FF6A5A", lon=50, lat=25, giro=14, rede=True))
c.motion("cem", 10.0, P("Contador", .5, .47, 1.35, valor=100000, rotulo="computadores", durMs=1000, largura=680))
cena(c, "nada", 13.6, [1.2, 1.7, 6.2], [-.4, 1.6, 5.8], [0, .95, 0], [*rede(10.2, .25), *[CARTAZ("NADA", (i - 2) * 1.02, 1.62, .1, .74, .26, 120, "#22335C", fromMs=k(12.3 + .15 * i)) for i in range(5)]], PU)
c.motion("procura", 17.2, P("Busca", .5, .47, 1.5, texto="uma peça de fábrica", digitaMs=1500, largura=620))
seq(c, ("caixinha", 19.6, "s7300", *zo(.5, .45, 1.0, 1.15)), ("painel", 21.9, "painel2", *A1))
cena(c, "comanda", 26.0, [-1.5, 1.7, 4.8], [.1, 1.5, 3.8], [0, 1.0, 0], [*paredeu(), *caixinha(-1.5, .3, .1, 1.0), deitado(.03, .7, [-.7, .3, .2], "#22272F"), *[p for j, x in enumerate((0, .85, 1.7)) for p in [*centrif(x, .1, .98), *gira(x, .1, .98, 21.9, 26.1, 2.2)]]], PU)
fl(c, "quase", 28.6, "e_aerea2", desde=1.2)
cena(c, "dorme", 31.2, [1.1, 1.6, 3.8], [.1, 1.4, 3.0], [0, 1.0, 0], [*paredeu("#4A4458"), *bancada(0, 2.4), *pc(0, .6, 0, 1.35, 28.9), CARTAZ("Z z z", .1, 2.05, .1, .9, .34, 160, "#22335C", fromMs=k(30.1))], PU, NOTURNO)
cena(c, "ladrao", 35.6, [-2.2, 1.7, 5.4], [1.4, 1.6, 4.8], [0, .8, -.2], [*casinhas(), *mov(masc(-3.2, .55, "#26282E", 1.35), 31.3, 35.4, 6.0)], bx(9, 4.6, "#3E5A44"), NOTURNO)
cena(c, "cofre", 38.0, [1.3, 1.6, 4.4], [.1, 1.4, 3.4], [0, 1.0, 0], [*paredeu("#4A4458"), *cofref(.75, -.3, 1.1), *masc(-.85, .15, "#26282E", 1.55), CARTAZ("SÓ ESTE", .75, 2.2, -.3, 1.3, .36, 150, VM, fromMs=k(36.4))], PU, NOTURNO)
c.motion("data", 42.0, P("CartaoData", .5, .46, 1.3, semana="DOM", dia="24", mes="JUN"))
c.motion("apaga", 44.1, P("Carregando", .5, .47, 1.4, durMs=1700, texto="Apagando o vírus", largura=620))
cena(c, "achou", 48.1, [-1.4, 1.9, 6.0], [.1, 1.4, 3.6], [0, 1.1, 0], [*natcorte(), CARTAZ("ACHOU", 0, 1.05, .46, 1.4, .42, 170, VM, fromMs=k(46.4))], PG, PERIGO)
c.tx = [T(.4, 3.2, "Vírus comum", size=56), T(3.7, 5.5, "Este não queria você", size=48), T(6.0, 8.4, "Deu a volta ao mundo", size=48), T(8.8, 9.9, "Ou mais", size=54), T(10.4, 12.1, "E o que ele fazia?", size=50), T(17.6, 19.3, "Esta caixinha cinza", size=50), T(19.6, 21.7, "Controla máquinas", size=52), T(22.4, 25.8, "E tinha que girar isto", size=48), T(26.4, 28.4, "Quase ninguém tem", size=50), T(28.8, 30.0, "Não achou?", size=54), T(31.7, 35.3, "Ladrão em 100 mil casas", size=42), T(38.4, 41.8, "Data para sumir: 2012", size=48), T(44.5, 46.2, "Embaixo da terra...", size=50)]
c.so += [S("toque", .3), S("impacto", 3.7), S("subida", 6.5), S("impacto", 8.7), S("clique", 12.3), S("impacto", 12.6), S("clique", 14.2), S("impacto", 17.4), S("motor", 22.0, durationMs=3800, volume=.35), S("toque", 30.1), S("passagem", 31.5), S("impacto", 36.4), S("carimbo", 40.0), S("impacto", 46.4)]
c.salva()

# 6 ================================================================ a tela mentirosa
c = Cap(6, 55.4, dict(already=4, alreadyPaid=[1, 3]))
def sal(a, b, v, extra=(), xs=(-1.0, 0, 1.0), cor="#E8862E"): return [*paredeu(), *fileira(9, 1, .55, -1.0), *[p for x in xs for p in [*centrif(x, .2, 1.02), *gira(x, .2, 1.02, a, b, v, cor)]], *extra]
cena(c, "observa", 4.5, [-1.4, 1.6, 4.4], [0, 1.45, 3.4], [-.2, .95, .1], [*sal(0, 4.6, 1.2, xs=(.3, 1.3)), *caixinha(-1.1, .3, .3, 1.0, .7)], PU)
cena(c, "acelera", 9.3, [1.4, 1.7, 4.6], [.1, 1.4, 3.1], [0, 1.0, .1], sal(4.5, 9.4, lambda t: 1.2 + max(0, t - 5.1) * 1.6, [CARTAZ("RÁPIDO DEMAIS", 0, 2.35, -.9, 2.2, .4, 150, VM, fromMs=k(7.4))]), PU, PERIGO)
c.motion("quinze", 10.9, P("Contador", .5, .47, 1.35, valor=15, rotulo="minutos", durMs=900, largura=520))
cena(c, "volta", 12.8, [-1.1, 1.6, 4.4], [.1, 1.45, 3.8], [0, 1.0, .1], sal(10.9, 12.9, 1.2), PU)
c.motion("dias", 17.0, P("Calendario", .5, .48, 1.35, folhas=[str(i) for i in (1, 2, 3, 5, 8, 12, 16, 20, 24, 26, 27)], durMs=2300, faixa="DIAS"))
cena(c, "freia", 21.4, [-1.5, 1.7, 4.6], [-.1, 1.4, 3.2], [0, 1.0, .1], sal(17.0, 21.5, lambda t: max(.12, 1.4 - max(0, t - 18.2) * .8), [CARTAZ("DEVAGAR DEMAIS", 0, 2.35, -.9, 2.3, .4, 150, "#2F5C8E", fromMs=k(19.6))], cor="#7FC8FF"), PU, FRIO)
c.motion("cinquenta", 23.2, P("Contador", .5, .47, 1.35, valor=50, rotulo="minutos", durMs=1000, largura=520))
cena(c, "solta", 24.5, [1.2, 1.5, 3.6], [.3, 1.4, 3.0], [0, 1.0, .2], sal(23.2, 24.6, lambda t: .5 + (t - 23.2) * 2.5), PU, PERIGO)
cena(c, "tubo", 30.1, [-.8, 1.5, 3.4], [.1, 1.3, 2.5], [0, .95, .3], [*paredeu(), *fileira(9, 1, .55, -1.0), *quebra(0, .4, 1.15, 28.6, 9, 24.7)], PU, PERIGO)
seq(c, ("devia", 32.7, "sala4", *zo(.35, .6, 1.05, 1.22)), ("gente", 36.2, "sala3", *zo(.65, .5, 1.05, 1.3)))
cena(c, "lindos", 38.4, [.9, 1.8, 2.6], [.1, 1.8, 1.9], [0, 1.75, -1.2], salactl(gente=False), PU)
def lado2(a, b, q=()): return corta2([*[p for j, x in enumerate((-3.0, -2.2, -1.4, -.7)) for p in (quebra(x, -.5 + .35 * (j % 2), .95, q[j], 3 + j, max(a, q[j] - 1.0)) if j < len(q) else centrif(x, -.5 + .35 * (j % 2), .95))]], [*telav(1.75, 1.6, -1.3, 1.1), *mesac(1.75, .2, 1.8), *costas(1.75, .7, e=1.45)])
cena(c, "mentira", 42.0, [-1.6, 1.8, 6.0], [.2, 1.6, 5.0], [0, 1.15, -.3], [*lado2(38.4, 42.0, (39.4, 40.6)), CARTAZ("DE VERDADE", -1.9, 2.4, -1.38, 1.9, .34, 130, VM), CARTAZ("NA TELA", 1.75, 2.4, -1.38, 1.6, .34, 130, VERDET)], PU, MUSEU)
cena(c, "assalto", 46.4, [1.5, 1.7, 5.4], [.1, 1.55, 4.5], [0, 1.25, -.2], [*corredor(), *camerav(.25, 2.15, -1.0, 1.3), *masc(-.75, -.2, "#26282E", 1.6), *folha(.25, 1.5, -.1, .95, .7, 0, cor="#5E6470"), bloco([.05, .9, .05], [.25, .75, -.12], "#8E6440"), CARTAZ("GRAVAÇÃO", .25, 1.4, -.06, .85, .26, 110, "#22335C", fromMs=k(43.6))], PU, NOTURNO)
cena(c, "guarda", 50.6, [-1.4, 1.7, 5.4], [.1, 1.5, 4.5], [0, 1.2, -.3], corta2([*[bloco([.9, 2.0, .05], [x, 1.0, -1.44], "#7A5A3E") for x in (-3.2, -1.2)], *mov(masc(-3.0, -.4, "#26282E", 1.45), 46.5, 49.3, 1.7)], [*tvcor(1.75, 1.6, -1.2, 1.25), *mesac(1.75, .1, 1.8), *costas(1.75, .7, NAVY, 1.5, "#17181C")]), PU, NOTURNO)

cena(c, "jurava", 55.4, [2.2, 1.8, 5.6], [.4, 1.55, 4.3], [.2, 1.15, -.3], lado2(50.6, 55.4, (51.2, 52.0, 53.2, 54.3)), PU, PERIGO)
pay(c, (2, 38.6))
c.tx = [T(.4, 2.2, "Só observa", size=56), T(2.5, 4.3, "Aprende um dia normal", size=48), T(5.2, 7.1, "Aí, acelera", size=56), T(11.2, 12.6, "E volta ao normal", size=50), T(13.3, 16.8, "Silêncio", size=58), T(17.7, 19.3, "O contrário", size=54), T(24.8, 27.0, "Dilata e treme", size=52), T(30.4, 32.5, "Ninguém viu?", size=56), T(33.0, 36.0, "Tinha gente olhando", size=50), T(36.4, 38.2, "Números lindos", size=54), T(39.0, 41.8, "A tela repetia um dia comum", size=42), T(42.4, 46.2, "Como em filme de assalto", size=46), T(46.8, 49.1, "O guarda vê: vazio", size=50), T(49.4, 50.5, "Era isso", size=56), T(51.0, 55.0, "“Está tudo bem”", size=54)]
c.so += [S("toque", .7), S("motor", 5.1, durationMs=4100, volume=.45), S("impacto", 7.4), S("clique", 10.0), S("subida", 14.9), S("impacto", 16.6), S("passagem", 18.2), S("impacto", 19.6), S("vento", 24.7, durationMs=3600, volume=.5), S("impacto", 28.6), S("toque", 31.7), S("impacto", 38.6), S("impacto", 40.6, volume=.6), S("clique", 43.6), S("toque", 47.5), S("impacto", 49.5), S("impacto", 51.2, volume=.6), S("impacto", 52.0, volume=.6), S("impacto", 53.2, volume=.6), S("impacto", 54.3, volume=.6)]
c.salva()

# 7 ================================================================ os homens que contavam sucata
c = Cap(7, 42.1, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("viena", 2.4, "viena", *zo(.5, .5, 1.03, 1.18)), ("carro", 4.6, "inspetor3", *zo(.75, .65, 1.0, 1.12)), ("gente", 6.7, "inspetor", *zo(.5, .55, 1.03, 1.18)))
def sucata(n=8): return [bloco([1.7, .1, .9], [.55, .36, .25], "#6B7885"), *rodas((0, 1.1), .6, .14), *[deitado(.11, 1.5, [.55, .5 + .2 * (i // 3), .02 + .24 * (i % 3)], (METAL, METAL2)[i % 2]) for i in range(n)]]
cena(c, "conferem", 11.5, [-1.5, 1.7, 4.8], [.1, 1.5, 3.7], [0, .85, 0], [*paredeu(), *sucata(6), *inspe(-.95, .1, 1.6), *folha(-.55, 1.0, .5, .34, .44, 4), *inspe(1.95, -.35, 1.55), CARTAZ("INSPETORES", 0, 2.35, -1.38, 2.0, .4, 150, "#2F5C8E")], PU, MUSEU)
c.motion("comum", 16.9, P("Contador", .5, .47, 1.35, valor=800, rotulo="quebras num ano inteiro", durMs=c.r(15.8), largura=640))
c.motion("mil", 21.1, P("Barras3D", .56, .47, 1.25, dados=[dict(v=800, rotulo="1 ano", texto="800", cor="#7FE3F2"), dict(v=1000, rotulo="poucos meses", texto="quase 1.000", cor="#FF5A50")], altura=260))
cena(c, "trocam", 24.1, [1.6, 1.8, 5.8], [0, 1.6, 5.0], [0, .95, 0], [*paredeu(), *fileira(9, 1, .55, -1.0), *mov([*tecnico(-2.4, .3, 1.45), *centrif(-1.95, .35, .8)], 21.2, 23.8, 1.5), *mov([*tecnico(2.4, .1, 1.45, "#6A5A3E"), *sucata(3)[:0], *[deitado(.1, 1.1, [1.8, .75, .25], METAL2)]], 21.2, 23.8, 1.0)], PU)
cena(c, "duvida", 27.1, [-1.2, 1.6, 4.8], [.1, 1.45, 4.0], [0, 1.0, 0], [*paredeu(), *tecnico(0, 0, 1.6), *caco(0, .05, .9, 1.1, 8, 5, 1.6, .3), CARTAZ("PEÇA RUIM?", -1.15, 1.75, -.3, 1.3, .34, 140, "#8E4A1E", fromMs=k(24.3)), CARTAZ("MONTAGEM?", 1.15, 1.75, -.3, 1.3, .34, 140, "#2F5C8E", fromMs=k(25.7))], PU, MUSEU)
seq(c, ("dentro", 29.7, "sala1", *zo(.35, .5, 1.05, 1.22)))
cena(c, "confia", 34.9, [1.5, 1.7, 5.0], [.1, 1.5, 3.9], [0, 1.05, -.1], [*paredeu(), *telav(0, 1.7, -1.1, 1.1), *mesac(0, -.6, 1.8), *caco(-2.0, .05, .3, 1.3, 12, 8, 1.7, .9), *caco(2.0, .05, .3, 1.3, 12, 9, 1.7, .9), *tecnico(-1.3, .1, 1.45), *tecnico(1.3, .1, 1.45, "#6A5A3E")], PU)
seq(c, ("nunca", 37.2, "ahmad10", *zo(.5, .2, 1.0, 1.12)), ("segredo", 39.9, "natanz", *A2))
c.motion("fugiu", 42.1, P("ChuvaCodigo", cor="#FF6A5A", children=txt("O VÍRUS FUGIU", 100, "#FFFFFF")))
c.tx = [T(.3, 2.2, "Agência atômica, Viena", size=46), T(4.9, 6.5, "Os inspetores", size=54), T(7.2, 11.2, "Toda sucata é conferida", size=46), T(12.0, 13.4, "Quebrar era comum", size=48), T(17.3, 19.2, "Nas câmeras:", size=50), T(21.5, 23.9, "Trocando, correndo", size=50), T(27.4, 29.5, "Sem como saber", size=52), T(30.2, 31.6, "Culpar o computador?", size=46), T(32.0, 34.7, "Só ele parecia funcionar", size=44), T(35.3, 37.0, "Irã: nunca confirmou", size=48), T(37.6, 39.7, "Podia durar para sempre", size=46)]
c.so += [S("toque", 2.6), S("clique", 6.9), S("clique", 9.0), S("subida", 13.6), S("impacto", 17.2), S("passagem", 21.3), S("clique", 24.3), S("clique", 25.7), S("toque", 31.8), S("impacto", 35.2), S("impacto", 40.0)]
c.salva()

# 8 ================================================================ o casamento
c = Cap(8, 61.4, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("nyt", 3.7, "nyt", *zo(.5, .15, 1.0, 1.15)))
def dois(q): return [bloco([.08, 3.0, 2.4], [0, 1.5, -.3], "#17181C"), bloco([4.4, 3.2, .1], [-2.2, 1.6, -1.5], "#46525E"), bloco([4.4, 3.2, .1], [2.2, 1.6, -1.5], "#7A5E4A"), *[p for x in (-3.4, -2.8) for p in centrif(x, -.9, .85)], CARTAZ("USINA", -1.9, 2.6, -1.38, 1.4, .36, 150, "#22335C"), CARTAZ("CASA", 1.9, 2.6, -1.38, 1.4, .36, 150, "#8E4A1E"), *q]
cena(c, "leva", 8.4, [-1.4, 1.7, 6.8], [.3, 1.55, 6.0], [0, 1.1, -.2], dois([*ate(mesa(-1.4, .1, 1.1, .6, .56) + pc(-1.4, .6, .05, 1.0, 4.6), None, 6.4), *ate(tecnico(-2.2, .2, 1.5), None, 6.4), *ate(mesa(1.5, .1, 1.1, .6, .56) + pc(1.5, .6, .05, 1.0, 6.4), 6.4), *ate(tecnico(2.4, .2, 1.5), 6.4)]), PU, MUSEU)
c.motion("saiu", 11.3, P("GloboDigital", .5, .5, 1.35, tamanho=420, cor="#FF6A5A", lon=52, lat=30, giro=10, rede=True))
seq(c, ("ira", 13.2, "tehran", *A1))
def escr(t=None, cor="#2F6FB8", fone=False): return [*salam("#6E7A6A"), *janela(-2.6, 1.8, -1.42, False, 1.0), *bancada(0, 2.6), *pc(0, .6, 0, 1.45), *tecnico(-1.2, .3, 1.5, "#7A5A3E"), *(mao_fone(-1.2, .3, 1.5, cor="#7A5A3E") if fone else []), *([CARTAZ(t, 0, 1.08, .09, 1.05, .4, 120, cor)] if t else [])]
cena(c, "escritorio", 17.1, [1.4, 1.7, 4.8], [.1, 1.5, 3.8], [0, 1.05, 0], escr(), KR, MUSEU)
cena(c, "reinicia", 19.7, [-.9, 1.6, 3.4], [0, 1.45, 2.6], [0, 1.2, 0], [*escr("REINICIANDO")], KR, MUSEU)
seq(c, ("azul", 21.0, "bsod", (.5, .1, 1.0), (.5, .15, 1.12)))
c.motion("formata", 23.7, P("Carregando", .5, .47, 1.4, durMs=2300, texto="Instalando tudo de novo", largura=620))
seq(c, ("azul2", 25.0, "bsod", (.5, .1, 1.15), (.5, .2, 1.3)))
cena(c, "quieto", 29.0, [1.2, 1.7, 3.8], [.1, 1.5, 2.9], [0, 1.15, 0], [*salam("#6E7A6A"), *bancada(0, 2.6), *pc(0, .6, 0, 1.45, 27.4), CARTAZ("PSIU!", 0, 2.15, -.2, 1.0, .36, 150, "#22335C", fromMs=k(25.3), untilMs=k(27.4)), CARTAZ("ERRO", 0, 1.09, .1, .9, .36, 150, "#8E1A1A", fromMs=k(27.4))], KR, SALA)
cena(c, "liga", 31.4, [-1.5, 1.7, 4.4], [-.3, 1.5, 3.4], [-.4, 1.1, 0], escr("ERRO", "#8E1A1A", True), KR, SALA)
c.globo("minsk", 34.0, gc((31.4, 47, 40, 1.1, .15), (34.0, 30, 52.5, .6, .2)), (30, 15), pins=[pin(TEH, "IRÃ", 31.5), pin(MIN, "MINSK", 32.6, side="left")], routes=[rota(31.6, 33.0, TEH, [42, 46], MIN)], countries=["Belarus"])
seq(c, ("empresa", 36.7, "minsk2", *A2))
cena(c, "festa", 39.4, [1.6, 1.7, 5.8], [.1, 1.5, 4.6], [0, 1.1, -.4], [*festa_(36.7, 39.5), *ulasen(1.15, .55, 1.5), CARTAZ("ULASEN", 1.15, .55, 1.05, .9, .26, 120, "#22335C")], KR, QUENTE)
cena(c, "fone", 42.8, [2.0, 1.6, 4.0], [.9, 1.4, 3.3], [.7, 1.05, .2], [*festa_(39.4, 42.9), *ulasen(1.1, .55, 1.55, True)], KR, QUENTE)
cena(c, "longe", 46.2, [1.6, 1.8, 6.0], [.1, 1.6, 5.0], [0, 1.1, -.3], [bloco([.08, 3.0, 2.4], [0, 1.5, -.3], "#17181C"), bloco([4.4, 3.2, .1], [-2.2, 1.6, -1.5], "#7A4E5E"), bloco([4.4, 3.2, .1], [2.2, 1.6, -1.5], "#6E7A6A"), *[bola(.05, [-4 + i * .5, 2.6 + .1 * (i % 2), -1.3], "#FFD98A", glow=2.6) for i in range(8)], *civil(-3.0, -.8, "#C9486E", 1.35, 1), *civil(-2.4, -.8, "#4C8FD6", 1.35, 1), *ulasen(-1.1, .1, 1.55, True), *mesa(1.6, .1, 1.4, .6, .56), *pc(1.6, .6, .05, 1.2, 42.8), *tecnico(2.7, .2, 1.45, "#7A5A3E"), CARTAZ("BIELORRÚSSIA", -2.0, 2.95, -1.38, 1.9, .3, 120, "#8E3A4A"), CARTAZ("IRÃ", 1.9, 2.95, -1.38, 1.0, .3, 130, "#1E7A4A")], PU, MUSEU)
c.motion("isola", 49.2, P("Decifra", .5, .47, 1.3, texto="PROGRAMA ISOLADO", durMs=1700, corpo=74, cor="#7FE3F2"))
cena(c, "menor", 53.2, [-1.0, 1.6, 5.0], [.3, 1.4, 4.2], [.3, .95, 0], [*paredeu("#4A4458"), bloco([1.5, 1.6, .5], [1.1, .85, -.3], "#2F6FB8"), CARTAZ("UMA FOTO", 1.1, 1.0, -.02, 1.3, .34, 140, "#22335C"), bloco([.7, .6, .7], [-.25, .32, .1], "#6E767E"), bloco([.34, .34, .34], [-.25, .8, .1], "#FF4A3A", glow=1.2), CARTAZ("O VÍRUS", -.25, 1.1, .1, .95, .28, 125, VM)], PU, MUSEU)
cena(c, "quatro", 58.7, [1.5, 1.7, 5.4], [.1, 1.5, 4.7], [0, .95, 0], [*paredeu("#4A4458"), *[p for i in range(4) for p in [dict(q, fromMs=k(53.6 + i * .5)) for q in (*chaveo(-1.6 + i * 1.0, 1.25, 0, 1.25), CARTAZ(f"FALHA {i + 1}", -1.5 + i * 1.0, .75, .05, .88, .26, 110, "#8E2A2A"))]], *[p for i in range(4) for p in [dict(q, fromMs=k(56.8 + i * .2)) for q in moeda(-1.5 + i * 1.0, .06, .35, 5, .2)]]], PU, MUSEU)
c.motion("quem", 61.4, P("Suspeitos", qtd=6, texto="Quem gastaria as quatro?"))
c.tx = [T(.3, 3.5, "Segundo o New York Times", size=44), T(4.0, 6.2, "Um computador da usina", size=46), T(6.6, 8.2, "Ligado na internet", size=50), T(8.8, 11.1, "O vírus sai de casa", size=50), T(11.7, 13.0, "Junho de 2010", size=54), T(13.6, 16.9, "Um escritório comum", size=50), T(20.0, 20.9, "Tela azul", size=56), T(24.0, 24.9, "De novo", size=58), T(29.3, 31.2, "“Me ajuda?”", size=54), T(34.3, 36.5, "Sergey Ulasen, antivírus", size=44), T(37.1, 39.2, "Num casamento", size=56, color="secondary"), T(39.8, 42.6, "A noite no telefone", size=50), T(47.4, 49.0, "Dias depois", size=54), T(49.7, 53.0, "Minúsculo", size=58), T(53.7, 56.5, "4 falhas que ninguém conhecia", size=42), T(57.0, 58.5, "Uma já vale fortuna", size=48), T(58.9, 61.0, "Quem gastaria as quatro?", size=48)]
c.so += [S("clique", 4.6), S("impacto", 6.4), S("subida", 8.6), S("toque", 14.6), S("impacto", 19.8), S("impacto", 23.8), S("toque", 25.3), S("impacto", 27.4), S("toque", 30.3), S("clique", 32.6), S("impacto", 36.9), S("toque", 39.6), S("clique", 47.2), S("impacto", 49.5), *[S("clique", 53.6 + i * .5) for i in range(4)], S("impacto", 56.8), S("impacto", 58.9)]
c.salva()

# 9 ================================================================ cento e sessenta e oito
c = Cap(9, 59.5, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("mundo", 2.8, "racks", *A1))
c.motion("nome", 4.7, P("Decifra", .5, .47, 1.5, texto="STUXNET", durMs=1000, corpo=120, cor="#FF6A5A"))
seq(c, ("california", 6.2, "mtview", *zo(.4, .5, 1.05, 1.2)))
def liam(x, z, e=1.55, **a): return homem(x, z, "#4A6A8E", e, 1, cab="#5A3A24", **a)
def lista168(t="?", a=None): return [*paredeu("#4A4458"), *bancada(-.1, 3.0), *pc(.55, .6, -.1, 1.7), *liam(-1.0, .15, 1.6), CARTAZ("O'MURCHU", -1.0, .66, .62, 1.0, .26, 115, "#22335C"), *([CARTAZ(t, .55, 1.14, .0, 1.1, .5, 200, VM, **({"fromMs": k(a)} if a is not None else {}))] if t else [])]
cena(c, "lista", 9.0, [-1.4, 1.7, 4.8], [.1, 1.5, 3.7], [0, 1.1, 0], lista168("LISTA", 7.6), PU, NOTURNO)
cena(c, "grupos", 12.9, [1.4, 2.5, 6.4], [.1, 2.2, 5.7], [0, .7, -.2], [*paredeu(), *[p for g in range(3) for p in [bloco([1.5, .04, 1.7], [(g - 1) * 1.8, .04, -.2], ("#8E2A2A", "#1E7A4A", "#2F5C8E")[g]), *[dict(i, position=[i["position"][0] + (g - 1) * 1.8, *i["position"][1:]], repeat=dict(count=4, step=[.36, 0, 0])) for l in range(3) for i in centrif(-.54, -.75 + l * .5, .5)]]], *[CARTAZ(f"GRUPO {g + 1}", (g - 1) * 1.8, .22, .78, 1.1, .26, 120, "#22335C", fromMs=k(9.8 + g * .5)) for g in range(3)]], PU, MUSEU)
c.motion("n168", 16.9, P("Contador", .5, .47, 1.35, valor=168, rotulo="em cada grupo", durMs=1400, largura=560))
c.motion("busca", 20.2, P("Busca", .5, .47, 1.5, texto="168 máquinas", digitaMs=1300, largura=620))
seq(c, ("docs", 23.5, "viena", *A2))
cena(c, "resposta", 26.7, [-1.6, 1.8, 5.2], [.1, 1.55, 3.9], [0, .95, 0], [*paredeu(), *fileira(11, 3, .5, -1.0, .5, .85), CARTAZ("168 CENTRÍFUGAS", 0, 2.35, -1.38, 2.6, .46, 160, VM, fromMs=k(23.7))], PU)
cena(c, "emocao", 28.9, [1.2, 1.6, 4.2], [-.2, 1.45, 3.3], [-.2, 1.15, 0], lista168("NATANZ!"), PU, MUSEU)
cena(c, "medo", 36.1, [-1.3, 1.7, 5.2], [0, 1.45, 3.4], [-.1, 1.1, 0], [*lista168("168"), *[bola(.045, [x + d, y, -1.2], "#FF3A2A", glow=3, fromMs=k(31.2 + .5 * j)) for j, (x, y) in enumerate(((-1.9, 1.7), (1.75, 1.75), (-1.2, 2.0), (-.35, 1.85), (.4, 2.12))) for d in (-.08, .08)]], PU, dict(NOTURNO, ambient=.55))
seq(c, ("admite", 39.4, "ahmad", *zo(.5, .22, 1.02, 1.15)), ("problemas", 42.5, "ahmad10", *zo(.5, .25, 1.1, 1.24)))
c.motion("quem", 43.5, P("Suspeitos", qtd=5, texto="Quem?"))
seq(c, ("times", 46.9, "nyt2", *A1))
c.globo("jogos", 51.0, gc((46.9, -10, 40, 1.9, .1), (51.0, 15, 38, 1.8, .15)), (10, 10), pins=[pin(WAS, "ESTADOS UNIDOS", 47.1), pin(TEL, "ISRAEL", 47.9, side="left"), pin(NAT, "NATANZ", 48.8)], routes=[rota(48.5, 50.0, WAS, [-20, 48], NAT, cor="#FF5A50"), rota(48.9, 50.0, TEL, [43, 34], NAT, cor="#FF5A50")], countries=["United States of America", "Israel"])
cena(c, "assumiu", 53.7, [1.3, 1.6, 4.4], [.1, 1.5, 3.6], [0, 1.15, 0], [*salam("#4E4038"), *terno(-.85, 0, "#26324E", 1.6), *terno(.85, 0, "#3A3A3E", 1.6, cab="#4A3A2A"), CARTAZ("EUA", -.85, .6, .5, .8, .28, 130, "#22335C"), CARTAZ("ISRAEL", .85, .6, .5, .9, .28, 130, "#2F6FB8"), *[CARTAZ("...", d * .85, 1.85, 0, .7, .3, 200, "#5E6470", fromMs=k(51.4)) for d in (-1, 1)]], KR, SALA)
seq(c, ("hayden", 56.8, "hayden", *zo(.5, .15, 1.0, 1.1)), ("boa", 59.5, "hayden2", *zo(.4, .3, 1.05, 1.18)))
c.tx = [T(.3, 2.6, "O mundo desmonta o vírus", size=44), T(5.0, 6.0, "Califórnia", size=56), T(9.4, 11.4, "Ele procura grupos", size=50), T(13.1, 15.0, "Exatamente", size=54), T(15.3, 16.7, "168 o quê?", size=56), T(17.3, 20.0, "Estava na internet", size=50), T(20.6, 23.3, "Documentos da agência atômica", size=42), T(27.0, 28.7, "“Foi emocionante”", size=50), T(31.5, 34.3, "Espionagem de governo?", size=48), T(34.8, 36.0, "E deu medo", size=54), T(36.5, 39.2, "Novembro de 2010", size=50), T(39.8, 42.1, "“Criaram problemas”", size=50), T(42.4, 43.5, "Quem?", size=56), T(43.8, 46.7, "2012: o jornal conta", size=48), T(49.0, 50.8, "Jogos Olímpicos", size=56, color="secondary"), T(51.6, 53.5, "Nunca assumiram", size=52), T(54.1, 56.6, "“Não sei de quem era”", size=46), T(57.1, 59.2, "“Mas foi boa ideia”", size=48)]
c.so += [S("impacto", 3.6), S("toque", 6.5), S("clique", 7.6), *[S("clique", 9.8 + g * .5) for g in range(3)], S("impacto", 13.1), S("toque", 15.3), S("clique", 17.4), S("impacto", 23.7), S("toque", 27.0), S("impacto", 31.2, volume=.6), S("subida", 33.0), S("impacto", 36.4), S("impacto", 42.7), S("toque", 43.8), S("impacto", 49.0), S("toque", 51.4), S("toque", 57.1)]
c.salva()

# 10 =============================================================== a caixa aberta
c = Cap(10, 54.6, dict(already=4, alreadyPaid=[1, 2, 3]))
seq(c, ("funcionou", 3.3, "natanz22", *A2))
c.motion("dois", 6.1, P("Contador", .5, .47, 1.35, valor=2, rotulo="anos de atraso, diz um analista", durMs=900, largura=680))
cena(c, "nemcaiu", 10.2, [-1.4, 1.7, 4.8], [.1, 1.5, 3.9], [0, .8, 0], [*paredeu(), *toneis(3), *[dict(i, fromMs=k(7.2 + .5 * (j // 5))) for j, i in enumerate(toneis(3, .38))], CARTAZ("PRODUÇÃO IGUAL", 0, 2.2, -1.38, 2.4, .42, 150, "#8A6A1E", fromMs=k(8.2))], PU, MUSEU)
cena(c, "trocou", 14.1, [1.5, 1.7, 5.9], [.1, 1.5, 5.1], [0, .95, 0], [*paredeu(), *fileira(9, 2), *[dict(i, fromMs=k(10.5 + .4 * j)) for j, x in enumerate((-1.2, 0, 1.2)) for i in centrif(x, .3, .95)], *tecnico(-1.75, .75, 1.4), *tecnico(1.75, .75, 1.4, "#6A5A3E")], PU)
cena(c, "caixa", 20.5, [-1.4, 1.9, 4.6], [.1, 1.6, 3.7], [0, .95, 0], [*paredeu("#3A3E50"), *caixaab(16.8)], PU, NOTURNO)
cena(c, "naovolta", 22.8, [1.2, 1.8, 3.8], [.1, 1.6, 3.2], [0, 1.0, 0], [*paredeu("#3A3E50"), *caixaab(), *risco(0, .42, .55, .7, fromMs=k(21.2))], PU, NOTURNO)
seq(c, ("porque", 25.1, "sitobama", *zo(.5, .5, 1.05, 1.2)))
c.globo("bombas", 27.6, gc((25.1, 47, 33, .8, .2), (27.6, 51.6, 33.6, .35, .35)), (52, 15), pins=[pin(NAT, "NATANZ", 25.3)], countries=["Iran"])
seq(c, ("cairam", 30.4, "firms", *zo(.5, .55, 1.0, 1.25)), ("israel", 32.5, "f15", *A2), ("eua", 35.3, "b2", *A1))
seq(c, ("agua", 37.7, "agua", *zo(.6, .5, 1.05, 1.2)))
fl(c, "luz", 38.9, "e_linhas", desde=2.6)
cena(c, "pao", 40.2, [-1.2, 1.6, 4.0], [0, 1.4, 3.3], [0, .85, 0], [*paredeu("#8E6A4E"), bloco([3.6, .1, .8], [0, .6, .1], "#3A424C"), *[bloco([.1, .58, .1], [d * 1.6, .3, .1], "#3A424C") for d in (-1, 1)], *[p for i in range(4) for p in mov([deitado(.15, .5, [-1.6 + i * .8, .8, .1], "#D99A4E"), bola(.15, [-1.85 + i * .8, .8, .1], "#D99A4E"), bola(.15, [-1.35 + i * .8, .8, .1], "#D99A4E")], 38.5, 40.2, .35)], *caixinha(1.9, 1.2, -1.1, .8)], PU, QUENTE)
cena(c, "telinha", 44.4, [1.3, 1.8, 4.0], [.1, 1.75, 2.8], [0, 1.65, -.9], salactl(gente=False), PU)
seq(c, ("quase", 46.7, "scada", *zo(.4, .4, 1.05, 1.2)))
cena(c, "enganada", 54.6, [-2.0, 1.8, 5.8], [.3, 1.6, 4.0], [0, 1.2, -.4], [*salactl(), *caco(-2.7, .05, .6, 1.3, 10, 8, 1.2, .9), *caco(2.7, .05, .6, 1.3, 10, 9, 1.2, .9)], PU, NOTURNO)
c.tx = [T(.3, 1.3, "Funcionou?", size=60), T(1.7, 3.1, "Depende de quem conta", size=46), T(10.5, 13.9, "Trocou, limpou e seguiu", size=46), T(14.6, 16.5, "A ideia ficou", size=54), T(17.3, 20.3, "“Eles abriram a caixa”", size=48), T(20.8, 22.6, "“E isso não volta”", size=50), T(23.1, 24.9, "Para que servia?", size=52), T(25.6, 27.4, "Para evitar bombas", size=50), T(27.9, 30.2, "Junho de 2025", size=56, color="secondary"), T(30.6, 32.3, "Israel", size=58), T(32.8, 35.1, "Estados Unidos", size=56), T(35.7, 37.5, "Água", size=58), T(37.8, 39.9, "Luz, pão...", size=54), T(44.7, 46.5, "Quase sempre é verdade", size=46), T(47.4, 49.9, "Por meses, em Natanz", size=46), T(50.2, 53.4, "Enganado: quem olhava a tela", size=42)]
c.so += [S("impacto", .2), S("clique", 4.3), S("impacto", 8.2), S("clique", 10.5), S("clique", 11.7), S("impacto", 16.8), S("impacto", 21.2), S("toque", 23.0), S("impacto", 28.0), S("motor", 30.7, durationMs=1600, volume=.35), S("motor", 33.4, durationMs=1700, volume=.35), S("clique", 35.9), S("clique", 37.8), S("clique", 38.6), S("toque", 43.1), S("impacto", 48.8, volume=.6)]
c.salva()
