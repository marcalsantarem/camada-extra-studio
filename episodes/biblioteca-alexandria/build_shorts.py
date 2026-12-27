import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "biblioteca-alexandria"


def reza():
    c = Short(L + "-reza", "O livro de Arquimedes escondido debaixo de uma reza", "investigacao", emphasis=[("dois", "accent"), ("Raspa.", "primary"), ("Arquimedes.", "accent"), ("churrasco", "primary"), ("ouro,", "accent"), ("couro.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("E ninguém"), "arpal1", (.3, .5, 1.05), (.35, .5, 1.3))
    c.reusa("dois", e("Há"), "c08:dois")
    c.foto("monge", e("E couro"), "monge1", (.55, .4, 1.05), (.5, .45, 1.25))
    c.foto("couro", e("Então"), "pergam1", (.5, .5, 1.05), (.5, .5, 1.2))
    c.reusa("raspa", e("Vira"), "c08:raspa", .7, corte=(0, .6))
    c.reusa("vira", e("O livro velho"), "c08:raspa", .75, None, (.5, .2), .9, corte=(.5, 1))
    c.foto("arq", e("E tinha"), "arq1", (.6, .3, 1.02), (.62, .28, 1.3), look="vivo")
    c.reusa("truque", e("Ela não"), "c08:balanca", .88)
    c.foto("unica", e("É como"), "arpal1", (.72, .4, 1.6), (.68, .6, 1.75), look="sepia")
    a, b = c.ini(), e("Séculos"); m = c.t("churrasco") + 250
    c.maq("churrasco", b, [-1.0, 1.9, 8.6], [.7, 1.7, 7.4], [0, 1.75, 0], [bloco([2.7, 1.75, .3], [0, 1.95, 0], "#3A2A1E"), bloco([1.2, 1.0, .5], [0, .52, 0], MAD), placa("CASAMENTO", [0, 1.95, .17], 2.4, 1.4, 90, AZ, untilMs=m), placa("CHURRASCO", [0, 1.95, .19], 2.4, 1.4, 90, VERM, fromMs=m), host("padrao", [.95, .02, 1.3], (0, "apontando"), (m, "em_panico"), scale=.6)], fov=38)
    c.reusa("santos", e("Até"), "c08:santos", .55)
    c.foto("slac", e("O raio"), "slac", (.5, .6, 1.05), (.5, .5, 1.25))
    c.reusa("raiox", e("E Arquimedes"), "c08:raiox", .6)
    c.foto("aparece", e("Nenhuma"), "arpal4", (.5, .5, 1.3), (.5, .45, 1.05))
    c.reusa("unico", e("porque", 60), "c08:paoduro", .55)
    c.foto("fim", c.fim(1700), "arpal1", (.35, .5, 1.3), (.3, .5, 1.05))
    c.tit(("abre", "Um livro de orações"), ("dois", "Dólares", "Vendido por"), ("monge", "Falta material", "Quase 800 anos atrás"), ("couro", "Couro é caro"), ("raspa", "Raspa um livro velho"), ("vira", "E escreve por cima"), ("arq", "Arquimedes", "O livro velho era de"), ("truque", "O truque de Arquimedes"), ("unica", "Cópia única no mundo"), ("churrasco", "Gravou por cima"), ("santos", "Santos falsos, em ouro"), ("slac", "Acelerador de partículas"), ("raiox", "Acha o ferro da tinta", "Raio X"), ("aparece", "O texto escondido"), ("unico", "Só sobrou esta"))
    a = c.sc[-1]["startMs"]; c.fecho(c.fala[-1]["startMs"] - 60)
    c.sons(("impacto", "abre"), ("clique", "dois", 200), ("passagem", "monge"), ("toque", "couro"), ("passagem", "raspa"), ("passagem", "vira"), ("impacto", "arq", 200), ("toque", "truque"), ("clique", "unica"), ("carimbo", "churrasco", m - c.sc[9]["startMs"]), ("toque", "santos"), ("passagem", "slac"), ("subida", "raiox"), ("impacto", "aparece"), ("clique", "unico"), ("toque", "fim"))
    c.salva()


def carvao():
    c = Short(L + "-carvao", "A biblioteca que foi salva pelo fogo", "comparacao", emphasis=[("salva", "accent"), ("Vesúvio", "primary"), ("carvão.", "accent"), ("Rato", "primary"), ("púrpura.", "accent"), ("fechados.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("Esta"), "c01:queima", .5)
    c.reusa("salva", e("Ano"), "c01:pelofogo", .75)
    c.foto("vesuvio", e("Do lado"), "vesuv1", (.5, .4, 1.05), (.5, .35, 1.3), look="vivo")
    c.foto("hercu", e("E lá"), "hercu1", (.3, .5, 1.05), (.6, .5, 1.15))
    c.reusa("mansao", e("Uma nuvem"), "c09:mansaobib", .7)
    c.reusa("nuvem", e("Só que"), "c09:nuvem", .8)
    c.reusa("cofre", e("Os livros"), "c09:cofre", .5)
    c.foto("rolo", e("Traça"), "novo1", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
    c.foto("traca", e("As outras"), "traca2", (.5, .5, 1.05), (.5, .45, 1.25))
    c.reusa("perderam", e("Só tem"), "c09:perderam")
    c.reusa("quebra", e("Não abre"), "c09:quebra", .55)
    c.reusa("tomografo", e("e uma"), "c10:tomografo", .8)
    c.reusa("ia", e("Em 2023"), "c10:ia")
    c.foto("vinte3", e("púrpura", 40), "rolo5", (.5, .5, 1.3), (.5, .5, 1.7))
    c.reusa("purpura", e("Mais"), "c10:purpura")
    c.reusa("fim", c.fim(1500), "c10:fechados", .5)
    c.tit(("abre", "Fogo acaba com livro"), ("salva", "Aqui, o fogo salvou"), ("vesuvio", "O Vesúvio explode", "Ano 79"), ("hercu", "Herculano"), ("mansao", "1.800 rolos e pedaços"), ("nuvem", "Torra tudo de uma vez"), ("cofre", "Sem ar, sem cinza"), ("rolo", "Viraram carvão"), ("traca", "Traça não come"), ("perderam", "Só uma ficou"), ("quebra", "Quebra se abrir"), ("tomografo", "Raio X", "Sem abrir"), ("ia", "A IA procura a tinta"), ("vinte3", "A primeira palavra", "2023"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("Esperando") - 150, "Mais de 600 fechados", size=48)); c.fecho(c.t("Esperando"))
    c.sons(("impacto", "abre"), ("toque", "salva"), ("impacto", "vesuvio"), ("passagem", "hercu"), ("toque", "mansao"), ("vento", "nuvem"), ("passagem", "cofre"), ("clique", "rolo"), ("toque", "traca"), ("clique", "perderam", 300), ("impacto", "quebra"), ("motor", "tomografo"), ("subida", "ia"), ("impacto", "purpura"), ("passagem", "fim"))
    c.salva()


for f in sys.argv[1:] or ["reza", "carvao"]: globals()[f]()
