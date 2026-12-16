"""Folha de QA das capas (chamada por scripts/render_thumbnail.ts).

Mostra cada variante como o público vê: 16:9 no tamanho real do feed do celular (168×94)
com o selo de duração, 16:9 a 320px, o teste de preto e branco e a capa 9:16 reduzida.
Também mede o contraste (desvio da luminância) — abaixo de ~35 a capa tende a "sumir" no feed.

    python3 scripts/thumb_qa_sheet.py <slug> episodes/<slug>/thumbnail.json
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageStat

ROOT = Path(__file__).resolve().parent.parent
BG = (13, 17, 23)
FG = (244, 239, 230)
MUTED = (140, 148, 160)


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def duration_badge(img, text="0:25"):
    d = ImageDraw.Draw(img)
    f = font(max(9, img.height // 9))
    w = d.textlength(text, font=f)
    pad = max(2, img.height // 40)
    x1, y1 = img.width - pad, img.height - pad
    d.rounded_rectangle([x1 - w - 2 * pad, y1 - f.size - pad, x1, y1], radius=pad, fill=(0, 0, 0))
    d.text((x1 - w - pad, y1 - f.size - pad // 2), text, fill=(255, 255, 255), font=f)
    return img


def main():
    slug, thumb_path = sys.argv[1], sys.argv[2]
    spec = json.loads((ROOT / thumb_path).read_text())
    out = ROOT / "out/thumbs" / slug
    rows = []
    for v in spec["variants"]:
        h = out / f"{v['id']}_16x9.png"
        vt = out / f"{v['id']}_9x16.png"
        rows.append((v, h if h.exists() else None, vt if vt.exists() else None))

    W, RH, M = 1640, 400, 24
    sheet = Image.new("RGB", (W, 90 + RH * len(rows)), BG)
    d = ImageDraw.Draw(sheet)
    d.text((M, 18), f"Capas · {slug}", fill=FG, font=font(30))
    d.text((M, 56), f"título: {spec['videoTitle']}", fill=MUTED, font=font(18))
    report = []
    for i, (v, h, vt) in enumerate(rows):
        y = 90 + i * RH
        words = " / ".join(l["text"] for l in v.get("lines", [])) or "(sem texto)"
        d.text((M, y + 6), f"[{v['id']}] {words}", fill=FG, font=font(22))
        if v.get("note"):
            d.text((M, y + 34), v["note"][:120], fill=MUTED, font=font(16))
        x = M
        yy = y + 64
        info = {"variant": v["id"]}
        if h:
            im = Image.open(h).convert("RGB")
            big = im.resize((480, 270), Image.LANCZOS)
            sheet.paste(big, (x, yy))
            d.text((x, yy + 276), "16:9 · 480px", fill=MUTED, font=font(14))
            x += 500
            bw = ImageOps.grayscale(big).convert("RGB")
            sheet.paste(bw, (x, yy))
            d.text((x, yy + 276), "teste P&B", fill=MUTED, font=font(14))
            x += 500
            feed = duration_badge(im.resize((168, 94), Image.LANCZOS))
            sheet.paste(feed, (x, yy))
            d.text((x, yy + 100), "feed real 168×94", fill=MUTED, font=font(14))
            sheet.paste(feed.resize((336, 188), Image.NEAREST), (x, yy + 124))
            d.text((x, yy + 316), "(o mesmo, ampliado 2×)", fill=MUTED, font=font(14))
            x += 356
            info["contraste_16x9"] = round(ImageStat.Stat(ImageOps.grayscale(im)).stddev[0], 1)
        if vt:
            im = Image.open(vt).convert("RGB")
            small = im.resize((180, 320), Image.LANCZOS)
            sheet.paste(small, (W - 180 - M, yy - 30))
            d.text((W - 180 - M, yy + 294), "9:16 · 180px", fill=MUTED, font=font(14))
            info["contraste_9x16"] = round(ImageStat.Stat(ImageOps.grayscale(im)).stddev[0], 1)
        report.append(info)
    dst = out / "qa_sheet.jpg"
    sheet.save(dst, quality=90)
    (out / "qa.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    for r in report:
        flags = [k for k, val in r.items() if k.startswith("contraste") and val < 35]
        print(f"  {r['variant']}: " + ", ".join(f"{k}={val}" for k, val in r.items() if k != "variant") + ("  ⚠ contraste baixo" if flags else ""))
    print(f"✔ folha de QA → out/thumbs/{slug}/qa_sheet.jpg")


if __name__ == "__main__":
    main()
