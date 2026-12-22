#!/usr/bin/env python3
"""Recorta a pessoa de uma foto real para a cena "portrait" do formato documental (vídeo longo).

Uso:
  python3 scripts/recorte_retrato.py episodes/<slug>/broll/<foto>.jpg [outra.jpg …] [--modelo u2net_human_seg]

Para cada foto escreve ao lado dela:
  <foto>_fg.webp   só a pessoa, com transparência (camada da frente)
  <foto>_bg.jpg    o fundo sem a pessoa, preenchido e desfocado (camada de trás)
As duas camadas se movem em velocidades diferentes: é o "2,5D" do documentário. A foto em si não é alterada.
Confira sempre o recorte (cabelo, ombros) antes de usar; se ficar ruim, use a cena "photo".

Requer: pip install "rembg[cpu]" scipy pillow   (gratuito; baixa o modelo na primeira vez)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def recortar(foto: Path, sessao) -> None:
    from rembg import remove
    from scipy.ndimage import gaussian_filter

    im = Image.open(foto).convert("RGB")
    im.thumbnail((1920, 1920), Image.LANCZOS)
    mask = remove(im, session=sessao, only_mask=True).convert("L")
    a = np.asarray(im).astype(float)
    m = np.asarray(mask).astype(float) / 255
    if not 0.03 < m.mean() < 0.95:
        print(f"⚠ {foto.name}: recorte suspeito (pessoa ocupa {m.mean():.0%} da foto) — confira")
    Image.fromarray(np.dstack([a, m * 255]).astype("uint8")).save(foto.with_name(foto.stem + "_fg.webp"), quality=90)

    # fundo: apaga a pessoa (com folga) e preenche com as cores ao redor, do borrão mais largo ao mais fino
    peq = im.resize((max(1, im.width // 3), max(1, im.height // 3)))
    p = np.asarray(peq).astype(float)
    folga = mask.resize(peq.size).filter(ImageFilter.MaxFilter(9))
    w = np.maximum(1 - np.asarray(folga).astype(float) / 255, 1e-4)
    base = None
    for s in (54, 20, 8):
        den = gaussian_filter(w, s)[..., None]
        est = np.dstack([gaussian_filter(p[..., c] * w, s) for c in range(3)]) / np.maximum(den, 1e-6)
        k = np.clip(den * 3, 0, 1)
        base = est if base is None else base * (1 - k) + est * k
    out = p * w[..., None] + base * (1 - w[..., None])
    Image.fromarray(np.clip(out, 0, 255).astype("uint8")).save(foto.with_name(foto.stem + "_bg.jpg"), quality=88)
    print(f"✔ {foto.stem}_fg.webp  {foto.stem}_bg.jpg")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fotos", nargs="+", type=Path)
    ap.add_argument("--modelo", default="u2net_human_seg", help="modelo do rembg (pessoas: u2net_human_seg; objetos: isnet-general-use)")
    args = ap.parse_args()
    try:
        from rembg import new_session
    except ImportError:
        print('falta o rembg: pip install "rembg[cpu]" scipy pillow', file=sys.stderr)
        return 2
    sessao = new_session(args.modelo)
    for f in args.fotos:
        recortar(f, sessao)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
