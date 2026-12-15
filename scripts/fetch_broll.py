#!/usr/bin/env python3
"""Busca B-roll histórico em Domínio Público / CC0 (Wikimedia Commons e Internet Archive).

Uso:
  python3 scripts/fetch_broll.py <slug> --query "Santos-Dumont 14-bis 1906" [--id 14bis] [--count 3]
  python3 scripts/fetch_broll.py <slug> --from-file          # lê episodes/<slug>/broll_queries.json
  python3 scripts/fetch_broll.py <slug> --query "..." --allow-cc-by   # aceita CC BY / CC BY-SA (exige crédito)

broll_queries.json: [{"id": "14bis_voo", "query": "Santos-Dumont 14-bis Bagatelle", "count": 2}]

Saída:
  episodes/<slug>/broll/<id>_<n>.jpg        (até 2000 px de largura)
  episodes/<slug>/broll/manifest.json       (créditos no formato do storyboard: title, author, source, license, url, year)
  assets/CREDITS.md                         (registro global de créditos de imagem)

Por padrão só aceita: Public domain / PD-* / CC0. Defina WIKIMEDIA_CONTACT no .env
(e-mail ou URL) para o User-Agent recomendado pela Wikimedia.
"""
from __future__ import annotations

import argparse
import html
import os
import json
import re
import sys
import time
from datetime import date
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_sfx import load_env  # noqa: E402  (mesmo leitor de .env tolerante a UTF-16)

TIMEOUT = 40
PD_RE = re.compile(r"(public domain|^pd\b|pd-|cc0|no restrictions|domínio público)", re.I)
BY_RE = re.compile(r"cc[- ]by", re.I)


def ua(env: dict[str, str]) -> str:
    contact = (os.environ.get("WIKIMEDIA_CONTACT") or env.get("WIKIMEDIA_CONTACT", "")).strip()
    return f"CamadaExtraStudio/1.0 (broll fetcher{'; ' + contact if contact else ''})"


def get(url: str, env: dict[str, str], **kw) -> requests.Response:
    for attempt in range(4):
        r = requests.get(url, headers={"User-Agent": ua(env)}, timeout=TIMEOUT, **kw)
        if r.status_code not in (429, 503):
            return r
        wait = int(r.headers.get("Retry-After", 0) or 0) or 10 * (attempt + 1)
        print(f"  … {url.split('/')[2]} limitou a taxa (HTTP {r.status_code}); aguardando {wait}s", flush=True)
        time.sleep(wait)
    return r


