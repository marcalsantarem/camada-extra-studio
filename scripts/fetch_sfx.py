#!/usr/bin/env python3
"""Monta o pack local de SFX/BGM gratuitos do Camada Extra.

Ordem das fontes para cada ID:
  1. Freesound APIv2 (só CC0) — exige FREESOUND_API_KEY no .env
  2. Pixabay Sound Effects — tentativa; se 403/Cloudflare, registra aviso e segue
  3. Kenney.nl (pacotes CC0) — tentativa; se bloqueado, segue
  4. Wikimedia Commons (arquivos de áudio CC0 / domínio público)
  5. Placeholder sintetizado via FFmpeg (marcado como "placeholder" no manifest)

Saída:
  assets/sfx/<id>.mp3, assets/bgm/<id>.mp3
  assets/sfx/manifest.json, assets/sfx/CREDITS.md

Uso:
  python3 scripts/fetch_sfx.py            # baixa só o que falta
  python3 scripts/fetch_sfx.py --force    # refaz tudo
  python3 scripts/fetch_sfx.py --only boing crash_car
"""
from __future__ import annotations

import argparse
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
SFX_DIR = ROOT / "assets" / "sfx"
BGM_DIR = ROOT / "assets" / "bgm"
CACHE_DIR = ROOT / ".cache" / "sfx"
UA = "CamadaExtraStudio/1.0 (asset fetcher)"
TIMEOUT = 30


# ----------------------------------------------------------------------------
# Catálogo
# ----------------------------------------------------------------------------
@dataclass
class Item:
    id: str
    kind: str  # "sfx" | "bgm"
    queries: list[str]
    min_dur: float
    max_dur: float
    keep_max: float  # duração máxima após o corte final (s)
    keywords: list[str] = field(default_factory=list)  # para Kenney/Wikimedia


