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
import subprocess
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

ALL_SOURCES = ["acervo", "wikidata", "wikipedia", "wikimedia", "openverse", "loc", "nasa", "met", "aic", "archive", "pixabay"]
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
# o acervo do canal (assets/acervo) vem antes de qualquer site
ORDER = {k: ["acervo", *v] for k, v in ORDER.items()}
# filme (job "video": true): só fontes com vídeo de uso livre
VIDEO_ORDER = {
    "espaco": ["acervo", "nasa", "archive"],
    "generico": ["acervo", "archive", "nasa", "pixabay"],
    "objeto": ["acervo", "archive", "pixabay", "nasa"],
    "lugar": ["acervo", "archive", "pixabay", "nasa"],
}
VIDEO_DEFAULT = ["acervo", "archive", "nasa"]  # pessoa/evento/documento: nunca banco de imagens
MAX_VIDEO_MB = 300
VIDEO_CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "camada-extra" / "videos"
ACERVO = ROOT / "assets" / "acervo" / "acervo.json"
CHANNEL_URL = "https://www.youtube.com/@camadaextratv"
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

    def key(self, name: str) -> str:
        return (os.environ.get(name) or self.env.get(name, "")).strip()

    def auth(self, url: str) -> dict[str, str]:
        """Chaves opcionais (.env.local) que aumentam muito o limite de acesso; nunca são impressas."""
        host = urlparse(url).netloc
        if re.search(r"(wikimedia|wikipedia|wikidata)\.org$", host) and self.key("WIKIMEDIA_TOKEN") and "upload." not in host:
            return {"Authorization": f"Bearer {self.key('WIKIMEDIA_TOKEN')}"}
        if host == "api.openverse.org" and "/auth_tokens/" not in url:
            tok = self.openverse_token()
            return {"Authorization": f"Bearer {tok}"} if tok else {}
        return {}

    def openverse_token(self) -> str | None:
        cid, sec = self.key("OPENVERSE_CLIENT_ID"), self.key("OPENVERSE_CLIENT_SECRET")
        if not (cid and sec):
            return None
        cache = CACHE_DIR.parent / "openverse_token.json"
        if cache.exists():
            t = json.loads(cache.read_text())
            if t.get("client") == hashlib.sha1(cid.encode()).hexdigest() and t.get("exp", 0) > time.time() + 300:
                return t["token"]
        try:
            r = self.s.post("https://api.openverse.org/v1/auth_tokens/token/", timeout=TIMEOUT,
                            data={"grant_type": "client_credentials", "client_id": cid, "client_secret": sec})
            r.raise_for_status()
            j = r.json()
        except (requests.RequestException, ValueError):
            print("    … Openverse: não consegui o token (confira OPENVERSE_CLIENT_ID/SECRET e o e-mail de verificação)", flush=True)
            return None
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({"token": j["access_token"], "exp": time.time() + int(j.get("expires_in", 3600)),
                                     "client": hashlib.sha1(cid.encode()).hexdigest()}))
        cache.chmod(0o600)
        return j["access_token"]

    def get(self, url: str, **kw) -> requests.Response:
        r = None
        kw["headers"] = {**self.auth(url), **kw.get("headers", {})}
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
    video: bool = False          # filme (mp4) em vez de foto
    duration: float = 0.0        # duração do filme de origem (s), quando a fonte informa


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
    video: bool = False              # quer filme em movimento (corta um trecho sem áudio)
    clipSec: float = 6.0             # duração do trecho cortado
    clipFrom: float | None = None    # início do trecho no filme de origem (padrão: ~15% do filme)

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


