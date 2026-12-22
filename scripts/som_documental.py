#!/usr/bin/env python3
"""Ambiente sonoro do formato documental (vídeo longo): um grave contínuo + os sons do storyboard, custo zero.

Uso: python3 scripts/som_documental.py <slug>-cNN
Lê  : episodes/<slug>-cNN/storyboard.json ("sounds") e a narração
Grava: episodes/<slug>-cNN/audio/ambiente.wav  (aponte em "audio.ambience"; o render.ts regera quando o storyboard muda)

Os sons são sintetizados aqui (numpy/scipy), sem arquivo de terceiros, e já saem abaixados sob a voz.
  impacto  grave curto: revelação, virada            toque     sino suave: pergunta/camada que acende
  passagem sopro na troca de cena importante         subida    tensão que cresce até o instante seguinte
  vento / motor  ambiente (use durationMs)           clique / carimbo  sons curtos de objeto (assets/sfx)
A trilha musical não entra aqui: é a do longo.json, contínua, na junção dos capítulos.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
rng = np.random.default_rng(7)  # fixo: o mesmo storyboard gera sempre o mesmo som


def carregar(p: Path) -> np.ndarray:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)


def banda(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x, axis=0)


def grave(x, hi):
    return sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x, axis=0)


def ruido(d):
    return rng.standard_normal((max(1, int(d * SR)), 2))


def tempo(d):
    return np.arange(int(d * SR)) / SR


def pico(x, p):
    return x / max(1e-9, np.abs(x).max()) * p


def borda(x, a, b):
    e = np.ones(len(x))
    a, b = min(int(a * SR), len(x) // 2), min(int(b * SR), len(x) // 2)
    e[:a] = np.linspace(0, 1, a) ** 1.5
    e[len(x) - b:] = np.linspace(1, 0, b) ** 1.5
    return x * e[:, None]


def continuo(d, f=49.0):
    t = tempo(d)
    x = sum(a * np.sin(2 * np.pi * f * m * t + q) * (1 + 0.35 * np.sin(2 * np.pi * r * t + q)) for m, a, q, r in [(1, 1, 0, 0.07), (1.5, 0.45, 1, 0.11), (2.004, 0.4, 2, 0.05), (3.01, 0.12, 3, 0.13)])
    return pico(np.stack([x, np.roll(x, 400)], 1) + grave(ruido(d)[: len(t)], 180) * 1.5, 0.10)


_ir = ruido(2.2) * np.exp(-tempo(2.2) * 3)[:, None]
_ir = grave(_ir, 4500)
_ir /= np.sqrt((_ir**2).sum(0))


def sala(x, w=0.35):
    """reverberação: o som parece vir de um lugar grande"""
    cauda = np.zeros((len(_ir), 2))
    seco = np.vstack([x, cauda])
    return seco + w * np.stack([fftconvolve(seco[:, c], _ir[:, c])[: len(seco)] for c in (0, 1)], 1)


def som(tipo: str, d: float | None) -> np.ndarray:
    if tipo == "impacto":
        t = tempo(2.6)
        x = np.sin(2 * np.pi * (34 * t + 26 * (1 - np.exp(-t * 7)) / 7 * 1.6)) * np.exp(-t * 1.9)
        return sala(pico(np.stack([x, x], 1) + grave(ruido(2.6), 220) * (np.exp(-t * 7) * 1.2)[:, None], 0.4))
    if tipo == "toque":
        t = tempo(1.8)
        x = (np.sin(2 * np.pi * 587 * t) + 0.5 * np.sin(2 * np.pi * 880 * t) + 0.25 * np.sin(2 * np.pi * 1174 * t)) * np.exp(-t * 3.4)
        return sala(pico(np.stack([x, x], 1), 0.16))
    if tipo == "passagem":
        x = banda(ruido(d or 1.1), 250, 2200)
        return pico(x * (np.sin(np.linspace(0, np.pi, len(x))) ** 2.5)[:, None], 0.13)
    if tipo == "subida":
        x = banda(ruido(d or 1.4), 500, 5000)
        return pico(x * (np.linspace(0, 1, len(x)) ** 3)[:, None], 0.14)
    if tipo == "vento":
        d = d or 4
        x = banda(ruido(d), 180, 900)
        return borda(pico(x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * np.arange(len(x)) / SR))[:, None], 0.08), 0.8, 1)
    if tipo == "motor":
        d = d or 4
        t = tempo(d)
        n = ruido(d)[: len(t)]
        x = grave(n, 320) * 2 + banda(n, 900, 2200) * 0.25 + (np.sin(2 * np.pi * 88 * t) * 0.10 + np.sin(2 * np.pi * 91 * t) * 0.10)[:, None]
        return borda(pico(x, 0.09), 0.6, 0.9)
    if tipo == "clique":
        return pico(carregar(ROOT / "assets/sfx/camera_click.mp3"), 0.12)
    if tipo == "carimbo":
        return sala(pico(carregar(ROOT / "assets/sfx/stamp_hit.mp3"), 0.35))
    raise SystemExit(f"som desconhecido: {tipo}")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    ep = ROOT / "episodes" / sys.argv[1]
    sb = json.loads((ep / "storyboard.json").read_text(encoding="utf-8"))
    dur = sb["durationMs"] / 1000
    n = int(dur * SR)
    mix = borda(continuo(dur)[:n], 1, 2)
    if len(mix) < n:
        mix = np.vstack([mix, np.zeros((n - len(mix), 2))])
    for s in sb.get("sounds", []):
        x = som(s["id"], s["durationMs"] / 1000 if s.get("durationMs") else None) * s.get("volume", 1)
        i = int(s["atMs"] / 1000 * SR)
        k = min(len(x), n - i)
        if k > 0:
            mix[i : i + k] += x[:k]
    # abaixa sob a voz: segue a envoltória da narração
    voz = np.zeros((n, 2))
    v = carregar(ROOT / sb["audio"]["narration"])
    a0 = int(sb["audio"].get("delayMs", 0) / 1000 * SR)
    v = v[: max(0, n - a0)]
    voz[a0 : a0 + len(v)] = v
    env = np.sqrt(np.maximum(grave(np.square(voz).mean(1, keepdims=True), 4), 1e-9))
    mix *= 0.68 * (0.55 + 0.45 / (1 + env / 0.03 * 0.9))
    dif = 20 * np.log10(np.sqrt((voz**2).mean()) / np.sqrt((mix**2).mean()))
    out = ep / "audio" / "ambiente.wav"
    wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    print(f"✔ {out.relative_to(ROOT)}  {dur:.1f}s, {len(sb.get('sounds', []))} sons, voz {dif:.0f} dB acima do ambiente")
    if dif < 8:
        print("⚠ ambiente alto demais: baixe o volume dos sons mais longos (meta: voz ≥ 8 dB acima)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
