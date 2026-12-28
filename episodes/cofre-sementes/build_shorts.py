import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "cofre-sementes"


def arroz():
    c = Short(L + "-arroz", "Eles passaram fome cercados de comida", "cronologico", emphasis=[("fome", "accent"), ("comida.", "primary"), ("sementes", "accent"), ("proteger.", "primary"), ("nenhum.", "accent"), ("nascido.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("E não comeram"), "c05:dentro", .75)
    c.reusa("nao", e("1941"), "c05:arroz", .95)
    c.foto("cerco", e("Quase novecentos"), "bombas", (.35, .5, 1.05), (.55, .5, 1.2))
    c.foto("fome", e("E, no meio"), "agua", (.3, .5, 1.05), (.5, .5, 1.25))
    c.foto("predio", e("com arroz"), "isaac", (.35, .5, 1.05), (.6, .5, 1.2))
    c.reusa("comida", e("Só que"), "c05:comida")
    c.foto("sementes", e("Quem juntou"), "feijoes", (.4, .5, 1.05), (.6, .5, 1.25), look="vivo")
    c.foto("vavilov", e("Os cientistas se"), "vavilov", (.5, .35, 1.05), (.5, .3, 1.25))
    c.reusa("trancam", e("Dos ratos"), "c05:dentro", .7)
    c.reusa("ratos", e("e da própria"), "c05:ratos", .7)
    c.foto("frio", e("Contam"), "fome", (.4, .5, 1.05), (.55, .45, 1.2))
    c.reusa("arroz", e("Não abriu"), "c05:arroz", 1.0)
    c.foto("pacotes", e("Porque"), "sacos", (.5, .5, 1.05), (.5, .5, 1.3))
    c.foto("tipo", e("A coleção"), "milhos", (.5, .5, 1.05), (.4, .5, 1.25), look="vivo")
    c.foto("lavoura", e("Eles guardaram"), "trigofoto", (.5, .5, 1.05), (.5, .5, 1.2), look="vivo")
    c.reusa("fim", c.fim(1700), "c05:dentro", .75, None, (.15, -.15))
    c.tit(("abre", "Fome, e comida ali"), ("nao", "Ninguém comeu"), ("cerco", "Leningrado", "1941"), ("fome", "Quase 900 dias"), ("predio", "Um prédio cheio"), ("comida", "Toneladas"), ("sementes", "Sementes do mundo"), ("vavilov", "Nikolai Vavilov", "Quem juntou"), ("trancam", "Para proteger"), ("ratos", "Ratos, frio, bombas"), ("frio", "Vários morrem"), ("arroz", "Milhares de pacotes"), ("pacotes", "Nenhum aberto"), ("tipo", "Cada um, único"), ("lavoura", "A coleção sobreviveu"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("toque", "nao"), ("passagem", "cerco"), ("vento", "fome"), ("passagem", "predio"), ("clique", "comida", 200), ("passagem", "sementes"), ("impacto", "vavilov"), ("toque", "trancam"), ("subida", "ratos"), ("vento", "frio"), ("toque", "arroz"), ("impacto", "pacotes"), ("passagem", "tipo"), ("passagem", "lavoura"), ("impacto", "fim"))
    c.salva()


def cofre():
    c = Short(L + "-cofre", "Já abriram o cofre do fim do mundo", "investigacao", badge="CIENCIA", emphasis=[("aberto.", "accent"), ("backup", "primary"), ("nunca.", "accent"), ("Síria.", "primary"), ("cópias", "accent"), ("funcionou.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("E ele já"), "entrada2", (.5, .55, 1.05), (.5, .5, 1.25), look="vivo")
    c.reusa("aberto", e("Fica numa"), "c06:pedido")
    c.reusa("onde", e("Atrás"), "c02:desce")
    c.foto("tunel", e("E, no fundo"), "tunel2", (.45, .5, 1.05), (.35, .5, 1.3))
    c.foto("caixas", e("É o backup"), "dentro2", (.5, .5, 1.05), (.5, .45, 1.25))
    c.reusa("backup", e("Ninguém"), "c01:ouro", .55)
    c.foto("porta", e("Tirar"), "vault6", (.5, .5, 1.05), (.5, .45, 1.25))
    c.reusa("pedido", e("Meteoro"), "c06:pedido")
    c.reusa("meteoro", e("Guerra na"), "c06:meteoro", 1.0)
    c.foto("siria", e("Perto da"), "aleppo4", (.5, .5, 1.05), (.6, .5, 1.25))
    c.foto("colecao", e("Com a guerra"), "icarda3", (.4, .5, 1.05), (.55, .5, 1.2), look="vivo")
    c.reusa("copia", e("As caixas"), "c06:backup", 1.0)
    c.reusa("saem", e("São plantadas"), "c06:saem", .9)
    c.foto("cresce", e("E dão"), "icarda2", (.5, .5, 1.05), (.55, .5, 1.2), look="vivo")
    c.foto("novas", e("O mundo não"), "trigograo", (.5, .5, 1.05), (.5, .5, 1.25))
    c.foto("fim", c.fim(1700), "entrada2", (.5, .5, 1.25), (.5, .55, 1.05), look="vivo")
    c.tit(("abre", "Cofre do fim do mundo"), ("aberto", "Já foi aberto"), ("onde", "Perto do Polo Norte", "Svalbard, Noruega"), ("tunel", "130 m de rocha"), ("caixas", "1 milhão de amostras"), ("backup", "O backup da comida"), ("porta", "Só abre para guardar"), ("pedido", "“Queremos tirar”", "2015"), ("meteoro", "Meteoro? Não"), ("siria", "Guerra na Síria"), ("colecao", "Sementes raras", "Perto de Aleppo"), ("copia", "Tinha cópia no gelo"), ("saem", "As caixas saem"), ("cresce", "Plantam de novo"), ("novas", "Sementes novas voltam"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("carimbo", "aberto", 200), ("vento", "onde"), ("passagem", "tunel"), ("passagem", "caixas"), ("toque", "backup"), ("vento", "porta"), ("carimbo", "pedido", 200), ("subida", "meteoro"), ("impacto", "siria"), ("passagem", "colecao"), ("clique", "copia", 300), ("motor", "saem"), ("passagem", "cresce"), ("toque", "novas"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["arroz", "cofre"]: globals()[f]()