CATALOG: list[Item] = [
    # Movimento / cortes
    Item("whoosh_fast", "sfx", ["whoosh fast", "swoosh quick", "swish"], 0.15, 2.0, 1.2, ["whoosh", "swish", "swoosh"]),
    Item("whoosh_heavy", "sfx", ["heavy whoosh", "deep whoosh", "whoosh low"], 0.4, 4.0, 2.5, ["whoosh"]),
    Item("pop_in", "sfx", ["pop cartoon", "pop mouth", "pop short"], 0.03, 1.0, 0.6, ["pop"]),
    Item("pop_out", "sfx", ["bubble pop", "cork pop", "pop pluck"], 0.03, 1.0, 0.6, ["pop", "bubble"]),
    Item("slide_whistle_up", "sfx", ["slide whistle up", "slide whistle ascending", "slide whistle"], 0.3, 4.0, 2.0, ["whistle"]),
    # Gags / reações
    Item("boing", "sfx", ["boing cartoon", "boing spring", "boing"], 0.2, 2.5, 1.5, ["boing", "spring"]),
    Item("ding_idea", "sfx", ["ding bell", "ding notification", "bell ding"], 0.2, 3.5, 2.0, ["ding", "bell"]),
    Item("record_scratch", "sfx", ["record scratch", "vinyl scratch", "turntable scratch"], 0.2, 3.0, 1.5, ["scratch"]),
    Item("vine_boom_soft", "sfx", ["boom hit deep", "cinematic boom", "bass boom impact"], 0.4, 4.0, 2.5, ["boom"]),
    Item("sweat_drop", "sfx", ["water drop", "droplet", "drip single"], 0.05, 1.5, 0.8, ["drop", "drip"]),
    Item("crowd_gasp", "sfx", ["crowd gasp", "audience gasp", "group gasp"], 0.5, 5.0, 3.0, ["gasp"]),
    Item("cash_register", "sfx", ["cash register", "cash register ching", "register ka-ching"], 0.3, 4.0, 2.5, ["cash", "register", "coin"]),
    # Ação / impacto
    Item("crash_car", "sfx", ["car crash", "car crash impact", "vehicle crash"], 0.5, 6.0, 4.0, ["crash"]),
    Item("wood_splinter", "sfx", ["wood break", "wood crack splinter", "wood snap"], 0.2, 4.0, 2.0, ["wood", "break", "crack"]),
    Item("cannon_boom", "sfx", ["cannon shot", "cannon fire", "cannon"], 0.5, 6.0, 4.0, ["cannon", "explosion"]),
    Item("fire_ignite", "sfx", ["fire ignite", "fire whoosh ignite", "match strike"], 0.3, 4.0, 2.5, ["fire", "ignite", "match"]),
    Item("metal_clang", "sfx", ["metal clang", "metal hit", "anvil hit"], 0.2, 4.0, 2.0, ["metal", "clang"]),
    Item("stamp_hit", "sfx", ["rubber stamp", "stamp paper hit", "office stamp"], 0.08, 2.0, 0.8, ["stamp"]),
    Item("tape_rewind", "sfx", ["vhs rewind", "tape rewind", "cassette rewind"], 0.6, 5.0, 1.6, ["rewind", "tape", "vhs", "cassette"]),
    Item("fuel_pour", "sfx", ["fuel pump nozzle", "liquid pouring glug", "pouring liquid"], 0.5, 6.0, 1.8, ["pour", "fuel", "liquid", "glug"]),
    Item("cash_tick", "sfx", ["counter tick fast", "mechanical counter", "odometer ticking"], 0.4, 4.0, 1.2, ["counter", "tick", "odometer"]),
    Item("camera_click", "sfx", ["camera shutter", "camera shutter click", "shutter"], 0.05, 1.5, 0.8, ["camera", "shutter", "click"]),
    # Virada / clima
    Item("sub_bass_drop", "sfx", ["sub drop", "bass drop sub", "sub boom"], 0.5, 6.0, 3.5, ["sub", "bass"]),
    Item("tension_riser", "sfx", ["tension riser", "riser cinematic", "suspense riser"], 2.0, 12.0, 8.0, ["riser", "tension"]),
    # Trilhas de fundo
    Item("bgm_quirky", "bgm", ["quirky music loop", "playful music loop", "comedy music"], 20, 300, 120, ["music", "loop"]),
    Item("bgm_mystery", "bgm", ["mystery music loop", "suspense music ambient", "dark ambient music"], 20, 300, 120, ["music", "ambient"]),
]


# ----------------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------------
def load_env() -> dict[str, str]:
    """Lê .env e .env.local (com precedência para .env.local) tolerando UTF-8, UTF-8 com BOM e UTF-16."""
    env: dict[str, str] = {}
    for name in (".env", ".env.local"):
        path = ROOT / name
        if not path.exists():
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def log(msg: str) -> None:
    print(msg, flush=True)


def http_get(url: str, retry_on: tuple[int, ...] = (), tries: int = 3, **kw) -> requests.Response:
    """GET com espera progressiva quando a fonte limita a taxa (ex.: 403/429)."""
    headers = {"User-Agent": UA, **kw.pop("headers", {})}
    for attempt in range(tries):
        r = requests.get(url, headers=headers, timeout=TIMEOUT, **kw)
        if r.status_code not in retry_on or attempt == tries - 1:
            return r
        wait = 20 * (attempt + 1)
        log(f"  … {url.split('/')[2]} limitou a taxa (HTTP {r.status_code}); aguardando {wait}s")
        time.sleep(wait)
    return r


def probe_duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True,
    )
    try:
        return round(float(out.stdout.strip()), 3)
    except ValueError:
        return 0.0


def normalize(src: Path, dst: Path, item: Item) -> None:
    """Trim de silêncio no início/fim, corte na duração máxima, fade curto,
    loudnorm e saída mp3 44.1 kHz."""
    trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.01"
    chain = [
        trim, "areverse", trim, "areverse",
        f"atrim=0:{item.keep_max}",
        f"afade=t=out:st={max(item.keep_max - 0.15, 0)}:d=0.15" if item.kind == "sfx" else f"afade=t=out:st={item.keep_max - 3}:d=3",
        "asetnsamples=n=4096",  # evita lentidão extrema do loudnorm após areverse
        # SFX mais altos que a BGM; a voz fica em -14 LUFS no pipeline de áudio
        "loudnorm=I=-16:TP=-1.5:LRA=11" if item.kind == "sfx" else "loudnorm=I=-24:TP=-2:LRA=11",
    ]
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(src), "-af", ",".join(chain),
         "-ar", "44100", "-ac", "2", "-b:a", "192k", str(dst)],
        check=True, stdin=subprocess.DEVNULL, timeout=180,
    )


