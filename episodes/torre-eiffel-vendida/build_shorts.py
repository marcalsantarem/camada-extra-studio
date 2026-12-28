import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "torre-eiffel-vendida"


def venda():
    c = Short(L + "-venda", "Ele vendeu a Torre Eiffel. E a vítima ficou quieta", "cronologico", emphasis=[("ferro-velho.", "accent"), ("segredo.", "primary"), ("peixe.", "accent"), ("propina.", "primary"), ("Nada.", "accent"), ("delegacia", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("É o"), "c01:dono", .5)
    c.foto("torre", e("Ele se"), "t4", (.5, .4, 1.1), (.5, .45, 1.3))
    c.foto("lustig", e("Não"), "lus1", (.5, .35, 1.02), (.5, .3, 1.2))
    c.reusa("nomes", e("Primeiro"), "c01:nomes")
    c.reusa("timbrado", e("Depois"), "c04:timbrado", .6)
    c.foto("hotel", e("e faz"), "cri1", (.4, .5, 1.05), (.55, .5, 1.2), look="vivo")
    c.reusa("noticia", e("Mas é"), "c04:noticia", .6)
    c.foto("povo", e("Repara"), "t3", (.5, .7, 1.05), (.5, .75, 1.25))
    c.reusa("telefone", e("Ele escolhe"), "c04:telefone", .6)
    c.reusa("poisson", e("Em francês"), "c04:poisson", .72)
    c.reusa("peixe", e("O peixe"), "c04:peixe", .55)
    c.reusa("desconfia", e("Então"), "c05:desconfia", .95)
    c.reusa("propina", e("Paga"), "c05:propina", 4.1, [.15, .85, .1])
    c.foto("espera", e("Lustig"), "t1", (.5, .6, 1.02), (.5, .4, 1.15), look="vivo")
    c.reusa("austria", e("e procura"), "c05:austria")
    c.reusa("jornal", e("Para dar"), "c05:espera", .6)
    c.reusa("vergonha", e("que comprou"), "c05:vergonha", .7)
    c.reusa("fim", c.fim(1700), "c01:dono", .5, None, (.2, -.1))
    c.tit(("abre", "Ferro-velho?", "Paris, 1925"), ("lustig", "“Conde” Lustig"), ("nomes", "Quem é ele?"), ("timbrado", "1. Papel do governo"), ("hotel", "2. Hotel de luxo"), ("noticia", "“A torre vai cair”"), ("povo", "“É segredo!”"), ("telefone", "Ninguém confere"), ("poisson", "O mais inseguro"), ("peixe", "Poisson = peixe", "Em francês"), ("desconfia", "O peixe desconfia"), ("propina", "Pede propina", "O truque final"), ("espera", "Cadê a torre?", "Ele pagou"), ("austria", "Fugiu com o dinheiro"), ("jornal", "Nada no jornal"), ("vergonha", "Dar queixa?"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("passagem", "torre"), ("impacto", "lustig"), ("clique", "nomes", 300), ("carimbo", "timbrado", 300), ("passagem", "hotel"), ("toque", "noticia"), ("passagem", "povo"), ("clique", "telefone", 300), ("toque", "poisson"), ("impacto", "peixe", 300), ("subida", "desconfia"), ("clique", "propina"), ("passagem", "espera"), ("motor", "austria"), ("toque", "jornal"), ("impacto", "vergonha"), ("impacto", "fim"))
    c.salva()


def fuga():
    c = Short(L + "-fuga", "Ele fugiu da prisão na frente de todo mundo", "cronologico", emphasis=[("ninguém", "accent"), ("chave.", "primary"), ("falsos,", "accent"), ("enganaram.", "primary"), ("limpa", "accent"), ("Alcatraz.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("E ninguém"), "c07:limpa", .5, corte=(0, .4))
    c.foto("povo", e("Victor"), "ts2", (.4, .5, 1.05), (.6, .5, 1.2))
    c.foto("lustig", e("Em 1935"), "lus1", (.5, .35, 1.02), (.5, .3, 1.2))
    c.reusa("cerco", e("Ele sorri"), "c07:cerco", .55)
    c.reusa("mala", e("Ela abre"), "c07:mala", .65)
    c.foto("metro", e("Dentro"), "metro", (.5, .5, 1.05), (.5, .5, 1.25))
    c.reusa("armario", e("Um agente"), "c07:armario", .5)
    c.motion("fala", e("Na véspera"), P("Baloes", y=.45, s=1.3, largura=470, corpo=34, itens=[dict(texto="Você é o golpista mais liso que já existiu.", lado="e", emMs=200), dict(texto="Eu não diria isso.", lado="d", emMs=c.r("eu")), dict(texto="Vocês me enganaram.", lado="d", emMs=c.r("Vocês"))]), reconstruction=True)
    c.reusa("lencol", e("As pessoas"), "c07:lencol", .55)
    c.reusa("olham", e("Então"), "c07:limpa", .6, corte=(0, .5))
    c.reusa("limpa", e("Quem"), "c07:limpa", .45, None, (.15, -.1), corte=(.4, 1))
    c.foto("foto", e("Durou"), "limpa2", (.5, .5, 1.02), (.5, .35, 1.2))
    c.foto("pitt", e("Dali"), "pitt", (.4, .5, 1.05), (.6, .5, 1.2))
    c.foto("alcatraz", e("E de"), "alc1", (.5, .5, 1.05), (.52, .45, 1.3), look="vivo")
    c.foto("fim", c.fim(1700), "alc3", (.5, .5, 1.02), (.5, .5, 1.3))
    c.tit(("abre", "Fuga à luz do dia", "Nova York"), ("povo", "Dezenas olhando"), ("lustig", "Victor Lustig", "O da Torre Eiffel"), ("cerco", "Cercado", "1935"), ("mala", "E uma chave", "Só roupa"), ("metro", "Abre um armário", "No metrô"), ("armario", "US$ 51 mil falsos"), ("lencol", "Desce pelos lençóis", "Véspera do julgamento"), ("olham", "Todo mundo olha"), ("limpa", "Ele limpa o vidro"), ("foto", "“É só o limpador”"), ("pitt", "Preso de novo", "Menos de 1 mês depois"), ("alcatraz", "Alcatraz"))
    c.tx.append(topo(c.sc[-1]["startMs"] + 80, c.t("janela", 4) - 150, "Aqui, sem janela", size=52)); c.fecho(c.t("janela", 4))
    c.sons(("impacto", "abre"), ("passagem", "povo"), ("impacto", "lustig"), ("motor", "cerco"), ("clique", "mala", 300), ("passagem", "metro"), ("impacto", "armario", 300), ("toque", "fala"), ("vento", "lencol"), ("toque", "olham"), ("clique", "limpa"), ("passagem", "foto"), ("carimbo", "pitt"), ("impacto", "alcatraz"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["venda", "fuga"]: globals()[f]()
