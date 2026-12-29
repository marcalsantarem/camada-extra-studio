import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "pokemon-escondido"


def caminhao():
    c = Short(L + "-caminhao", "O que tinha embaixo do caminhão do Pokémon", "investigacao", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("caminhão. Mew. navio embora. Nada. segredo.".split())], bgm="bgm_quirky", longo=L)
    c.tabela(
        ("abre", "Muita", "c06:caminhao", "O caminhão do Pokémon", None, dict(w=1.0)),
        ("jogo", "Pokémon", "j_turma", "Pokémon, anos 90"),
        ("porto", "Num canto", "g_porto", "Parado no porto", None, dict(card=True)),
        ("parado", "Ele não", "c06:parado", "Por que está ali?", None, dict(w=.9)),
        ("recreio", "No recreio", "c06:recreio", "Todo mundo sabia", None, dict(sem=lambda x: x["type"] == "panel")),
        ("mew", "embaixo dele", "c06:empurra", "“O Mew está embaixo”"),
        ("lista", "O Pokémon", "mn_fim", "Fora da lista", None, dict(card=True)),
        ("navio", "Só tem", "g_atraca", "Só com o navio aqui", None, dict(card=True)),
        ("partiu", "E para", "g_parte", "E ele já partiu", None, dict(card=True)),
        ("apague", "Quer", "g_ola", "Comece do zero", None, dict(card=True)),
        ("mentira", "É a mentira", "newyorker", "Difícil de desmentir"),
        ("nada", "E o que", "c06:nada", "Nada", None, dict(w=1.0)),
        ("existia", "Só que", "mewpix", "Mas o Mew existia", None, dict(card=True)),
        ("dentro", "Estava", "c04:fabrica", "Escondido no cartucho"),
        ("fim", "O recreio errou", "c06:caminhao", "", None, dict(w=1.0)),
    )
    c.salva()


def missingno():
    c = Short(L + "-missingno", "O erro do Pokémon que virou lenda", "comparacao", badge="CIENCIA", emphasis=[(q, ("accent", "primary")[i % 2]) for i, q in enumerate("nome. MissingNo. memória. apagar sexto Mew.".split())], bgm="bgm_mystery", longo=L)
    c.tabela(
        ("abre", "Este borrão", "missing", "Isto não é um Pokémon", None, dict(card=True)),
        ("nome", "É o", "telanome", "É o seu nome", None, dict(card=True)),
        ("recreio", "Fim", "c06:recreio", "A receita do recreio", "Anos 90", dict(sem=lambda x: x["type"] == "panel")),
        ("velho", "Fale", "n_velho", "1. O velhinho", None, dict(card=True)),
        ("ilha", "Voe", "m_voa", "2. A ilha", None, dict(card=True)),
        ("nade", "Nade", "n_nada", "3. Nade na costa", None, dict(card=True)),
        ("surge", "E surge", "n_bloco", "MissingNo.", None, dict(card=True)),
        ("numero", "Número", "missing", "“Número faltando”", None, dict(card=True)),
        ("memoria", "O que é", "placa", "Leu a memória errada"),
        ("letras", "Ele pega", "telanome", "As letras do seu nome", None, dict(card=True)),
        ("avisa", "A Nintendo", "noa", "“Não toquem nisso”"),
        ("sexto", "As crianças", "n_item", "Multiplica o 6º item", None, dict(card=True)),
        ("raro", "Item raro", "u_console", "Quem ia parar?", None, dict(x=.75)),
        ("erro", "Um erro", "n_num", "O mais procurado", None, dict(card=True)),
        ("dentro", "E ensinou", "c08:dentro", "O lado de dentro"),
        ("fim", "E lá", "mewpix", "", None, dict(card=True)),
    )
    c.salva()


for f in sys.argv[1:] or ["caminhao", "missingno"]: globals()[f]()