# ----------------------------------------------------------------------------
# Fontes
# ----------------------------------------------------------------------------
class SourceBlocked(Exception):
    pass


def from_freesound(item: Item, key: str, used: set[str], tmp: Path) -> dict | None:
    for q in item.queries:
        params = {
            "query": q,
            "filter": f'license:"Creative Commons 0" duration:[{item.min_dur} TO {item.max_dur}]',
            "fields": "id,name,username,license,duration,num_downloads,avg_rating,url,previews",
            "page_size": 15,
            "token": key,
        }
        time.sleep(1.1)  # limite da APIv2: 60 requisições/minuto
        r = http_get("https://freesound.org/apiv2/search/text/", retry_on=(403, 429), params=params)
        if r.status_code in (401, 403):
            raise SourceBlocked(f"Freesound respondeu {r.status_code} (chave inválida?)")
        r.raise_for_status()
        results = [x for x in r.json().get("results", []) if f"freesound:{x['id']}" not in used]
        if not results:
            continue
        # Relevância da busca + popularidade: entre os 6 primeiros, o mais baixado.
        best = max(results[:6], key=lambda x: (x.get("num_downloads", 0), x.get("avg_rating", 0)))
        url = best["previews"]["preview-hq-mp3"]
        f = tmp / f"{item.id}_fs.mp3"
        f.write_bytes(http_get(url, retry_on=(403, 429)).content)
        return {
            "source": "freesound",
            "source_id": f"freesound:{best['id']}",
            "title": best["name"],
            "author": best["username"],
            "license": "CC0 1.0",
            "license_url": best["license"],
            "source_url": best["url"],
            "query": q,
            "file": f,
        }
    return None


def from_pixabay(item: Item, tmp: Path) -> dict | None:
    q = item.queries[0].replace(" ", "-")
    r = http_get(f"https://pixabay.com/sound-effects/search/{q}/", headers={"User-Agent": "Mozilla/5.0"})
    if r.status_code in (403, 429, 503) or "cf-chl" in r.text[:5000]:
        raise SourceBlocked(f"Pixabay bloqueou acesso automatizado (HTTP {r.status_code})")
    m = re.search(r'https://cdn\.pixabay\.com/(?:download/)?audio/[^"\']+\.mp3', r.text)
    if not m:
        return None
    url = m.group(0)
    f = tmp / f"{item.id}_px.mp3"
    f.write_bytes(http_get(url).content)
    return {
        "source": "pixabay", "source_id": f"pixabay:{url.rsplit('/', 1)[-1]}",
        "title": url.rsplit("/", 1)[-1], "author": "Pixabay",
        "license": "Pixabay Content License", "license_url": "https://pixabay.com/service/license-summary/",
        "source_url": url, "query": item.queries[0], "file": f,
    }


KENNEY_PACKS = ["impact-sounds", "interface-sounds", "ui-audio", "digital-audio", "sci-fi-sounds", "casino-audio"]
_kenney_files: list[tuple[str, str, bytes]] | None = None


