"""Folha cega do inventário de B-roll, para o revisor frio de imagens.

Só as imagens, numeradas, em ordem embaralhada: sem nome de arquivo, assunto, site ou legenda.
O revisor descreve o que vê; depois você compara com o assunto esperado (mapa.json).

    python3 scripts/blind_broll_sheet.py <slug>
    → episodes/<slug>/broll/.cego/folha.jpg + mapa.json
"""
import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TILE = 420
COLS = 4


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    broll = ROOT / "episodes" / slug / "broll"
    report = json.loads((broll / "report.json").read_text())
    items = []
    for item_id, it in report["items"].items():
        for f in it.get("files", []):
            p = ROOT / f
            if p.suffix.lower() == ".mp4":
                p = p.with_suffix(".jpg")  # pôster do filme
            if p.exists():
                items.append({"file": str(p.relative_to(ROOT)), "item": item_id, "subject": it["subject"], "kind": it["kind"]})
    if not items:
        sys.exit("nenhuma imagem no inventário")
    random.Random(slug).shuffle(items)

    rows = (len(items) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * TILE, rows * (TILE + 50)), (13, 17, 23))
    d = ImageDraw.Draw(sheet)
    f = font(34)
    for n, it in enumerate(items, 1):
        im = Image.open(ROOT / it["file"]).convert("RGB")
        im.thumbnail((TILE - 16, TILE - 16))
        x, y = ((n - 1) % COLS) * TILE, ((n - 1) // COLS) * (TILE + 50)
        sheet.paste(im, (x + (TILE - im.width) // 2, y + 50 + (TILE - 16 - im.height) // 2))
        d.text((x + 10, y + 6), f"#{n}", font=f, fill=(245, 158, 11))
        it["n"] = n
    out = broll / ".cego"
    out.mkdir(exist_ok=True)
    sheet.save(out / "folha.jpg", quality=88)
    (out / "mapa.json").write_text(json.dumps(items, ensure_ascii=False, indent=1))
    print(f"✔ {(out / 'folha.jpg').relative_to(ROOT)} ({len(items)} imagens) · mapa em .cego/mapa.json (não mostre ao revisor)")


if __name__ == "__main__":
    main()
