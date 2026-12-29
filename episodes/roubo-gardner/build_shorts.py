import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "roubo-gardner"


def copo():
    c = Short(L + "-copo", "Deixaram um Michelangelo e levaram um copo", "investigacao", badge="MISTERIOS", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("Michelangelo copo. Rembrandt. esquisito. bronze. escada.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Os ladrões", "michel", "Isto eles deixaram", "Michelangelo"),
        ("copo0", "E levaram", "c06:copo", "E levaram um copo"),
        ("boston", "Boston", "c01:falsos", "Falsos policiais // O museu é só deles", "Boston, 1990"),
        ("remb", "Tiram um", "tempestade", "Um Rembrandt"),
        ("verm", "Tiram um", "concerto", "Um Vermeer"),
        ("especial", "Até aqui", "c05:especial", "Parecem especialistas"),
        ("copo", "Aí fica", "c06:copo", "Um copo de bronze"),
        ("troco", "Vale", "c06:troco", "O copo vale pouco"),
        ("bandeira", "Tentam", "c06:bandeira", "A bandeira de Napoleão"),
        ("aguia", "Desistem", "c06:aguia", "Largam a bandeira // Só a águia. De bronze", None, dict(sem=lambda x: x["type"] == "panel")),
        ("rafael", "E o que", "rafael", "Rafael", "Ficou nesta sala"),
        ("botti", "Botticelli", "botti", "Botticelli", "Ficou na parede"),
        ("michel", "Michelangelo", "michel", "Michelangelo", "Ficou na parede"),
        ("ticiano", "E no", "ticiano", "Ticiano", "Ficou no 3º andar", dict(x=.75)),
        ("escada", "Eles nem", "c06:escada", "Nem subiram"),
        ("encomenda", "Por isso", "c06:encomenda", "Não era encomenda // Entrar, eles sabiam", None, dict(sem=lambda x: x["type"] == "panel")),
        ("fim", "Só não", "c06:levar", ""),
    )
    c.salva()


def sala():
    c = Short(L + "-sala", "O quadro sumiu de uma sala onde ninguém entrou", "investigacao", badge="MISTERIOS", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("ninguém sensores. nada. Manet. Abath, moldura.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Um quadro", "tortoni_vazio", "Quem entrou aqui?"),
        ("sensor", "E o sensor", "c07:ninguem", "O sensor diz: ninguém"),
        ("boston", "Boston", "palacio", "Falsos policiais // 81 minutos lá dentro", "Boston, 1990"),
        ("fita", "Eles levam", "c07:fita", "Levam a fita"),
        ("disco", "Mas esquecem", "c07:disco", "Esquecem o computador", None, dict(w=.95, sem=lambda x: x["type"] == "panel")),
        ("seguir", "Então", "c07:seguir", "Passo por passo"),
        ("segundo", "No segundo", "tempestade", "2º andar: passos"),
        ("azul", "Na Sala", "c07:sumiu", "Sala Azul: nada"),
        ("manet", "E foi", "tortoni", "Sumiu um Manet"),
        ("ronda", "Os únicos", "c07:ronda", "Passos de antes", None, dict(w=.8)),
        ("abath", "São do", "c04:abath", "O vigia"),
        ("jurou", "Foi ele", "patio_pb", "Nunca foi acusado"),
        ("tecnico", "O sensor falhou", "c07:tecnico", "O sensor falhou?"),
        ("mesa", "E tem", "c07:mesa", "Moldura na mesa do chefe"),
        ("fim", "Mais de", "tortoni_vazio2", ""),
    )
    c.salva()


for f in sys.argv[1:] or ["copo", "sala"]: globals()[f]()
