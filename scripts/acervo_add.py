#!/usr/bin/env python3
"""Acervo do canal: guarda fotos/vídeos que o canal tem e a internet não (enviados pelo dono, licenciados, próprios).

O buscador de B-roll (scripts/fetch_broll.py) consulta o acervo ANTES de qualquer site: se o assunto
estiver aqui, a imagem entra com confiança alta e a linha "Fonte: arquivo do canal".

Uso:
  python3 scripts/acervo_add.py foto.jpg --subject "Tsutomu Yamaguchi" --kind pessoa \\
      [--alias "山口彊"] [--alias "Yamaguchi Tsutomu"] [--author "Foto enviada por ..."] [--year 1945] \\
      [--license "Uso autorizado pelo canal"] [--tags "hibakusha,nagasaki"] [--note "..."]
  python3 scripts/acervo_add.py --list

Saída: assets/acervo/<assunto>_<n>.jpg (JPEG até 2000 px) e assets/acervo/acervo.json.
Vídeos (.mp4/.mov/.webm) são copiados como estão; um quadro vira o pôster <assunto>_<n>.jpg.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "assets" / "acervo"
INDEX = DIR / "acervo.json"
KINDS = ["pessoa", "lugar", "evento", "documento", "objeto", "obra", "espaco", "generico"]


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "item"


def load() -> dict:
    return json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {"items": []}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--subject")
    ap.add_argument("--kind", choices=KINDS, default="generico")
    ap.add_argument("--alias", action="append", default=[])
    ap.add_argument("--title")
    ap.add_argument("--author", default="Arquivo do canal")
    ap.add_argument("--year")
    ap.add_argument("--license", default="Uso autorizado pelo canal")
    ap.add_argument("--tags", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()

    idx = load()
    if a.list:
        for it in idx["items"]:
            print(f"{it['file']}  [{it['kind']}] {it['subject']}  ({it['license']})")
        return 0
    if not a.file or not a.subject:
        ap.error("informe o arquivo e --subject")
    src = Path(a.file)
    if not src.exists():
        sys.exit(f"não achei {src}")

    DIR.mkdir(parents=True, exist_ok=True)
    base = slugify(a.subject)
    n = 1 + sum(1 for it in idx["items"] if Path(it["file"]).stem.rsplit("_", 1)[0] == base)
    is_video = src.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv")
    poster = DIR / f"{base}_{n}.jpg"
    entry = {
        "subject": a.subject, "aliases": a.alias, "kind": a.kind, "title": a.title or a.subject, "author": a.author,
        "license": a.license, "year": a.year, "tags": [t.strip() for t in a.tags.split(",") if t.strip()],
        "added": date.today().isoformat(), "note": a.note,
    }
    if is_video:
        vid = DIR / f"{base}_{n}{src.suffix.lower()}"
        shutil.copyfile(src, vid)
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", "1", "-i", str(vid), "-frames:v", "1", "-q:v", "3", str(poster)], check=True)
        entry["video"] = str(vid.relative_to(ROOT))
    else:
        from PIL import Image

        im = Image.open(src).convert("RGB")
        if im.width > 2000:
            im = im.resize((2000, round(im.height * 2000 / im.width)), Image.LANCZOS)
        im.save(poster, "JPEG", quality=92)
    entry = {"file": str(poster.relative_to(ROOT)), **entry}
    idx["items"].append(entry)
    INDEX.write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"✔ {entry['file']}{' + ' + entry['video'] if is_video else ''}  [{a.kind}] {a.subject}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