def src_acervo(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    """Fotos/filmes que o canal tem (scripts/acervo_add.py). Assunto igual ao do item = confiança máxima."""
    if not ACERVO.exists():
        return []
    want = set(tokens(job.subject))
    out: list[Cand] = []
    for it in json.loads(ACERVO.read_text(encoding="utf-8")).get("items", []):
        if job.video and not it.get("video"):
            continue
        names = [it["subject"], *it.get("aliases", [])]
        exact = any(want and want <= set(tokens(n)) for n in names)
        local = ROOT / (it["video"] if job.video else it["file"])
        if not local.exists():
            continue
        out.append(Cand(
            title=it.get("title") or it["subject"], author=it.get("author") or "Arquivo do canal", source="Arquivo do canal",
            license=it.get("license") or "Uso autorizado pelo canal", url=CHANNEL_URL, download=f"file:{local}",
            text=" ".join([*names, it.get("title", ""), " ".join(it.get("tags", []))]), year=it.get("year"), entity=exact, video=job.video,
        ))
    return out


def vsrc_archive(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    for q in job.queries[:2]:
        qq = f'({q}) AND mediatype:movies AND (licenseurl:*publicdomain* OR licenseurl:*cc0* OR rights:"public domain")'
        docs = net.json("https://archive.org/advancedsearch.php", params={
            "q": qq, "fl[]": ["identifier", "title", "creator", "licenseurl", "year", "description", "subject"], "rows": 10, "output": "json",
        }).get("response", {}).get("docs", [])
        for d in docs[:6]:
            ident = d["identifier"]
            m = net.get(f"https://archive.org/metadata/{ident}")
            if m.status_code != 200:
                continue
            mp4 = [f for f in m.json().get("files", []) if f.get("name", "").lower().endswith(".mp4") and int(f.get("size", 0) or 0) > 0]
            if not mp4:
                continue
            # busca por faixa: só o trecho é baixado, então vale a melhor versão (a menor fica de reserva)
            best = max(mp4, key=lambda f: int(f["size"]))
            small = min(mp4, key=lambda f: int(f["size"]))
            out.append(Cand(
                title=clean(d.get("title")) or ident, author=clean(d.get("creator")) or "Autor desconhecido", source="Internet Archive",
                license="CC0" if "cc0" in str(d.get("licenseurl", "")).lower() else "Public domain",
                url=f"https://archive.org/details/{ident}", download=f"https://archive.org/download/{ident}/{quote(best['name'])}",
                fallback=f"https://archive.org/download/{ident}/{quote(small['name'])}" if small is not best else None,
                text=" ".join([clean(d.get("title")), clean(d.get("description"))[:500], clean(d.get("subject"))]),
                year=str(d.get("year") or "") or None, video=True, duration=float(best.get("length") or 0) if str(best.get("length", "")).replace(".", "").isdigit() else 0,
            ))
    return out


def vsrc_nasa(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    out: list[Cand] = []
    for q in job.queries[:2]:
        data = net.json("https://images-api.nasa.gov/search", params={"q": q, "media_type": "video", "page_size": 15})
        for it in (data.get("collection") or {}).get("items", [])[:8]:
            d = (it.get("data") or [{}])[0]
            nid = d.get("nasa_id", "")
            files = [x.get("href", "") for x in (net.json(f"https://images-api.nasa.gov/asset/{quote(nid)}").get("collection") or {}).get("items", [])]
            mp4s = [f.replace("http://", "https://") for pref in ("~large.mp4", "~medium.mp4", "~small.mp4", "~orig.mp4", "~mobile.mp4") for f in files if f.endswith(pref)]
            if not mp4s:
                continue
            pick = mp4s[0]
            out.append(Cand(
                title=clean(d.get("title")), author=clean(d.get("center") or "NASA"), source="NASA Image Library", license="Public domain (NASA)",
                url=f"https://images.nasa.gov/details/{quote(nid)}", download=pick, fallback=mp4s[1] if len(mp4s) > 1 else None,
                text=" ".join([clean(d.get("title")), clean(d.get("description"))[:500], " ".join(d.get("keywords") or [])]),
                year=year_of(d.get("date_created", "")), video=True,
            ))
    return out


def vsrc_pixabay(net: Net, job: Job, allow_by: bool) -> list[Cand]:
    key = (os.environ.get("PIXABAY_API_KEY") or net.env.get("PIXABAY_API_KEY", "")).strip()
    if not key or job.kind not in ("objeto", "lugar", "generico", "espaco"):
        return []
    out: list[Cand] = []
    for q in job.queries[:2]:
        data = net.json("https://pixabay.com/api/videos/", params={"key": key, "q": q[:100], "safesearch": "true", "per_page": 15, "lang": "pt"})
        for h in data.get("hits", []):
            v = h.get("videos") or {}
            src = (v.get("medium") or v.get("small") or v.get("large") or {}).get("url")
            if not src:
                continue
            out.append(Cand(
                title=h.get("tags", q), author=h.get("user") or "Pixabay", source="Pixabay", license="Pixabay Content License", url=h.get("pageURL", ""),
                download=src, text=h.get("tags", ""), video=True, duration=float(h.get("duration") or 0),
            ))
    return out


VIDEO_FN = {"acervo": src_acervo, "archive": vsrc_archive, "nasa": vsrc_nasa, "pixabay": vsrc_pixabay}

SOURCE_FN = {
    "acervo": src_acervo,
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
    seq = tokens(c.text)
    n = len(want)
    # o nome do assunto tem de aparecer JUNTO (em qualquer ordem, com no máximo 1 palavra no meio) — palavras
    # espalhadas em categorias longas não contam: "Walt Disney Concert Hall … California … State … University"
    # não é "California State University Long Beach"; um retrato do barão Wrangel não é "Wrangel Island".
    def together(words: list[str], bag: list[str]) -> bool:
        k = len(words)
        if k <= 1:
            return bool(words) and words[0] in bag
        target = sorted(words)
        for w in ((k,) if k == 2 else (k, k + 1)):  # 2 palavras: lado a lado; 3+: aceita 1 no meio
            for i in range(max(0, len(bag) - w + 1)):
                win = bag[i : i + w]
                if all(win.count(t) >= target.count(t) for t in set(target)):
                    return True
        return False
    title_seq = tokens(c.title)
    in_title = sum(1 for t in want if t in title) / n
    joined = together(want, seq)
    if job.kind == "pessoa":
        # o nome tem de aparecer junto (em qualquer ordem: "Tsutomu Yamaguchi" ou "Yamaguchi Tsutomu"), não espalhado
        windows = {tuple(sorted(seq[i : i + n])) for i in range(max(0, len(seq) - n + 1))}
        ok = tuple(sorted(want)) in windows or (n > 2 and want[-1] in have and c.score >= 0.66 and tuple(sorted(want[-2:])) in {tuple(sorted(seq[i : i + 2])) for i in range(len(seq) - 1)})
    elif job.kind in ("generico", "objeto", "espaco"):
        ok = c.score >= 0.34 or any(t in have for t in tokens(job.query))
    elif job.kind in ("evento", "documento"):
        ok = c.score >= 0.5 and c.qscore >= 0.4 and (n < 2 or joined or (n >= 3 and in_title >= 0.6))  # o acontecimento, não só o lugar
    else:
        ok = c.score >= 0.5 and (n < 2 or joined or (n >= 3 and in_title >= 0.6))
    # confiança alta só com o nome junto NO TÍTULO (ou no texto, para pessoa) e, fora de pessoa, a busca inteira presente:
    # "Hogwarts — Universal Studios Japan" não é alta para "Universal Studios Hollywood".
    best_q = max(qs, key=lambda q: frac(have, q))
    full_query = all(t in have for t in tokens(best_q))
    if job.kind == "pessoa":
        strong = ok and c.score >= 0.99
    else:
        strong = ok and c.score >= 0.99 and together(want, title_seq) and full_query and (job.kind == "lugar" or c.qscore >= 0.6)
    c.conf = "alta" if strong else "media"
    return ok


def fetch_image(net: Net, c: Cand) -> bytes | None:
    from PIL import Image  # import tardio: só quem baixa precisa do Pillow

    for url in [c.download, c.fallback]:
        if not url:
            continue
        if url.startswith("file:"):
            content = Path(url[5:]).read_bytes()
        else:
            try:
                r = net.get(url)
            except Budget:
                return None
            except requests.RequestException:
                continue
            if r.status_code != 200 or not r.headers.get("content-type", "").startswith("image"):
                continue
            content = r.content
        try:
            im = Image.open(io.BytesIO(content))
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


CA_BUNDLE = next((p for p in (os.environ.get("SSL_CERT_FILE"), os.environ.get("REQUESTS_CA_BUNDLE"), "/root/.ccr/ca-bundle.crt") if p and Path(p).exists()), None)


def ff_env() -> dict[str, str]:
    """ffmpeg lê o proxy de http_proxy (também para https)."""
    env = dict(os.environ)
    proxy = env.get("HTTPS_PROXY") or env.get("https_proxy")
    if proxy:
        env["http_proxy"] = proxy
    return env


def ff_in(src: str) -> list[str]:
    """Entrada do ffmpeg: arquivo local ou URL (com verificação TLS ativa)."""
    if src.startswith("http"):
        return ["-tls_verify", "1", *(["-ca_file", CA_BUNDLE] if CA_BUNDLE else []), "-i", src]
    return ["-i", src]


def probe_secs(src: str | Path) -> float:
    src = str(src)
    tls = ["-tls_verify", "1", *(["-ca_file", CA_BUNDLE] if CA_BUNDLE else [])] if src.startswith("http") else []
    r = subprocess.run(["ffprobe", "-v", "error", *tls, "-show_entries", "format=duration", "-of", "csv=p=0", src],
                       capture_output=True, text=True, env=ff_env(), timeout=90)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def download_capped(net: Net, url: str) -> Path | None:
    """Reserva para fontes sem busca por faixa (range): baixa inteiro, com limite de tamanho e cache."""
    VIDEO_CACHE.mkdir(parents=True, exist_ok=True)
    dst = VIDEO_CACHE / (hashlib.sha1(url.encode()).hexdigest() + ".mp4")
    if dst.exists():
        return dst
    try:
        with net.s.get(url, stream=True, timeout=TIMEOUT) as r:
            if r.status_code != 200:
                return None
            total, tmp = 0, dst.with_suffix(".part")
            with tmp.open("wb") as f:
                for chunk in r.iter_content(1 << 20):
                    total += len(chunk)
                    if total > MAX_VIDEO_MB * 1_000_000:
                        tmp.unlink(missing_ok=True)
                        print(f"    … filme maior que {MAX_VIDEO_MB} MB, pulado", flush=True)
                        return None
                    f.write(chunk)
            tmp.rename(dst)
            return dst
    except requests.RequestException:
        return None


def fetch_video(net: Net, c: Cand, job: Job, out_dir: Path, base: str) -> dict | None:
    """Corta um trecho sem áudio direto da URL (só os bytes do trecho), extrai pôster e tira de 6 quadros."""
    ff = ["ffmpeg", "-nostdin", "-y", "-v", "error"]
    mp4, poster, strip = out_dir / f"{base}.mp4", out_dir / f"{base}.jpg", out_dir / ".tiras" / f"{base}_tira.jpg"
    for url in [c.download, c.fallback]:
        if not url:
            continue
        src = url[5:] if url.startswith("file:") else url
        dur = probe_secs(src)
        if dur < 2 and src.startswith("http"):  # sem range: baixa inteiro (com limite)
            local = download_capped(net, src)
            src, dur = (str(local), probe_secs(local)) if local else (src, 0)
        if dur < 2:
            continue
        clip = min(job.clipSec, dur)
        start = job.clipFrom if job.clipFrom is not None else min(dur * 0.15, max(0.0, dur - clip))
        start = max(0.0, min(start, dur - clip))
        r = subprocess.run([*ff, "-ss", f"{start:.2f}", *ff_in(src), "-t", f"{clip:.2f}", "-an", "-vf", "scale='min(1280,iw)':-2",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)],
                           env=ff_env(), timeout=300, capture_output=True)
        if r.returncode != 0 or probe_secs(mp4) < 1:
            mp4.unlink(missing_ok=True)
            continue
        wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width", "-of", "csv=p=0", str(mp4)],
                            capture_output=True, text=True).stdout.strip()
        if wh.isdigit() and int(wh) < 480 and url == c.download and c.fallback:
            continue  # pequeno demais para o cartão de 1000 px: tenta a outra versão
        subprocess.run([*ff, "-i", str(mp4), "-frames:v", "1", "-q:v", "3", str(poster)])
        # tira com 6 quadros do filme inteiro (buscas rápidas): ajuda a escolher outro clipFrom
        strip.parent.mkdir(exist_ok=True)
        frames = []
        for i in range(6):
            fp = strip.parent / f"{base}_{i}.jpg"
            subprocess.run([*ff, "-ss", f"{dur * (i + 0.5) / 6:.2f}", *ff_in(src), "-frames:v", "1", "-vf", "scale=320:-2", "-q:v", "4", str(fp)],
                           env=ff_env(), timeout=120, capture_output=True)
            if fp.exists():
                frames.append(fp)
        if frames:
            from PIL import Image, ImageDraw

            ims = [Image.open(f) for f in frames]
            h = max(i.height for i in ims)
            sheet = Image.new("RGB", (320 * len(ims), h + 26), "#111")
            for i, im in enumerate(ims):
                sheet.paste(im, (320 * i, 0))
                ImageDraw.Draw(sheet).text((320 * i + 6, h + 6), f"{dur * (i + 0.5) / 6:.0f}s", fill="white")
            sheet.save(strip, quality=85)
            for f in frames:
                f.unlink()
        c.duration = dur
        return {"video": f"{base}.mp4", "poster": f"{base}.jpg", "sourceSec": round(dur, 1), "clipFrom": round(start, 1), "clipSec": round(clip, 1),
                "strip": f".tiras/{base}_tira.jpg" if strip.exists() else None}
    return None


def ahash(data: bytes) -> str:
    from PIL import Image

    im = Image.open(io.BytesIO(data)).convert("L").resize((8, 8))
    px = list(im.get_flattened_data() if hasattr(im, 'get_flattened_data') else im.getdata())
    avg = sum(px) / 64
    return "".join("1" if p > avg else "0" for p in px)


def run_job(net: Net, job: Job, allow_by: bool, out_dir: Path, slug: str, seen: set[str], only: list[str] | None = None,
            prev: dict | None = None) -> tuple[dict, list[dict]]:
    order = job.sources or (VIDEO_ORDER.get(job.kind, VIDEO_DEFAULT) if job.video else ORDER.get(job.kind, ORDER["generico"]))
    if only:
        order = [o for o in order if o in only]
    tried, pool = [], []
    for name in order:
        fn = (VIDEO_FN if job.video else SOURCE_FN).get(name)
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
        enough = (sum(1 for c in pool if c.tier == 0 and c.conf == "alta") >= job.count * 2
                  or sum(1 for c in pool if c.entity) >= job.count)  # acervo/verbete oficial já resolve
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
        if job.video:
            n = len(saved) + 1
            v = fetch_video(net, c, job, out_dir, f"{job.id}_{n}")
            if not v:
                continue
            saved.append({
                "file": f"episodes/{slug}/broll/{v['poster']}", "video": f"episodes/{slug}/broll/{v['video']}", "title": c.title[:200], "author": c.author,
                "source": c.source, "site": "arquivo do canal" if c.source == "Arquivo do canal" else site_of(c.url), "license": c.license, "url": c.url, "year": c.year, "confidence": c.conf,
                "sourceSec": v["sourceSec"], "clipFrom": v["clipFrom"], "clipSec": v["clipSec"],
                **({"strip": f"episodes/{slug}/broll/{v['strip']}"} if v["strip"] else {}),
            })
            print(f"  ✔ {v['video']}  [{c.license}] {site_of(c.url)} · trecho {v['clipFrom']}s+{v['clipSec']}s de {v['sourceSec']}s · {c.title[:45]}", flush=True)
            continue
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
            "file": f"episodes/{slug}/broll/{fname}", "title": c.title[:200], "author": c.author, "source": c.source, "site": "arquivo do canal" if c.source == "Arquivo do canal" else site_of(c.url),
            "license": c.license, "url": c.url, "year": c.year, "confidence": c.conf, "width": c.width, "height": c.height,
        })
        print(f"  ✔ {fname}  [{c.license}] {site_of(c.url)} · confiança {c.conf} · {c.title[:50]}", flush=True)
        time.sleep(0.5)

    status = "ok" if len(saved) >= job.count else "parcial" if saved else "faltando"
    if prev:  # segunda passada: junta o histórico e mantém só a última tentativa de cada fonte
        tried = [t for t in prev["tried"] if t["fonte"] not in {x["fonte"] for x in tried}] + tried
    failed = [t["fonte"] for t in tried if "erro" in t]
    entry = {
        "subject": job.subject, "kind": job.kind, "query": job.query, "essential": job.essential, "status": status, "video": job.video,
        # verificado=false: alguma fonte não respondeu (limite de taxa/rede) — "faltando" pode ser só falta de resposta
        "verificado": not failed, "fontesSemResposta": failed,
        "files": [s["file"] for s in saved], "confidence": [s["confidence"] for s in saved], "tried": tried, "planoB": job.planoB,
        "_saved": saved,
    }
    return entry, saved


