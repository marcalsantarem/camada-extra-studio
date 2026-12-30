#!/usr/bin/env python3
"""CAMADA QUIZ: monta um Short de 4 perguntas a partir de episodes/<slug>/quiz.json (docs/quiz.md, "Quiz de várias perguntas").

  python3 scripts/quiz_serie.py <slug> --texto     escreve narration.txt, thumbnail.json e comentario.txt
  EDGE_TTS_RATE=+18% python3 scripts/audio_pipeline.py <slug>
  python3 scripts/quiz_serie.py <slug>             monta o storyboard.json

quiz.json: numero (opcional; se omitido, não mostra #n), tema ("o espaço"), abre (opcional: tema mais curto na vinheta), titulo, comentario, placar (4 títulos, de "0–1" a "4") e perguntas, cada uma com:
  pergunta (na tela), fala (opcional, se for lida diferente), nivel, destaque[], explica (falado), nota (na tela), foto (nome no broll), foco [x, y]
  múltipla escolha: opcoes[4] e certa (0 = A); figura = imagem mostrada na pergunta; figuras[4] = as opções viram imagens numa grade · verdadeiro ou falso: verdade (true/false)
  quem sou eu?: pistas[3] (da mais difícil à mais fácil) e resposta; não tem pergunta, fala nem destaque
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doc_kit import P, ROOT, Short, topo  # noqa: E402

SUSP, SEG_MC, SEG_VF, VF = 1200, 5, 4, ("VERDADEIRO", "FALSO")
FINAL = ["E aí, quantas você acertou?", "Comenta aqui embaixo,", "e segue para mais vídeos como esse!"]


def trechos(q: dict) -> list[tuple[str, str, float]]:
    """a narração em trechos: (chave, texto, pausa depois em s)"""
    t = [("abre", f"Quatro perguntas sobre {q['tema']}!", .15)]
    for i, p in enumerate(q["perguntas"]):
        fala = p.get("fala", p.get("pergunta"))
        if "pistas" in p:
            t.append((f"p{i}", "Quem sou eu?", .3))
            for j, x in enumerate(p["pistas"]): t.append((f"p{i}o{j}", x + ".", .3 if j < 2 else SEG_VF + SUSP / 1000 + .15))
            t.append((f"p{i}r", p["resposta"] + "!", .3))
        elif "opcoes" in p:
            t.append((f"p{i}", fala, .3 if "figuras" not in p else 1.6 + SEG_MC + SUSP / 1000 + .15))
            for j, o in enumerate(p["opcoes"] if "figuras" not in p else []):
                t.append((f"p{i}o{j}", ("ou " if j == 3 else "") + o + ("?" if j == 3 else ";"), .25 if j < 3 else SEG_MC + SUSP / 1000 + .15))
            t.append((f"p{i}r", ("Letra " if "figuras" in p else "") + p["opcoes"][p["certa"]] + "!", .3))
        else:
            t += [(f"p{i}v", ("Última! " if i == len(q["perguntas"]) - 1 else "") + "Verdadeiro ou falso:", .25), (f"p{i}", fala + "?", SEG_VF + SUSP / 1000 + .15),
                  (f"p{i}r", "Verdadeiro!" if p["verdade"] else "Falso!", .3)]
        t.append((f"p{i}e", p["explica"], .45))
    return t + [("fim", FINAL[0], 1.5), ("comenta", FINAL[1], .2), ("segue", FINAL[2], 0)]


def foco(slug: str, nome: str) -> list[float]:
    """foto em pé (retrato): mira no alto, para não cortar a cabeça"""
    from PIL import Image
    w, h = Image.open(ROOT / "episodes" / slug / "broll" / f"{nome}.jpg").size
    return [.5, .05 if h > w * 1.12 else .5]


def texto(slug: str, q: dict) -> None:
    ep = ROOT / "episodes" / slug
    (ep / "narration.txt").write_text("\n".join(f"{x} [pausa {round(s, 2)}]" if s else x for _, x, s in trechos(q)) + "\n")
    (ep / "comentario.txt").write_text(q["comentario"] + "\n")
    thumb = dict(
        slug=slug, serie="quiz",
        **({"numero": q["numero"]} if q.get("numero") is not None else {}),
        frase=q.get("frase", "Você consegue acertar todas?"), subject="Quiz", videoTitle=q["titulo"],
        promise="Quatro perguntas com timer, e a resposta com imagem real.", chosen="logo",
        variants=[dict(id="logo", estilo="logo", note="gatilho: desafio; arquétipo: capa de série (o logo se abre e guarda a pergunta)")],
    )
    (ep / "thumbnail.json").write_text(json.dumps(thumb, ensure_ascii=False, indent=2) + "\n")
    print(f"✔ textos de {slug}")


def monta(slug: str, q: dict) -> None:
    c = Short(slug, q["titulo"], arco=None, badge="QUIZ", legenda="nenhuma")
    # instante de cada trecho: a legenda pode juntar palavras ("38 minutos"), então conta palavra por palavra
    dito, conta = [], 0
    for x in c.fala:
        dito.append((conta, x["startMs"])); conta += len(x["text"].split())
    em, n = {}, 0
    for k, x, _ in trechos(q):
        achado = [ms for i, ms in dito if i == n]
        if not achado: raise SystemExit(f"{slug}: a narração não bate com o quiz.json em \"{x}\"; rode --texto e o audio_pipeline.py de novo")
        em[k] = achado[0]; n += len(x.split())
    if n != conta: raise SystemExit(f"{slug}: narração com {conta} palavras, quiz.json com {n}")

    ps, total, cortes, trilha = q["perguntas"], len(q["perguntas"]), [], [(0, "bgm_quirky", .2)]
    sub = f"#{q['numero']}: {q.get('abre', q['tema'])}" if q.get("numero") is not None else q.get("abre", q["tema"])
    c.motion("vinheta", em["p0"] - 130, P("FundoQuiz"), P("QuizAbertura", chamada="CAMADA", sub=sub))
    c.efeito("quiz_vinheta", 0, .5)
    for i, p in enumerate(ps):
        r, comum = em[f"p{i}r"], dict(suspense=SUSP, destaque=p.get("destaque", []), nivel=p["nivel"], atual=i + 1, total=total)
        prox = f"p{i + 1}" if i + 1 < total and "verdade" not in ps[i + 1] else f"p{i + 1}v" if i + 1 < total else "fim"
        # a resposta com foto fica ao menos 2,3 s na tela, para dar tempo de ler
        corte = max(r + 950, min(r + (1450 if "opcoes" in p else 1350), em[prox] - 2500))
        if "pistas" in p:
            seg, letra, certa = SEG_VF, "✓", p["resposta"]; comum.pop("destaque")
            c.quiz_pistas(f"q{i + 1}", corte, p["pistas"], certa, [em[f"p{i}o{j}"] - 120 for j in range(3)], r - SUSP, r, segundos=seg, **comum)
        elif "opcoes" in p:
            seg, letra, certa = SEG_MC, "ABCD"[p["certa"]], p.get("resposta", p["opcoes"][p["certa"]])
            if "figura" in p: comum["figura"] = c.figura(p["figura"])
            ops = [dict(texto=o, figura=c.figura(f)) for o, f in zip(p.get("nomes", [""] * 4), p["figuras"])] if "figuras" in p else p["opcoes"]
            if "figuras" in p: comum.update(formato="grade", torcida=None)
            surge = [r - SUSP - SEG_MC * 1000 - 1500 + j * 300 for j in range(4)] if "figuras" in p else [em[f"p{i}o{j}"] - 120 for j in range(4)]
            c.quiz(f"q{i + 1}", corte, p["pergunta"], ops, p["certa"], surge, r - SUSP, r, segundos=seg, **comum)
        else:
            seg, letra, certa = SEG_VF, "✓" if p["verdade"] else "×", "Verdadeiro" if p["verdade"] else "Falso"
            c.quiz_vf(f"q{i + 1}", corte, p["pergunta"], p["verdade"], r - SUSP, r, segundos=seg, rotulos=VF, pergunta_em=em[f"p{i}"] - 200, **comum)
        cortes.append(c.ini())
        c.motion(f"r{i + 1}", em[prox] - 200, P("FundoQuiz", ambar=True), P("QuizResposta", letra=letra, texto=certa, nota=p["nota"], notaMs=300, foto=c.figura(p["foto"], *p.get("foco", foco(slug, p["foto"])))), entra="chicote")
        trilha += [(r - SUSP - seg * 1000, "bgm_mystery", 1, 0, 400), (r - SUSP, "silencio"), (r + 900, "bgm_quirky", .22, 8 + i * 14, 400)]
    a = c.ini()
    faixas = [dict(de=d, ate=t, titulo=x) for (d, t), x in zip([(0, 1), (2, 2), (3, 3), (4, 4)], q["placar"])]
    c.motion("placar", em["comenta"] - 200, P("FundoQuiz"), P("QuizPlacar", .48, .47, total=total, em=[700, 1050, 1400, 1750], faixas=faixas), entra="cobre:diagonal")
    b = c.ini()
    c.motion("comenta", c.fim(700), P("FundoQuiz"), P("QuizChamada", .48, .335, texto="COMENTA QUANTAS!", letras="01234", passoMs=300),
             P("QuizTorcida", .48, .62, altura=440, poses=[dict(atMs=0, pose="apontando"), dict(atMs=em["segue"] - b, pose="pulando")]), entra="chicote")
    c.tx = [topo(em["segue"] - 150, c.ini(), "Segue para mais quiz!", size=50)]
    for i in range(4): c.efeito("pop_in", a + 700 + i * 350, .25)
    for x in [*cortes, b]: c.efeito("whoosh_fast", x - 170, .18)
    c.trilha_partes(*trilha)
    c.salva()


if __name__ == "__main__":
    slug = sys.argv[1]
    dados = json.loads((ROOT / "episodes" / slug / "quiz.json").read_text())
    (texto if "--texto" in sys.argv else monta)(slug, dados)
