import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "muro-de-berlim"


def piquenique():
    c = Short(L + "-piquenique", "O piquenique que furou o Muro de Berlim", "cronologico", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("piquenique. torres. Hungria correndo. fundos. erro".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "O Muro de", "c04:piquenique", "O Muro vazou aqui"),
        ("muro", "Agosto", "grafite", "De pé", "Agosto de 1989"),
        ("dois", "Dois muros", "c03:corredor", "Dois muros"),
        ("torre", "Trezentas", "torre", "302 torres"),
        ("guardas", "E guardas", "c03:guardas", "Podiam atirar"),
        ("hungria", "Só que", "c04:hungria", "Outro caminho // A Hungria"),
        ("front", "E a Hungria", "picfron", "A fronteira com a Áustria", None, dict(x=.1, y=.62)),
        ("piq", "Um dia", "c04:piquenique", "Um piquenique"),
        ("portao", "E abrem", "picfron", "Aberto por 3 horas", None, dict(x=.9, y=.6)),
        ("correm", "Mais de", "c04:correm", "Mais de 600 pessoas"),
        ("trabi", "Muitos", "trabi", "O carro fica"),
        ("fundos", "É como", "c04:fundos", "Sem parede nos fundos"),
        ("concreto", "O concreto", "c_bloco", "O concreto ficou"),
        ("erro", "Mas menos", "coletiva", "Um erro ao vivo"),
        ("fim", "e o Muro", "r_abre", "", None, dict(card=True)),
        data="2 de março",
    )
    c.salva()


def casal():
    c = Short(L + "-casal", "Eles só queriam dar uma olhada no outro lado do Muro", "cronologico", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("olhada. filhos. ida. entrar. Jäger. voltar.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Eles saíram", "c08:voltam", "Não podem mais voltar?", "Berlim, 1989"),
        ("filhos0", "E quase", "c08:filhos", "Os filhos, em casa"),
        ("berlim", "Berlim", "r_portao", "Berlim, 9/11/1989", None, dict(card=True)),
        ("tv", "A televisão", "c06:apresenta", "A TV se engana"),
        ("multidao", "Mas uma", "born2", "Uma multidão vai ver"),
        ("ideia", "Os guardas", "c08:ideia", "Ordem que vem de cima", None, dict(sem=lambda x: x["type"] == "panel" and "CIMA" in x.get("text", ""))),
        ("carimbo", "e carimbar", "c08:carimba", "Um carimbo"),
        ("ida", "O carimbo", "c08:ida", "Só de ida"),
        ("voltam", "Minutos", "c08:voltam", "Voltam, sorrindo"),
        ("entra", "E escutam", "c08:denovo", "Não podem entrar"),
        ("dorme", "Só que", "c08:filhos", "Os filhos, dormindo"),
        ("jager", "Chamam", "jager", "Harald Jäger"),
        ("nunca", "Vinte", "c06:nunca", "25 anos obedecendo"),
        ("ordem", "E a ordem", "c08:chamam", "A ordem"),
        ("olha", "Ele olha", "c08:olha", "Ele olha para os pais"),
        ("deixa", "E deixa", "c08:deixa", "Podem voltar"),
        ("primeira", "Foi a", "born1", "1ª ordem desobedecida"),
        ("fim", "Na segunda", "r_abre", "", None, dict(card=True)),
        data="2 de março",
    )
    c.salva()


for f in sys.argv[1:] or ["piquenique", "casal"]: globals()[f]()
