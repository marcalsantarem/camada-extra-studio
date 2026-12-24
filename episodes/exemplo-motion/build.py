"""Exemplo vivo de Short montado só com a biblioteca de motion graphics, pelo storyboard (docs/motion-graphics.md).
Mesma história do MotionInvasores. Som: python3 scripts/audio_pipeline.py exemplo-motion --duracao 41"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from doc_kit import *

c = Short("exemplo-motion", "O defeito que virou regra dos games", arco="investigacao", bgm="bgm_quirky", volume=.1, legenda="falado",
          emphasis=[(w, "accent") for w in "videogames defeito Japão invasores máquina lento destruído rápido velocidade deixou difícil último febre dificuldade melhor".split()])
A = 130  # a cena entra um pouco antes da palavra
BICHO = ["GG......GG", ".GGGGGGGG.", ".GGWWWWGG.", ".GGWKKWGG.", ".GGWWWWGG.", "..GGGGGG..", "..GG..GG.."]
bando = lambda n, **k: P("Invasao", vivos=n if isinstance(n, dict) else caminho((0, n)), **k)

c.motion("gancho", c.t("Japão") - A, P("Falha", forca=valor((0, .3), (400, 0), (c.r("defeito") - 60, 0), (c.r("defeito"), .9), (c.r("defeito") + 800, 0)), children=grupo(bando(24, base=2.4, mostra=False))))
c.motion("japao", c.t("Tomohiro") - A, P("Mapa", tema="digital", inclina=44, camera=[dict(atMs=0, lon=120, lat=28, graus=70), dict(atMs=1300, lon=137, lat=35, graus=25)],
         territorios=[dict(paises=["Japan"], origem=[139.7, 35.7], emMs=500, durMs=900)], pinos=[dict(em=[139.7, 35.7], texto="JAPÃO", sub="1978", emMs=850)]), entra="blocos")
c.motion("cria", c.t("monta") - A - 100, P("Pixel", y=.54, mapa=BICHO, px=56), P("Brasas", cor="61,220,132"), entra="zoom")
c.motion("maquina", c.t("Só") - A, P("VistaExplodida", y=.54, tamanho=330, vao=125, abreMs=150, camadas=[dict(rotulo="Caixa", cor="#8A4B2A"), dict(rotulo="Memória", cor="#F59E0B"), dict(rotulo="Placa", cor="#15803D"), dict(rotulo="Tela", cor="#06B6D4")]), entra="chicote")
c.motion("fraco", c.t("Tela") - A, P("Placa", texto="CPU", cor="#EF4444"), entra="zoom")
c.motion("lento", c.t("Aí") - A, bando(36, base=.55), entra="blocos")
c.motion("rapido", c.t("Menos") - A, bando(caminho((0, 36), (c.r("destruído") - 700, 36), (c.r("rápido"), 5))))
c.motion("balanca", c.t("Era", 2) - A, P("Balanca", y=.57, largura=680, pesos=[dict(atMs=100, peso=-.7), dict(atMs=1300, peso=.9)], esquerda=grupo(P("Pixel", x=0, y=0, mapa=BICHO, px=9)), direita=grupo(P("Heroi", x=0, y=0, px=8))), entra="giro")
c.motion("escolha", c.t("quanto") - 2 * A, P("MenuJogo", opcoes=["CONSERTAR", "DEIXAR"], escolha=1, passoMs=c.r("deixou"), corpo=92), entra="falha")
c.motion("dificil", c.t("último") - 2 * A, P("Barras3D", y=.57, altura=420, dados=[dict(v=v, rotulo="", texto="★" * n) for n, v in enumerate((1, 2, 4, 7), 1)]), entra="cobre:quadrados")
c.motion("ultimo", c.t("jogo", 3) - 2 * A, bando(1), entra="zoom")
c.motion("febre", c.t("dificuldade") - 2 * A, P("Tubo", children=grupo(P("TituloRetro", texto="FEBRE", corpo=190))), entra="falha")
c.motion("hoje", c.t("Às") - A, P("FaseCorrida"), entra="blocos")
c.motion("fim", 41000, bando(24, base=2.4, mostra=False), P("Conquista", y=.56, ini=300, titulo="CONQUISTA", texto="Defeito virou ideia"), entra=dict(type="cobre:diagonal", colors=["#F59E0B", "#EF4444"]))
for s in c.sc[1:]: c.efeito("whoosh_fast", s["startMs"] - 170, .18)
c.efeito("record_scratch", c.t("defeito"), .3); c.efeito("ding_idea", c.t("deixou") + 300, .25); c.efeito("crowd_gasp", c.t("desespero"), .2)
c.salva()
