"""Exemplo vivo do Short de quiz (docs/quiz.md): vinheta, pergunta com timer, resposta e resultado por letra.
Voz: EDGE_TTS_RATE=+18% python3 scripts/audio_pipeline.py exemplo-quiz"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *

c = Short("exemplo-quiz", "Qual IA fez esse vídeo?", arco=None, badge="QUIZ", legenda="nenhuma")
revela = c.t("B", 2)

c.vinheta("vinheta", c.t("Qual") - 200, "6 segundos. Vale?")
c.quiz("pergunta", revela + 1500, "Qual IA fez esse vídeo?", ["Nenhuma", "Claude Code", "Outra qualquer", "Foi Deus"], certa=1,
       em=[c.t("A") - 120, c.t("B") - 120, c.t("C") - 120, c.t("D") - 120], tempo=c.t("Tempo"), revela=revela, segundos=6, destaque=["IA"], nivel="FÁCIL")
c.motion("resposta", c.t("sua") - 250, P("FundoQuiz", ambar=True), P("QuizResposta", letra="B", texto="Claude Code", nota="Cenário, relógio e animação: tudo escrito em código.", notaMs=c.r("Cenário")),
         P("QuizTorcida", .5, .79, altura=330, poses=[dict(atMs=0, pose="pulando"), dict(atMs=1500, pose="apontando")]), P("QuizConfete", y=.3), entra="chicote")
fala = c.r("letra")
c.motion("perfil", c.t("Comenta") - 200, P("FundoQuiz"), P("QuizPerfil", .48, .46, certa=1, em=[fala + 300 + i * 420 for i in range(4)], perfis=[
    dict(titulo="Desconfiado", texto="Não acredita nem no timer"), dict(titulo="Olho treinado", texto="Acertou. Pode se gabar"),
    dict(titulo="No chute", texto="Quase. Só que não"), dict(titulo="Pulou etapas", texto="Foi direto na chefia")]), entra="cobre:diagonal")
a = c.ini()
c.motion("comenta", c.fim(700), P("FundoQuiz"), P("QuizChamada", .48, .29), P("QuizTorcida", .48, .59, altura=440, poses=[dict(atMs=0, pose="apontando"), dict(atMs=c.r("errou"), pose="em_panico"), dict(atMs=c.r("finge"), pose="parado")]), entra="chicote")

perfil = next(x for x in c.sc if x["id"] == "perfil")["startMs"]
c.tx = [topo(perfil + 350, a - 150, "Sua letra diz que você é…", size=44)]
for i in range(4): c.efeito("pop_in", perfil + fala + 300 + i * 420, .25)
for x in c.sc[2:]: c.efeito("whoosh_fast", x["startMs"] - 170, .18)
# música leve na pergunta, tensão no timer, silêncio na revelação
c.trilha_partes((0, "bgm_quirky", .12), (c.t("Valendo"), "bgm_mystery", .2, 0, 500), (revela - 1400, "silencio"), (revela + 900, "bgm_quirky", .14, 8, 500))
c.salva()