def clean(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def license_ok(lic: str, allow_by: bool) -> bool:
    return bool(PD_RE.search(lic)) or (allow_by and bool(BY_RE.search(lic)))


# ----------------------------------------------------------------------------
def search_wikimedia(query: str, count: int, allow_by: bool, env: dict[str, str]) -> list[dict]:
    r = get(
        "https://commons.wikimedia.org/w/api.php",
        env,
        params={
            "action": "query",
            "format": "json",
            "generator": "search",
            "gsrnamespace": 6,
            "gsrsearch": f"{query} filetype:bitmap",
            "gsrlimit": 30,
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|size|mime",
            "iiurlwidth": 2000,
        },
    )
    r.raise_for_status()
    data = r.json()
    for attempt in range(4):
        # A API pode responder 200 com {"error": ...} (ex.: cirrussearch-too-busy-error)
        if "error" not in data:
            break
        wait = 15 * (attempt + 1)
        print(f"  … Wikimedia: {data['error'].get('code')}; tentando de novo em {wait}s", flush=True)
        time.sleep(wait)
        data = get(r.url, env).json()
    if "error" in data:
        raise ValueError(f"Wikimedia: {data['error'].get('info')}")
    pages = sorted(((data.get("query") or {}).get("pages") or {}).values(), key=lambda p: p.get("index", 999))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata") or {}
        lic = clean((meta.get("LicenseShortName") or {}).get("value", ""))
        if not license_ok(lic, allow_by) or ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff"):
            continue
        if min(ii.get("width", 0), ii.get("height", 0)) < 500:
            continue
        date_s = clean((meta.get("DateTimeOriginal") or {}).get("value", ""))
        year = (re.search(r"(1[5-9]\d\d|20\d\d)", date_s) or [None])[0]
        out.append({
            "title": clean((meta.get("ObjectName") or {}).get("value", "")) or p["title"].removeprefix("File:"),
            "author": clean((meta.get("Artist") or {}).get("value", ""))[:120] or "Autor desconhecido",
            "source": "Wikimedia Commons",
            "license": lic,
            "url": ii.get("descriptionurl", ""),
            "year": year,
            "download": ii.get("thumburl") or ii["url"],
            "width": ii.get("thumbwidth") or ii.get("width"),
            "height": ii.get("thumbheight") or ii.get("height"),
        })
        if len(out) >= count:
            break
    return out


def search_archive(query: str, count: int, env: dict[str, str]) -> list[dict]:
    q = f'({query}) AND mediatype:image AND (licenseurl:*publicdomain* OR licenseurl:*cc0* OR rights:"public domain")'
    r = get(
        "https://archive.org/advancedsearch.php",
        env,
        params={"q": q, "fl[]": ["identifier", "title", "creator", "licenseurl", "year"], "rows": count * 3, "output": "json"},
    )
    r.raise_for_status()
    out = []
    for d in r.json().get("response", {}).get("docs", []):
        ident = d["identifier"]
        m = get(f"https://archive.org/metadata/{ident}", env)
        if m.status_code != 200:
            continue
        files = [f for f in m.json().get("files", []) if f.get("name", "").lower().endswith((".jpg", ".jpeg", ".png"))]
        if not files:
            continue
        best = max(files, key=lambda f: int(f.get("size", 0) or 0))
        out.append({
            "title": d.get("title", ident) if isinstance(d.get("title"), str) else ident,
            "author": (d.get("creator") if isinstance(d.get("creator"), str) else ", ".join(d.get("creator") or [])) or "Autor desconhecido",
            "source": "Internet Archive",
            "license": "Public domain" if "publicdomain" in str(d.get("licenseurl", "")) or not d.get("licenseurl") else "CC0",
            "url": f"https://archive.org/details/{ident}",
            "year": str(d.get("year", "")) or None,
            "download": f"https://archive.org/download/{ident}/{best['name']}",
        })
        if len(out) >= count:
            break
    return out


# ----------------------------------------------------------------------------
def append_global_credits(items: list[dict], slug: str) -> None:
    path = ROOT / "assets" / "CREDITS.md"
    if not path.exists():
        path.write_text(
            "# Créditos de imagens e modelos 3D — Camada Extra\n\n"
            "Registro gerado por `scripts/fetch_broll.py` (e manualmente para modelos .glb/HDRIs).\n\n"
            "| Data | Episódio | Arquivo | Título | Autor | Fonte | Licença | Link |\n|---|---|---|---|---|---|---|---|\n",
            encoding="utf-8",
        )
    existing = path.read_text(encoding="utf-8")
    rows = []
    for it in items:
        if it["file"] in existing:
            continue
        rows.append(
            f"| {date.today().isoformat()} | {slug} | `{it['file']}` | {it['title'][:80].replace('|', '/')} | {it['author'][:60].replace('|', '/')} "
            f"| {it['source']} | {it['license']} | [link]({it['url']}) |"
        )
    if rows:
        path.write_text(existing.rstrip("\n") + "\n" + "\n".join(rows) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--query")
    ap.add_argument("--id", help="prefixo do arquivo (padrão: derivado da query)")
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--source", choices=["wikimedia", "archive", "both"], default="both")
    ap.add_argument("--allow-cc-by", action="store_true")
    ap.add_argument("--from-file", action="store_true")
    args = ap.parse_args()
    env = load_env()

    ep = ROOT / "episodes" / args.slug
    out_dir = ep / "broll"
    out_dir.mkdir(parents=True, exist_ok=True)
    if args.from_file:
        jobs = json.loads((ep / "broll_queries.json").read_text(encoding="utf-8"))
    elif args.query:
        jobs = [{"id": args.id or re.sub(r"[^a-z0-9]+", "_", args.query.lower()).strip("_")[:40], "query": args.query, "count": args.count}]
    else:
        ap.error("use --query ou --from-file")

    manifest_path = out_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    saved = []
    for job in jobs:
        count = job.get("count", args.count)
        print(f"🔎 {job['id']}: \"{job['query']}\"", flush=True)
        found: list[dict] = []
        if args.source in ("wikimedia", "both"):
            try:
                found += search_wikimedia(job["query"], count, args.allow_cc_by, env)
            except (requests.RequestException, ValueError) as e:
                print(f"  ! Wikimedia falhou: {e}  (dica: defina WIKIMEDIA_CONTACT no .env)")
        if args.source in ("archive", "both") and len(found) < count:
            try:
                found += search_archive(job["query"], count - len(found), env)
            except requests.RequestException as e:
                print(f"  ! Internet Archive falhou: {e}")
        if not found:
            print("  ✗ nada em domínio público/CC0. Tente outra query (inglês/francês, nome do fotógrafo, ano).")
            continue
        for n, it in enumerate(found[:count], 1):
            ext = ".png" if it["download"].lower().endswith(".png") else ".jpg"
            fname = f"{job['id']}_{n}{ext}"
            try:
                r = get(it.pop("download"), env)
            except requests.RequestException as e:
                print(f"  ! download bloqueado/falhou para {it['url']}: {type(e).__name__}")
                continue
            if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"):
                print(f"  ! download falhou ({r.status_code}) para {it['url']}")
                continue
            (out_dir / fname).write_bytes(r.content)
            rel = f"episodes/{args.slug}/broll/{fname}"
            it["file"] = rel
            manifest[fname] = it
            saved.append(it)
            print(f"  ✔ {rel}  [{it['license']}] {it['title'][:60]} — {it['author'][:40]}")
            time.sleep(1)

    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    append_global_credits(saved, args.slug)
    print(f"\n{len(saved)} imagem(ns) salvas. Créditos em {manifest_path.relative_to(ROOT)} e assets/CREDITS.md")
    return 0 if saved else 1


if __name__ == "__main__":
    sys.exit(main())
