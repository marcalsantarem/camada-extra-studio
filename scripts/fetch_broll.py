#!/usr/bin/env python3
"""Inventário de imagens reais (B-roll) — roda ANTES de montar as cenas.

Busca em várias fontes livres, confere se a imagem é mesmo do assunto e grava um
relatório dizendo o que existe e o que NÃO existe. A montagem (skill diretor +
validate_storyboard) usa esse relatório: o que faltar vira "plano B" na direção
da cena, nunca um substituto genérico.

Uso:
  python3 scripts/fetch_broll.py <slug> --from-file              # lê episodes/<slug>/broll_queries.json
  python3 scripts/fetch_broll.py <slug> --query "Tsutomu Yamaguchi" --kind pessoa [--id yamaguchi] [--count 2]
  python3 scripts/fetch_broll.py <slug> --from-file --pd-only    # só domínio público / CC0
  python3 scripts/fetch_broll.py <slug> --from-file --only yamaguchi_retrato   # refaz só um item

broll_queries.json (campos além de id/query são opcionais, mas ajudam muito):
  [{
    "id": "yamaguchi_retrato",
    "subject": "Tsutomu Yamaguchi",          # nome exato do assunto (confere relevância)
    "kind": "pessoa",                        # pessoa | lugar | objeto | evento | documento | obra | espaco | generico
    "query": "Tsutomu Yamaguchi",
    "alt": ["山口彊", "Yamaguchi hibakusha Nagasaki"],   # outras grafias, idiomas, termos de época
    "count": 2,
    "essential": true,                       # a cena depende desta imagem
    "planoB": "host conta em 3D + carimbo do nome + mapa Hiroshima→Nagasaki"
  }]

Fontes (na ordem que faz sentido para cada `kind`): Wikidata (imagem oficial do
verbete + categoria do Commons), Wikipedia pt/en (imagem do artigo, só se for livre),
Wikimedia Commons (busca + categorias), Openverse (Flickr, museus…), Library of
Congress, NASA, Met Museum, Art Institute of Chicago, Internet Archive e Pixabay
(só para objeto/lugar/genérico e com PIXABAY_API_KEY). Uma fonte fora do ar ou
bloqueada pela rede é registrada e a busca segue nas outras.

Licenças: domínio público / CC0 primeiro. Se não houver, aceita CC BY / CC BY-SA
(o vídeo mostra autor + licença na linha "Fonte"). --pd-only desliga isso.

Saída:
  episodes/<slug>/broll/<id>_<n>.jpg     (JPEG, até 2000 px de largura, verificado com Pillow)
  episodes/<slug>/broll/manifest.json    (créditos no formato do storyboard + site + confiança)
  episodes/<slug>/broll/report.json      (inventário: ok | parcial | faltando, fontes tentadas, plano B)
  assets/CREDITS.md                      (registro global de créditos)
Código de saída: 0 tudo ok · 2 falta algum item essencial · 1 nada encontrado.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import os
import re
import sys
import time
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_sfx import load_env  # noqa: E402  (mesmo leitor de .env tolerante a UTF-16)

TIMEOUT = 40
MIN_SIDE = 500
MAX_W = 2000
RETRY_WAIT = 60
SOURCE_BUDGET = 120  # s por fonte; quem estourar é registrado e a busca segue
PD_RE = re.compile(r"(public domain|^pd\b|pd-|cc0|no known restrictions|no restrictions|domínio público|pdm)", re.I)
BY_RE = re.compile(r"cc[- ]by(?![- ]?nc)(?![- ]?nd)", re.I)  # CC BY / BY-SA (nunca NC/ND)
COMMONS = "https://commons.wikimedia.org/w/api.php"

ALL_SOURCES = ["wikidata", "wikipedia", "wikimedia", "openverse", "loc", "nasa", "met", "aic", "archive", "pixabay"]
ORDER = {
    "pessoa": ["wikidata", "wikipedia", "wikimedia", "loc", "openverse", "archive"],
    "lugar": ["wikidata", "wikipedia", "wikimedia", "loc", "openverse", "nasa", "archive", "pixabay"],
    "evento": ["wikimedia", "wikipedia", "loc", "archive", "nasa", "openverse", "wikidata"],
    "documento": ["wikimedia", "loc", "archive", "wikipedia", "openverse"],
    "objeto": ["wikimedia", "wikidata", "openverse", "met", "aic", "loc", "archive", "pixabay"],
    "obra": ["met", "aic", "wikimedia", "wikidata", "openverse"],
    "espaco": ["nasa", "wikimedia", "wikidata", "openverse"],
    "generico": ["wikimedia", "openverse", "pixabay", "loc", "archive", "nasa"],
}
STOP = set("a o as os de da do das dos e em no na nos nas um uma the of and in on at to for by with la le les du des el los y von van der".split())


# ── utilidades ────────────────────────────────────────────────────────────────
def ua(env: dict[str, str]) -> str:
    contact = (os.environ.get("WIKIMEDIA_CONTACT") or env.get("WIKIMEDIA_CONTACT", "")).strip()
    return f"CamadaExtraStudio/1.1 (broll fetcher{'; ' + contact if contact else ''})"


class Budget(requests.RequestException):
    """A fonte estourou o tempo dela (taxa limitada/ocupada demais): segue para a próxima."""


CACHE_DIR = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "camada-extra" / "broll-api"
CACHE_TTL = 7 * 86400


class Net:
    def __init__(self, env: dict[str, str]):
        self.env = env
        self.s = requests.Session()
        self.s.headers["User-Agent"] = ua(env)
        self.deadline = float("inf")

    def get(self, url: str, **kw) -> requests.Response:
        r = None
        for attempt in range(3):
            if time.time() > self.deadline:
                raise Budget(f"tempo esgotado em {urlparse(url).netloc}")
            r = self.s.get(url, timeout=TIMEOUT, **kw)
            if r.status_code not in (429, 503):
                return r
            wait = min(20, int(r.headers.get("Retry-After", 0) or 0) or 5 * (attempt + 1), max(0, self.deadline - time.time()))
            print(f"    … {urlparse(url).netloc} limitou a taxa (HTTP {r.status_code}); aguardando {wait:.0f}s", flush=True)
            time.sleep(wait)
        return r

    def json(self, url: str, **kw) -> dict:
        key = hashlib.sha1(json.dumps([url, kw.get("params")], sort_keys=True, default=str).encode()).hexdigest()
        cache = CACHE_DIR / f"{key}.json"
        if cache.exists() and time.time() - cache.stat().st_mtime < CACHE_TTL:
            return json.loads(cache.read_text(encoding="utf-8"))
        data: dict = {}
        for attempt in range(3):
            r = self.get(url, **kw)
            r.raise_for_status()
            data = r.json()
            # a API da Wikimedia responde 200 com {"error": "...too-busy..."} quando a busca está sobrecarregada
            err = data.get("error") if isinstance(data, dict) else None
            if not (isinstance(err, dict) and "busy" in str(err.get("code", ""))):
                CACHE_DIR.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps(data), encoding="utf-8")
                return data
            wait = min(8 * (attempt + 1), max(0, self.deadline - time.time()))
            print(f"    … {urlparse(url).netloc}: busca ocupada; tentando de novo em {wait:.0f}s", flush=True)
            time.sleep(wait)
        raise Budget(f"{urlparse(url).netloc}: busca ocupada")


def clean(s) -> str:
    if isinstance(s, list):
        s = " ".join(str(x) for x in s)
    return html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).replace("\n", " ").strip()


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def tokens(s: str) -> list[str]:
    return [t for t in re.split(r"[^\w]+", norm(s)) if len(t) > 1 and t not in STOP]


def site_of(url: str) -> str:
    """Site principal (sem subdomínio): commons.wikimedia.org → wikimedia.org, tile.loc.gov → loc.gov."""
    host = urlparse(url).netloc.lower().split(":")[0]
    parts = [p for p in host.split(".") if p and p != "www"]
    if len(parts) >= 3 and len(parts[-1]) == 2 and parts[-2] in {"com", "gov", "org", "edu", "ac", "co", "net", "gob", "go"}:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else host


def year_of(s: str) -> str | None:
    m = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", s or "")
    return m.group(1) if m else None


@dataclass
class Cand:
    title: str
    author: str
    source: str
    license: str
    url: str          # página de origem (crédito)
    download: str
    text: str         # título + descrição + categorias, para conferir relevância
    year: str | None = None
    width: int = 0
    height: int = 0
    fallback: str | None = None  # download alternativo (miniatura) se o principal falhar
    entity: bool = False         # imagem oficial do verbete (Wikidata/Wikipedia) → alta confiança
    tier: int = 0                # 0 = PD/CC0 · 1 = CC BY/BY-SA
    conf: str = ""
    score: float = 0.0
    qscore: float = 0.0


@dataclass
class Job:
    id: str
    query: str
    subject: str
    kind: str = "generico"
    alt: list[str] = field(default_factory=list)
    count: int = 2
    essential: bool = False
    planoB: str = ""
    sources: list[str] | None = None

    @property
    def queries(self) -> list[str]:
        out: list[str] = []
        for q in [self.query, self.subject, *self.alt]:
            if q and q.strip() and q.strip() not in out:
                out.append(q.strip())
        return out


def lic_tier(lic: str, allow_by: bool) -> int | None:
    if PD_RE.search(lic or ""):
        return 0
    if allow_by and BY_RE.search(lic or ""):
        return 1
    return None


# ── Wikimedia Commons ────────────────────────────────────────────────────────
def commons_info(net: Net, titles: list[str], allow_by: bool, src: str = "Wikimedia Commons") -> list[Cand]:
    out: list[Cand] = []
    for i in range(0, len(titles), 40):
        chunk = titles[i : i + 40]
        data = net.json(COMMONS, params={
            "action": "query", "format": "json", "titles": "|".join(chunk), "prop": "imageinfo",
            "iiprop": "url|extmetadata|size|mime",
            "iiextmetadatafilter": "LicenseShortName|Artist|ObjectName|ImageDescription|DateTimeOriginal|Categories",
        })
        pages = (data.get("query") or {}).get("pages") or {}
        order = {t: n for n, t in enumerate(chunk)}
        for p in sorted(pages.values(), key=lambda p: order.get(p.get("title", ""), 999)):
            ii = (p.get("imageinfo") or [None])[0]
            if not ii:
                continue
            meta = ii.get("extmetadata") or {}
            mv = lambda k: clean((meta.get(k) or {}).get("value", ""))  # noqa: E731
            lic = mv("LicenseShortName")
            tier = lic_tier(lic, allow_by)
            if tier is None or ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff", "image/webp"):
                continue
            if min(ii.get("width", 0), ii.get("height", 0)) < MIN_SIDE:
                continue
            name = p["title"].removeprefix("File:")
            out.append(Cand(
                title=mv("ObjectName") or re.sub(r"\.\w+$", "", name), author=mv("Artist")[:120] or "Autor desconhecido",
                source=src, license=lic, url=ii.get("descriptionurl", ""), download=std_thumb(ii["url"], ii.get("width", 0)),
                fallback=std_thumb(ii["url"], ii.get("width", 0), smaller=True),
                text=" ".join([name, mv("ObjectName"), mv("ImageDescription")[:600], mv("Categories")]),
                year=year_of(mv("DateTimeOriginal")), width=ii.get("width", 0), height=ii.get("height", 0), tier=tier,
            ))
    return out


STD_WIDTHS = [1920, 1280, 960, 500]  # larguras-padrão que a Wikimedia serve do cache (https://w.wiki/GHai)


def std_thumb(orig: str, width: int, smaller: bool = False) -> str | None:
    """Miniatura num tamanho-padrão (nunca o original: a Wikimedia limita downloads de originais)."""
    m = re.match(r"(https://upload\.wikimedia\.org/wikipedia/commons)/(\w/\w\w)/([^?]+)", orig)
    if not m:
        return None if smaller else orig
    fits = [w for w in STD_WIDTHS if w < width] or [STD_WIDTHS[-1]]
    if smaller:
        fits = fits[1:]
        if not fits:
            return None
    name = m.group(3)
    suffix = ".jpg" if re.search(r"\.tiff?$", name, re.I) else ""
    return f"{m.group(1)}/thumb/{m.group(2)}/{name}/{fits[0]}px-{name}{suffix}"


def commons_search(net: Net, q: str, ns: int, limit: int) -> list[str]:
    data = net.json(COMMONS, params={
        "action": "query", "format": "json", "list": "search", "srnamespace": ns, "srlimit": limit,
        "srsearch": f"{q} filetype:bitmap" if ns == 6 else q,
    })
    if "error" in data:
        raise ValueError(data["error"].get("info"))
    return [h["title"] for h in (data.get("query") or {}).get("search", [])]


def commons_category_files(net: Net, cat: str, limit: int = 60) -> list[str]:
    data = net.json(COMMONS, params={
        "action": "query", "format": "json", "list": "categorymembers", "cmtitle": cat if cat.startswith("Category:") else f"Category:{cat}",
        "cmtype": "file", "cmlimit": limit,
    })
    return [m["title"] for m in (data.get("query") or {}).get("categorymembers", []) if re.search(r"\.(jpe?g|png|tiff?|webp)$", m["title"], re.I)]


def src_wikimedia(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    titles: list[str] = []
    for q in job.queries[:4]:
        titles += [t for t in commons_search(net, q, 6, 25) if t not in titles]
    # categorias com o nome do assunto ("Category:Tsutomu Yamaguchi") costumam ter as melhores fotos
    want = set(tokens(job.subject))
    for cat in commons_search(net, job.subject, 14, 6):
        if want and want <= set(tokens(cat)):
            titles += [t for t in commons_category_files(net, cat, 40) if t not in titles]
            if len(titles) > 120:
                break
    return commons_info(net, titles[:120], allow_by)


# ── Wikidata / Wikipedia ─────────────────────────────────────────────────────
def src_wikidata(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    api = "https://www.wikidata.org/w/api.php"
    term = job.subject if job.kind in ("pessoa", "lugar", "objeto", "obra") else job.query
    ids: list[str] = []
    for lang in ("pt", "en"):
        res = net.json(api, params={"action": "wbsearchentities", "format": "json", "search": term, "language": lang, "limit": 3, "type": "item"})
        ids += [r["id"] for r in res.get("search", []) if r["id"] not in ids]
    if not ids:
        return []
    ents = net.json(api, params={"action": "wbgetentities", "format": "json", "ids": "|".join(ids[:5]), "props": "claims|labels", "languages": "pt|en"}).get("entities", {})
    out: list[Cand] = []
    want = set(tokens(job.subject))
    for qid in ids[:5]:
        e = ents.get(qid) or {}
        label = " ".join(v.get("value", "") for v in (e.get("labels") or {}).values())
        if want and not want <= set(tokens(label)):
            continue  # outro verbete com nome parecido
        claims = e.get("claims") or {}
        is_human = any(((c.get("mainsnak") or {}).get("datavalue") or {}).get("value", {}).get("id") == "Q5" for c in claims.get("P31", []))
        if job.kind == "pessoa" and not is_human:
            continue
        val = lambda p: [((c.get("mainsnak") or {}).get("datavalue") or {}).get("value") for c in claims.get(p, [])]  # noqa: E731
        files = [f"File:{f}" for f in val("P18") if isinstance(f, str)]
        for c in commons_info(net, files, allow_by, "Wikimedia Commons"):
            c.entity, c.text = True, c.text + " " + label
            out.append(c)
        for cat in [v for v in val("P373") if isinstance(v, str)][:1]:
            out += commons_info(net, commons_category_files(net, cat, 40), allow_by)
        if out:
            break
    return out


def src_wikipedia(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    # pessoa/lugar/objeto: o verbete do assunto; evento/documento: o artigo do acontecimento (a query)
    term = job.subject if job.kind in ("pessoa", "lugar", "objeto", "obra") else job.query
    want = set(tokens(job.subject))
    for lang in ("pt", "en"):
        api = f"https://{lang}.wikipedia.org/w/api.php"
        data = net.json(api, params={
            "action": "query", "format": "json", "generator": "search", "gsrsearch": term, "gsrlimit": 2,
            "prop": "pageimages|images", "piprop": "name", "imlimit": 30, "redirects": 1,
        })
        for p in sorted(((data.get("query") or {}).get("pages") or {}).values(), key=lambda p: p.get("index", 9)):
            if want and not want <= set(tokens(p.get("title", ""))):
                continue
            lead = p.get("pageimage")
            files = ([f"File:{lead}"] if lead else []) + [i["title"] for i in p.get("images", []) if re.search(r"\.(jpe?g|png|tiff?)$", i["title"], re.I)]
            # só vale se o arquivo for livre e estiver no Commons (imagens "fair use" ficam na Wikipedia e são descartadas)
            files = ["File:" + f.split(":", 1)[1] for f in files]
            for c in commons_info(net, list(dict.fromkeys(files))[:30], allow_by):
                c.source = "Wikimedia Commons"
                c.entity = job.kind in ("pessoa", "lugar", "objeto", "obra") and bool(lead) and unquote(c.url.split("File:")[-1]).replace(" ", "_") == lead.replace(" ", "_")
                c.text += f" {p.get('title', '')}" if c.entity else ""
                out.append(c)
        if out:
            break
    return out


# ── outras fontes ────────────────────────────────────────────────────────────
def src_openverse(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    lic = "pdm,cc0" + (",by,by-sa" if allow_by else "")
    for q in job.queries[:2]:
        data = net.json("https://api.openverse.org/v1/images/", params={"q": q, "license": lic, "page_size": 20, "mature": "false"})
        for r in data.get("results", []):
            if min(r.get("width") or 9999, r.get("height") or 9999) < MIN_SIDE:
                continue
            lname = f"{'Public domain' if r.get('license') == 'pdm' else 'CC ' + r.get('license', '').upper()} {r.get('license_version') or ''}".strip()
            tier = lic_tier(lname.replace("CC CC0", "CC0"), allow_by)
            if tier is None:
                continue
            out.append(Cand(
                title=clean(r.get("title")) or q, author=clean(r.get("creator")) or "Autor desconhecido", source=f"Openverse / {r.get('source', '')}".strip(" /"),
                license=lname.replace("CC CC0", "CC0"), url=r.get("foreign_landing_url") or r.get("url"), download=r.get("url"),
                fallback=f"https://api.openverse.org/v1/images/{r['id']}/thumb/", text=" ".join([clean(r.get("title")), " ".join(t.get("name", "") for t in r.get("tags") or [])]),
                width=r.get("width") or 0, height=r.get("height") or 0, tier=tier,
            ))
    return out


def src_loc(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    for q in job.queries[:2]:
        data = net.json("https://www.loc.gov/photos/", params={"q": q, "fo": "json", "c": 25})
        for r in data.get("results", []):
            rights = clean(r.get("rights_advisory") or (r.get("item") or {}).get("rights_advisory") or r.get("rights") or "")
            if not PD_RE.search(rights):
                continue
            imgs = [u.split("#")[0] for u in r.get("image_url") or [] if "tile.loc.gov" in u or "loc.gov" in u]
            if not imgs:
                continue
            item = r.get("item") or {}
            out.append(Cand(
                title=clean(r.get("title")), author=clean(item.get("creator") or item.get("contributor_names") or "Library of Congress")[:120],
                source="Library of Congress", license="No known restrictions (Library of Congress)", url=r.get("url") or r.get("id", ""),
                download=imgs[-1], fallback=imgs[-2] if len(imgs) > 1 else None,
                text=" ".join([clean(r.get("title")), clean(r.get("description")), clean(r.get("subject"))]), year=year_of(str(r.get("date", ""))),
            ))
    return out


def src_nasa(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    for q in job.queries[:2]:
        data = net.json("https://images-api.nasa.gov/search", params={"q": q, "media_type": "image", "page_size": 25})
        for it in (data.get("collection") or {}).get("items", []):
            d = (it.get("data") or [{}])[0]
            thumb = ((it.get("links") or [{}])[0]).get("href", "")
            if not thumb:
                continue
            out.append(Cand(
                title=clean(d.get("title")), author=clean(d.get("photographer") or d.get("secondary_creator") or d.get("center") or "NASA"),
                source="NASA Image Library", license="Public domain (NASA)", url=f"https://images.nasa.gov/details/{quote(d.get('nasa_id', ''))}",
                download=thumb.replace("~thumb", "~large"), fallback=thumb.replace("~thumb", "~medium"),
                text=" ".join([clean(d.get("title")), clean(d.get("description"))[:500], " ".join(d.get("keywords") or [])]), year=year_of(d.get("date_created", "")),
            ))
    return out


def src_met(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    base = "https://collectionapi.metmuseum.org/public/collection/v1"
    ids = (net.json(f"{base}/search", params={"q": job.query, "hasImages": "true"}).get("objectIDs") or [])[:12]
    out: list[Cand] = []
    for oid in ids:
        o = net.json(f"{base}/objects/{oid}")
        if not o.get("isPublicDomain") or not o.get("primaryImage"):
            continue
        out.append(Cand(
            title=o.get("title", ""), author=o.get("artistDisplayName") or "The Met", source="The Metropolitan Museum of Art", license="CC0 (Met Open Access)",
            url=o.get("objectURL", ""), download=o["primaryImage"], fallback=o.get("primaryImageSmall"),
            text=" ".join(str(o.get(k, "")) for k in ("title", "objectName", "culture", "artistDisplayName", "tags")), year=year_of(o.get("objectDate", "")),
        ))
    return out


def src_aic(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    data = net.json("https://api.artic.edu/api/v1/artworks/search", params={
        "q": job.query, "limit": 15, "fields": "id,title,image_id,artist_display,date_display,is_public_domain,term_titles",
        "query[term][is_public_domain]": "true",
    })
    out: list[Cand] = []
    for a in data.get("data", []):
        if not a.get("image_id") or not a.get("is_public_domain"):
            continue
        out.append(Cand(
            title=a.get("title", ""), author=clean(a.get("artist_display"))[:120] or "Art Institute of Chicago", source="Art Institute of Chicago", license="CC0 (AIC)",
            url=f"https://www.artic.edu/artworks/{a['id']}", download=f"https://www.artic.edu/iiif/2/{a['image_id']}/full/1686,/0/default.jpg",
            fallback=f"https://www.artic.edu/iiif/2/{a['image_id']}/full/843,/0/default.jpg",
            text=" ".join([a.get("title", ""), " ".join(a.get("term_titles") or [])]), year=year_of(a.get("date_display", "")),
        ))
    return out


def src_archive(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    for q in job.queries[:2]:
        qq = f'({q}) AND mediatype:image AND (licenseurl:*publicdomain* OR licenseurl:*cc0* OR rights:"public domain" OR rights:"no known")'
        docs = net.json("https://archive.org/advancedsearch.php", params={
            "q": qq, "fl[]": ["identifier", "title", "creator", "licenseurl", "year", "description", "subject"], "rows": 12, "output": "json",
        }).get("response", {}).get("docs", [])
        for d in docs[:8]:
            ident = d["identifier"]
            m = net.get(f"https://archive.org/metadata/{ident}")
            if m.status_code != 200:
                continue
            files = [f for f in m.json().get("files", []) if f.get("name", "").lower().endswith((".jpg", ".jpeg", ".png")) and "thumb" not in f.get("name", "").lower()]
            if not files:
                continue
            best = max(files, key=lambda f: int(f.get("size", 0) or 0))
            lic = "CC0" if "cc0" in str(d.get("licenseurl", "")).lower() else "Public domain"
            out.append(Cand(
                title=clean(d.get("title")) or ident, author=clean(d.get("creator")) or "Autor desconhecido", source="Internet Archive", license=lic,
                url=f"https://archive.org/details/{ident}", download=f"https://archive.org/download/{ident}/{quote(best['name'])}",
                text=" ".join([clean(d.get("title")), clean(d.get("description"))[:500], clean(d.get("subject"))]), year=str(d.get("year") or "") or None,
            ))
    return out


def src_pixabay(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    key = (os.environ.get("PIXABAY_API_KEY") or net.env.get("PIXABAY_API_KEY", "")).strip()
    if not key or job.kind not in ("objeto", "lugar", "generico", "espaco"):
        return []  # foto de banco de imagens nunca representa pessoa/evento histórico
    out: list[Cand] = []
    for q in job.queries[:2]:
        data = net.json("https://pixabay.com/api/", params={"key": key, "q": q[:100], "image_type": "photo", "safesearch": "true", "per_page": 20, "lang": "pt"})
        for h in data.get("hits", []):
            out.append(Cand(
                title=h.get("tags", q), author=h.get("user") or "Pixabay", source="Pixabay", license="Pixabay Content License", url=h.get("pageURL", ""),
                download=h.get("largeImageURL") or h.get("webformatURL"), fallback=h.get("webformatURL"), text=h.get("tags", ""),
                width=h.get("imageWidth", 0), height=h.get("imageHeight", 0),
            ))
    return out


SOURCE_FN = {
    "wikidata": src_wikidata, "wikipedia": src_wikipedia, "wikimedia": src_wikimedia, "openverse": src_openverse, "loc": src_loc,
    "nasa": src_nasa, "met": src_met, "aic": src_aic, "archive": src_archive, "pixabay": src_pixabay,
}


# ── relevância, download e inventário ────────────────────────────────────────
def judge(c: Cand, job: Job) -> bool:
    """Confere se a imagem é do assunto. Pessoa exige o nome junto; o resto, a maior parte das palavras."""
    want = tokens(job.subject)
    have = set(tokens(c.text))
    # desempate: quanto da busca (query/alt) aparece na descrição — "Apollo 11 Moon landing" > "festival Apollo 11"
    title = set(tokens(c.title))
    frac = lambda bag, q: sum(t in bag for t in tokens(q)) / max(1, len(tokens(q)))  # noqa: E731
    qs = [q for q in [job.query, *job.alt] if q] or [job.subject]
    c.qscore = max((0.65 * frac(title, q) + 0.35 * frac(have, q) for q in qs), default=0)
    # época: se a busca tem ano, foto de outra época perde pontos (Nagasaki 2023 não é Nagasaki 1945)
    want_year = next((year_of(q) for q in qs if year_of(q)), None)
    got_year = c.year or year_of(c.title)
    if want_year and got_year:
        c.qscore += 0.3 if abs(int(got_year) - int(want_year)) <= 2 else -0.5 if abs(int(got_year) - int(want_year)) > 15 else 0
    if c.entity:
        c.score, c.conf = 1.0, "alta"
        return True
    if not want:
        c.score, c.conf = 0.5, "media"
        return True
    hit = sum(1 for t in want if t in have)
    c.score = hit / len(want)
    if job.kind == "pessoa":
        # o nome tem de aparecer junto (em qualquer ordem: "Tsutomu Yamaguchi" ou "Yamaguchi Tsutomu"), não espalhado
        seq = tokens(c.text)
        n = len(want)
        windows = {tuple(sorted(seq[i : i + n])) for i in range(max(0, len(seq) - n + 1))}
        ok = tuple(sorted(want)) in windows or (n > 2 and want[-1] in have and c.score >= 0.66 and tuple(sorted(want[-2:])) in {tuple(sorted(seq[i : i + 2])) for i in range(len(seq) - 1)})
    elif job.kind in ("generico", "objeto", "espaco"):
        ok = c.score >= 0.34 or any(t in have for t in tokens(job.query))
    elif job.kind in ("evento", "documento"):
        ok = c.score >= 0.5 and c.qscore >= 0.4  # o acontecimento, não só o lugar
    else:
        ok = c.score >= 0.5
    c.conf = "alta" if c.score >= 0.99 and (job.kind in ("pessoa", "lugar") or c.qscore >= 0.6) else "media"
    return ok


def fetch_image(net: Net, c: Cand) -> bytes | None:
    from PIL import Image  # import tardio: só quem baixa precisa do Pillow

    for url in [c.download, c.fallback]:
        if not url:
            continue
        try:
            r = net.get(url)
        except Budget:
            return None
        except requests.RequestException:
            continue
        if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"):
            continue
        try:
            im = Image.open(io.BytesIO(r.content))
            im.load()
        except Exception:  # noqa: BLE001 — arquivo corrompido ou não-imagem
            continue
        if min(im.size) < MIN_SIDE:
            continue
        im = im.convert("RGB")
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=90)
        c.width, c.height = im.size
        return buf.getvalue()
    return None


def ahash(data: bytes) -> str:
    from PIL import Image

    im = Image.open(io.BytesIO(data)).convert("L").resize((8, 8))
    px = list(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())
    avg = sum(px) / 64
    return "".join("1" if p > avg else "0" for p in px)


def run_job(net: Net, job: Job, allow_by: bool, out_dir: Path, slug: str, seen: set[str], only: list[str] | None = None,
            prev: dict | None = None) -> tuple[dict, list[dict]]:
    order = job.sources or ORDER.get(job.kind, ORDER["generico"])
    if only:
        order = [o for o in order if o in only]
    tried, pool = [], []
    for name in order:
        fn = SOURCE_FN.get(name)
        if not fn:
            continue
        net.deadline = time.time() + SOURCE_BUDGET
        try:
            found = fn(net, job, allow_by)
            good = [c for c in found if judge(c, job)]
            tried.append({"fonte": name, "resultados": len(found), "relevantes": len(good)})
            pool += good
            print(f"  · {name:<9} {len(found):>3} resultados, {len(good)} do assunto", flush=True)
        except Budget as e:
            tried.append({"fonte": name, "erro": f"sem resposta a tempo ({e})"})
            print(f"  · {name:<9} sem resposta a tempo (taxa limitada/ocupada)", flush=True)
        except requests.exceptions.ProxyError:
            tried.append({"fonte": name, "erro": "bloqueada pela rede"})
            print(f"  · {name:<9} bloqueada pela rede (libere o host)", flush=True)
        except (requests.RequestException, ValueError, KeyError) as e:
            tried.append({"fonte": name, "erro": f"{type(e).__name__}: {str(e)[:120]}"})
            print(f"  · {name:<9} falhou ({type(e).__name__})", flush=True)
        enough = sum(1 for c in pool if c.tier == 0 and c.conf == "alta") >= job.count * 2
        if enough:
            break

    # melhor primeiro: verbete oficial, confiança, licença mais livre, fonte mais confiável, resolução
    rank = {n: i for i, n in enumerate(order)}
    src_key = lambda c: next((i for n, i in rank.items() if n in norm(c.source).replace(" ", "")), 9)  # noqa: E731
    net.deadline = time.time() + 60 + 30 * job.count
    pool.sort(key=lambda c: (not c.entity, -round(c.score, 2), -round(c.qscore, 2), c.tier, src_key(c), -(c.width or 0)))
    saved: list[dict] = list((prev or {}).get("_saved", []))
    urls: set[str] = set()
    for c in pool:
        if len(saved) >= job.count:
            break
        if c.download in urls:
            continue
        urls.add(c.download)
        data = fetch_image(net, c)
        if not data:
            continue
        h = ahash(data)
        if h in seen:
            continue  # mesma foto já baixada (outra fonte/espelho)
        seen.add(h)
        fname = f"{job.id}_{len(saved) + 1}.jpg"
        (out_dir / fname).write_bytes(data)
        saved.append({
            "file": f"episodes/{slug}/broll/{fname}", "title": c.title[:200], "author": c.author, "source": c.source, "site": site_of(c.url),
            "license": c.license, "url": c.url, "year": c.year, "confidence": c.conf, "width": c.width, "height": c.height,
        })
        print(f"  ✔ {fname}  [{c.license}] {site_of(c.url)} · confiança {c.conf} · {c.title[:50]}", flush=True)
        time.sleep(0.5)

    status = "ok" if len(saved) >= job.count else "parcial" if saved else "faltando"
    if prev:  # segunda passada: junta o histórico e mantém só a última tentativa de cada fonte
        tried = [t for t in prev["tried"] if t["fonte"] not in {x["fonte"] for x in tried}] + tried
    failed = [t["fonte"] for t in tried if "erro" in t]
    entry = {
        "subject": job.subject, "kind": job.kind, "query": job.query, "essential": job.essential, "status": status,
        # verificado=false: alguma fonte não respondeu (limite de taxa/rede) — "faltando" pode ser só falta de resposta
        "verificado": not failed, "fontesSemResposta": failed,
        "files": [s["file"] for s in saved], "confidence": [s["confidence"] for s in saved], "tried": tried, "planoB": job.planoB,
        "_saved": saved,
    }
    return entry, saved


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


def load_jobs(args, ep: Path) -> list[Job]:
    if args.from_file:
        raw = json.loads((ep / "broll_queries.json").read_text(encoding="utf-8"))
    else:
        raw = [{"id": args.id or re.sub(r"[^a-z0-9]+", "_", norm(args.query)).strip("_")[:40], "query": args.query, "count": args.count,
                "kind": args.kind, "subject": args.subject or args.query, "essential": args.essential}]
    jobs = []
    for r in raw:
        jobs.append(Job(
            id=r["id"], query=r["query"], subject=r.get("subject") or r["query"], kind=r.get("kind", "generico"), alt=r.get("alt", []),
            count=int(r.get("count", args.count)), essential=bool(r.get("essential", False)), planoB=r.get("planoB", ""),
            sources=r.get("sources") or ([args.source] if args.source not in (None, "all", "both") else None),
        ))
    if args.only:
        jobs = [j for j in jobs if j.id in args.only.split(",")]
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--query")
    ap.add_argument("--subject", help="nome exato do assunto (padrão: a query)")
    ap.add_argument("--kind", default="generico", choices=list(ORDER))
    ap.add_argument("--id", help="prefixo do arquivo (padrão: derivado da query)")
    ap.add_argument("--count", type=int, default=2)
    ap.add_argument("--essential", action="store_true")
    ap.add_argument("--source", choices=[*ALL_SOURCES, "all", "both"], help="força uma única fonte")
    ap.add_argument("--pd-only", action="store_true", help="só domínio público / CC0 (sem CC BY)")
    ap.add_argument("--allow-cc-by", action="store_true", help=argparse.SUPPRESS)  # compatibilidade: CC BY já é o padrão de reserva
    ap.add_argument("--from-file", action="store_true")
    ap.add_argument("--only", help="ids separados por vírgula (refaz só esses itens)")
    ap.add_argument("--no-retry", action="store_true", help="sem a 2ª passada nas fontes que não responderam")
    args = ap.parse_args()
    if not args.from_file and not args.query:
        ap.error("use --query ou --from-file")
    env = load_env()
    net = Net(env)

    ep = ROOT / "episodes" / args.slug
    out_dir = ep / "broll"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path, report_path = out_dir / "manifest.json", out_dir / "report.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {"items": {}}
    seen = set()

    all_saved = []
    jobs = load_jobs(args, ep)
    results: dict[str, tuple[Job, dict, list[dict]]] = {}
    for job in jobs:
        print(f"🔎 {job.id} ({job.kind}{', essencial' if job.essential else ''}): \"{job.subject}\"", flush=True)
        for old in [k for k in manifest if k.startswith(f"{job.id}_")]:  # refazer um item substitui os arquivos dele
            (out_dir / old).unlink(missing_ok=True)
            manifest.pop(old)
        entry, saved = run_job(net, job, not args.pd_only, out_dir, args.slug, seen)
        results[job.id] = (job, entry, saved)

    # 2ª passada: fontes que não responderam (429/ocupada/rede) ganham outra chance depois de uma pausa
    retry = [jid for jid, (job, e, _) in results.items() if e["status"] != "ok" and e["fontesSemResposta"]]
    if retry and not args.no_retry:
        print(f"\n⏳ {len(retry)} item(ns) com fontes sem resposta; nova tentativa em {RETRY_WAIT}s…", flush=True)
        time.sleep(RETRY_WAIT)
        for jid in retry:
            job, e, saved = results[jid]
            print(f"🔁 {jid}: {', '.join(e['fontesSemResposta'])}", flush=True)
            e2, saved2 = run_job(net, job, not args.pd_only, out_dir, args.slug, seen, only=e["fontesSemResposta"], prev=e)
            results[jid] = (job, e2, saved2)

    for jid, (job, entry, saved) in results.items():
        entry.pop("_saved", None)
        for s in saved:
            manifest[Path(s["file"]).name] = {k: v for k, v in s.items() if k not in ("width", "height")}
        report["items"][jid] = entry
        all_saved += saved
        if entry["status"] == "faltando":
            print(f"  ✗ {jid}: nada real encontrado.{' Use o plano B: ' + job.planoB if job.planoB else ' Defina um plano B (sem substituto genérico).'}")

    report["generatedAt"] = datetime.now().isoformat(timespec="seconds")
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    append_global_credits(all_saved, args.slug)

    items = report["items"]
    missing = [k for k, v in items.items() if v["status"] == "faltando"]
    miss_ess = [k for k in missing if items[k]["essential"]]
    print(f"\n📦 Inventário ({report_path.relative_to(ROOT)}): {sum(v['status'] == 'ok' for v in items.values())} ok · "
          f"{sum(v['status'] == 'parcial' for v in items.values())} parcial · {len(missing)} faltando")
    for k in missing:
        unv = "" if items[k].get("verificado", True) else f" [não verificado: {', '.join(items[k]['fontesSemResposta'])} sem resposta — rode de novo mais tarde com --only {k}]"
        print(f"   ✗ {k}{' (ESSENCIAL)' if items[k]['essential'] else ''} — plano B: {items[k]['planoB'] or '(defina)'}{unv}")
    low = [f for v in items.values() for f, c in zip(v["files"], v["confidence"]) if c != "alta"]
    if low:
        print(f"   👁 confira visualmente (confiança média): {', '.join(Path(f).name for f in low)}")
    if not any(v["files"] for v in items.values()):
        return 1
    return 2 if miss_ess else 0


if __name__ == "__main__":
    sys.exit(main())
