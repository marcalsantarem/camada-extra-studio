import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "stuxnet"


def casamento():
    c = Short(L + "-casamento", "A arma secreta descoberta numa festa de casamento", "cronologico", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("casamento. azul. Ulasen quatro arma, normal.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Uma das", "c08:festa", "A arma achada na festa", None, dict(w=.93)),
        ("escr", "Junho", "c08:escritorio", "Irã, junho de 2010"),
        ("azul", "Tela", "bsod", "Tela azul"),
        ("formata", "Eles formatam", "c08:formata", "Instalam de novo", None, dict(escala=.68)),
        ("azul2", "Tela", "bsod", "Tela azul. De novo"),
        ("liga", "O técnico", "c08:liga", "“Me ajuda?”", None, dict(w=.85)),
        ("minsk", "na Bielorrússia", "c08:minsk", "Um amigo na Bielorrússia"),
        ("ulasen", "Sergey", "minsk2", "Sergey Ulasen", "Antivírus"),
        ("festa", "E está", "c08:festa", "Num casamento", None, dict(w=.93)),
        ("fone", "Enquanto", "c08:fone", "A noite no telefone"),
        ("isola", "Dias", "c08:isola", "Dias depois", None, dict(escala=.68)),
        ("menor", "É minúsculo", "c08:menor", "Menor que uma foto"),
        ("quatro", "E carrega", "c08:quatro", "4 falhas secretas", None, dict(w=1.0)),
        ("quem", "Quem", "c08:quem", "Quem gastaria quatro?"),
        ("usina", "Não era", "c01:enterrada", "A arma escapou daqui // Uma usina no Irã"),
        ("quebra", "Lá", "cascata", "Máquinas quebrando"),
        ("fim", "E a tela", "c01:tela", ""),
        data="4 de março",
    )
    c.salva()


def ladrao():
    c = Short(L + "-ladrao", "O vírus que invadiu 100 mil computadores e não fez nada", "investigacao", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("nada. caixinha rápidos. cofre 168 despedaçar.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Este vírus", "c05:cem", "Computadores invadidos"),
        ("nada", "E em", "c05:nada", "E não fez nada", None, dict(w=.62, sem=lambda x: x["type"] == "panel")),
        ("senha", "Não roubou", "c05:comum", "Nem senha, nem dinheiro"),
        ("olha", "Ele chegava", "c05:procura", "Procurava uma peça", None, dict(escala=.68)),
        ("caixa", "Uma caixinha", "s7300", "Esta caixinha", None, dict(card=True)),
        ("rapido", "E não", "c05:comanda", "Só a que move isto"),
        ("dorme", "Não achou", "c05:dorme", "Não achou? Dorme"),
        ("ladrao", "É um", "c05:ladrao", "1 ladrão, 100 mil casas"),
        ("cofre", "Porque", "c05:cofre", "Um cofre só"),
        ("pista", "Que cofre", "c09:lista", "Uma pista no código", None, dict(w=1.0)),
        ("grupos", "ele procurava", "c09:grupos", "Grupos de 168", None, dict(w=1.0)),
        ("net", "E esse", "viena", "Na agência atômica"),
        ("centri", "Cento", "c09:resposta", "168 centrífugas"),
        ("separam", "As máquinas", "cascata", "Elas separam urânio"),
        ("usina", "O cofre", "c01:enterrada", "Uma usina no Irã"),
        ("fim", "E quando", "c06:solta", ""),
        data="4 de março",
    )
    c.salva()


for f in sys.argv[1:] or ["casamento", "ladrao"]: globals()[f]()
