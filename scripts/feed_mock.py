"""Folha "como no feed" das variantes de capa + título, para o revisor frio.

Cada variante aparece no tamanho em que o público decide o clique (capa de Short ~180×320 na
prateleira de Shorts e thumbnail 16:9 a 168×94), com o título embaixo, rotulada X/Y/Z em ordem
embaralhada, sem nota, gatilho ou nome de variante.

    python3 scripts/feed_mock.py <slug> --titulo "Título único"
    python3 scripts/feed_mock.py <slug> --titulos "a=Título A;b=Título B;c=Título C"
    python3 scripts/feed_mock.py <slug> --sem-titulo   # teste da capa sozinha: ninguém vê o título
    → out/thumbs/<slug>/feed_cego.jpg (ou capa_sozinha.jpg) + feed_mapa.json
"""
import argparse
import json
import random
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BG, FG, MUTED = (15, 15, 15), (241, 241, 241), (170, 170, 170)
COL_W = 420


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    p = Path("/usr/share/fonts/truetype/dejavu") / name
    return ImageFont.truetype(str(p), size) if p.exists() else ImageFont.load_default()


def fit(path, w, h):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--titulo")
    ap.add_argument("--titulos", help='"a=Título;b=Outro"')
    ap.add_argument("--sem-titulo", action="store_true", help="só as capas: o revisor diz do que é o vídeo")
    a = ap.parse_args()
    thumbs = ROOT / "out/thumbs" / a.slug
    spec = json.loads((ROOT / "episodes" / a.slug / "thumbnail.json").read_text())
    titles = dict(kv.split("=", 1) for kv in (a.titulos or "").split(";") if "=" in kv)
    variants = []
    for v in spec["variants"]:
        t = "" if a.sem_titulo else titles.get(v["id"], a.titulo)
        if not t and not a.sem_titulo:
            raise SystemExit(f"sem título para a variante {v['id']} (use --titulo ou --titulos)")
        variants.append({"id": v["id"], "title": t,
                         "9x16": thumbs / f"{v['id']}_9x16.jpg", "16x9": thumbs / f"{v['id']}_16x9.jpg"})
    random.Random(a.slug).shuffle(variants)

    H = 40 + 320 + 90 + 94 + 70
    sheet = Image.new("RGB", (COL_W * len(variants), H), BG)
    d = ImageDraw.Draw(sheet)
    for i, v in enumerate(variants):
        label = "XYZW"[i]
        v["label"] = label
        x0 = i * COL_W + 20
        d.text((x0, 8), label, font=font(26), fill=(245, 158, 11))
        y = 40
        if v["9x16"].exists():
            sheet.paste(fit(v["9x16"], 180, 320), (x0, y))
            d.multiline_text((x0 + 190, y + 4), "\n".join(textwrap.wrap(v["title"], 18)[:5]), font=font(17), fill=FG, spacing=4)
        y += 330
        if v["16x9"].exists():
            sheet.paste(fit(v["16x9"], 168, 94), (x0, y + 70))
            d.multiline_text((x0 + 178, y + 70), "\n".join(textwrap.wrap(v["title"], 22)[:3]), font=font(15), fill=FG, spacing=3)
            if not a.sem_titulo:
                d.text((x0 + 178, y + 140), "Camada Extra", font=font(12, False), fill=MUTED)
    out = thumbs / ("capa_sozinha.jpg" if a.sem_titulo else "feed_cego.jpg")
    sheet.save(out, quality=90)
    (thumbs / "feed_mapa.json").write_text(json.dumps(
        [{"label": v["label"], "id": v["id"], "title": v["title"]} for v in variants], ensure_ascii=False, indent=1))
    print(f"✔ {out.relative_to(ROOT)} · mapa em feed_mapa.json (não mostre ao revisor)")


if __name__ == "__main__":
    main()
