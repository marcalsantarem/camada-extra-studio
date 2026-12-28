import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "ano-sem-verao"


def canhao():
    c = Short(L + "-canhao", "A tropa que marchou contra um vulcão", "investigacao", emphasis=[("guerra", "accent"), ("canhão", "accent"), ("cinza", "primary"), ("montanha", "primary"), ("verão", "accent")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("tropa", e("Ilha"), "c07:tropa", 3.4, [0, .7, 0])
    c.reusa("java", e("Ao"), "c07:java")
    c.reusa("tiros", e("Os"), "c07:tiros", 3.4, [0, .9, -.6])
    c.foto("raffles", e("tropa", 400), "raffles", (.5, .3, 1.05), (.5, .24, 1.3))
    c.reusa("corre", e("Barcos"), "c07:tropa", 2.6, [.6, .7, 0], (.3, -.1), .12)
    c.foto("navio", e("Ninguém"), "naufragio", (.35, .5, 1.05), (.6, .5, 1.2))
    c.reusa("nada", e("No"), "c07:nada")
    c.reusa("cinza", e("Cinco"), "c07:cinza", 3.2, [0, .6, 0], extra=neve(e("No"), e("Cinco"), 30, "#8E8A84"))
    c.reusa("volta", e("Ouvem"), "c07:cinco")
    c.reusa("sumatra", e("Porto", 900), "c07:sumatra", alt=1.9)
    c.reusa("brasil", e("Não"), "c07:brasil", desvio=(1.5, -5))
    c.reusa("montanha", e("vulcão", 250), "c07:montanha", 3.6, [0, 1.5, 0])
    c.reusa("noite", e("Ele"), "c08:noite", 4.0, [0, 1.8, 0], (.2, -.12))
    c.foto("cratera", e("jogou", 250), "tespaco", (.45, .5, 1.05), (.42, .5, 1.45))
    c.reusa("veu", e("Um ano"), "c08:voltamundo")
    c.foto("neve", e("tropa", 250), "milhoneve_frio", (.35, .5, 1.05), (.6, .5, 1.2))
    f = c.fala[-1]["endMs"] + 1100
    c.reusa("fim", f, "c07:tropa", 3.4, [0, .7, 0], (.22, -.2), extra=neve(c.ini(), f, 44))
    c.tit(("tropa", "Marcham para a guerra", "Java, 1815"), ("java", "Ilha de Java", "Abril de 1815"), ("tiros", "Canhões?"), ("raffles", "Quem está atacando?", "O governo inglês"), ("corre", "Tropa na rua"), ("navio", "Navio em perigo?"), ("nada", "Ninguém achou nada"), ("cinza", "Cai cinza do céu", "No dia seguinte"), ("volta", "O barulho volta", "Cinco dias depois"), ("sumatra", "2.600 km", "Dava para ouvir a"), ("brasil", "Como daqui até ali"), ("montanha", "Era um vulcão"), ("noite", "Tambora", "A maior já registrada"), ("cratera", "Perdeu 1/3 da altura", "O Tambora, visto do espaço"), ("veu", "Sujeira em volta da Terra"), ("neve", "Neve em junho", "Estados Unidos, 1816"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("contra") - 150, "Era um ataque", size=54)); c.fecho(c.t("contra") - 30)
    c.sons(("impacto", "tropa"), ("impacto", "tiros"), ("impacto", "tiros", 700), ("passagem", "raffles"), ("vento", "navio"), ("clique", "nada", 500), ("vento", "cinza"), ("impacto", "sumatra"), ("subida", "montanha"), ("impacto", "noite"), ("passagem", "veu"), ("vento", "neve"), ("impacto", "fim"))
    c.salva()


def frankenstein():
    c = Short(L + "-frankenstein", "O Frankenstein nasceu porque choveu nas férias", "fim_primeiro", emphasis=[("choveu", "accent"), ("desafio", "accent"), ("Mary", "primary"), ("Frankenstein", "accent"), ("vulcão", "primary"), ("monstro", "accent")], bgm="bgm_mystery", longo=L); e = c.e
    c.foto("monstro", e("Lago"), "frank", (.22, .45, 1.02), (.2, .62, 1.3), look="contraste")
    c.reusa("suica", e("poeta", 300), "c04:suica")
    c.foto("byron", e("alugou"), "byron", (.5, .3, 1.05), (.5, .3, 1.2))
    c.foto("casa", e("Ganhou"), "villagrav", (.4, .45, 1.05), (.55, .45, 1.25))
    c.foto("chuva", e("Três"), "orage", (.2, .5, 1.05), (.4, .5, 1.2), look="vivo")
    c.reusa("tres", e("Aí"), "c05:tres")
    c.reusa("leem", e("Todo"), "c05:leem", 3.4, [0, .9, 0])
    c.reusa("menos", e("namorada", 250), "c05:menos", 3.6, [.5, .85, 0], (-.2, .1))
    c.foto("mary", e("Toda"), "mary", (.5, .3, 1.05), (.48, .24, 1.5))
    c.reusa("pergunta", e("aluna", 350), "c05:pergunta")
    c.reusa("licao", e("Até"), "c05:menos", 2.2, [1.2, .85, 0], (.3, .0), corte=(.4, 1))
    c.foto("pesadelo", e("vê"), "fuseli", (.8, .5, 1.05), (.72, .45, 1.15))
    c.foto("criatura", e("Nasceu"), "frank", (.85, .3, 1.25), (.2, .68, 1.45), look="contraste")
    c.pag("livro", e("aquela", 300), "frankpag", [.2, .55, 3.0], [0, .5, 2.5], [0, .12, 0])
    c.reusa("vulcao", e("bagunçou", 250), "c08:noite", 4.0, [0, 1.8, 0])
    c.foto("frio", e("vulcão", 250), "verao", (.4, .5, 1.05), (.35, .55, 1.3))
    c.foto("ceu", e("deixou", 250), "hampstead", (.4, .4, 1.05), (.6, .4, 1.2))
    c.foto("fim", c.fala[-1]["endMs"] + 1900, "frank", (.2, .62, 1.4), (.22, .45, 1.02), look="contraste")
    c.tit(("monstro", "Nasceu de uma chuva", "O monstro mais famoso"), ("suica", "Suíça", "Junho de 1816"), ("byron", "Lord Byron", "O poeta"), ("casa", "Alugou por causa do sol"), ("chuva", "Ganhou tempestade"), ("tres", "3 dias preso"), ("leem", "Uma história de fantasma", "O desafio"), ("menos", "Falta uma"), ("mary", "Mary, 18 anos"), ("pergunta", "E a história?", "Toda manhã"), ("licao", "Sem a lição de casa"), ("pesadelo", "Uma noite sem dormir"), ("criatura", "A criatura"), ("livro", "Frankenstein", "1818"), ("vulcao", "Um vulcão", "Um ano antes"), ("frio", "O verão de 1816", "Azul: mais frio"), ("ceu", "O verão sumiu"))
    c.fecho(c.t("monstro", 2) + 250)
    c.sons(("impacto", "monstro"), ("passagem", "suica"), ("vento", "chuva"), ("clique", "tres", 300), ("toque", "leem"), ("clique", "pergunta", 300), ("subida", "pesadelo"), ("impacto", "criatura"), ("carimbo", "livro", 300), ("impacto", "vulcao"), ("passagem", "frio"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["canhao", "frankenstein"]: globals()[f]()
