import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "jules-rimet"


def pickles():
    c = Short(L + "-pickles", "O cachorro que achou a taça da Copa", "cronologico", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("cachorro. sumiu. libras, Pickles taça. Rio".split())], bgm="bgm_quirky", longo=L)
    c.tabela(
        ("abre", "Roubaram", "pickles_alto", "Ele achou a taça", "Pickles", dict(z=1.0, x=.47)),
        ("londres", "Londres", "c03:londres", "Londres, 1966"),
        ("copa", "Faltam", "w_estadio", "4 meses para a Copa"),
        ("selos", "A taça", "c03:selos", "Guarda dia e noite"),
        ("hora", "Domingo", "c03:hora", "Domingo, 12h10", None, dict(layers=[dict(piece="Relogio", props={"de": 700, "ate": 730, "durMs": 1100}, x=.5, y=.47, scale=1.2)])),
        ("sumiu", "A vitrine", "c03:sumiu", "Sumiu"),
        ("pacote", "Chega", "c03:pacote", "Pague, ou ela derrete", None, dict(w=.8)),
        ("mala", "A polícia", "c03:mala", "Embaixo, só papel"),
        ("preso", "Prende", "c03:preso", "“Sou o mensageiro”"),
        ("nada", "E nada", "yard", "E nada da taça"),
        ("passeio", "Uma semana", "c03:passeio", "7 dias depois", None, dict(w=.85)),
        ("fareja", "Pickles", "pickles_alto", "Pickles fareja", None, dict(z=1.1, x=.45, y=.45)),
        ("dentro", "Dentro", "c03:dentro", "A taça!"),
        ("dono", "O dono", "c03:dono", "O dono vira suspeito"),
        ("medalha", "O cachorro", "coleira", "Medalha e ração"),
        ("rio", "Anos", "r_centro", "Roubada de novo", "Rio, 1983"),
        ("fim", "E dessa", "pickles_alto", "", None, dict(z=1.0, x=.47)),
    )
    c.salva()


def broa():
    c = Short(L + "-broa", "O ladrão que se recusou a roubar a taça", "cronologico", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("arrombador irmão Broa. não. infarto, amava.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "O melhor", "c05:nao", "Ele disse não", None, dict(w=.85, sem=lambda x: x["type"] == "panel" and x.get("text") in ("BAR", "LUIZ BIGODE"))),
        ("bar", "Rio", "c05:bar", "Uma proposta no bar // Roubar a taça", "Rio, 1983", dict(sem=lambda x: x["type"] == "panel" and x.get("text") in ("BAR", "LUIZ BIGODE"))),
        ("taca", "roubar", "replica", "A Jules Rimet"),
        ("nossa", "A da Copa", "t_ergue", "Nossa para sempre", None, dict(card=True)),
        ("broa", "O convidado", "c05:broa", "Broa, arrombador"),
        ("dezoito", "Tem dezoito", "c05:inqueritos", "18 inquéritos"),
        ("nao", "E ele", "c05:nao", "Não é medo", None, dict(sem=lambda x: x["type"] == "panel" and x.get("text") in ("BAR", "LUIZ BIGODE"))),
        ("irmao", "Em 1970", "t_placar", "O irmão teve um infarto", "1970", dict(card=True)),
        ("aquela", "vendo", "t_recebe", "Vendo esta cena", None, dict(card=True)),
        ("outros", "Peralta procura", "c05:outros", "Peralta acha outros", None, dict(sem=lambda x: x["type"] == "panel" and x.get("text") in ("BAR", "LUIZ BIGODE"))),
        ("some", "E numa", "c06:pe", "Dezembro: a taça some"),
        ("tv", "Broa vê", "c07:tv", "Broa entende na hora", None, dict(sem=lambda x: x["type"] == "panel" and x.get("text") in ("BAR", "LUIZ BIGODE"))),
        ("denuncia", "O arrombador", "c07:denuncia", "O ladrão denuncia"),
        ("semanas", "Só semanas", "deleg", "Semanas depois..."),
        ("quatro", "Os quatro", "c09:condenados", "Os quatro condenados"),
        ("vazia", "A taça", "vitvazia", "Nunca mais vista"),
        ("dirig", "Um dirigente", "c05:lembra", "“Até os ladrões...”", None, dict(w=1.0)),
        ("fim", "Um pelo", "t_abraco", "", None, dict(card=True)),
    )
    c.salva()


for f in sys.argv[1:] or ["pickles", "broa"]: globals()[f]()
