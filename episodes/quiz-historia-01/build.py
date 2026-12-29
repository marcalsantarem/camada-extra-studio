"""Quiz de história nº 1: 4 perguntas, alternando múltipla escolha e verdadeiro ou falso (docs/quiz.md).
Voz: EDGE_TTS_RATE=+18% python3 scripts/audio_pipeline.py quiz-historia-01"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *

c = Short("quiz-historia-01", "Quiz de história: quantas você acerta?", arco=None, badge="QUIZ", legenda="nenhuma")
TOTAL, SUSP, VF = 4, 1200, ("VERDADEIRO", "FALSO")
rodadas, corta = [], []  # (revelação, segundos) de cada pergunta; fim de cada cena de resposta

def resposta(i, fim, letra, texto, nota, notaMs, foto, pose="pulando"):
    c.motion(i, fim, P("FundoQuiz", ambar=True), P("QuizResposta", letra=letra, texto=texto, nota=nota, notaMs=notaMs, foto=foto), entra="chicote")
    corta.append(c.sc[-1]["startMs"])

c.vinheta("vinheta", c.t("Austrália") - 300, "4 perguntas de história")

r = c.t("Emu", 2); rodadas.append((r, 5))
c.quiz("q1", r + 1350, "A Austrália já mandou soldados com metralhadora contra qual bicho?", ["Canguru", "Coelho", "Emu", "Crocodilo"], certa=2,
       em=[c.t(x) - 120 for x in ("Canguru", "coelho", "emu", "crocodilo")], tempo=r - SUSP, revela=r, segundos=5, suspense=SUSP, destaque=["bicho"], nivel="FÁCIL", atual=1, total=TOTAL)
resposta("r1", c.t("Verdadeiro") - 200, "C", "Emu", "Milhares invadiram as plantações em 1932. Quem recuou foi o exército!", 300, c.figura("emu", .5, .3))

r = c.t("Falso", 2); rodadas.append((r, 4))
c.quiz_vf("q2", r + 1350, "Os vikings usavam capacete com chifres", False, r - SUSP, r, suspense=SUSP, destaque=["chifres"], rotulos=VF, nivel="FÁCIL", atual=2, total=TOTAL, pergunta_em=c.t("vikings") - 350)
resposta("r2", c.t("Quanto") - 200, "×", "Falso", "Nunca acharam um com chifres. A moda pegou com uma ópera, em 1876.", 300, c.figura("viking", .5, .5))

r = c.t("38 minutos", 2); rodadas.append((r, 5))
c.quiz("q3", r + 1500, "Quanto durou a guerra mais curta da história?", ["5 horas", "38 minutos", "2 dias", "1 semana"], certa=1,
       em=[c.t(x) - 120 for x in ("5 horas", "38 minutos", "2 dias", "1 semana")], tempo=r - SUSP, revela=r, segundos=5, suspense=SUSP, destaque=["curta"], nivel="MÉDIO", atual=3, total=TOTAL)
resposta("r3", c.t("Última") - 200, "B", "38 minutos", "Reino Unido contra Zanzibar, em 1896. Há quem conte 45 minutos.", 300, c.figura("zanzibar", .45, .5))

r = c.t("Verdadeiro", 3); rodadas.append((r, 4))
c.quiz_vf("q4", r + 1350, "Cleópatra viveu mais perto da chegada à Lua do que da construção da Grande Pirâmide", True, r - SUSP, r, suspense=SUSP, destaque=["Lua", "Pirâmide"], rotulos=VF, nivel="DIFÍCIL", atual=4, total=TOTAL, pergunta_em=c.t("Cleópatra") - 200)
fim = [x["startMs"] for x in c.fala if x["text"].strip() == "E"][-1]
resposta("r4", fim - 200, "✓", "Verdadeiro", "Ela nasceu quase 2.500 anos depois da pirâmide e uns 2.000 antes da Lua.", 300, c.figura("cleopatra", .5, .35))

a = c.ini()
c.motion("placar", c.t("Comenta") - 200, P("FundoQuiz"), P("QuizPlacar", .48, .47, total=TOTAL, em=[700, 1050, 1400, 1750], faixas=[
    dict(de=0, ate=1, titulo="Dormiu na aula"), dict(de=2, ate=2, titulo="Passou raspando"), dict(de=3, ate=3, titulo="Quase historiador"), dict(de=4, ate=4, titulo="Gabaritou!")]), entra="cobre:diagonal")
b = c.ini()
c.motion("comenta", c.fim(700), P("FundoQuiz"), P("QuizChamada", .48, .335, texto="COMENTA QUANTAS!", letras="01234", passoMs=300),
         P("QuizTorcida", .48, .62, altura=440, poses=[dict(atMs=0, pose="apontando"), dict(atMs=c.r("segue"), pose="pulando")]), entra="chicote")
c.tx = [topo(c.t("segue") - 150, c.sc[-1]["endMs"], "Segue para mais quiz!", size=50)]

for i in range(4): c.efeito("pop_in", a + 700 + i * 350, .25)
for x in [*corta, b]: c.efeito("whoosh_fast", x - 170, .18)
# por pergunta: música leve na leitura, tensão no timer, silêncio no suspense
partes = [(0, "bgm_quirky", .2)]
for n, (r, seg) in enumerate(rodadas):
    partes += [(r - SUSP - seg * 1000, "bgm_mystery", 1, 0, 400), (r - SUSP, "silencio"), (r + 900, "bgm_quirky", .22, 8 + n * 14, 400)]
c.trilha_partes(*partes)
c.salva()