def _kenney_index() -> list[tuple[str, str, bytes]]:
    global _kenney_files
    if _kenney_files is not None:
        return _kenney_files
    _kenney_files = []
    for pack in KENNEY_PACKS:
        cached = CACHE_DIR / f"kenney_{pack}.zip"
        if not cached.exists():
            r = http_get(f"https://kenney.nl/assets/{pack}")
            if r.status_code != 200:
                raise SourceBlocked(f"Kenney.nl respondeu HTTP {r.status_code}")
            m = re.search(r'href="([^"]+\.zip)"', r.text)
            if not m:
                continue
            z = http_get(m.group(1) if m.group(1).startswith("http") else "https://kenney.nl" + m.group(1))
            if z.status_code != 200:
                continue
            cached.parent.mkdir(parents=True, exist_ok=True)
            cached.write_bytes(z.content)
        with zipfile.ZipFile(cached) as zf:
            for n in zf.namelist():
                if n.lower().endswith((".ogg", ".wav", ".mp3")):
                    _kenney_files.append((pack, n, zf.read(n)))
    return _kenney_files


def from_kenney(item: Item, used: set[str], tmp: Path) -> dict | None:
    for pack, name, data in _kenney_index():
        base = Path(name).stem.lower()
        sid = f"kenney:{pack}/{name}"
        if sid in used or not any(k in base for k in item.keywords):
            continue
        f = tmp / f"{item.id}_kn{Path(name).suffix}"
        f.write_bytes(data)
        return {
            "source": "kenney", "source_id": sid, "title": Path(name).name, "author": "Kenney (kenney.nl)",
            "license": "CC0 1.0", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "source_url": f"https://kenney.nl/assets/{pack}", "query": ",".join(item.keywords), "file": f,
        }
    return None


def from_wikimedia(item: Item, used: set[str], tmp: Path) -> dict | None:
    api = "https://commons.wikimedia.org/w/api.php"
    for q in item.queries:
        r = http_get(api, retry_on=(429,), params={
            "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
            "gsrsearch": f"{q} filetype:audio", "gsrlimit": 10,
            "prop": "imageinfo", "iiprop": "url|extmetadata|size",
        })
        if r.status_code != 200:
            raise SourceBlocked(f"Wikimedia Commons respondeu HTTP {r.status_code}")
        pages = (r.json().get("query") or {}).get("pages") or {}
        for p in sorted(pages.values(), key=lambda p: p.get("index", 99)):
            ii = (p.get("imageinfo") or [{}])[0]
            meta = ii.get("extmetadata") or {}
            lic = (meta.get("LicenseShortName") or {}).get("value", "")
            if not re.search(r"CC0|Public domain|PD", lic, re.I):
                continue
            dur = float(ii.get("duration") or 0) or None
            if dur and not (item.min_dur <= dur <= item.max_dur * 3):
                continue
            sid = f"wikimedia:{p['title']}"
            if sid in used:
                continue
            url = ii["url"]
            f = tmp / f"{item.id}_wm{Path(url).suffix}"
            f.write_bytes(http_get(url).content)
            artist = re.sub("<[^>]+>", "", (meta.get("Artist") or {}).get("value", "")).strip() or "desconhecido"
            return {
                "source": "wikimedia", "source_id": sid, "title": p["title"], "author": artist,
                "license": lic, "license_url": (meta.get("LicenseUrl") or {}).get("value", ""),
                "source_url": ii.get("descriptionurl", url), "query": q, "file": f,
            }
    return None


