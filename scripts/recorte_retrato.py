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
import json
import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter


def auditar_recorte(fg_path: Path, salvar_previas: bool = True) -> dict:
    """Audita um recorte RGBA (<foto>_fg.webp ou .png):
    - gera prévias sobre fundo preto e branco (<nome>_qa_preto.png / _qa_branco.png) onde halos saltam aos olhos
    - mede alfa médio no anel de 3 px da borda (detecta borda lavada/halo)
    - detecta buracos transparentes presos DENTRO da figura (flood-fill pela borda)
    - detecta sujeito cortado abruptamente no topo ou nas laterais
    """
    im = Image.open(fg_path).convert("RGBA")
    w, h = im.size
    if salvar_previas:
        base = fg_path.with_name(fg_path.stem.removesuffix("_fg"))
        for nome, cor in (("qa_preto", (0, 0, 0, 255)), ("qa_branco", (255, 255, 255, 255))):
            fundo = Image.new("RGBA", (w, h), cor)
            fundo.alpha_composite(im)
            fundo.convert("RGB").save(base.with_name(f"{base.name}_{nome}.png"))

    # Reduz para medir rápido em ~480px no lado maior
    escala = min(1.0, 480.0 / max(w, h))
    sw, sh = max(1, int(round(w * escala))), max(1, int(round(h * escala)))
    small = im.resize((sw, sh), Image.BILINEAR) if escala < 1.0 else im
    alpha = small.getchannel("A")
    ap = alpha.load()

    vis = Image.new("L", (sw, sh), 0)
    vp = vis.load()
    area_vis = 0
    for y in range(sh):
        for x in range(sw):
            if ap[x, y] > 128:
                vp[x, y] = 255
                area_vis += 1

    # Anel de borda (3 px para dentro da figura)
    erodido = vis.filter(ImageFilter.MinFilter(7))
    ep = erodido.load()
    anel_alphas = []
    for y in range(sh):
        for x in range(sw):
            if vp[x, y] and not ep[x, y]:
                anel_alphas.append(ap[x, y] / 255.0)
    alfa_borda = round(sum(anel_alphas) / max(1, len(anel_alphas)), 3)

    # Buracos internos: pixels transparentes (alpha <= 128) que NÃO alcançam a borda da imagem
    alcanca = bytearray(sw * sh)
    q: deque[tuple[int, int]] = deque()
    for x in range(sw):
        for y in (0, sh - 1):
            if vp[x, y] == 0 and not alcanca[y * sw + x]:
                alcanca[y * sw + x] = 1
                q.append((x, y))
    for y in range(sh):
        for x in (0, sw - 1):
            if vp[x, y] == 0 and not alcanca[y * sw + x]:
                alcanca[y * sw + x] = 1
                q.append((x, y))
    while q:
        cx, cy = q.popleft()
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < sw and 0 <= ny < sh:
                idx = ny * sw + nx
                if not alcanca[idx] and vp[nx, ny] == 0:
                    alcanca[idx] = 1
                    q.append((nx, ny))

    buracos_px = sum(1 for y in range(sh) for x in range(sw) if vp[x, y] == 0 and not alcanca[y * sw + x])
    buracos_pct = round(buracos_px / max(1, area_vis), 4)

    # Bordas cortadas (topo/esq/dir; base é esperada em retratos de busto)
    topo_toca = sum(1 for x in range(sw) if vp[x, 0]) / sw
    esq_toca = sum(1 for y in range(sh) if vp[0, y]) / sh
    dir_toca = sum(1 for y in range(sh) if vp[sw - 1, y]) / sh
    ocupacao = round(area_vis / max(1, sw * sh), 3)

    erros, avisos = [], []
    if ocupacao < 0.03 or ocupacao > 0.95:
        erros.append(f"ocupação anômala ({ocupacao:.0%})")
    if alfa_borda < 0.72:
        avisos.append(f"borda semitransparente/halo provável (alfa anel 3px = {alfa_borda:.2f}; confira *_qa_preto/branco.png)")
    if buracos_pct > 0.015:
        avisos.append(f"buraco interno detectado ({buracos_pct:.1%} da figura)")
    if topo_toca > 0.08:
        avisos.append(f"cabeça/topo encostando na borda superior ({topo_toca:.0%})")
    if esq_toca > 0.35 or dir_toca > 0.35:
        avisos.append(f"sujeito cortado na lateral (esq {esq_toca:.0%}, dir {dir_toca:.0%})")

    rel = {
        "arquivo": str(fg_path),
        "tamanho": [w, h],
        "ocupacao": ocupacao,
        "alfaBorda3px": alfa_borda,
        "buracosPct": buracos_pct,
        "tocaBordas": {"topo": round(topo_toca, 3), "esq": round(esq_toca, 3), "dir": round(dir_toca, 3)},
        "erros": erros,
        "avisos": avisos,
    }
    qa_json = fg_path.with_name(fg_path.stem.removesuffix("_fg") + "_qa.json")
    qa_json.write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for a in avisos:
        print(f"⚠ {fg_path.name}: {a}")
    for e in erros:
        print(f"✗ {fg_path.name}: {e}")
    if not erros and not avisos:
        print(f"✔ {fg_path.name}: recorte limpo (ocupação {ocupacao:.0%}, borda α={alfa_borda:.2f})")
    return rel


def recortar(foto: Path, sessao) -> int:
    import numpy as np
    from rembg import remove
    from scipy.ndimage import gaussian_filter

    im = Image.open(foto).convert("RGB")
    im.thumbnail((1920, 1920), Image.LANCZOS)
    mask = remove(im, session=sessao, only_mask=True).convert("L")
    a = np.asarray(im).astype(float)
    m = np.asarray(mask).astype(float) / 255
    if not 0.03 < m.mean() < 0.95:
        print(f"⚠ {foto.name}: recorte suspeito (pessoa ocupa {m.mean():.0%} da foto) — confira")
    fg_path = foto.with_name(foto.stem + "_fg.webp")
    Image.fromarray(np.dstack([a, m * 255]).astype("uint8")).save(fg_path, quality=90)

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
    rel = auditar_recorte(fg_path, salvar_previas=True)
    return 1 if rel["erros"] else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fotos", nargs="+", type=Path)
    ap.add_argument("--modelo", default="u2net_human_seg", help="modelo do rembg (pessoas: u2net_human_seg; objetos: isnet-general-use)")
    ap.add_argument("--auditar", action="store_true", help="só audita recortes RGBA existentes (*_fg.webp / .png), sem rodar rembg")
    args = ap.parse_args()
    if args.auditar:
        falhou = 0
        for f in args.fotos:
            rel = auditar_recorte(f, salvar_previas=True)
            if rel["erros"]:
                falhou = 1
        return falhou
    try:
        from rembg import new_session
    except ImportError:
        print('falta o rembg: pip install "rembg[cpu]" scipy pillow', file=sys.stderr)
        return 2
    sessao = new_session(args.modelo)
    falhou = 0
    for f in args.fotos:
        falhou |= recortar(f, sessao)
    return falhou


if __name__ == "__main__":
    raise SystemExit(main())
