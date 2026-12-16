#!/usr/bin/env python3
"""Recorta as folhas de referência de assets/characters/ em sprites PNG transparentes.

Saída:
  assets/characters/sprites/<variant>/<movement>.png         (512x640 RGBA, pés alinhados em y=616)
  assets/characters/sprites/<variant>/expr_<expression>.png  (512x512 RGBA, centralizado)
  assets/characters/sprites/index.json                       (catálogo de sprites)
  out/qa/sprites_audit.jpg                                   (folha visual sobre fundo claro para QA)

Uso:
  python3 scripts/slice_character_sheets.py
  python3 scripts/slice_character_sheets.py --only padrao aviador detetive
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
CHAR_DIR = ROOT / "assets" / "characters"
OUT_DIR = CHAR_DIR / "sprites"

MOVEMENTS = ["parado", "andando", "correndo", "pulando", "apontando", "segurando", "em_panico", "caindo"]
EXPRESSIONS = ["neutro", "curioso", "chocado", "furioso", "desconfiado", "suando_frio"]


def bracket_mask(img_bgr: np.ndarray) -> np.ndarray:
    """Máscara das cantoneiras ciano (#06B6D4) e âmbar (#F59E0B) das molduras."""
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    cyan = (hsv[:, :, 0] >= 82) & (hsv[:, :, 0] <= 108) & (hsv[:, :, 1] > 110) & (hsv[:, :, 2] > 90)
    amber = (hsv[:, :, 0] >= 12) & (hsv[:, :, 0] <= 28) & (hsv[:, :, 1] > 130) & (hsv[:, :, 2] > 115)
    return (cyan | amber).astype(np.uint8)


def peak_in_band(proj: np.ndarray, lo: int, hi: int, fallback: int) -> int:
    sub = proj[lo:hi]
    if sub.size == 0 or int(sub.max()) < 15:
        return fallback
    return lo + int(np.argmax(sub))


def detect_movement_cells(img_bgr: np.ndarray) -> list[tuple[int, int, int, int]]:
    """Detecta as 8 células (4 colunas x 2 linhas) em movimentos.jpg."""
    m = bracket_mask(img_bgr)
    m[:260, :] = 0
    kh = cv2.getStructuringElement(cv2.MORPH_RECT, (24, 3))
    kv = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 24))
    hp = cv2.morphologyEx(m, cv2.MORPH_OPEN, kh).sum(axis=1)
    vp = cv2.morphologyEx(m, cv2.MORPH_OPEN, kv).sum(axis=0)

    col_bands = [
        ((80, 200), (630, 730)),
        ((720, 820), (1280, 1370)),
        ((1360, 1460), (1910, 2000)),
        ((1990, 2090), (2540, 2650)),
    ]
    cols = []
    for (l0, l1), (r0, r1) in col_bands:
        lx = peak_in_band(vp, l0, l1, (l0 + l1) // 2)
        rx = peak_in_band(vp, r0, r1, (r0 + r1) // 2)
        cols.append((lx, rx))

    row_bands = [
        ((270, 430), (740, 900)),
        ((870, 990), (1320, 1480)),
    ]
    rows = []
    for (t0, t1), (b0, b1) in row_bands:
        ty = peak_in_band(hp, t0, t1, (t0 + t1) // 2)
        by = peak_in_band(hp, b0, b1, (b0 + b1) // 2)
        rows.append((ty, by))

    cells = []
    for ty, by in rows:
        for lx, rx in cols:
            cells.append((lx, ty, rx, by))
    return cells


def detect_expression_cells(img_bgr: np.ndarray) -> list[tuple[int, int, int, int]]:
    """Detecta as 6 células (3 colunas x 2 linhas) no lado direito de expressoes*.jpg."""
    m = bracket_mask(img_bgr)
    m[:320, :] = 0
    m[:, :1150] = 0
    kh = cv2.getStructuringElement(cv2.MORPH_RECT, (22, 3))
    kv = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 22))
    hp = cv2.morphologyEx(m, cv2.MORPH_OPEN, kh).sum(axis=1)
    vp = cv2.morphologyEx(m, cv2.MORPH_OPEN, kv).sum(axis=0)

    rx_end = peak_in_band(vp, 2540, 2650, 2597)
    cand = np.where(vp[1180:1500] > 35)[0]
    lx_start = 1180 + int(cand[0]) if cand.size else 1320

    span = rx_end - lx_start
    gap = 74
    col_w = (span - 2 * gap) / 3.0
    cols = []
    for c in range(3):
        est_l = int(round(lx_start + c * (col_w + gap)))
        est_r = int(round(est_l + col_w))
        lx = peak_in_band(vp, max(1160, est_l - 35), est_l + 35, est_l)
        rx = peak_in_band(vp, est_r - 35, min(2660, est_r + 35), est_r)
        cols.append((lx, rx))

    row_bands = [
        ((350, 510), (760, 870)),
        ((910, 1040), (1300, 1400)),
    ]
    rows = []
    for (t0, t1), (b0, b1) in row_bands:
        ty = peak_in_band(hp, t0, t1, (t0 + t1) // 2)
        by = peak_in_band(hp, b0, b1, (b0 + b1) // 2)
        rows.append((ty, by))

    cells = []
    for ty, by in rows:
        for lx, rx in cols:
            cells.append((lx, ty, rx, by))
    return cells


def strip_thin_grid_lines(fg_mask: np.ndarray) -> np.ndarray:
    """Remove linhas retas finas (1-4px) da grade decorativa de fundo sem afetar traços do personagem."""
    # Uma linha de grade é fina em uma direção (<=4px) e comprida na outra (>=55px)
    # Detecta o que é "grosso" (espessura >= 6px) via opening 5x5; o resto que formar linhas longas é grade
    thick = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    thin = cv2.subtract(fg_mask, thick)
    h_grid = cv2.morphologyEx(thin, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (55, 1)))
    v_grid = cv2.morphologyEx(thin, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, 55)))
    grid = cv2.bitwise_or(h_grid, v_grid)
    grid = cv2.dilate(grid, np.ones((3, 3), np.uint8), iterations=1)
    # Remove apenas onde não pertence ao núcleo grosso do personagem
    return np.where((grid > 0) & (thick == 0), 0, fg_mask).astype(np.uint8)


def remove_background(cell_bgr: np.ndarray, is_movement: bool) -> np.ndarray:
    """Remove o fundo escuro da célula preservando o contorno preto (#0D1117) e detalhes."""
    h, w = cell_bgr.shape[:2]

    # Se houver tarja escura de rótulo no quarto inferior (ex.: padrao/movimentos.jpg), corta acima dela.
    # A tarja é uma faixa QUASE TOTALMENTE escura e contínua (≥ 8 linhas seguidas com ≥ 97% de pixels escuros).
    # (Antes bastava 72% numa linha: em folhas de fundo escuro, linhas que cruzam só as canelas/lança
    #  passavam do limite e o sprite saía com as pernas cortadas — ex.: soldado_romano/parado.)
    if is_movement:
        gray = cv2.cvtColor(cell_bgr, cv2.COLOR_BGR2GRAY)
        # ignora a moldura/cantoneiras nas laterais
        inner = gray[:, 18 : w - 18]
        row_dark = (inner < 28).mean(axis=1)
        band_start = None
        run = 0
        for y in range(int(h * 0.72), h):
            run = run + 1 if row_dark[y] > 0.97 else 0
            if run >= 8:
                band_start = y - run + 1
                break
        if band_start is not None:
            cell_bgr = cell_bgr[: max(10, band_start - 6), :]
            h, w = cell_bgr.shape[:2]

    lab = cv2.cvtColor(cell_bgr, cv2.COLOR_BGR2LAB).astype(np.float32)

    border_pixels = np.concatenate([
        cell_bgr[4:14, 16:w - 16].reshape(-1, 3),
        cell_bgr[h - 14:h - 4, 16:w - 16].reshape(-1, 3),
        cell_bgr[16:h - 16, 4:14].reshape(-1, 3),
        cell_bgr[16:h - 16, w - 14:w - 4].reshape(-1, 3),
    ], axis=0)
    bg_bgr = np.median(border_pixels, axis=0).astype(np.float32)
    bg_lab = cv2.cvtColor(bg_bgr.reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)[0, 0]

    dist_lab = np.linalg.norm(lab - bg_lab[None, None, :], axis=2)
    dist_rgb = np.linalg.norm(cell_bgr.astype(np.float32) - bg_bgr[None, None, :], axis=2)

    bg_luma = float(bg_bgr[0] * 0.114 + bg_bgr[1] * 0.587 + bg_bgr[2] * 0.299)
    tol = 18.0 if bg_luma > 26 else 13.5

    cand_bg = ((dist_lab < tol) & (dist_rgb < tol * 1.45)).astype(np.uint8)

    flood = np.zeros((h + 2, w + 2), np.uint8)
    work = cand_bg.copy()
    for x in range(w):
        if work[0, x] == 1 and flood[1, x + 1] == 0:
            cv2.floodFill(work, flood, (x, 0), 2)
        if work[h - 1, x] == 1 and flood[h, x + 1] == 0:
            cv2.floodFill(work, flood, (x, h - 1), 2)
    for y in range(h):
        if work[y, 0] == 1 and flood[y + 1, 1] == 0:
            cv2.floodFill(work, flood, (0, y), 2)
        if work[y, w - 1] == 1 and flood[y + 1, w] == 0:
            cv2.floodFill(work, flood, (w - 1, y), 2)

    bg_mask = (work == 2)

    strict_tol = 11.5 if bg_luma > 26 else 8.5
    inner_cand = ((dist_lab < strict_tol) & (dist_rgb < strict_tol * 1.35) & (~bg_mask)).astype(np.uint8)
    num, labels, stats, _ = cv2.connectedComponentsWithStats(inner_cand)
    for i in range(1, num):
        area = stats[i, cv2.CC_STAT_AREA]
        if area >= 120:
            comp = labels == i
            mean_bgr = cell_bgr[comp].mean(axis=0)
            if mean_bgr[0] >= mean_bgr[2] + 2.0 and np.linalg.norm(mean_bgr - bg_bgr) < strict_tol * 1.2:
                bg_mask |= comp

    fg_mask = (~bg_mask).astype(np.uint8) * 255
    fg_mask = strip_thin_grid_lines(fg_mask)

    if is_movement:
        num, labels, stats, _ = cv2.connectedComponentsWithStats(fg_mask)
        for i in range(1, num):
            x, y, cw, ch, area = stats[i]
            if y > int(h * 0.78) and ch < int(h * 0.12) and area < 2500:
                fg_mask[labels == i] = 0
        for i in range(1, num):
            x, y, cw, ch, area = stats[i]
            if (cw > w * 0.65 and ch < 12) or (ch > h * 0.65 and cw < 12):
                fg_mask[labels == i] = 0

    num, labels, stats, _ = cv2.connectedComponentsWithStats(fg_mask)
    if num > 1:
        areas = stats[1:, cv2.CC_STAT_AREA]
        main_idx = 1 + int(np.argmax(areas))
        mx, my, mw, mh, _ = stats[main_idx]
        pad = int(max(w, h) * 0.28)
        for i in range(1, num):
            if i == main_idx:
                continue
            x, y, cw, ch, area = stats[i]
            near_border = (x < 8 or y < 8 or x + cw > w - 8 or y + ch > h - 8)
            outside_roi = (x + cw < mx - pad or x > mx + mw + pad or y + ch < my - pad or y > my + mh + pad)
            line_like = area / max(1, cw + ch) < 7  # cantoneira/moldura: traço fino em L
            near_border20 = (x < 20 or y < 20 or x + cw > w - 20 or y + ch > h - 20)
            if area < 35 or (near_border and area < 1200) or (near_border20 and line_like) or outside_roi:
                fg_mask[labels == i] = 0

    alpha = cv2.GaussianBlur(fg_mask, (3, 3), 0.6)
    eroded = cv2.erode(fg_mask, np.ones((3, 3), np.uint8), iterations=1)
    alpha = np.where(eroded > 0, 255, alpha).astype(np.uint8)

    rgba = cv2.cvtColor(cell_bgr, cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha
    return rgba


def trim_and_place(rgba: np.ndarray, out_w: int, out_h: int, mode: str, movement_name: str = "") -> tuple[np.ndarray, dict]:
    """Recorta o bounding box do sprite e encaixa no canvas padronizado."""
    ys, xs = np.where(rgba[:, :, 3] > 25)
    if ys.size == 0:
        return np.zeros((out_h, out_w, 4), dtype=np.uint8), {"empty": True}

    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    crop = rgba[y0:y1, x0:x1]
    ch, cw = crop.shape[:2]

    if mode == "movement":
        # Reserva margem segura; pés assentam em y = out_h - 24 (y=616 em 640)
        foot_y = out_h - 24
        if movement_name == "pulando":
            foot_y = out_h - 68
        elif movement_name == "caindo":
            foot_y = out_h - 38
        max_h = foot_y - 24
        max_w = out_w - 36
        scale = min(max_w / cw, max_h / ch)
        nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
        resized = cv2.resize(crop, (nw, nh), interpolation=cv2.INTER_AREA)
        canvas = np.zeros((out_h, out_w, 4), dtype=np.uint8)
        ox = (out_w - nw) // 2
        oy = foot_y - nh
        canvas[oy:oy + nh, ox:ox + nw] = resized
        return canvas, {"w": out_w, "h": out_h, "bbox": [ox, oy, nw, nh], "footY": foot_y}
    else:
        max_w = out_w - 40
        max_h = out_h - 40
        scale = min(max_w / cw, max_h / ch)
        nw, nh = max(1, int(round(cw * scale))), max(1, int(round(ch * scale)))
        resized = cv2.resize(crop, (nw, nh), interpolation=cv2.INTER_AREA)
        canvas = np.zeros((out_h, out_w, 4), dtype=np.uint8)
        ox = (out_w - nw) // 2
        oy = (out_h - nh) // 2
        canvas[oy:oy + nh, ox:ox + nw] = resized
        return canvas, {"w": out_w, "h": out_h, "bbox": [ox, oy, nw, nh]}


CUT_WARNINGS: list[str] = []


def check_edges(rgba: np.ndarray, label: str, sides: str = "tblr") -> None:
    """Avisa se o personagem encosta na borda do recorte (sinal de membro/objeto cortado)."""
    a0 = (rgba[:, :, 3] > 60).astype(np.uint8)
    num, labels, stats, _ = cv2.connectedComponentsWithStats(a0)
    if num <= 1:
        return
    main = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    a = labels == main  # só o corpo principal do personagem
    band = 2
    touches = {
        "t": int(a[:band, :].sum()),
        "b": int(a[-band:, :].sum()),
        "l": int(a[:, :band].sum()),
        "r": int(a[:, -band:].sum()),
    }
    names = {"t": "topo", "b": "base", "l": "esquerda", "r": "direita"}
    hit = [names[k] for k in sides if touches[k] > 40]
    if hit:
        CUT_WARNINGS.append(f"{label}: encosta na borda do recorte ({', '.join(hit)}) — possível corte")


def grow_cell(img: np.ndarray, box: tuple[int, int, int, int], grow: int) -> np.ndarray:
    """Recorta a célula com margem `grow` (negativa = para dentro da moldura). Restos de
    cantoneira que entrarem no recorte são descartados em remove_background (traço fino em L)."""
    H, W = img.shape[:2]
    x0, y0, x1, y1 = box
    x0, y0, x1, y1 = max(0, x0 - grow), max(0, y0 - grow), min(W, x1 + grow), min(H, y1 + grow)
    cell = img[y0:y1, x0:x1].copy()
    return cell


def process_variant(variant: dict) -> dict:
    vid = variant["id"]
    vdir = OUT_DIR / vid
    vdir.mkdir(parents=True, exist_ok=True)
    entry = {"id": vid, "label": variant["label"], "movements": {}, "expressions": {}}

    # 1. Movimentos (8 poses)
    mov_path = ROOT / "assets" / variant["sheets"]["movements"]
    mov_img = cv2.imread(str(mov_path))
    cells = detect_movement_cells(mov_img)
    for name, (x0, y0, x1, y1) in zip(MOVEMENTS, cells):
        # Folga de 26px em volta da moldura detectada (cantoneiras são apagadas em grow_cell)
        cell = grow_cell(mov_img, (x0, y0, x1, y1), -12)
        rgba = remove_background(cell, is_movement=True)
        check_edges(rgba, f"{vid}/{name}")
        canvas, meta = trim_and_place(rgba, 512, 640, "movement", name)
        out_file = vdir / f"{name}.png"
        Image.fromarray(canvas, "RGBA").save(out_file, optimize=True)
        entry["movements"][name] = f"assets/characters/sprites/{vid}/{name}.png"

    # 2. Expressões (6 cabeças)
    expr_rel = variant["sheets"].get("expressions") or variant["sheets"].get("expressions_and_movements")
    expr_img = cv2.imread(str(ROOT / "assets" / expr_rel))
    ecells = detect_expression_cells(expr_img)
    for name, (x0, y0, x1, y1) in zip(EXPRESSIONS, ecells):
        cell = grow_cell(expr_img, (x0, y0, x1, y1), -14)
        rgba = remove_background(cell, is_movement=False)
        # cabeças em busto (ombros) podem tocar a base de propósito; checa topo e laterais
        check_edges(rgba, f"{vid}/expr_{name}", "tlr")
        canvas, meta = trim_and_place(rgba, 512, 512, "expression")
        out_file = vdir / f"expr_{name}.png"
        Image.fromarray(canvas, "RGBA").save(out_file, optimize=True)
        entry["expressions"][name] = f"assets/characters/sprites/{vid}/expr_{name}.png"

    return entry


def build_audit_sheet(index: dict, variants_to_show: list[str]) -> Path:
    """Gera folha visual em fundo claro (#DCE7F3) para verificar halo, corte e alinhamento."""
    cols = 8
    cell_w, cell_h = 220, 275
    rows = len(variants_to_show)
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (218, 232, 245))
    draw = ImageDraw.Draw(sheet)

    for r, vid in enumerate(variants_to_show):
        v = index["variants"][vid]
        for c, mov in enumerate(MOVEMENTS):
            p = ROOT / v["movements"][mov]
            sp = Image.open(p).convert("RGBA").resize((cell_w - 16, cell_h - 32), Image.Resampling.LANCZOS)
            x, y = c * cell_w, r * cell_h
            # Alterna leve tom de xadrez para evidenciar transparência real
            bg = (228, 240, 224) if (r + c) % 2 == 0 else (238, 234, 222)
            draw.rectangle([x, y, x + cell_w - 1, y + cell_h - 1], fill=bg, outline=(180, 190, 200))
            sheet.paste(sp, (x + 8, y + 6), sp)
            draw.text((x + 8, y + cell_h - 22), f"{vid[:9]}:{mov}", fill=(20, 25, 35))

    out = ROOT / "out" / "qa" / "sprites_audit.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=90)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", nargs="*", help="processar só estas variantes")
    args = ap.parse_args()

    manifest = json.loads((CHAR_DIR / "manifest.json").read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    index_path = OUT_DIR / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {
        "movements": MOVEMENTS,
        "expressions": EXPRESSIONS,
        "variants": {},
    }

    selected = [v for v in manifest["variants"] if not args.only or v["id"] in args.only]
    for v in selected:
        print(f"✂  {v['id']}…", flush=True)
        index["variants"][v["id"]] = process_variant(v)

    index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    audit = build_audit_sheet(index, [v["id"] for v in selected])
    print(f"✔ {len(selected)} variante(s) recortadas → {OUT_DIR.relative_to(ROOT)}/ ({len(selected) * 14} PNGs)")
    print(f"✔ folha de auditoria: {audit.relative_to(ROOT)}")
    if CUT_WARNINGS:
        print(f"⚠ {len(CUT_WARNINGS)} sprite(s) encostam na borda do recorte — confira em {audit.relative_to(ROOT)}:")
        for w in CUT_WARNINGS:
            print(f"  - {w}")
        return 1
    print("✔ nenhum sprite encosta na borda do recorte")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