# Receitas lavfi para placeholders (sons limpos e curtos, só para o teste não quebrar).
SYNTH = {
    "whoosh_fast": "anoisesrc=d=0.6:c=pink:a=0.8,bandpass=f=1800:w=1500,afade=t=in:d=0.25,afade=t=out:st=0.3:d=0.3",
    "whoosh_heavy": "anoisesrc=d=1.4:c=brown:a=0.9,lowpass=f=900,afade=t=in:d=0.6,afade=t=out:st=0.7:d=0.7",
    "pop_in": "sine=f=900:d=0.08,afade=t=out:d=0.08",
    "pop_out": "sine=f=600:d=0.08,afade=t=out:d=0.08",
    "slide_whistle_up": "aevalsrc='0.5*sin(2*PI*(500*t+700*t*t))':d=1.0",
    "boing": "aevalsrc='0.6*sin(2*PI*(180+80*sin(2*PI*12*t))*t)*exp(-3*t)':d=0.9",
    "ding_idea": "aevalsrc='0.5*sin(2*PI*1568*t)*exp(-4*t)+0.2*sin(2*PI*3136*t)*exp(-6*t)':d=1.5",
    "record_scratch": "anoisesrc=d=0.5:c=white:a=0.6,bandpass=f=2500:w=2000,vibrato=f=14:d=1",
    "vine_boom_soft": "aevalsrc='0.9*sin(2*PI*(70-30*t)*t)*exp(-2.5*t)':d=1.6",
    "sweat_drop": "aevalsrc='0.6*sin(2*PI*(1200+2500*t)*t)*exp(-25*t)':d=0.25",
    "crowd_gasp": "anoisesrc=d=1.2:c=pink:a=0.5,bandpass=f=1200:w=900,afade=t=in:d=0.3,afade=t=out:st=0.5:d=0.7",
    "cash_register": "aevalsrc='0.4*sin(2*PI*2093*t)*exp(-5*t)+0.4*sin(2*PI*2637*t)*exp(-5*t)':d=1.2",
    "crash_car": "anoisesrc=d=1.8:c=white:a=1,lowpass=f=3500,afade=t=out:st=0.05:d=1.7",
    "wood_splinter": "anoisesrc=d=0.7:c=brown:a=1,highpass=f=300,afade=t=out:st=0.02:d=0.68",
    "cannon_boom": "aevalsrc='0.9*sin(2*PI*(60-20*t)*t)*exp(-1.8*t)':d=2.2,highpass=f=25",
    "fire_ignite": "anoisesrc=d=1.2:c=pink:a=0.7,bandpass=f=900:w=800,afade=t=in:d=0.2,afade=t=out:st=0.5:d=0.7",
    "metal_clang": "aevalsrc='0.5*sin(2*PI*523*t)*exp(-3*t)+0.4*sin(2*PI*1379*t)*exp(-4*t)+0.3*sin(2*PI*2712*t)*exp(-5*t)':d=1.5",
    "camera_click": "anoisesrc=d=0.06:c=white:a=0.9,highpass=f=2000,afade=t=out:d=0.06",
    "sub_bass_drop": "aevalsrc='0.9*sin(2*PI*(90*t-30*t*t))*exp(-1.2*t)':d=2.5",
    "tension_riser": "aevalsrc='0.4*t/6*sin(2*PI*(200*t+60*t*t))':d=6",
    "bgm_quirky": "aevalsrc='0.15*sin(2*PI*262*t)*(mod(floor(t*4),2))+0.15*sin(2*PI*392*t)*(1-mod(floor(t*4),2))':d=60",
    "bgm_mystery": "aevalsrc='0.12*sin(2*PI*110*t)+0.08*sin(2*PI*164.8*t)*(0.5+0.5*sin(2*PI*0.1*t))':d=60",
}


def synth_placeholder(item: Item, tmp: Path) -> dict:
    f = tmp / f"{item.id}_synth.wav"
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi", "-i", SYNTH[item.id], "-ac", "2", "-ar", "44100", str(f)],
        check=True, stdin=subprocess.DEVNULL, timeout=120,
    )
    return {
        "source": "synth", "source_id": f"synth:{item.id}", "title": "Placeholder sintetizado (FFmpeg)",
        "author": "Camada Extra (gerado)", "license": "próprio", "license_url": "",
        "source_url": "", "query": "", "file": f,
    }


