#!/usr/bin/env python3
"""Refina timestamps de captions.json usando "ilhas de fala" (envelope RMS de 10 ms em 150–4000 Hz).

Resolve o erro clássico do Whisper/WhisperX de ancorar o início de uma palavra (após pausa)
no meio do silêncio. Quando `startMs` cai fora de uma ilha de fala, empurra-o para o início
real da ilha seguinte (sem invadir `endMs`) e registra `startMsOriginal` e `ajustado: true`.

Funciona com `ffmpeg` ou `PyAV`.

Uso:
  python3 scripts/ilhas_fala.py <audio.mp3> <captions.json> [--out saida.json] [--limiar -30]
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import struct
import subprocess
import sys
from pathlib import Path

SR = 16000
HOP_MS = 10


def _ler_banda_voz(audio_path: Path) -> list[float]:
    if shutil.which("ffmpeg"):
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(audio_path), "-ac", "1", "-ar", str(SR),
             "-af", "highpass=f=150,lowpass=f=4000", "-f", "f32le", "-"],
            capture_output=True, check=True,
        )
        n = len(r.stdout) // 4
        return list(struct.unpack(f"<{n}f", r.stdout[: n * 4]))
    import av  # type: ignore

    samples: list[float] = []
    with av.open(str(audio_path)) as container:
        resampler = av.AudioResampler(format="flt", layout="mono", rate=SR)
        for frame in container.decode(audio=0):
            for rf in resampler.resample(frame):
                n = rf.samples
                buf = bytes(rf.planes[0])[: n * 4]
                samples.extend(struct.unpack(f"<{n}f", buf))
        for rf in resampler.resample(None):
            n = rf.samples
            buf = bytes(rf.planes[0])[: n * 4]
            samples.extend(struct.unpack(f"<{n}f", buf))
    # Filtro passa-alta simples de 1ª ordem (~150 Hz) para tirar zumbido grave
    if not samples:
        return []
    rc = 1.0 / (2.0 * math.pi * 150.0)
    dt = 1.0 / SR
    alpha = rc / (rc + dt)
    out = [0.0] * len(samples)
    out[0] = samples[0]
    for i in range(1, len(samples)):
        out[i] = alpha * (out[i - 1] + samples[i] - samples[i - 1])
    return out


def detectar_ilhas(audio_path: Path, limiar_db: float = -30.0, fechar_ms: int = 80) -> list[bool]:
    x = _ler_banda_voz(audio_path)
    hop = int(SR * HOP_MS / 1000)
    n = len(x) // hop
    if n <= 0:
        return []
    rms = []
    for i in range(n):
        seg = x[i * hop : (i + 1) * hop]
        rms.append(math.sqrt(sum(v * v for v in seg) / hop + 1e-12))
    pico = max(rms) or 1e-9
    fala = [(20.0 * math.log10(r / pico)) > limiar_db for r in rms]

    # Fecha micro-pausas (oclusivas p/t/k/b/d/g) menores que fechar_ms
    k = max(1, fechar_ms // HOP_MS)
    i = 0
    while i < len(fala):
        if not fala[i]:
            j = i
            while j < len(fala) and not fala[j]:
                j += 1
            if i > 0 and j < len(fala) and (j - i) < k:
                for p in range(i, j):
                    fala[p] = True
            i = j
        else:
            i += 1
    return fala


def refinar_captions(audio_path: Path, captions: list[dict], limiar_db: float = -30.0) -> tuple[list[dict], int]:
    fala = detectar_ilhas(audio_path, limiar_db=limiar_db)
    if not fala:
        return captions, 0
    ajustadas = 0
    out = []
    for item in captions:
        novo = dict(item)
        ini_ms = int(novo["startMs"])
        fim_ms = int(novo["endMs"])
        b0 = max(0, min(len(fala) - 1, ini_ms // HOP_MS))
        b1 = max(b0, min(len(fala) - 1, fim_ms // HOP_MS))
        if not fala[b0]:
            # Procura o primeiro bloco de fala real dentro da janela da palavra
            achou = None
            for b in range(b0, b1 + 1):
                if fala[b]:
                    achou = b
                    break
            if achou is not None:
                novo_ini = achou * HOP_MS
                if novo_ini - ini_ms >= 30 and novo_ini < fim_ms - 40:
                    novo["startMsOriginal"] = ini_ms
                    novo["startMs"] = novo_ini
                    novo["timestampMs"] = int((novo_ini + fim_ms) / 2)
                    novo["ajustado"] = True
                    ajustadas += 1
        out.append(novo)
    return out, ajustadas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audio", type=Path)
    ap.add_argument("captions", type=Path)
    ap.add_argument("--out", type=Path, help="arquivo de saída (padrão: sobrescreve captions.json)")
    ap.add_argument("--limiar", type=float, default=-30.0, help="limiar em dB relativo ao pico (padrão: -30)")
    args = ap.parse_args()

    caps = json.loads(args.captions.read_text(encoding="utf-8"))
    refinadas, qtd = refinar_captions(args.audio, caps, limiar_db=args.limiar)
    destino = args.out or args.captions
    destino.write_text(json.dumps(refinadas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"✔ ilhas_fala: {qtd}/{len(caps)} palavra(s) ajustada(s) em {destino}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
