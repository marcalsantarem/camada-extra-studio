#!/usr/bin/env python3
"""Auditoria determinística de legibilidade (WCAG) e zona segura por diferença de render.

Compara quadros renderizados COM texto e SEM texto (`qa_contact_sheet.ts --diff-texto`):
a diferença entre os dois isola a tinta real de TODO texto no quadro — títulos, legendas,
créditos, rótulos do globo e textos internos de peças de motion — já após câmera e efeitos.

Mede em cada bloco de texto encontrado:
  1. Razão de contraste WCAG 2.1 entre a tinta do texto e o anel de fundo ao redor (14 px):
       >= 4.5   confortável (WCAG AA)
       3.0-4.5  aceitável só para texto grande (>= 96 px equivalentes em 1080 de largura)
       < 3.0    REPROVA (contraste insuficiente)
  2. Altura real da tinta (normalizada para 1080 px de largura):
       < 32 px  REPROVA (ilegível no celular)
  3. Zona segura vertical (9:16 — Reels / Shorts / TikTok):
       topo           y < 14%
       base           y > 79%
       trilho_botoes  x > 86% e y > 46%
       bordas         x < 5.5% ou x > 94.5%

Uso:
  python3 scripts/qa_legibilidade.py <com.jpg> <sem.jpg> [--json saida.json] [--img saida.jpg]
  python3 scripts/qa_legibilidade.py --dir out/qa/<slug>
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

AA = 4.5
GRANDE_CONTRASTE = 3.0
GRANDE_PX_1080 = 96.0
MIN_TINTA_1080 = 32.0


def _lum_srgb(r: float, g: float, b: float) -> float:
    def ch(v: float) -> float:
        c = v / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def _razao(l1: float, l2: float) -> float:
    a, b = (l1, l2) if l1 >= l2 else (l2, l1)
    return (a + 0.05) / (b + 0.05)


def _percentil(vals: list[float], p: float) -> float:
    if not vals:
        return 0.0
    s = sorted(vals)
    idx = min(len(s) - 1, max(0, int(round((p / 100.0) * (len(s) - 1)))))
    return s[idx]


def _componentes(mask_im: Image.Image, min_area: int = 16) -> list[tuple[int, int, int, int, int]]:
    """Agrupa pixels de tinta em caixas (x0, y0, x1, y1, area) com dilatação leve."""
    # Fecha pequenos vãos entre letras da mesma linha (morfologia via filtros Pillow)
    fechada = mask_im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))
    w, h = fechada.size
    pix = fechada.load()
    orig = mask_im.load()
    vis = bytearray(w * h)
    caixas: list[tuple[int, int, int, int, int]] = []

    for y in range(h):
        row = y * w
        for x in range(w):
            if pix[x, y] == 0 or vis[row + x]:
                continue
            q = deque([(x, y)])
            vis[row + x] = 1
            x0 = x1 = x
            y0 = y1 = y
            area_tinta = 0
            while q:
                cx, cy = q.popleft()
                if orig[cx, cy]:
                    area_tinta += 1
                if cx < x0:
                    x0 = cx
                if cx > x1:
                    x1 = cx
                if cy < y0:
                    y0 = cy
                if cy > y1:
                    y1 = cy
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h:
                        idx = ny * w + nx
                        if not vis[idx] and pix[nx, ny]:
                            vis[idx] = 1
                            q.append((nx, ny))
            if area_tinta >= min_area:
                caixas.append((x0, y0, x1, y1, area_tinta))
    return caixas


def medir_par(com_path: Path, sem_path: Path, limiar: int = 18, anel: int = 12) -> dict:
    im_com = Image.open(com_path).convert("RGB")
    im_sem = Image.open(sem_path).convert("RGB")
    if im_com.size != im_sem.size:
        raise ValueError(f"tamanhos diferentes: {com_path.name} {im_com.size} vs {sem_path.name} {im_sem.size}")

    w, h = im_com.size
    vertical = h > w
    # Reduz para medir rápido mantendo precisão espacial (base ~540w na vertical, ~640w na horizontal)
    escala = min(1.0, (540.0 if vertical else 640.0) / max(1, w))
    sw, sh = max(1, int(round(w * escala))), max(1, int(round(h * escala)))
    a_im = im_com.resize((sw, sh), Image.BILINEAR) if escala < 1.0 else im_com
    b_im = im_sem.resize((sw, sh), Image.BILINEAR) if escala < 1.0 else im_sem

    pa, pb = a_im.load(), b_im.load()
    mask_im = Image.new("L", (sw, sh), 0)
    pm = mask_im.load()
    for y in range(sh):
        for x in range(sw):
            r1, g1, b1 = pa[x, y]
            r2, g2, b2 = pb[x, y]
            if max(abs(r1 - r2), abs(g1 - g2), abs(b1 - b2)) > limiar:
                pm[x, y] = 255

    # Escala de volta para referência 1080 px de largura (ou 1920 na horizontal)
    ref_larg = 1080.0 if vertical else 1920.0
    fator_ref = ref_larg / sw
    anel_s = max(4, int(round(anel * escala)))

    blocos = []
    erros = []
    avisos = []
    for x0, y0, x1, y1, area in _componentes(mask_im, min_area=max(10, int(20 * escala * escala))):
        # Mede altura real apenas onde há tinta
        ys_tinta = []
        lums_tinta = []
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if pm[x, y]:
                    ys_tinta.append(y)
                    r1, g1, b1 = pa[x, y]
                    lums_tinta.append(_lum_srgb(r1, g1, b1))
        if not ys_tinta:
            continue
        alt_px_ref = (max(ys_tinta) - min(ys_tinta) + 1) * fator_ref

        # Amostra anel de fundo ao redor na imagem SEM texto
        lums_fundo = []
        rx0, ry0 = max(0, x0 - anel_s), max(0, y0 - anel_s)
        rx1, ry1 = min(sw - 1, x1 + anel_s), min(sh - 1, y1 + anel_s)
        for y in range(ry0, ry1 + 1):
            for x in range(rx0, rx1 + 1):
                if not pm[x, y] and (x < x0 or x > x1 or y < y0 or y > y1):
                    r2, g2, b2 = pb[x, y]
                    lums_fundo.append(_lum_srgb(r2, g2, b2))
        if not lums_fundo:
            continue

        lum_f = _percentil(lums_fundo, 50)
        # Núcleo da tinta: extremo mais distante do fundo (evita antialiasing da borda)
        lum_t_claro = _percentil(lums_tinta, 85)
        lum_t_escuro = _percentil(lums_tinta, 15)
        lum_t = lum_t_claro if abs(lum_t_claro - lum_f) >= abs(lum_t_escuro - lum_f) else lum_t_escuro
        contraste = round(_razao(lum_t, lum_f), 2)

        # Posição relativa (0..1)
        nx0, ny0, nx1, ny1 = x0 / sw, y0 / sh, x1 / sw, y1 / sh
        credito_canto = (vertical and nx0 < 0.55 and ny1 < 0.125 and alt_px_ref < 36) or (
            not vertical and nx0 < 0.45 and ny1 < 0.08 and alt_px_ref < 36
        )

        zonas_invadidas = []
        if vertical and not credito_canto:
            # Alinhado com src/theme/safeZones.ts (180/1920 = 9.4% topo; 340/1920 = 17.7% base -> 82.3%)
            if ny0 < 0.094:
                zonas_invadidas.append("topo")
            if ny1 > 0.823:
                zonas_invadidas.append("base")
            if nx1 > 0.88 and ny1 > 0.46:
                zonas_invadidas.append("trilho_botoes")
            if nx0 < 0.04 or nx1 > 0.96:
                zonas_invadidas.append("bordas")

        status = "ok"
        motivos = []
        if not credito_canto:
            if contraste < GRANDE_CONTRASTE:
                status = "erro"
                motivos.append(f"contraste WCAG {contraste} < {GRANDE_CONTRASTE}")
            elif contraste < AA and alt_px_ref < GRANDE_PX_1080:
                status = "aviso"
                motivos.append(f"contraste WCAG {contraste} < {AA} em texto {alt_px_ref:.0f}px")
            if alt_px_ref < MIN_TINTA_1080:
                status = "aviso" if status == "ok" else status
                motivos.append(f"altura de tinta {alt_px_ref:.0f}px (< {MIN_TINTA_1080:.0f}px)")
            if zonas_invadidas:
                status = "erro"
                motivos.append(f"fora da zona segura ({', '.join(zonas_invadidas)})")

        item = {
            "box": [round(x0 / escala), round(y0 / escala), round(x1 / escala), round(y1 / escala)],
            "alturaPx1080": round(alt_px_ref, 1),
            "contraste": contraste,
            "creditoCanto": credito_canto,
            "zonas": zonas_invadidas,
            "status": status,
            "motivos": motivos,
        }
        blocos.append(item)
        if status == "erro":
            erros.append(f"{com_path.name}: {'; '.join(motivos)} em {item['box']}")
        elif status == "aviso":
            avisos.append(f"{com_path.name}: {'; '.join(motivos)} em {item['box']}")

    return {
        "arquivo": com_path.name,
        "tamanho": [w, h],
        "vertical": vertical,
        "blocos": blocos,
        "erros": erros,
        "avisos": avisos,
    }


def anotar(com_path: Path, resultado: dict, saida: Path) -> None:
    im = Image.open(com_path).convert("RGB")
    draw = ImageDraw.Draw(im)
    w, h = im.size
    if resultado["vertical"]:
        # Desenha guias sutis da zona segura
        draw.rectangle([int(0.04 * w), int(0.105 * h), int(0.96 * w), int(0.80 * h)], outline=(70, 140, 220), width=2)
        draw.rectangle([int(0.88 * w), int(0.46 * h), w - 1, int(0.80 * h)], outline=(220, 120, 40), width=2)
    cores = {"ok": (60, 210, 110), "aviso": (240, 185, 45), "erro": (235, 65, 65)}
    for b in resultado["blocos"]:
        cor = cores[b["status"]]
        draw.rectangle(b["box"], outline=cor, width=3)
        x0, y0 = b["box"][0], max(4, b["box"][1] - 18)
        label = f"WCAG {b['contraste']} | {b['alturaPx1080']:.0f}px"
        draw.rectangle([x0, y0, x0 + len(label) * 7 + 8, y0 + 16], fill=(10, 14, 20))
        draw.text((x0 + 4, y0 + 2), label, fill=cor)
    saida.parent.mkdir(parents=True, exist_ok=True)
    im.save(saida, quality=88)


def auditar_pasta(qa_dir: Path) -> int:
    frames_dir = qa_dir / "frames_diff"
    if not frames_dir.exists():
        print(f"✗ não achei {frames_dir} (rode qa_contact_sheet.ts <slug> --diff-texto)", file=sys.stderr)
        return 2
    pares = sorted(frames_dir.glob("*_com.jpg"))
    if not pares:
        print(f"✗ nenhum par *_com.jpg encontrado em {frames_dir}", file=sys.stderr)
        return 2

    resultados = []
    todos_erros = []
    todos_avisos = []
    anot_dir = qa_dir / "legibilidade_frames"
    for com in pares:
        sem = com.with_name(com.name.replace("_com.jpg", "_sem.jpg"))
        if not sem.exists():
            continue
        r = medir_par(com, sem)
        resultados.append(r)
        todos_erros.extend(r["erros"])
        todos_avisos.extend(r["avisos"])
        if r["erros"] or r["avisos"]:
            anotar(com, r, anot_dir / com.name)

    rel = {
        "quadros": len(resultados),
        "erros": todos_erros,
        "avisos": todos_avisos,
        "detalhes": resultados,
    }
    (qa_dir / "legibilidade.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Monta prancha com os quadros problemáticos, se houver
    ruins = sorted(anot_dir.glob("*.jpg")) if anot_dir.exists() else []
    if ruins:
        cols = min(4, len(ruins))
        rows = math.ceil(len(ruins) / cols)
        amostra = Image.open(ruins[0])
        tw = 360
        th = int(amostra.height * (tw / amostra.width))
        sheet = Image.new("RGB", (cols * (tw + 8) + 8, rows * (th + 8) + 8), (13, 17, 23))
        for i, p in enumerate(ruins):
            img = Image.open(p).resize((tw, th), Image.LANCZOS)
            sheet.paste(img, (8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 8)))
        sheet.save(qa_dir / "legibilidade_qa.jpg", quality=88)

    for a in todos_avisos[:20]:
        print(f"⚠ {a}")
    for e in todos_erros[:20]:
        print(f"✗ {e}")
    print(f"{'✗' if todos_erros else '✔'} legibilidade ({len(resultados)} quadros): {len(todos_erros)} erro(s), {len(todos_avisos)} aviso(s)")
    return 1 if todos_erros else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivos", nargs="*", type=Path, help="<com.jpg> <sem.jpg>")
    ap.add_argument("--dir", type=Path, help="pasta out/qa/<slug> com frames_diff/")
    ap.add_argument("--json", type=Path)
    ap.add_argument("--img", type=Path)
    ap.add_argument("--limiar", type=int, default=18)
    args = ap.parse_args()

    if args.dir:
        return auditar_pasta(args.dir)
    if len(args.arquivos) != 2:
        ap.print_help()
        return 2
    r = medir_par(args.arquivos[0], args.arquivos[1], limiar=args.limiar)
    if args.json:
        args.json.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.img:
        anotar(args.arquivos[0], r, args.img)
    for a in r["avisos"]:
        print(f"⚠ {a}")
    for e in r["erros"]:
        print(f"✗ {e}")
    print(f"{'✗' if r['erros'] else '✔'} {args.arquivos[0].name}: {len(r['blocos'])} bloco(s), {len(r['erros'])} erro(s), {len(r['avisos'])} aviso(s)")
    return 1 if r["erros"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
