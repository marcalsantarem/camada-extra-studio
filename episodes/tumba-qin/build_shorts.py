import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "tumba-qin"


def cor():
    c = Short(L + "-cor", "Eles perderam a cor na frente de todo mundo", "prova_primeiro", emphasis=[("colorido.", "accent"), ("quatro", "primary"), ("oito", "accent"), ("pintados.", "primary"), ("segundos,", "accent"), ("miojo.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("Perdeu"), "color1", (.4, .5, 1.05), (.55, .5, 1.25), look="vivo")
    c.foto("barro", e("China"), "tk13", (.5, .4, 1.05), (.5, .35, 1.2))
    c.reusa("poco", e("Embaixo da terra, tem"), "c02:poco", .8)
    c.foto("oito", e("Eles guardam"), "frente2", (.5, .6, 1.05), (.5, .4, 1.25))
    c.reusa("tumba", e("E eles eram"), "c01:embaixo", .8)
    c.foto("pintados", e("Rosto"), "cores", (.4, .5, 1.05), (.5, .45, 1.3), look="vivo")
    c.reusa("roupa", e("Imagina"), "c07:roupa", .85)
    c.reusa("umido", e("E o ar de fora"), "c07:umidade", .85)
    c.foto("ar", e("Em quinze"), "dx_cava74", (.4, .5, 1.05), (.6, .5, 1.2))
    c.reusa("quinze", e("Os arqueólogos"), "c07:quinze", .6)
    c.foto("olham", e("Dois mil anos"), "gx_soldado", (.4, .5, 1.05), (.5, .5, 1.15))
    c.reusa("miojo", e("Aí vem"), "c07:cafe", 1.0)
    c.foto("morro", e("Fechada"), "g_morroar", (.45, .5, 1.05), (.5, .5, 1.15))
    c.reusa("porta", e("Talvez"), "c01:porta", .8)
    c.reusa("seda", e("E, se o"), "c07:seda", .85)
    c.reusa("erra", e("Por isso"), "c08:desfaz", .75)
    c.foto("fim", c.fim(1700), "color1", (.55, .5, 1.25), (.4, .5, 1.05), look="vivo")
    c.tit(("abre", "Eram assim", "Reprodução"), ("barro", "4 minutos depois..."), ("poco", "Um poço", "China, 1974"), ("oito", "8 mil soldados"), ("tumba", "Guardam o imperador"), ("pintados", "Restos de tinta"), ("roupa", "Antes e depois"), ("umido", "Lá embaixo: úmido"), ("ar", "Aqui fora: seco"), ("olham", "Sem poder fazer nada"), ("miojo", "Menos que um miojo"), ("morro", "E o imperador?"), ("porta", "Ainda fechada"), ("seda", "O que tem lá dentro?"), ("erra", "Só dá para errar 1 vez"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("impacto", "barro"), ("toque", "poco"), ("passagem", "oito"), ("toque", "tumba"), ("passagem", "pintados"), ("clique", "roupa", 300), ("vento", "umido"), ("vento", "ar"), ("impacto", "quinze", 300), ("passagem", "olham"), ("toque", "miojo"), ("passagem", "morro"), ("toque", "porta"), ("clique", "seda"), ("subida", "erra"), ("impacto", "fim"))
    c.salva()


def peixe():
    c = Short(L + "-peixe", "O imperador que queria ser imortal e o peixe podre", "cronologico", emphasis=[("sempre.", "accent"), ("peixe", "primary"), ("morte.", "accent"), ("veneno.", "primary"), ("cheiro", "accent"), ("Conseguiu.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.foto("abre", e("Voltou"), "qshret3", (.5, .4, 1.05), (.5, .35, 1.25), look="vivo")
    c.reusa("carroca", e("É o primeiro"), "c05:peixe", .75)
    c.reusa("titulo", e("Só faltava"), "c03:titulo", .75)
    c.foto("morte", e("Ele mandou"), "qshest", (.5, .4, 1.05), (.5, .35, 1.25))
    c.reusa("frota", e("Os navios"), "c05:frota", 1.0)
    c.reusa("partiu", e("Bebeu"), "c05:partiu")
    c.reusa("bebe", e("Dizem"), "c05:bebe", .85)
    c.foto("hg", e("Aos quarenta"), "hg3", (.45, .5, 1.05), (.47, .5, 1.3))
    c.reusa("segredo", e("Então, a viagem"), "c05:segredo", .7)
    c.foto("viagem", e("Trocam"), "carro2", (.4, .5, 1.05), (.55, .5, 1.2))
    c.reusa("finge", e("Só que é"), "c05:finge", 1.0)
    c.foto("estrada", e("O cheiro"), "museu", (.4, .5, 1.05), (.55, .5, 1.2))
    c.reusa("cheiro", e("Se alguém"), "c05:peixe", .6, None, (.2, -.1))
    c.reusa("peixe", e("Hoje"), "c05:peixe", .9)
    c.foto("morro", e("com um exército"), "g_morroar", (.45, .5, 1.05), (.5, .5, 1.15))
    c.foto("exercito", e("Ele queria ser"), "frente2", (.5, .6, 1.05), (.5, .4, 1.25))
    c.foto("fim", c.fim(1700), "qshret3", (.5, .35, 1.25), (.5, .4, 1.05), look="vivo")
    c.tit(("abre", "Queria ser imortal"), ("carroca", "Voltou com peixe podre"), ("titulo", "1º imperador", "China"), ("morte", "Falta vencer a morte"), ("frota", "A ilha dos imortais"), ("partiu", "Nunca voltaram"), ("bebe", "Poção da vida eterna"), ("hg", "Mercúrio. Veneno"), ("segredo", "Ele morre. Segredo!"), ("viagem", "A viagem continua"), ("finge", "Fingem que ele manda"), ("estrada", "2 meses, no verão"), ("cheiro", "Para disfarçar o cheiro"), ("peixe", "“É o peixe”"), ("morro", "Ele está aqui"), ("exercito", "Um exército na porta"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("toque", "carroca"), ("impacto", "titulo"), ("passagem", "morte"), ("vento", "frota"), ("passagem", "partiu"), ("toque", "bebe"), ("impacto", "hg"), ("impacto", "segredo"), ("motor", "viagem"), ("toque", "finge"), ("passagem", "estrada"), ("impacto", "cheiro"), ("toque", "peixe"), ("vento", "morro"), ("passagem", "exercito"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["cor", "peixe"]: globals()[f]()
