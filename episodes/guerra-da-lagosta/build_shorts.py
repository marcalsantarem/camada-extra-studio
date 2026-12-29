import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "guerra-da-lagosta"


def canguru():
    c = Short(L + "-canguru", "Lagosta é peixe? Então canguru é ave", "comparacao", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("canguru. nada? Brasil saltos. ave. pé.".split())], bgm="bgm_quirky", longo=L)
    c.tabela(
        ("abre", "O Brasil", "canguru", "Guerra por lagosta?"),
        ("barcos", "Anos", "barcof", "Franceses pescam aqui", "Nordeste, anos 60"),
        ("manda", "O Brasil manda", "c03:papel", "Brasil: “parem!”", None, dict(escala=.72)),
        ("mesa", "E a briga", "c03:mesa", "Briga de diplomatas", None, dict(w=.85)),
        ("anda", "lagosta anda", "c03:anda", "Anda... ou nada?", None, dict(w=.85)),
        ("fortuna", "Parece", "venda", "Valia uma fortuna"),
        ("regra", "Pela regra", "c03:regra", "Se anda, é do Brasil"),
        ("nossa", "O Brasil diz", "pescador", "Brasil: ela anda"),
        ("salta", "A França responde", "c03:salta", "França: ela salta", None, dict(w=.85)),
        ("peixe", "Se sai", "c03:logica", "Se salta, é peixe?"),
        ("ocean", "Aí", "c03:ocean", "Paulo Moreira da Silva", "Oceanógrafo da Marinha", dict(w=.95)),
        ("canguru", "se a lagosta", "c03:canguru", "Então isto é uma ave"),
        ("viva", "E a lagosta", "espinhosa", "E a lagosta?"),
        ("fila", "Dezenas", "c03:fila", "Em fila, a pé"),
        ("franca", "A França não", "degaulle", "A França não gostou", None, dict(x=.5, z=1.0)),
        ("fim", "E mandou", "tartu", ""),
    )
    c.salva()


def emprestado():
    c = Short(L + "-emprestado", "O Brasil foi para a guerra com navio emprestado", "cronologico", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("emprestado. lagosta. bala dois Pearl nevoeiro.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Domingo", "parana", "Guerra por lagosta", "Brasil x França, 1963", dict(x=.45)),
        ("franca", "O Brasil manda", "tartu", "Contra um navio francês"),
        ("emp", "Com navio", "d27", "Navio emprestado dos EUA"),
        ("lagosta", "A briga", "dupla", "A briga: lagosta"),
        ("folia", "A maioria", "c05:carnaval", "Marinheiros na folia"),
        ("canhoes", "O maior", "barroso", "15 canhões"),
        ("balas", "e nenhuma", "c05:vazio", "Nenhuma bala"),
        ("dois", "De madrugada", "c06:cinco", "Só dois saem"),
        ("adido", "Aí", "c06:adido", "Os EUA chamam"),
        ("eua", "Os melhores", "tamandare", "Os navios são deles"),
        ("aliada", "E o contrato", "c06:emprestimo", "O contrato proíbe", None, dict(layers=[dict(piece="Carimbo", props=dict(texto="PROIBIDO", cor="#C8372D"), x=.5, y=.48, scale=1.5)], background="papel")),
        ("voltem", "O recado", "c06:telefone", "“Voltem”", None, dict(w=.95)),
        ("pearl", "O almirante", "pearl2", "Pearl Harbor, 1941 // “Lutamos por vocês”"),
        ("vez", "Agora", "c06:palavra", "“Declarem guerra”"),
        ("ninguem", "Ninguém declarou", "proa", "Os navios não voltaram", None, dict(x=.33)),
        ("nevoa", "Encontraram", "c07:sai", "Cara a cara, na névoa", None, dict(w=.8, sem=lambda x: x["type"] == "panel")),
        ("tiro", "Ninguém atirou", "encontro", "Ninguém atira"),
        ("fim", "E dias", "tartu2", ""),
    )
    c.salva()


for f in sys.argv[1:] or ["canguru", "emprestado"]: globals()[f]()