def persist(results: dict, manifest: dict, report: dict, manifest_path: Path, report_path: Path) -> None:
    """Grava manifest.json e report.json com o que já foi baixado (chamado após cada item)."""
    for job, entry, saved in results.values():
        for s in saved:
            manifest[Path(s["file"]).name] = {k: v for k, v in s.items() if k not in ("width", "height")}
        report["items"][job.id] = {k: v for k, v in entry.items() if k != "_saved"}
    report["generatedAt"] = datetime.now().isoformat(timespec="seconds")
    for path, data in ((manifest_path, manifest), (report_path, report)):
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        tmp.replace(path)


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


def _font(size: int, bold: bool = False):
    from PIL import ImageFont

    for f in (f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",):
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size=size)


def _wrap(draw, text: str, font, width: int) -> list[str]:
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return [*lines, cur] if cur else lines


def make_sheet(report: dict, manifest: dict, out_dir: Path) -> Path | None:
    """broll/candidatas.jpg: tudo o que o inventário achou (e o que faltou), para conferir de relance."""
    from PIL import Image, ImageDraw

    TW, TH, PAD, HEAD = 360, 270, 14, 44
    rows = []
    for jid, it in report["items"].items():
        files = [manifest.get(Path(f).name, {"file": f}) for f in it["files"]]
        rows.append((jid, it, files))
    if not rows:
        return None
    cols = max(2, max(len(f) + (2 if any(x.get("strip") for x in f) else 0) for _, _, f in rows))
    W = PAD + cols * (TW + PAD)
    H = PAD + len(rows) * (HEAD + TH + 52 + PAD)
    sheet = Image.new("RGB", (W, H), "#0D1117")
    d = ImageDraw.Draw(sheet)
    f_head, f_small, f_big = _font(22, True), _font(16), _font(30, True)
    y = PAD
    colors = {"ok": "#22C55E", "parcial": "#F59E0B", "faltando": "#EF4444"}
    for jid, it, files in rows:
        tag = f"{jid} · {it['subject']} ({it['kind']}{', filme' if it.get('video') else ''}{', ESSENCIAL' if it['essential'] else ''})"
        d.text((PAD, y + 8), it["status"].upper(), fill=colors[it["status"]], font=f_head)
        d.text((PAD + 140, y + 8), tag, fill="#F4EFE6", font=f_head)
        y += HEAD
        x = PAD
        for m in files:
            path = ROOT / m["file"]
            if path.exists():
                im = Image.open(path).convert("RGB")
                im.thumbnail((TW, TH))
                sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
            if m.get("video"):
                d.rectangle([x, y, x + 110, y + 30], fill="#EF4444")
                d.text((x + 8, y + 5), "▶ FILME", fill="white", font=f_small)
            conf = m.get("confidence", "")
            d.text((x, y + TH + 6), f"{Path(m['file']).name} · {m.get('site', '')}", fill="#F4EFE6", font=f_small)
            d.text((x, y + TH + 26), f"{m.get('license', '')[:30]} · confiança {conf}", fill="#22C55E" if conf == "alta" else "#F59E0B", font=f_small)
            x += TW + PAD
        strips = [m["strip"] for m in files if m.get("strip") and (ROOT / m["strip"]).exists()]
        if strips:
            im = Image.open(ROOT / strips[0]).convert("RGB")
            im.thumbnail((TW * 2 + PAD, TH))
            sheet.paste(im, (x, y + (TH - im.height) // 2))
            d.text((x, y + TH + 6), "filme inteiro (escolha outro clipFrom)", fill="#9CA3AF", font=f_small)
        if it["status"] == "faltando":
            d.rectangle([x, y, x + TW * 2 + PAD, y + TH], outline="#EF4444", width=3)
            d.text((x + 16, y + 16), "SEM IMAGEM REAL", fill="#EF4444", font=f_big)
            plan = it.get("planoB") or "defina um plano B (sem substituto genérico)"
            for i, line in enumerate(_wrap(d, "Plano B: " + plan, f_head, TW * 2 - 20)[:6]):
                d.text((x + 16, y + 64 + i * 30), line, fill="#F4EFE6", font=f_head)
            if not it.get("verificado", True):
                d.text((x + 16, y + TH - 34), f"não verificado: {', '.join(it.get('fontesSemResposta', []))} sem resposta", fill="#F59E0B", font=f_small)
        y += TH + 52 + PAD
    out = out_dir / "candidatas.jpg"
    sheet.save(out, quality=88)
    return out


def load_jobs(args, ep: Path) -> list[Job]:
    if args.from_file:
        raw = json.loads((ep / "broll_queries.json").read_text(encoding="utf-8"))
    else:
        raw = [{"id": args.id or re.sub(r"[^a-z0-9]+", "_", norm(args.query)).strip("_")[:40], "query": args.query, "count": args.count,
                "kind": args.kind, "subject": args.subject or args.query, "essential": args.essential,
                "video": args.video, "clipSec": args.clip_sec}]
    jobs = []
    for r in raw:
        jobs.append(Job(
            id=r["id"], query=r["query"], subject=r.get("subject") or r["query"], kind=r.get("kind", "generico"), alt=r.get("alt", []),
            count=int(r.get("count", args.count)), essential=bool(r.get("essential", False)), planoB=r.get("planoB", ""),
            sources=r.get("sources") or ([args.source] if args.source not in (None, "all", "both") else None),
            video=bool(r.get("video", False)), clipSec=float(r.get("clipSec", 6)), clipFrom=r.get("clipFrom"),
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
    ap.add_argument("--video", action="store_true", help="procura filme (mp4) e corta um trecho sem áudio")
    ap.add_argument("--clip-sec", type=float, default=6.0)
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
            for extra in ("video", "strip"):
                if manifest[old].get(extra):
                    (ROOT / manifest[old][extra]).unlink(missing_ok=True)
            manifest.pop(old)
        entry, saved = run_job(net, job, not args.pd_only, out_dir, args.slug, seen)
        results[job.id] = (job, entry, saved)
        persist(results, manifest, report, manifest_path, report_path)  # se for interrompido, os créditos já estão gravados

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
            persist(results, manifest, report, manifest_path, report_path)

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
    sheet = make_sheet(report, manifest, out_dir)

    items = report["items"]
    missing = [k for k, v in items.items() if v["status"] == "faltando"]
    miss_ess = [k for k in missing if items[k]["essential"]]
    print(f"\n📦 Inventário ({report_path.relative_to(ROOT)}): {sum(v['status'] == 'ok' for v in items.values())} ok · "
          f"{sum(v['status'] == 'parcial' for v in items.values())} parcial · {len(missing)} faltando")
    for k in missing:
        unv = "" if items[k].get("verificado", True) else f" [não verificado: {', '.join(items[k]['fontesSemResposta'])} sem resposta — rode de novo mais tarde com --only {k}]"
        print(f"   ✗ {k}{' (ESSENCIAL)' if items[k]['essential'] else ''} — plano B: {items[k]['planoB'] or '(defina)'}{unv}")
    if sheet:
        print(f"   🖼  confira tudo de relance: {sheet.relative_to(ROOT)}")
    low = [f for v in items.values() for f, c in zip(v["files"], v["confidence"]) if c != "alta"]
    if low:
        print(f"   👁 confira visualmente (confiança média): {', '.join(Path(f).name for f in low)}")
    if not any(v["files"] for v in items.values()):
        return 1
    return 2 if miss_ess else 0


if __name__ == "__main__":
    sys.exit(main())
