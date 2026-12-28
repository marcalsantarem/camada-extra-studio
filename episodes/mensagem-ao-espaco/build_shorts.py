import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *
L = "mensagem-ao-espaco"


def voz():
    c = Short(L + "-voz", "A brasileira que fala com os extraterrestres", "investigacao", badge="CIENCIA", emphasis=[("português", "accent"), ("ouro", "primary"), ("Janet", "accent"), ("Paz", "primary"), ("felicidade", "primary"), ("extraterrestre", "accent")], bgm="bgm_mystery", longo=L); e = c.e
    c.reusa("longe", e("dona", 260), "c01:longe", 3.4, [0, 1.1, 0])
    c.reusa("minutos", e("Junho"), "c03:minutos")
    c.foto("lanca", e("nunca", 250), "lancav1b", (.5, .6, 1.05), (.5, .4, 1.25))
    c.reusa("vao", e("Do"), "c02:nao_voltam", 6.0)
    c.foto("disco", e("dona", 200), "disco", (.5, .5, 1.0), (.5, .5, 1.25))
    c.reusa("janet", e("criada"), "c10:moca", 2.6, [0, .9, 0])
    c.reusa("rio", e("Os"), "c02:rio", alt=1.7, desvio=(0, -4), corte=(.15, .5))
    c.reusa("onu", e("fizeram", 300), "c02:onu", 3.8, [0, 1.0, 0])
    c.reusa("discurso", e("Janet"), "c02:discurso")
    c.reusa("papel", e("escolhe", 300), "c03:papel")
    c.reusa("grava", e("Paz"), "c03:janet", 3.2, [.2, 1.0, 0])
    c.reusa("onda", e("Dois"), "c01:q_voz")
    c.foto("capa", e("Quarenta"), "capad", (.5, .5, 1.0), (.45, .45, 1.3))
    c.reusa("anos", e("Nenhum"), "c03:anos")
    c.foto("voy", e("medo", 350), "inter", (.62, .5, 1.05), (.72, .5, 1.35))
    c.reusa("et", e("Era quem"), "c03:marciano", 2.8, [0, 1.1, 0], corte=(.2, 1), sem=lambda o: o.get("text") == "???")
    c.reusa("fim", c.fala[-1]["endMs"] + 1100, "c09:janet", 3.4, [0, 1.1, 0])
    c.tit(("longe", "Uma voz em português", "A 26 bilhões de km"), ("minutos", "Minutos para pensar"), ("lanca", "NASA, 1977"), ("vao", "Nunca mais voltam"), ("disco", "O recado da Terra", "Disco de ouro"), ("janet", "Janet, 23 anos", "A dona da voz"), ("rio", "Criada no Rio"), ("onu", "Só um oizinho", "Pedido aos diplomatas"), ("discurso", "Difícil resumir", "Os diplomatas"), ("papel", "Vale fora da Terra", "A autorização"), ("grava", "5 palavras"), ("onda", "Paz e felicidade a todos"), ("capa", "2 segundos de voz"), ("anos", "49 anos de viagem"), ("voy", "O mais longe que existe", "Feito por gente"), ("et", "E se o ET não gostar?"))
    a = c.sc[-1]["startMs"]; c.tx.append(topo(a + 80, c.t("gostar") - 200, "Medo de nós", size=58)); c.fecho(c.t("gostar") - 80)
    c.sons(("impacto", "longe"), ("clique", "minutos", 300), ("motor", "lanca"), ("passagem", "vao"), ("toque", "disco"), ("toque", "janet"), ("passagem", "rio"), ("clique", "discurso", 300), ("clique", "discurso", 1200), ("carimbo", "papel", 500), ("subida", "grava"), ("impacto", "anos", 500), ("passagem", "voy"), ("impacto", "et"), ("impacto", "fim"))
    c.salva()


def apaixonada():
    c = Short(L + "-apaixonada", "O cérebro apaixonado que foi para o espaço", "cronologico", badge="CIENCIA", emphasis=[("apaixonada", "accent"), ("cérebro", "accent"), ("noivos", "primary"), ("apaixonar", "accent"), ("galáxia", "primary"), ("bilhão", "accent")], bgm="bgm_quirky", longo=L); e = c.e
    c.reusa("lab", e("Está"), "c05:lab", 3.6, [.15, 1.1, 0])
    c.foto("disco", e("som", 350), "voyhq", (.2, .45, 1.05), (.12, .5, 1.3))
    c.reusa("neuro", e("Ann"), "c01:q_paixao")
    c.foto("ann", e("Primeiro"), "ann", (.45, .35, 1.05), (.45, .3, 1.35))
    c.reusa("data", e("Ela"), "c05:data")
    c.reusa("recado", e("Carl"), "c05:achou", 3.2, [.4, 1.0, 0])
    c.foto("sagan", e("hora", 350), "sagan", (.5, .1, 1.02), (.5, .1, 1.12))
    c.reusa("ligacao", e("Os"), "c05:ligacao", alt=2.7, desvio=(-3, -2))
    c.reusa("casar", e("dias", 350), "c05:casar", 4.6, [0, 1.0, 0])
    c.reusa("fios", e("Por"), "c05:lab", 2.3, [-.4, 1.2, 0], (.3, .05), corte=(.3, 1))
    c.reusa("hora", e("Aquilo"), "c05:hora")
    c.reusa("minuto", e("Sabe"), "c05:minuto")
    c.reusa("grupo", e("mandou", 300), "c05:grupo")
    c.foto("lanca", e("Eles"), "lanc2", (.5, .6, 1.05), (.5, .35, 1.25))
    c.foto("juntos", e("disco", 250), "sagan2", (.6, .4, 1.05), (.65, .4, 1.25))
    c.foto("ouro", e("bilhão", 300), "disco", (.5, .5, 1.25), (.5, .5, 1.0))
    c.foto("fim", c.fala[-1]["endMs"] + 2100, "inter2", (.4, .5, 1.05), (.45, .5, 1.35))
    c.tit(("lab", "O cérebro dela, no espaço"), ("disco", "Disco da Voyager"), ("neuro", "Nem música, nem palavra"), ("ann", "Ann Druyan", "Em foto de 2017"), ("data", "1º de junho de 1977"), ("recado", "Um recado para ele"), ("sagan", "Carl Sagan", "O chefe do projeto"), ("ligacao", "1 hora depois"), ("casar", "Noivos", "Sem nenhum beijo antes"), ("fios", "Fios na cabeça", "2 dias depois"), ("hora", "No que ela pensou"), ("minuto", "1 hora virou 1 minuto"), ("grupo", "Grupo errado"), ("lanca", "Mandou para a galáxia"), ("juntos", "Juntos até o fim"), ("ouro", "A paixão está aqui dentro"))
    c.tx.append(topo(c.sc[-1]["startMs"] + 80, c.fala[-1]["endMs"] + 300, "1 bilhão de anos", eyebrow="Feito para durar", size=56)); c.fecho(c.fala[-1]["endMs"] + 450)
    c.sons(("impacto", "lab"), ("passagem", "disco"), ("subida", "neuro"), ("clique", "data", 300), ("toque", "recado"), ("passagem", "ligacao"), ("impacto", "casar"), ("toque", "fios"), ("clique", "hora", 300), ("clique", "minuto", 300), ("clique", "grupo", 200), ("motor", "lanca"), ("toque", "ouro"), ("impacto", "fim"))
    c.salva()


for f in sys.argv[1:] or ["voz", "apaixonada"]: globals()[f]()
