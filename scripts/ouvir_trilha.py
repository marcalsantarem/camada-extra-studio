#!/usr/bin/env python3
"""Triagem objetiva de trilhas (BGM) antes de usar sob narração.

Mede cada faixa em:
  - estabilidade de nível (desvio padrão em janelas de 0,5 s; <= 3,5 dB ideal para documentário)
  - ataques/pulso por segundo (acima de ~4,0/s fica frenético sob a voz)
  - fração de energia na faixa da voz (300 Hz - 3,4 kHz; quanto menor, mais espaço para a narração)
  - janela contínua de 25 s mais estável (para escolher `fromSec` no storyboard)
  - checagem opcional de canto escondido (`--whisper`, se `faster_whisper` estiver instalado)

Funciona com `ffmpeg` ou com `PyAV` (embutido em Python).

Uso:
  python3 scripts/ouvir_trilha.py assets/bgm/*.mp3 [--json out/bgm_analise.json] [--whisper]
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
import shutil
import struct
import subprocess
import sys
from pathlib import Path

SR = 16000


def _ler_mono_float(path: Path) -> list[float]:
    if shutil.which("ffmpeg"):
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
            capture_output=True, check=True,
        )
        n = len(r.stdout) // 4
        return list(struct.unpack(f"<{n}f", r.stdout[: n * 4]))
    import av  # type: ignore

    samples: list[float] = []
    with av.open(str(path)) as container:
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
    return samples


def _energia_faixa_voz(x: list[float]) -> float:
    """Estima fração de energia entre 300 Hz e 3400 Hz usando DFT em blocos amostrados."""
    nfft = 256
    step = max(nfft, len(x) // 60)
    k_lo = max(1, int(300 * nfft / SR))
    k_hi = min(nfft // 2, int(3400 * nfft / SR))
    e_total = 0.0
    e_voz = 0.0
    # Janela de Hann
    win = [0.5 * (1.0 - math.cos(2 * math.pi * i / (nfft - 1))) for i in range(nfft)]
    for pos in range(0, max(0, len(x) - nfft), step):
        seg = [x[pos + i] * win[i] for i in range(nfft)]
        # Usa FFT de Cooley-Tukey iterativa para ser rápida em Python puro
        a = [complex(v, 0.0) for v in seg]
        j = 0
        for i in range(1, nfft):
            bit = nfft >> 1
            while j & bit:
                j ^= bit
                bit >>= 1
            j ^= bit
            if i < j:
                a[i], a[j] = a[j], a[i]
        m = 2
        while m <= nfft:
            ang = -2.0 * math.pi / m
            wm = cmath.exp(complex(0.0, ang))
            for k in range(0, nfft, m):
                w = 1.0 + 0j
                half = m // 2
                for t in range(half):
                    u = a[k + t]
                    v = w * a[k + t + half]
                    a[k + t] = u + v
                    a[k + t + half] = u - v
                    w *= wm
            m <<= 1
        for k in range(1, nfft // 2):
            p = a[k].real * a[k].real + a[k].imag * a[k].imag
            e_total += p
            if k_lo <= k <= k_hi:
                e_voz += p
    return round(e_voz / max(e_total, 1e-12), 3)


def analisar(path: Path, checar_whisper: bool = False) -> dict:
    x = _ler_mono_float(path)
    dur = len(x) / SR
    if dur < 1.0:
        return {"arquivo": str(path), "erro": "áudio muito curto"}

    # RMS em janelas de 0,5 s para estabilidade e melhor trecho de 25 s
    hop500 = int(0.5 * SR)
    dbs = []
    for i in range(0, len(x) - hop500 + 1, hop500):
        seg = x[i : i + hop500]
        rms = math.sqrt(sum(v * v for v in seg) / len(seg) + 1e-12)
        dbs.append(20.0 * math.log10(rms))
    # Ignora bordas de fade (primeiro e último 1,5 s) se a faixa for longa
    miolo = dbs[3:-3] if len(dbs) > 10 else dbs
    media_db = sum(miolo) / max(1, len(miolo))
    desvio_db = math.sqrt(sum((v - media_db) ** 2 for v in miolo) / max(1, len(miolo)))

    # Melhor janela de 25 s (50 blocos de 0,5 s) com menor variância e nível ativo
    melhor_ini = 0.0
    if len(dbs) >= 50:
        melhor_score = 1e9
        for i in range(0, len(dbs) - 50 + 1):
            jan = dbs[i : i + 50]
            m = sum(jan) / 50
            if m < media_db - 6.0:
                continue
            sd = math.sqrt(sum((v - m) ** 2 for v in jan) / 50)
            if sd < melhor_score:
                melhor_score = sd
                melhor_ini = i * 0.5

    # Ataques / pulso em janelas de 50 ms (subida > +3,5 dB)
    hop50 = int(0.05 * SR)
    e50 = []
    for i in range(0, len(x) - hop50 + 1, hop50):
        seg = x[i : i + hop50]
        rms = math.sqrt(sum(v * v for v in seg) / len(seg) + 1e-12)
        e50.append(20.0 * math.log10(rms))
    ataques = 0
    ultimo = -10
    for i in range(1, len(e50)):
        if e50[i] - e50[i - 1] > 3.5 and e50[i] > media_db - 10.0 and i - ultimo >= 3:
            ataques += 1
            ultimo = i
    ataques_por_s = round(ataques / max(1.0, dur), 2)

    frac_voz = _energia_faixa_voz(x)
    pico_db = round(20.0 * math.log10(max(max((abs(v) for v in x), default=1e-9), 1e-9)), 1)

    tem_canto = None
    canto_texto = None
    if checar_whisper:
        try:
            from faster_whisper import WhisperModel  # type: ignore

            model = WhisperModel("small", device="cpu", compute_type="int8")
            segs, _ = model.transcribe(str(path), vad_filter=True)
            palavras = " ".join(s.text.strip() for s in segs).strip()
            tem_canto = len(palavras.split()) >= 5
            canto_texto = palavras[:120] if palavras else ""
        except Exception as e:
            canto_texto = f"indisponível ({e})"

    avisos = []
    if desvio_db > 4.2:
        avisos.append(f"nível oscila muito ({desvio_db:.1f} dB); pode 'respirar' sob a voz")
    if ataques_por_s > 4.0:
        avisos.append(f"pulso acelerado ({ataques_por_s:.1f} ataques/s); pode disputar atenção com a fala")
    if frac_voz > 0.62:
        avisos.append(f"muita energia na faixa da voz ({frac_voz:.0%} em 300–3400 Hz); considere EQ ou volume menor")
    if tem_canto:
        avisos.append(f"canto detectado em faixa instrumental: \"{canto_texto}\"")

    return {
        "arquivo": str(path),
        "duracaoS": round(dur, 1),
        "rmsMedioDb": round(media_db, 1),
        "picoDb": pico_db,
        "estabilidadeDb": round(desvio_db, 2),
        "ataquesPorS": ataques_por_s,
        "energiaFaixaVoz": frac_voz,
        "melhorTrecho25sIni": melhor_ini,
        "temCanto": tem_canto,
        "cantoAmostra": canto_texto,
        "adequadaParaVoz": len(avisos) == 0,
        "avisos": avisos,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivos", nargs="+", type=Path)
    ap.add_argument("--json", type=Path)
    ap.add_argument("--whisper", action="store_true", help="roda faster-whisper para detectar canto escondido")
    args = ap.parse_args()

    res = []
    for p in args.arquivos:
        r = analisar(p, checar_whisper=args.whisper)
        res.append(r)
        sinal = "✔" if r.get("adequadaParaVoz") else "⚠"
        print(
            f"{sinal} {p.name:24s}  {r.get('duracaoS', 0):5.1f}s  "
            f"estab={r.get('estabilidadeDb', 0):.2f}dB  "
            f"ataques={r.get('ataquesPorS', 0):.2f}/s  "
            f"faixaVoz={r.get('energiaFaixaVoz', 0):.0%}  "
            f"melhor25s@{r.get('melhorTrecho25sIni', 0):.1f}s"
        )
        for a in r.get("avisos", []):
            print(f"    ↳ {a}")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
