import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "epidemia-de-danca"


def pandeiro():
    c = Short(L + "-pandeiro", "A cidade que teve medo de um pandeiro", "fim_primeiro", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("pandeiro. parar. mais. lenha. quatrocentas prefeitura.".split())], bgm="bgm_quirky", longo=L)
    c.tabela(
        ("abre", "Uma cidade", "c04:pandeiro", "O pandeiro proibido"),
        ("rua", "Estrasburgo", "c01:rua", "Estrasburgo, 1518"),
        ("cai", "E não", "c01:cai", "Ela não consegue parar"),
        ("trinta", "Em poucos", "beham1", "Mais de 30"),
        ("bracos", "Braços", "c03:bracos", "Pedem socorro"),
        ("medicos", "A cidade chama", "medico", "Chamem os médicos"),
        ("receita", "E eles", "c01:receita", "A receita", None, dict(w=.8)),
        ("palco", "Então", "c04:monta", "Um palco no mercado"),
        ("musicos", "Paga", "c04:musicos", "Uma banda, paga", None, dict(w=.85)),
        ("fortes", "E contrata", "hond1", "Pagos para segurar"),
        ("lenha", "É tratar", "c03:lenha", "É pôr mais lenha no fogo", None, dict(w=.8)),
        ("dispara", "O número", "bruegel", "400 pessoas"),
        ("derruba", "Aí", "c04:derruba", "Derrubem tudo!"),
        ("pode", "Em casamento", "c04:pode", "Instrumento de corda, sim"),
        ("papel", "O papel", "ordem", "2 de agosto de 1518", "O papel existe"),
        ("sem", "A mulher", "c10:sozinha", "Sem música nenhuma"),
        ("fim", "Quem trouxe", "c04:musicos", "", None, dict(w=.85)),
    )
    c.salva()


def sapato():
    c = Short(L + "-sapato", "Os sapatos vermelhos que pararam a dança", "investigacao", badge="HISTORIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("vermelhos. parar, capela, dançar. param. convencer".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "O remédio", "c08:vermelho", "Curados por sapatos?", None, dict(w=.8, sem=lambda x: x["type"] == "panel")),
        ("rua", "Estrasburgo", "bruegel", "Estrasburgo, 1518"),
        ("pes", "sem conseguir", "c01:pes", "Não conseguem parar"),
        ("medicos", "Os médicos", "medico", "Os médicos: só piorou"),
        ("carrocas", "Então", "c08:carrocas", "Os casos mais graves"),
        ("morro", "para uma", "c08:morro", "Uma capela no morro"),
        ("vito", "A capela é", "s_vito", "São Vito"),
        ("castiga", "O povo", "c07:castiga", "Ele fazia dançar", None, dict(w=.82)),
        ("padres", "Os padres", "c08:embaixo", "Embaixo da imagem"),
        ("calca", "E calçam", "c08:vermelho", "Sapatos vermelhos", None, dict(sem=lambda x: x["type"] == "panel")),
        ("cruzes", "com uma cruz", "c08:cruzes", "Cruz em cima e na sola"),
        ("latim", "Água benta", "s_catedral", "Incenso e latim"),
        ("param", "E eles", "c08:param", "Pararam", None, dict(w=.85)),
        ("fungo", "Muita gente", "espigas", "O pão?", "Outra teoria"),
        ("medo", "Mas fungo", "c08:fungo", "Medo, não fungo", None, dict(w=1.0)),
        ("surto", "Essa é", "bodas", "Surto coletivo"),
        ("dor", "Não era", "hond2", "A dor era real"),
        ("fim", "O sapato", "c08:calca", "", None, dict(w=.62)),
    )
    c.salva()


for f in sys.argv[1:] or ["pandeiro", "sapato"]: globals()[f]()
