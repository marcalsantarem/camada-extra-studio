import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "alcatraz"


def cabeca():
    c = Short(L + "-cabeca", "A receita da cabeça que enganou Alcatraz", "contagem", badge="MISTERIOS", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("cabeça cama, sabão, barbearia. conta, prova.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "O guarda", "c01:empurra", "7 da manhã"),
        ("cai", "e a cabeça", "c01:cai", "A cabeça cai"),
        ("ilha", "Alcatraz", "p_ilha", "Alcatraz, 1962"),
        ("tres", "Três", "c01:tres", "Três querem fugir"),
        ("buraco", "Eles já", "buraco", "Já têm o buraco"),
        ("ofic", "E uma", "oficina", "E uma oficina"),
        ("conta", "Só tem", "c05:conta", "Contam os presos"),
        ("cabecas", "Então", "cabeca2", "Eles fazem cabeças", "Foto real"),
        ("receita", "A receita", "c06:receita", "A receita"),
        ("tinta", "Tinta", "c06:tinta", "Tinta cor de pele"),
        ("cabelo", "E cabelo", "c06:barbearia", "Cabelo da barbearia"),
        ("toalhas", "Umas", "cama", "Na cama", "Foto real"),
        ("passa", "O guarda passa", "c06:conta", "Um, dois, três, quatro"),
        ("descobre", "Os guardas", "c01:cai", "Só às 7 da manhã"),
        ("sumiram", "Os três", "nevoa", "Já tinham sumido"),
        ("prova", "Hoje", "cabeca", "Guardada como prova", "Foto real"),
        ("fim", "Porque", "c06:tres", ""),
        data="6 de março",
    )
    c.salva()


def luvas():
    c = Short(L + "-luvas", "Ele fugiu de Alcatraz com luvas de borracha", "cronologico", badge="MISTERIOS", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("água. luvas afogaram. Scott ponte vivo.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "A prisão", "c02:jurava", "“Daqui ninguém escapa”"),
        ("luvas", "Aí", "c08:scott", "Luvas de borracha"),
        ("alc", "Alcatraz", "p_ilha", "Alcatraz, 1962"),
        ("bote", "Em junho", "c07:enche", "Três, num bote"),
        ("corpo", "Nenhum", "remo", "Só acharam o remo"),
        ("fbi", "Para", "c02:etiqueta", "“Provavelmente”"),
        ("gelada", "A água", "p_onda", "Água gelada"),
        ("corrente", "E a", "s_mar", "Puxa para o mar aberto"),
        ("scott", "Só que", "c08:mesma", "Outro preso, dezembro"),
        ("sem", "Sem bote", "c08:scott", "Luvas cheias de ar"),
        ("nada", "Ele nada", "c08:nada", "Mais de 4 km"),
        ("ponte", "E chega", "g_ponte", "Até a Golden Gate"),
        ("jovens", "Quem", "c08:jovens", "Adolescentes o acham"),
        ("vivo", "Ele está", "horse2", "Congelando. Mas vivo"),
        ("preso", "Foi", "cela", "De volta à cela"),
        ("par", "Mas deixou", "porsol", "E os outros três?"),
        ("fim", "Se um", "c07:enche", ""),
        data="6 de março",
    )
    c.salva()


for f in sys.argv[1:] or ["cabeca", "luvas"]: globals()[f]()