# ----------------------------------------------------------------------------
# Principal
# ----------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="refaz itens já existentes")
    ap.add_argument("--only", nargs="*", help="IDs específicos")
    args = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            log(f"ERRO: {tool} não encontrado no PATH.")
            return 1

    env = load_env()
    fs_key = env.get("FREESOUND_API_KEY", "")
    manifest_path = SFX_DIR / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"items": {}}
    items = manifest.setdefault("items", {})
    used = {v["source_id"] for v in items.values()}

    blocked: dict[str, str] = {}
    if not fs_key:
        blocked["freesound"] = "FREESOUND_API_KEY ausente no .env"

    todo = [i for i in CATALOG if not args.only or i.id in args.only]
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for item in todo:
            out_dir = SFX_DIR if item.kind == "sfx" else BGM_DIR
            dst = out_dir / f"{item.id}.mp3"
            prev = items.get(item.id)
            if dst.exists() and prev and prev["status"] == "real" and not args.force:
                log(f"= {item.id}: já existe ({prev['source']})")
                continue
            if prev:
                used.discard(prev["source_id"])

            got = None
            sources = [
                ("freesound", lambda: from_freesound(item, fs_key, used, tmp)),
                ("pixabay", lambda: from_pixabay(item, tmp)),
                ("kenney", lambda: from_kenney(item, used, tmp)),
                ("wikimedia", lambda: from_wikimedia(item, used, tmp)),
            ]
            for name, fn in sources:
                if name in blocked:
                    continue
                try:
                    got = fn()
                except SourceBlocked as e:
                    blocked[name] = str(e)
                    log(f"  ! {name}: {e} — usando próximo fallback")
                except (requests.RequestException, zipfile.BadZipFile, KeyError, ValueError) as e:
                    log(f"  ! {name} falhou para {item.id}: {e}")
                if got:
                    break
            if not got:
                got = synth_placeholder(item, tmp)

            try:
                normalize(got["file"], dst, item)
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                log(f"  ! normalização falhou para {item.id}; gerando placeholder")
                got = synth_placeholder(item, tmp)
                normalize(got["file"], dst, item)

            entry = {k: v for k, v in got.items() if k != "file"}
            entry.update({
                "id": item.id,
                "kind": item.kind,
                "path": str(dst.relative_to(ROOT)),
                "duration": probe_duration(dst),
                "status": "placeholder" if got["source"] == "synth" else "real",
            })
            items[item.id] = entry
            used.add(entry["source_id"])
            log(f"+ {item.id}: {entry['status']} via {entry['source']} ({entry['duration']}s) — {entry['title'][:60]}")
            save(manifest, manifest_path, blocked)

    save(manifest, manifest_path, blocked)


    real = [k for k, v in manifest["items"].items() if v["status"] == "real"]
    ph = [k for k, v in manifest["items"].items() if v["status"] == "placeholder"]
    log(f"\nResumo: {len(real)} reais, {len(ph)} placeholders.")
    if ph:
        log("Placeholders a substituir: " + ", ".join(ph))
        if not fs_key:
            log("Crie uma chave gratuita em https://freesound.org/apiv2/apply e adicione FREESOUND_API_KEY ao .env")
    for k, v in blocked.items():
        log(f"Fonte indisponível — {k}: {v}")
    return 0


def save(manifest: dict, manifest_path: Path, blocked: dict) -> None:
    """Grava manifest + créditos (chamado a cada item, para não perder progresso)."""
    items = manifest["items"]
    manifest["generated"] = date.today().isoformat()
    manifest["blocked_sources"] = blocked
    ordered = {i.id: items[i.id] for i in CATALOG if i.id in items}
    items.clear()
    items.update(ordered)  # mantém o mesmo objeto usado por main()
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    write_credits(manifest)


def write_credits(manifest: dict) -> None:
    lines = [
        "# Créditos de SFX e trilhas — Camada Extra",
        "",
        f"Gerado por `scripts/fetch_sfx.py` em {manifest['generated']}.",
        "CC0 não exige atribuição, mas registramos a origem de cada arquivo.",
        "",
        "| ID | Status | Fonte | Título | Autor | Licença | Link |",
        "|---|---|---|---|---|---|---|",
    ]
    for v in manifest["items"].values():
        title = v["title"].replace("|", "/")
        link = f"[link]({v['source_url']})" if v["source_url"] else "—"
        lines.append(f"| `{v['id']}` | {v['status']} | {v['source']} | {title} | {v['author']} | {v['license']} | {link} |")
    if manifest.get("blocked_sources"):
        lines += ["", "## Fontes indisponíveis na última execução", ""]
        lines += [f"- **{k}**: {v}" for k, v in manifest["blocked_sources"].items()]
    (SFX_DIR / "CREDITS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
