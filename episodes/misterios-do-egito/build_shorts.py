import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "misterios-do-egito"


def porta():
    c = Short(L + "-porta", "A portinha dentro da Grande Pirâmide", "investigacao", emphasis=[("portinha", "accent"), ("gato", "primary"), ("robô", "accent"), ("outra", "primary"), ("vermelha", "accent"), ("Fechada", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("E ninguém"), "c03:macaneta", .5)
    c.foto("gp", e("Porque"), "gp2", (.5, .7, 1.05), (.5, .72, 1.35))
    c.reusa("palmo", e("Não passa"), "c02:palmo", .5)
    c.reusa("gato", e("Em 1993"), "c03:gato", .7, [-.55, .9, 0])
    c.reusa("robo", e("O robô"), "c03:robo", .55)
    c.reusa("sobem", e("E para"), "c03:sobem", .75)
    c.reusa("para", e("com as"), "c03:sobe", .6)
    c.reusa("macaneta", e("Levam"), "c03:macaneta", .4)
    c.foto("nove", e("Em 2002"), "entrada3", (.5, .7, 1.05), (.5, .3, 1.2))
    c.reusa("fura", e("E atrás"), "c03:fura", .6)
    c.reusa("outra", e("É a"), "c03:outra", .5)
    a, b = c.ini(), e("Em 2011"); m = a + 900
    sobe = lambda y0, y1, t: dict(moves=[dict(atMs=t, position=[0, y0, 0]), dict(atMs=t + 700, position=[0, y1, 0])])
    cx = lambda t, y, cor: [bloco([t, t * .8, t], [0, y, 0], cor), bloco([t * .16, t * .81, t * 1.01], [0, y, 0], OURO), bloco([t * 1.01, t * .81, t * .16], [0, y, 0], OURO)]
    c.maq("caixa", b, [-1.6, 2.6, 7.4], [1.0, 2.3, 6.4], [0, 1.35, 0], [*cx(1.5, .62, VERM), bloco([1.62, .16, 1.62], [0, 1.3, 0], "#A93434", **sobe(1.3, 4.4, a + 350)), bloco([.26, .17, 1.64], [0, 1.3, 0], OURO, **sobe(1.3, 4.4, a + 350)),
        *[dict(q, **sobe(.6, 1.75, m)) for q in cx(.9, .6, "#3F74B5")], *[dict(q, **sobe(.6, 2.34, m + 900)) for q in cx(.45, .6, "#2E8B57")], host("explorador", [-.72, .02, 1.5], (0, "apontando"), scale=.45)], fov=38)
    c.reusa("tinta", e("E a segunda"), "c03:tinta", .6)
    c.reusa("fechada", e("O que"), "c03:fechada")
    c.reusa("fim", c.fim(1500), "c03:gato", .75, [-.5, .85, 0], corte=(.4, 1))
    c.tit(("abre", "Quem passa por ela?", "Na Grande Pirâmide"), ("palmo", "Um túnel deste tamanho"), ("robo", "Um robô sob medida", "1993"), ("sobem", "Dezenas de metros"), ("para", "E para"), ("macaneta", "Duas maçanetas"), ("nove", "9 anos depois", "2002"), ("fura", "Furaram a porta"), ("outra", "Outra porta!"), ("caixa", "Caixa dentro da caixa"), ("tinta", "Tinta vermelha", "2011"), ("fechada", "A segunda porta"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("Nem", 2) - 250, "Ninguém sabe", size=58)); c.fecho(c.t("Nem", 2) - 130)
    c.sons(("impacto", "abre"), ("passagem", "gp"), ("clique", "palmo", 200), ("toque", "gato"), ("motor", "robo"), ("subida", "sobem"), ("impacto", "para"), ("clique", "macaneta"), ("passagem", "nove"), ("motor", "fura"), ("impacto", "outra", 200), ("toque", "caixa", 350), ("passagem", "tinta"), ("impacto", "fechada"), ("toque", "fim"))
    c.salva()


def charuto():
    c = Short(L + "-charuto", "O pedaço da pirâmide que sumiu numa lata de charutos", "fim_primeiro", emphasis=[("charutos", "accent"), ("cedro", "primary"), ("some", "accent"), ("latinha", "primary"), ("quinhentos", "accent"), ("antiguidade", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("Em 1872"), "c10:lata", .8)
    c.reusa("ano", e("Lá dentro"), "c10:ano72")
    c.reusa("tres", e("uma bola"), "c10:tres", .92)
    c.foto("bola", e("e um pedaço"), "dixon1", (.55, .55, 1.0), (.62, .6, 1.15))
    c.reusa("cedro", e("São"), "c10:tres", 1.7, [1.25, .45, 0], (.2, -.1), .5)
    c.reusa("mochila", e("A madeira"), "c10:mochila", .55)
    c.foto("aberd", e("E some"), "aberd2", (.5, .6, 1.05), (.5, .4, 1.2), look="vivo")
    c.reusa("some", e("Até"), "c01:perdida", .55, extra=[host("detetive", [0, .02, 1.5], (0, "em_panico"), scale=.62)])
    c.reusa("caixas", e("No meio"), "c10:caixas", .55)
    c.reusa("lata", e("Aí"), "c01:promessa", .75)
    c.reusa("teste", e("Ela é"), "c10:teste", .55)
    c.reusa("quinhentos", e("Ou seja"), "c10:quinhentos")
    c.foto("obra", e("aquilo"), "entrada3", (.5, .4, 1.05), (.5, .7, 1.25))
    c.reusa("fim", c.fim(1700), "c10:lata", .85, None, (.3, -.2))
    c.tit(("abre", "Pedaço da pirâmide", "Aqui dentro tem um"), ("tres", "Só 3 objetos"), ("bola", "Bola e gancho"), ("cedro", "E um pedaço de cedro"), ("mochila", "Cabe numa mochila"), ("aberd", "Foi para a Escócia", "A madeira"), ("some", "Sumiu no museu"), ("caixas", "Caixa da coleção Ásia", "Fim de 2019"), ("lata", "Era ela!"), ("teste", "Qual a idade?"), ("quinhentos", "Mais velha que a pirâmide", "Em anos"), ("obra", "Na mão dos pedreiros"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.fala[-1]["startMs"] + 300, "Já era antiguidade?", size=52)); c.fecho(c.fala[-1]["startMs"] + 420)
    c.sons(("impacto", "abre"), ("passagem", "ano"), ("clique", "tres", 200), ("toque", "bola"), ("clique", "cedro"), ("toque", "mochila"), ("passagem", "aberd"), ("impacto", "some"), ("toque", "caixas"), ("impacto", "lata"), ("clique", "teste"), ("subida", "quinhentos"), ("passagem", "obra"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["porta", "charuto"]: globals()[f]()
