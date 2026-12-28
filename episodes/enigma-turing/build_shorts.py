import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "enigma-turing"


def preguica():
    c = Short(L + "-preguica", "A máquina quase invencível que perdeu para a preguiça", "investigacao", badge="CIENCIA", emphasis=[("tempo.", "accent"), ("Enigma.", "primary"), ("defeito.", "accent"), ("palavra.", "primary"), ("Wetter.", "accent"), ("senha", "primary"), ("digitava.", "accent")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("abre", e("E perdeu"), "c01:invencivel", .55)
    c.reusa("tempo", e("É a Enigma"), "c01:q_tempo", 1.0)
    c.foto("maquina", e("E, à"), "e13", (.5, .5, 1.05), (.5, .5, 1.3))
    c.reusa("cadeado", e("Só que"), "c02:cadeado", .95)
    c.reusa("menos", e("Com isso"), "c07:menos"); q = c.sc[-1]["layers"][0]; q["y"] -= .06; q["scale"] = round(q["scale"] * .88, 3)
    c.reusa("adivinha", e("Só faltava"), "c07:adivinha", .6)
    c.foto("sol", e("Todo dia"), "e2", (.5, .6, 1.05), (.55, .6, 1.3))
    c.reusa("estacao", e("Wetter"), "c08:estacao", .88)
    c.reusa("wetter", e("É como"), "c08:wetter")
    c.reusa("monitor", e("Com esse"), "c08:monitor", .9)
    c.foto("turing", e("caçava"), "tur1", (.5, .35, 1.05), (.5, .3, 1.25))
    c.reusa("bombe", e("E os ingleses"), "c09:bombe", .7)
    c.foto("bp", e("Os alemães confiaram"), "bp1", (.3, .5, 1.05), (.55, .5, 1.2), look="vivo")
    c.foto("conf", e("E esqueceram"), "rot1", (.5, .5, 1.05), (.4, .5, 1.3))
    c.reusa("fim", c.fim(1700), "c01:preguica", .88)
    c.tit(("abre", "Quase invencível"), ("tempo", "Previsão do tempo?!"), ("maquina", "Enigma", "2ª Guerra"), ("cadeado", "Senha nova todo dia"), ("menos", "A nunca vira A", "O defeito"), ("adivinha", "Falta uma palavra"), ("sol", "Eles davam de graça"), ("estacao", "Todo dia, igual"), ("wetter", "Wetter = tempo"), ("monitor", "Senha no papelzinho"), ("turing", "Alan Turing"), ("bombe", "Caça ao ajuste"), ("bp", "Os ingleses leem tudo"), ("conf", "Matemática perfeita"))
    c.fecho(c.sc[-1]["startMs"] + 700)
    c.sons(("impacto", "abre"), ("toque", "tempo"), ("passagem", "maquina"), ("clique", "cadeado", 300), ("impacto", "menos"), ("toque", "adivinha"), ("passagem", "sol"), ("vento", "estacao"), ("impacto", "wetter"), ("clique", "monitor", 300), ("passagem", "turing"), ("motor", "bombe"), ("subida", "bp"), ("passagem", "conf"), ("impacto", "fim"))
    c.salva()


def abc():
    c = Short(L + "-abc", "O segredo nazista que era A, B, C", "fim_primeiro", badge="CIENCIA", emphasis=[("furioso", "accent"), ("Enigma,", "primary"), ("fio.", "accent"), ("alfabeto?", "primary"), ("Era.", "accent"), ("demais.", "primary")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("abre", e("A, B"), "c05:furioso", .75)
    c.reusa("letras", e("É que"), "c04:abc")
    c.foto("enigma", e("1932"), "e14", (.5, .5, 1.05), (.5, .55, 1.35))
    c.foto("polones", e("Um espião"), "rej1", (.5, .35, 1.05), (.5, .3, 1.25))
    c.reusa("espiao", e("Mas falta"), "c03:fotografa", .6)
    c.reusa("caminho", e("São letras"), "c02:caminho"); q = c.sc[-1]["layers"][0]; q["y"] -= .07
    c.reusa("equacao", e("Aí ele"), "c04:equacao", .75)
    c.foto("alem", e("E se"), "e3", (.5, .5, 1.05), (.5, .6, 1.3))
    c.foto("fios", e("A primeira"), "rot7", (.5, .5, 1.05), (.5, .5, 1.3))
    c.reusa("abc", e("A senha"), "c04:abc")
    c.reusa("cofre", e("E a Polônia"), "c02:cadeado", .95)
    c.foto("sax", e("Quando"), "sax2", (.4, .5, 1.05), (.6, .5, 1.2))
    c.reusa("pyry", e("E o especialista"), "c05:floresta", .7)
    c.reusa("furia", e("Ele tinha"), "c05:furioso", .75, None, (.25, -.1))
    c.reusa("fim", c.fim(1700), "c04:abc")
    for x in c.sc:
        for o in x.get("objects", []):
            if x["id"] in ("abre", "furia") and o["type"] == "host": o["poses"] = [dict(atMs=0, pose="apontando")]
    c.tit(("abre", "Furioso com 3 letras", "O maior especialista inglês"), ("letras", "A... B... C"), ("abc", "A, B, C!"), ("enigma", "O segredo da Enigma"), ("polones", "Ele nunca viu a máquina", "Polônia, 1932"), ("espiao", "Um espião ajuda"), ("caminho", "Qual tecla, qual fio?"), ("equacao", "Qualquer ordem?"), ("alem", "“Eles gostam de ordem”"), ("fios", "Era o alfabeto"), ("cofre", "Fácil demais"), ("sax", "Anos lendo em segredo", "Os poloneses"), ("pyry", "Entregam aos ingleses", "Antes da guerra"), ("furia", "Ele já tinha pensado"))
    c.fecho(c.sc[-1]["startMs"] + 900)
    c.sons(("impacto", "abre"), ("clique", "letras"), ("passagem", "enigma"), ("passagem", "polones"), ("clique", "espiao", 300), ("toque", "caminho"), ("toque", "equacao"), ("passagem", "alem"), ("subida", "fios"), ("impacto", "abc"), ("clique", "cofre", 300), ("passagem", "sax"), ("vento", "pyry"), ("impacto", "furia"), ("toque", "fim"))
    c.salva()


for f in sys.argv[1:] or ["preguica", "abc"]: globals()[f]()
