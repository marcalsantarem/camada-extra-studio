#!/usr/bin/env python3
"""Detector de cenas visualmente repetidas (dentro do mesmo episódio e entre episódios).

Compara dois quadros por cena (50% e 85% da duração) usando:
  - estrutura sem fundo (luminância menos borrão largo, para comparar composição e silhueta)
  - cor grossa em grade reduzida
Distância = 1 - correlação de Pearson (0 = idênticas).
Grava out/qa/<slug>/cenas_iguais.json e out/qa/<slug>/cenas_iguais.jpg (pares lado a lado).

Uso:
  python3 scripts/qa_cenas_iguais.py <slug> [outro_slug ...] [--limite 0.15]
Lê quadros de out/<slug>.mp4 (via ffmpeg ou PyAV) ou, se o mp4 ainda não existir,
de out/qa/<slug>/frames/ + index.json (gerados por qa_contact_sheet.ts).
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent


def _extrair_quadro_mp4(mp4: Path, t_sec: float, w: int = 240, h: int = 426) -> Image.Image | None:
    if shutil.which("ffmpeg"):
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t_sec):.3f}", "-i", str(mp4),
             "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True,
        )
        if r.returncode == 0 and len(r.stdout) >= w * h * 3:
            return Image.frombytes("RGB", (w, h), r.stdout[: w * h * 3])
    try:
        import av  # type: ignore

        with av.open(str(mp4)) as container:
            stream = container.streams.video[0]
            ts = int(max(0.0, t_sec) / float(stream.time_base))
            container.seek(ts, stream=stream, backward=True)
            for frame in container.decode(video=0):
                if frame.time is None or frame.time >= max(0.0, t_sec - 0.12):
                    return frame.to_image().convert("RGB").resize((w, h), Image.BILINEAR)
    except Exception:
        return None
    return None


def _assinatura(im: Image.Image) -> tuple[list[float], list[float]]:
    """Devolve (vetor de estrutura sem fundo, vetor de cor grossa), ambos normalizados."""
    g = im.convert("L").resize((24, 36), Image.BILINEAR)
    blur = g.filter(ImageFilter.GaussianBlur(radius=4))
    gp, bp = list(g.getdata()), list(blur.getdata())
    est = [float(a - b) for a, b in zip(gp, bp)]

    rgb = im.convert("RGB").resize((12, 18), Image.BILINEAR)
    cor = [float(c) for px in rgb.getdata() for c in px]
    return _norm(est), _norm(cor)


def _norm(v: list[float]) -> list[float]:
    n = len(v)
    if not n:
        return []
    m = sum(v) / n
    c = [x - m for x in v]
    mag = math.sqrt(sum(x * x for x in c))
    return [x / mag for x in c] if mag > 1e-6 else [0.0] * n


def _dist(a: tuple[list[float], list[float]], b: tuple[list[float], list[float]]) -> float:
    dot_e = sum(x * y for x, y in zip(a[0], b[0]))
    dot_c = sum(x * y for x, y in zip(a[1], b[1]))
    sim = 0.65 * dot_e + 0.35 * dot_c
    return max(0.0, min(2.0, 1.0 - sim))


def _carregar_cenas(slug: str) -> list[dict]:
    sb_path = ROOT / "episodes" / slug / "storyboard.json"
    if not sb_path.exists():
        raise SystemExit(f"não achei {sb_path}")
    sb = json.loads(sb_path.read_text(encoding="utf-8"))
    mp4 = ROOT / "out" / f"{slug}.mp4"
    qa_index = ROOT / "out" / "qa" / slug / "index.json"
    vertical = sb.get("format") == "vertical"
    tw, th = (240, 426) if vertical else (426, 240)

    frames_cache = []
    if not mp4.exists() and qa_index.exists():
        frames_cache = json.loads(qa_index.read_text(encoding="utf-8"))

    cenas = []
    for idx, s in enumerate(sb.get("scenes", [])):
        a, b = s["startMs"], s["endMs"]
        dur = max(1, b - a)
        alvos = [a + dur * 0.50, a + dur * 0.85]
        imgs = []
        sigs = []
        for t_ms in alvos:
            im = None
            if mp4.exists():
                im = _extrair_quadro_mp4(mp4, t_ms / 1000.0, tw, th)
            elif frames_cache:
                melhor = min(frames_cache, key=lambda x: abs(x["ms"] - t_ms))
                if abs(melhor["ms"] - t_ms) <= max(1200, dur * 0.45) and Path(melhor["file"]).exists():
                    im = Image.open(melhor["file"]).convert("RGB").resize((tw, th), Image.BILINEAR)
            if im is not None:
                imgs.append(im)
                sigs.append(_assinatura(im))
        if sigs:
            cenas.append({
                "slug": slug,
                "idx": idx,
                "id": s["id"],
                "sceneType": s["sceneType"],
                "startMs": a,
                "endMs": b,
                "imgs": imgs,
                "sigs": sigs,
            })
    return cenas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="+", help="episódio principal seguido opcionalmente de outros episódios para comparar")
    ap.add_argument("--limite", type=float, default=0.15, help="distância máxima para marcar repetição (padrão: 0.15)")
    args = ap.parse_args()

    principal = args.slugs[0]
    todas: list[dict] = []
    for sl in args.slugs:
        todas.extend(_carregar_cenas(sl))

    iguais = []
    parecidas = []
    for i in range(len(todas)):
        for j in range(i + 1, len(todas)):
            c1, c2 = todas[i], todas[j]
            # Ignora cenas vizinhas do mesmo episódio (ex.: loop intencional no 1º/último quadro é avisado à parte)
            if c1["slug"] == c2["slug"] and abs(c1["idx"] - c2["idx"]) <= 1:
                continue
            # Pelo menos uma cena precisa ser do episódio principal
            if c1["slug"] != principal and c2["slug"] != principal:
                continue
            d = min(_dist(s1, s2) for s1 in c1["sigs"] for s2 in c2["sigs"])
            # Loop intencional abertura <-> fecho do mesmo Short é permitido (regra do estilo)
            mesmo_loop = (
                c1["slug"] == c2["slug"]
                and c1["idx"] == 0
                and c2["idx"] == max(x["idx"] for x in todas if x["slug"] == c1["slug"])
            )
            if mesmo_loop:
                continue
            par = {
                "a": f"{c1['slug']}:{c1['id']}",
                "b": f"{c2['slug']}:{c2['id']}",
                "distancia": round(d, 4),
                "_c1": c1,
                "_c2": c2,
            }
            if d <= args.limite:
                iguais.append(par)
            elif d <= args.limite + 0.08:
                parecidas.append(par)

    iguais.sort(key=lambda x: x["distancia"])
    parecidas.sort(key=lambda x: x["distancia"])

    out_dir = ROOT / "out" / "qa" / principal
    out_dir.mkdir(parents=True, exist_ok=True)
    limpar = lambda lst: [{k: v for k, v in x.items() if not k.startswith("_")} for x in lst]
    (out_dir / "cenas_iguais.json").write_text(
        json.dumps({"slug": principal, "comparados": args.slugs, "limite": args.limite, "iguais": limpar(iguais), "parecidas": limpar(parecidas)}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    mostrar = (iguais + parecidas)[:12]
    if mostrar:
        tw, th = mostrar[0]["_c1"]["imgs"][0].size
        row_h = th + 34
        sheet = Image.new("RGB", (tw * 2 + 24, row_h * len(mostrar) + 12), (13, 17, 23))
        draw = ImageDraw.Draw(sheet)
        for k, par in enumerate(mostrar):
            y = 8 + k * row_h
            sheet.paste(par["_c1"]["imgs"][0], (8, y + 26))
            sheet.paste(par["_c2"]["imgs"][0], (tw + 16, y + 26))
            cor = (235, 70, 70) if par["distancia"] <= args.limite else (240, 185, 45)
            draw.text((10, y + 6), f"dist={par['distancia']:.3f}  |  {par['a']}   ×   {par['b']}", fill=cor)
        sheet.save(out_dir / "cenas_iguais.jpg", quality=88)

    for p in parecidas[:10]:
        print(f"⚠ parecida ({p['distancia']:.3f}): {p['a']} × {p['b']}")
    for p in iguais[:10]:
        print(f"✗ repetida ({p['distancia']:.3f}): {p['a']} × {p['b']}")
    print(f"{'✗' if iguais else '✔'} cenas_iguais ({len(todas)} cenas): {len(iguais)} repetida(s), {len(parecidas)} parecida(s)")
    return 1 if iguais else 0


if __name__ == "__main__":
    raise SystemExit(main())
