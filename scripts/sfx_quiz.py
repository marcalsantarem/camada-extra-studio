#!/usr/bin/env python3
"""Efeitos do quiz (docs/quiz.md), sintetizados aqui: obra própria, sem licença de terceiros.

Uso: python3 scripts/sfx_quiz.py   → assets/sfx/quiz_*.mp3 + registro em manifest.json e CREDITS.md
Todos no mesmo tom (dó), para o tique, o acerto e a vinheta combinarem entre si.
"""
import json
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

ROOT, SR = Path(__file__).resolve().parents[1], 44100
rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
nota = lambda n: 261.63 * 2 ** (n / 12)  # semitons a partir do dó central
filtra = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
pico = lambda x, p=0.8: x / np.abs(x).max() * p


def poe(base, x, em):
    i = int(em * SR)
    x = x[: max(0, len(base) - i)]
    base[i : i + len(x)] += x
    return base


def sino(f, d=1.2, cai=4.0):
    t = T(d)
    return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * cai * k) for m, a, k in [(1, 1, 1), (2.0, 0.45, 1.6), (3.01, 0.22, 2.4), (5.4, 0.1, 5)])


def madeira(f, d=0.12):
    t = T(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 60) + 0.5 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 110) + 0.12 * rng.standard_normal(len(t)) * np.exp(-t * 400)


def baque(f=52, d=0.5, cai=9):
    t = T(d)
    return np.sin(2 * np.pi * (f * t + 1.6 * (1 - np.exp(-t * 30)))) * np.exp(-t * cai)


def sala(x, d=0.9, w=0.2):
    ir = filtra(rng.standard_normal(int(d * SR)), 300, 5000) * np.exp(-T(d) * 6)
    y = np.concatenate([x, np.zeros(len(ir))])
    return y + w * fftconvolve(y, ir / np.sqrt((ir**2).sum()))[: len(y)]


def vinheta():  # quatro chapas caindo (as letras de QUIZ) e o acorde
    x = np.zeros(int(1.7 * SR))
    for i, n in enumerate([0, 4, 7, 12]):
        em = 0.06 + i * 0.11
        poe(x, 0.7 * baque(60 + i * 9, 0.3, 14), em)
        poe(x, 0.55 * madeira(nota(n) * 2, 0.15), em)
        poe(x, 0.3 * sino(nota(n), 0.7, 7), em)
    for n in (0, 4, 7, 12, 16):
        poe(x, 0.24 * sino(nota(n), 1.1, 4), 0.56)
    return sala(poe(x, 0.8 * baque(48, 0.8, 6), 0.56))


def suspense():  # rufo que cresce; corta seco na revelação
    d = 1.4
    x = np.zeros(int(d * SR))
    em = 0.0
    while em < d - 0.05:
        g = 0.15 + 0.85 * (em / d) ** 1.6
        poe(x, g * (0.5 * filtra(rng.standard_normal(int(0.09 * SR)), 180, 2600) * np.exp(-T(0.09) * 45) + 0.5 * baque(95, 0.09, 30)), em)
        em += 0.052 - 0.016 * em / d
    t = T(d)
    x += 0.10 * np.sin(2 * np.pi * (110 * t + 60 * t**2)) * (t / d) ** 2
    x[-int(0.03 * SR) :] *= np.linspace(1, 0, int(0.03 * SR))
    return x


def certo():
    x = np.zeros(int(1.6 * SR))
    for i, n in enumerate([7, 12, 16, 19]):
        poe(x, 0.6 * sino(nota(n), 1.2, 3.6), i * 0.075)
    poe(x, 0.7 * baque(50, 0.7, 6), 0)
    return sala(poe(x, 0.35 * sino(nota(24), 1.1, 3), 0.3), 1.2, 0.25)


def errado():
    x = np.zeros(int(0.7 * SR))
    for em, n in ((0, -8), (0.17, -13)):
        t = T(0.4)
        poe(x, sum(np.sin(2 * np.pi * nota(n) * m * t) / m for m in (1, 2, 3, 4, 5)) * np.exp(-t * 8), em)
    return sosfilt(butter(2, 1400, "low", fs=SR, output="sos"), x)


def tempo():  # gongo curto: acabou
    x = np.zeros(int(1.3 * SR))
    for n, a in ((-12, 0.8), (-5, 0.5), (1, 0.25)):
        poe(x, a * sino(nota(n), 1.3, 3.2), 0)
    return sala(poe(x, baque(46, 0.8, 5), 0), 1.0, 0.25)


SONS = {
    "quiz_vinheta": ("Vinheta de abertura do quiz", vinheta, 0.8),
    "quiz_tique": ("Tique do timer", lambda: madeira(nota(24)), 0.6),
    "quiz_taque": ("Taque do timer (segundo par)", lambda: madeira(nota(19)), 0.6),
    "quiz_tique_final": ("Tique dos 3 segundos finais, com batida de coração", lambda: poe(poe(poe(np.zeros(int(0.55 * SR)), 0.8 * madeira(nota(24)), 0), 0.9 * baque(50, 0.3, 14), 0), 0.55 * baque(46, 0.3, 15), 0.17), 0.8),
    "quiz_tempo": ("Fim do tempo", tempo, 0.8),
    "quiz_suspense": ("Rufo antes da resposta", suspense, 0.75),
    "quiz_certo": ("Resposta certa", certo, 0.8),
    "quiz_errado": ("Resposta errada", errado, 0.7),
}


def main():
    pasta = ROOT / "assets/sfx"
    man = json.loads((pasta / "manifest.json").read_text())
    cred = (pasta / "CREDITS.md").read_text().rstrip("\n").split("\n")
    for id_, (nome, faz, p) in SONS.items():
        x = pico(faz(), p)
        with tempfile.NamedTemporaryFile(suffix=".wav") as w:
            with wave.open(w.name, "wb") as f:
                f.setparams((1, 2, SR, 0, "NONE", ""))
                f.writeframes((x * 32767).astype("<i2").tobytes())
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", w.name, "-b:a", "160k", str(pasta / f"{id_}.mp3")], check=True, stdin=subprocess.DEVNULL)
        man["items"][id_] = dict(source="proprio", source_id="scripts/sfx_quiz.py", title=nome, author="Camada Extra", license="Obra própria", license_url="", source_url="", query="", id=id_, kind="sfx", path=f"assets/sfx/{id_}.mp3", duration=round(len(x) / SR, 3), status="real")
        if not any(f"`{id_}`" in l for l in cred):
            cred.append(f"| `{id_}` | real | proprio | {nome} | Camada Extra | Obra própria | scripts/sfx_quiz.py |")
        print(f"✔ {id_}  {len(x) / SR:.2f}s")
    (pasta / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2))
    (pasta / "CREDITS.md").write_text("\n".join(cred) + "\n")


if __name__ == "__main__":
    main()
