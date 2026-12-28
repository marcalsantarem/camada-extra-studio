import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "silent-hill"


def nevoa():
    c = Short(L + "-nevoa", "A névoa de Silent Hill escondia um defeito", "comparacao", badge="CIENCIA", emphasis=[("defeito.", "accent"), ("perto.", "primary"), ("névoa.", "accent"), ("escuridão.", "primary"), ("desaparece.", "accent"), ("Névoa.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("E o que"), "s1_01", (.5, .5, 1.02), (.5, .55, 1.25))
    c.foto("defeito", e("1999"), "s1bach", (.6, .5, 1.05), (.62, .5, 1.25))
    c.foto("capa", e("A equipe"), "capaus", (.5, .5, 1.0), (.5, .5, 1.08), layout="card")
    c.foto("mapa", e("Só que"), "mapa", (.35, .5, 1.05), (.6, .5, 1.2))
    c.foto("ps1", e("Ele só"), "ps1", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
    c.reusa("lanterna", e("O resto"), "c04:lanterna", 1.0, [-.4, .85, 0])
    c.reusa("brota", e("A solução"), "c04:brota", .6)
    c.foto("dia", e("De noite"), "s1_02", (.5, .5, 1.05), (.5, .5, 1.2))
    c.foto("noite", e("O que"), "s1_22", (.6, .4, 1.1), (.6, .4, 1.3))
    c.foto("escondia", e("E funcionou"), "s1_28", (.55, .5, 1.05), (.55, .5, 1.25))
    c.foto("medo", e("Aí"), "s1grey", (.35, .5, 1.05), (.5, .5, 1.15))
    c.foto("hd", e("E a"), "hdcapa", (.5, .5, 1.0), (.5, .5, 1.08), layout="card")
    c.foto("some", e("Dava"), "hrua", (.6, .4, 1.05), (.7, .4, 1.25))
    c.foto("placa", e("Dava"), "hplaca", (.5, .4, 1.02), (.45, .35, 1.25))
    c.reusa("cenario", e("Mesmos"), "c11:cenario", .6)
    c.reusa("limpa", e("No novo"), "c11:limpa", .7)
    c.foto("novo", e("E sabe"), "r10", (.6, .5, 1.05), (.7, .5, 1.2))
    c.foto("fim", c.fim(1900), "r9", (.5, .5, 1.02), (.5, .45, 1.2))
    c.tit(("abre", "Silent Hill", "Jogo de terror"), ("defeito", "O que esconde aqui?"), ("capa", "1999"), ("mapa", "Uma cidade inteira 3D"), ("ps1", "Não aguenta"), ("lanterna", "Só desenha o perto"), ("brota", "Prédio que brota"), ("dia", "Névoa", "De dia"), ("noite", "Escuridão", "De noite"), ("escondia", "Escondia o que faltava"), ("medo", "Medo do que não se vê"), ("hd", "Versão em HD", "2012"), ("some", "Cadê a névoa?"), ("placa", "Letra de festinha"), ("cenario", "O cenário acaba"), ("limpa", "Nítido, e sem medo"), ("novo", "Dá para ver tudo", "2024"))
    c.tx.append(topo(c.sc[-1]["startMs"] + 80, c.fala[-1]["startMs"] - 150, "E o que puseram?", size=50)); c.fecho(c.fala[-1]["startMs"] + 300)
    c.sons(("impacto", "abre"), ("vento", "defeito"), ("clique", "capa"), ("passagem", "mapa"), ("impacto", "ps1"), ("toque", "lanterna"), ("subida", "brota"), ("vento", "dia"), ("impacto", "noite"), ("passagem", "escondia"), ("toque", "medo"), ("clique", "hd"), ("passagem", "some"), ("clique", "placa"), ("impacto", "cenario"), ("toque", "limpa"), ("passagem", "novo"), ("vento", "fim"))
    c.salva()


def pt():
    c = Short(L + "-pt", "O jogo grátis que foi parar em mil dólares", "fim_primeiro", badge="CIENCIA", emphasis=[("graça.", "accent"), ("mil", "primary"), ("Lisa.", "accent"), ("atrás", "primary"), ("loja.", "accent"), ("apagar.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("E fez"), "pta2", (.5, .5, 1.05), (.45, .5, 1.25))
    c.foto("ps4", e("Agosto"), "ps4", (.5, .5, 1.0), (.5, .5, 1.1), layout="card")
    c.reusa("loja", e("O nome"), "c10:loja", .5, corte=(0, .2))
    c.foto("nome", e("Você"), "ptb1", (.55, .5, 1.05), (.55, .5, 1.25))
    c.foto("corredor", e("Abre"), "pta3", (.5, .5, 1.05), (.5, .5, 1.35))
    c.reusa("volta", e("Só que"), "c10:volta", .75)
    c.foto("mudou", e("E tem"), "ptb10", (.5, .5, 1.05), (.5, .5, 1.3))
    c.foto("lisa", e("Anos"), "lisa35", (.42, .5, 1.05), (.42, .45, 1.35))
    c.reusa("abriu", e("desde"), "c10:abriu")
    c.foto("atras", e("No fim"), "lisa34", (.5, .5, 1.05), (.5, .45, 1.35))
    c.foto("segredo", e("Um milhão"), "pta7", (.5, .5, 1.05), (.55, .5, 1.25))
    c.reusa("milhao", e("Aí"), "c10:milhao")
    c.foto("kojima", e("e tira"), "kojima", (.7, .45, 1.05), (.7, .4, 1.25))
    c.reusa("tirou", e("Então"), "c10:loja", .55, corte=(.35, 1))
    c.foto("vende", e("Um anúncio"), "ps4", (.5, .5, 1.0), (.5, .5, 1.12), layout="card")
    c.foto("nunca", e("E que"), "pta8", (.5, .5, 1.05), (.5, .5, 1.25))
    c.foto("fim", c.fim(1700), "pta2", (.45, .5, 1.25), (.5, .5, 1.02))
    c.tit(("abre", "Um jogo de graça"), ("ps4", "US$ 1.000", "Com ele dentro"), ("loja", "Jogo grátis", "Agosto de 2014"), ("nome", "P.T."), ("corredor", "Um corredor"), ("volta", "O mesmo corredor"), ("mudou", "Algo mudou"), ("lisa", "Lisa"), ("abriu", "Um fã abriu o jogo"), ("atras", "Sempre atrás de você"), ("segredo", "Era um anúncio", "Novo Silent Hill"), ("milhao", "1 milhão baixaram"), ("kojima", "Cancelado", "Kojima, o criador, briga"), ("tirou", "Apagou? Já era"), ("vende", "À venda, com P.T."), ("nunca", "O jogo nunca saiu"))
    c.tx.append(topo(c.sc[-1]["startMs"] + 80, c.t("coragem") - 170, "Não apague!", size=58)); c.fecho(c.t("coragem"))
    c.sons(("impacto", "abre"), ("clique", "ps4", 300), ("toque", "loja"), ("impacto", "nome", 300), ("vento", "corredor"), ("passagem", "volta"), ("impacto", "mudou"), ("impacto", "lisa"), ("clique", "abriu", 300), ("subida", "atras"), ("passagem", "segredo"), ("subida", "milhao"), ("carimbo", "kojima", 300), ("clique", "tirou", 300), ("clique", "vende"), ("passagem", "nunca"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["nevoa", "pt"]: globals()[f]()
