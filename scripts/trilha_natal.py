#!/usr/bin/env python3
"""
Gera assets/bgm/bgm_natal.mp3: caixinha de música com melodias natalinas em DOMÍNIO PÚBLICO
(Jingle Bells, 1857; Noite Feliz, 1818; Deck the Halls, séc. XVI/1862; We Wish You a Merry Christmas,
tradicional), tocadas por síntese própria — sem gravação de terceiros. Trilha leve para vídeos de Natal.

  python3 scripts/trilha_natal.py
"""
import subprocess, tempfile, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 44100
N = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
AC = {"C": (0, 4, 7), "F": (5, 9, 12), "G": (7, 11, 14), "D": (2, 6, 9), "Am": (9, 12, 16), "E": (4, 8, 11), "Dm": (2, 5, 9)}

def midi(n):  # "G4", "F#4"
    s = 1 if "#" in n else 0
    return 12 * (int(n[-1]) + 1) + N[n[0]] + s

def mel(t):  # "G4:1.5 F4:.5 …"
    return [(midi(a.split(":")[0]), float(a.split(":")[1])) for a in t.split()]

DECK_A = "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 D4:.5 E4:.5 F4:.5 D4:.5 E4:1.5 D4:.5 C4:1 B3:1 C4:2 "
DECK = DECK_A * 2 + "D4:1.5 E4:.5 F4:1 D4:1 E4:1.5 F4:.5 G4:1 D4:1 E4:.5 F#4:.5 G4:1 A4:.5 B4:.5 C5:1 B4:1 A4:1 G4:2 " \
    "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 A4:.5 A4:.5 A4:.5 A4:.5 G4:1.5 F4:.5 E4:1 D4:1 C4:2"
NOITE = "G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 " \
    "A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3 C5:1 G4:1 E4:1 G4:1.5 F4:.5 D4:1 C4:6"
WISH_A = "C5:1 C5:.5 D5:.5 C5:.5 B4:.5 A4:1 A4:1 A4:1 D5:1 D5:.5 E5:.5 D5:.5 C5:.5 B4:1 G4:1 G4:1 E5:1 E5:.5 F5:.5 E5:.5 D5:.5 C5:1 A4:1 G4:.5 G4:.5 A4:1 D5:1 B4:1 C5:2 G4:1 "
JB_A = "E4:1 E4:1 E4:2 E4:1 E4:1 E4:2 E4:1 G4:1 C4:1.5 D4:.5 E4:4 F4:1 F4:1 F4:1.5 F4:.5 F4:1 E4:1 E4:1 E4:.5 E4:.5 "
JINGLE = JB_A + "E4:1 D4:1 D4:1 E4:1 D4:2 G4:2 " + JB_A + "G4:1 G4:1 F4:1 D4:1 C4:4"
# (melodia, compasso, acordes por compasso, bpm)
MUSICAS = [
    (mel(DECK), 4, "C C G C C C G C G C G G C C F C".split(), 104),
    (mel(NOITE), 3, "C C C C G G C C F F C C F F C C G G C C C G C C".split(), 88),
    (mel(WISH_A * 2), 3, "C F D G E Am Dm C".split() * 2, 116),
    (mel(JINGLE), 4, "C C C C F C D G C C C C F C G C".split(), 104),
]

def sino(f, d, v):
    t = np.arange(int(SR * d)) / SR
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 2.2), (2, .28, 3.4), (3.01, .16, 6), (5.4, .06, 11)))
    return v * s * np.minimum(1, t / .003)

def corda(f, d, v):  # almofada macia
    t = np.arange(int(SR * d)) / SR
    s = sum(np.sin(2 * np.pi * f * x * t + p) / k for x, p, k in ((1, 0, 1), (1.003, 1, 1), (2, .5, 4)))
    env = np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6)
    return v * s * np.clip(env, 0, 1)

def main():
    total = sum(sum(b for _, b in m) * 60 / bpm + 1.2 for m, _, _, bpm in MUSICAS) + 4
    mix = np.zeros((int(SR * total), 2)); T = 0.2
    def põe(s, t0, pan):
        i = int(t0 * SR); s = s[: len(mix) - i]
        mix[i:i + len(s), 0] += s * (1 - pan); mix[i:i + len(s), 1] += s * pan
    for notas, comp, acordes, bpm in MUSICAS:
        beat = 60 / bpm; assert abs(sum(b for _, b in notas) - comp * len(acordes)) < 1e-6, (sum(b for _, b in notas), comp * len(acordes))
        t = T
        for m, b in notas:
            põe(sino(440 * 2 ** ((m + 12 - 69) / 12), 2.6, .20), t, .5 + (m - 68) * .012); t += b * beat
        for i, a in enumerate(acordes):
            t0 = T + i * comp * beat
            for k in AC[a]: põe(corda(440 * 2 ** ((48 + k - 69) / 12), comp * beat + .5, .035), t0, .35 + .1 * (k % 4))
            for j in range(comp):  # arpejo suave por baixo
                põe(sino(440 * 2 ** ((60 + AC[a][(0, 1, 2, 1)[j]] - 69) / 12), 1.4, .055), t0 + j * beat, .3 if j % 2 else .7)
        T += sum(b for _, b in notas) * beat + 1.2
    # sala: ecos curtos
    for d, g in ((.031, .22), (.053, .18), (.089, .14), (.137, .10), (.211, .07)):
        k = int(d * SR); mix[k:] += g * mix[:-k][:, ::-1]
    mix *= .8 / np.abs(mix).max()
    with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
        with wave.open(tmp.name, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
        out = ROOT / "assets/bgm/bgm_natal.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp.name, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "160k", str(out)], check=True)
    print(f"✔ {out.relative_to(ROOT)}  {total:.0f}s")

if __name__ == "__main__":
    main()
