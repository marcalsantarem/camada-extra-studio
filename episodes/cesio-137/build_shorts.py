import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "cesio-137"


def cadeira():
    c = Short(L + "-cadeira", "O que estava em cima desta cadeira", "prova_primeiro", badge="CIENCIA", emphasis=[("cadeira,", "accent"), ("azul", "primary"), ("césio.", "accent"), ("Gabriela,", "primary"), ("ônibus.", "accent"), ("máximo.", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("tem uma das"), "cadeira", (.5, .5, 1.0), (.5, .5, 1.14), layout="card")
    c.reusa("solta", e("Goiânia"), "c06:solta", .5)
    c.foto("ruina", e("vai parar"), "ruina", (.4, .5, 1.05), (.6, .5, 1.25))
    c.foto("fv", e("Dentro"), "fv1", (.5, .5, 1.05), (.5, .55, 1.25))
    c.reusa("brilho", e("O dono"), "c01:brilho", .55)
    c.reusa("casa", e("É césio"), "c01:casa", .7)
    c.reusa("cesio", e("As pessoas"), "c04:aviso", .55)
    c.reusa("alergia", e("Mas Maria"), "c05:alergia")
    c.foto("gabi", e("faz a conta"), "rgabi", (.5, .4, 1.3), (.5, .4, 1.15))
    c.reusa("conta", e("Doente, ela"), "c05:conta", 1.0)
    c.reusa("saco", e("E pega"), "c06:saco", .65)
    c.reusa("onibus", e("Na Vigilância"), "c06:onibus", .8)
    c.reusa("mesa", e("O funcionário"), "c06:mesa", .85)
    c.reusa("patio", e("No dia"), "c06:cadeira", .5)
    c.foto("fisico", e("O ponteiro"), "walter", (.4, .5, 1.05), (.4, .6, 1.25))
    c.reusa("agulha", e("Só aí"), "c07:agulha", .88)
    c.foto("limpeza", e("Gabriela morreu"), "fv3a", (.5, .5, 1.05), (.6, .5, 1.2))
    c.foto("flores", e("Mas foi"), "rgabi", (.5, .5, 1.05), (.5, .45, 1.15))
    c.foto("fim", c.fim(1900), "cadeira", (.5, .5, 1.14), (.5, .5, 1.0), layout="card")
    for x in c.sc:
        if x["id"] == "cesio": x["objects"] = [o for o in x["objects"] if o["type"] != "panel"]
    c.tit(("abre", "O que tem no saco?", "Foto real"), ("solta", "Um perigo invisível"), ("ruina", "Goiânia, 1987"), ("fv", "Um ferro-velho"), ("brilho", "Brilha no escuro"), ("casa", "Ele mostra à família"), ("cesio", "Césio, radioativo"), ("alergia", "“É alergia”"), ("gabi", "Maria Gabriela"), ("conta", "Quem adoeceu?"), ("saco", "Ela vai buscar"), ("onibus", "De ônibus"), ("mesa", "“Está nos matando”"), ("patio", "Ele põe na cadeira"), ("fisico", "Chega um físico"), ("agulha", "No máximo"), ("limpeza", "Era radiação"), ("flores", "Morreu aos 37", "Maria Gabriela"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("subida", "solta"), ("passagem", "ruina"), ("passagem", "fv"), ("impacto", "brilho"), ("toque", "casa"), ("impacto", "cesio"), ("carimbo", "alergia", 200), ("passagem", "gabi"), ("toque", "conta"), ("toque", "saco"), ("motor", "onibus"), ("toque", "mesa"), ("clique", "patio"), ("passagem", "fisico"), ("impacto", "agulha"), ("vento", "limpeza"), ("toque", "fim"))
    c.salva()


def colher():
    c = Short(L + "-colher", "Uma colher de pó e um bairro inteiro enterrado", "comparacao", badge="CIENCIA", emphasis=[("casas,", "accent"), ("colher", "primary"), ("azul.", "accent"), ("sal:", "primary"), ("toneladas", "accent"), ("trezentos", "primary")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("abre", e("Por causa"), "morro", (.3, .6, 1.05), (.45, .6, 1.25), look="vivo")
    c.reusa("colher", e("Goiânia"), "c10:colher", .7)
    c.foto("ruina", e("Alguém"), "ruina", (.5, .5, 1.05), (.6, .5, 1.2))
    c.reusa("carro", e("e a cápsula"), "c03:carro", .7)
    c.reusa("fura", e("É césio"), "c03:fura", .55)
    c.reusa("gramas", e("Só que"), "c03:graos", .55)
    c.foto("sal", e("gruda"), "sal", (.5, .5, 1.05), (.5, .5, 1.3))
    c.reusa("espalha", e("Quatro pessoas"), "c04:espalha", .8)
    c.foto("fila", e("Aí começa"), "fila2", (.4, .5, 1.05), (.6, .5, 1.2))
    c.foto("chao", e("Derrubam"), "buraco", (.4, .5, 1.05), (.55, .5, 1.2))
    c.foto("casas", e("Levam"), "escava", (.5, .5, 1.05), (.5, .5, 1.25))
    c.reusa("coisas", e("No fim"), "c08:coisas", .9)
    T = lambda q: {"$": "texto", "texto": q, "corpo": 46, "cor": "#F4EFE6"}
    c.motion("balanca", e("E nenhum"), P("Balanca", y=.47, s=1, largura=640, cor="#E9B949", esquerda=T("19 g"), direita=T("6 mil t"), pesos=[dict(atMs=0, peso=-.3), dict(atMs=700, peso=.85)]))
    c.foto("caixas", e("Fica a poucos"), "caixas", (.4, .5, 1.05), (.5, .5, 1.2), look="vivo")
    c.reusa("corte", e("Hoje"), "c10:corte", .85)
    c.foto("parque", e("Mas ali"), "lixo", (.5, .5, 1.05), (.45, .6, 1.25), look="vivo")
    c.foto("radio", e("E precisa"), "radio", (.5, .5, 1.05), (.5, .6, 1.25))
    c.foto("fim", c.fim(1900), "morro", (.45, .6, 1.25), (.3, .6, 1.05), look="vivo")
    for x in c.sc:
        for o in x.get("objects", []):
            if x["id"] == "corte" and o["type"] == "panel": o["position"] = [-.75 if o["text"] == "30 ANOS" else .85, 1.68, .3]
    c.tit(("abre", "O que tem aí embaixo?"), ("colher", "Uma colher de pó"), ("ruina", "Uma clínica largada", "Goiânia, 1987"), ("carro", "Vira ferro-velho"), ("fura", "Furam a cápsula"), ("gramas", "19 gramas de césio"), ("sal", "Parece sal"), ("espalha", "Vai na roupa e no pé"), ("fila", "4 mortos. E o medo"), ("chao", "Arrancam o chão"), ("casas", "Derrubam casas"), ("coisas", "Levam tudo"), ("balanca", "6 mil toneladas de lixo"), ("caixas", "Ninguém quer receber"), ("corte", "Concreto e grama"), ("parque", "Parece um parque"), ("radio", "A vida de muita gente"))
    c.fecho(c.sc[-1]["startMs"] + 1100)
    c.sons(("impacto", "abre"), ("toque", "colher"), ("passagem", "ruina"), ("motor", "carro"), ("impacto", "fura"), ("subida", "gramas"), ("passagem", "sal"), ("vento", "espalha"), ("impacto", "fila"), ("motor", "chao"), ("passagem", "casas"), ("toque", "coisas"), ("impacto", "balanca", 300), ("passagem", "caixas"), ("toque", "corte"), ("vento", "parque"), ("passagem", "radio"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["cadeira", "colher"]: globals()[f]()
