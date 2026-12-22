#!/usr/bin/env python3
"""Aprender com o próprio canal: puxa as métricas reais de cada Short publicado e
gera docs/aprendizados.md (o que a skill de roteiro e a de capa leem antes de criar).

Para cada vídeo do canal:
  - views, duração média, % médio assistido, likes, comentários, compartilhamentos, inscritos;
  - retenção nos 3 primeiros segundos (curva audienceWatchRatio) → força do gancho;
  - o episódio de origem (episodes/<slug>/publish.json): arco, moldura, gatilho/arquétipo
    da capa (thumbnail.json) e o texto do gancho (primeiros ~3 s das legendas).

Saídas:
  episodes/<slug>/metricas.json      (por episódio)
  docs/canal_metricas.json           (todos os vídeos)
  docs/aprendizados.md               (tabelas por arco, moldura e capa; 5 melhores e 5 piores ganchos)

  python3 scripts/yt_analytics.py [--dias-min 3] [--max 50]

Autorização: usa token_analytics.json (separado do token.json de publicação), com leitura
do canal e do YouTube Analytics. Na 1ª vez abre o navegador para autorizar — rode numa
máquina com navegador e client_secret.json. Só lê dados; não altera nada no canal.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publish_youtube import _RequestsHttp, google_auth_httplib2  # noqa: E402  (transporte com proxy)

ROOT = Path(__file__).resolve().parent.parent
CLIENT_SECRET = ROOT / "client_secret.json"
TOKEN = ROOT / "token_analytics.json"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]
# estrutura antiga → (arco, moldura), igual a ESTRUTURA_LEGADA em src/schema/storyboard.types.ts
ESTRUTURA_LEGADA = {
    "classica": ("cronologico", "nenhuma"), "prova_primeiro": ("prova_primeiro", "nenhuma"),
    "transmissao": ("cronologico", "transmissao"), "contagem": ("contagem", "nenhuma"),
    "antes_depois": ("comparacao", "nenhuma"), "fim_primeiro": ("fim_primeiro", "nenhuma"),
    "dialogo": ("cronologico", "dialogo"), "dossie": ("investigacao", "dossie"),
}
GANCHO_S = 3.0  # segundos que definem "o gancho segurou"


def autenticar() -> Credentials:
    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if creds and not creds.valid and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except RefreshError:
            creds = None
    if not creds or not creds.valid:
        if not CLIENT_SECRET.exists():
            raise SystemExit(f"Credencial não encontrada: {CLIENT_SECRET.name}")
        if not os.environ.get("DISPLAY") and sys.platform.startswith("linux"):
            raise SystemExit(
                f"Falta autorizar a leitura do Analytics ({TOKEN.name}). Rode este script uma vez numa máquina "
                "com navegador e copie o token_analytics.json gerado para a raiz do projeto."
            )
        creds = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES).run_local_server(port=0)
    TOKEN.write_text(creds.to_json(), encoding="utf-8")
    try:
        os.chmod(TOKEN, 0o600)
    except OSError:
        pass
    return creds


def clientes(creds: Credentials):
    if _RequestsHttp is not None and (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")):
        mk = lambda api, v: build(api, v, http=google_auth_httplib2.AuthorizedHttp(creds, http=_RequestsHttp()))  # noqa: E731
    else:
        mk = lambda api, v: build(api, v, credentials=creds)  # noqa: E731
    return mk("youtube", "v3"), mk("youtubeAnalytics", "v2")


def segundos(iso: str) -> float:
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0.0
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


def videos_do_canal(yt, maximo: int) -> list[dict]:
    canal = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    uploads = canal["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while len(ids) < maximo:
        r = yt.playlistItems().list(part="contentDetails", playlistId=uploads, maxResults=50, pageToken=token).execute()
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        token = r.get("nextPageToken")
        if not token:
            break
    out = []
    for k in range(0, len(ids[:maximo]), 50):
        r = yt.videos().list(part="snippet,contentDetails,status", id=",".join(ids[k : k + 50])).execute()
        out += r["items"]
    return out


def episodios_por_video() -> dict[str, str]:
    m = {}
    for p in (ROOT / "episodes").glob("*/publish.json"):
        try:
            vid = json.loads(p.read_text(encoding="utf-8")).get("videoId")
        except json.JSONDecodeError:
            continue
        if vid:
            m[vid] = p.parent.name
    return m


def info_episodio(slug: str) -> dict:
    ep = ROOT / "episodes" / slug
    info: dict = {"slug": slug}
    sb = ep / "storyboard.json"
    longo = ep / "longo.json"
    if longo.exists():  # vídeo longo: arco/moldura vêm do 1º capítulo
        lj = json.loads(longo.read_text(encoding="utf-8"))
        sb = ROOT / "episodes" / lj["capitulos"][0]["slug"] / "storyboard.json"
        cap = ROOT / "episodes" / lj["capitulos"][0]["slug"] / "audio" / "captions.json"
    if sb.exists():
        d = json.loads(sb.read_text(encoding="utf-8"))
        legado = ESTRUTURA_LEGADA.get(d.get("estrutura") or "", (None, None))
        info["arco"] = d.get("arco") or legado[0]
        info["moldura"] = d.get("moldura") or legado[1] or "nenhuma"
        info["formato"] = "longo" if longo.exists() else d.get("formato", "padrao")
    th = ep / "thumbnail.json"
    if th.exists():
        t = json.loads(th.read_text(encoding="utf-8"))
        v = next((x for x in t["variants"] if x["id"] == t.get("chosen")), t["variants"][0])
        note = v.get("note", "")
        g = re.search(r"gatilho[:\s]+([\w\- ]+)", note, re.I)
        a = re.search(r"arqu[eé]tipo[:\s]+([\w\- ]+)", note, re.I)
        info["capa_gatilho"] = g.group(1).strip().lower() if g else None
        info["capa_arquetipo"] = a.group(1).strip().lower() if a else None
        info["capa_texto"] = " ".join([l["text"] for l in v.get("lines", [])] + ([v["tag"]["text"]] if v.get("tag") else []))
        layouts = [L for L in v.get("layouts", {}).values() if L]
        info["capa_rosto"] = any((L.get("host") or {}).get("display") == "expression" for L in layouts)
    if not longo.exists():
        cap = ep / "audio" / "captions.json"
    if cap.exists():
        words = json.loads(cap.read_text(encoding="utf-8"))
        info["gancho"] = "".join(w["text"] for w in words if w["startMs"] < GANCHO_S * 1000).strip()
    elif (ep / "narration.txt").exists():
        info["gancho"] = re.split(r"(?<=[.!?])\s", (ep / "narration.txt").read_text(encoding="utf-8").strip())[0]
    return info


def metricas(yta, vid: str, inicio: str, fim: str, dur: float) -> dict:
    base = yta.reports().query(
        ids="channel==MINE", startDate=inicio, endDate=fim, filters=f"video=={vid}",
        metrics="views,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained",
    ).execute()
    m = dict(zip([h["name"] for h in base["columnHeaders"]], (base.get("rows") or [[0] * 7])[0]))
    try:
        curva = yta.reports().query(
            ids="channel==MINE", startDate=inicio, endDate=fim, filters=f"video=={vid}",
            dimensions="elapsedVideoTimeRatio", metrics="audienceWatchRatio",
        ).execute().get("rows") or []
    except Exception:  # noqa: BLE001 — vídeo novo demais para ter curva
        curva = []
    if curva and dur:
        alvo = min(GANCHO_S / dur, 1.0)
        perto = min(curva, key=lambda r: abs(r[0] - alvo))
        m["retencao_3s"] = round(perto[1], 3)
        m["retencao_fim"] = round(curva[-1][1], 3)
    return m


def tabela(rows: list[dict], chave: str, titulo: str) -> list[str]:
    grupos: dict[str, list[dict]] = {}
    for r in rows:
        grupos.setdefault(str(r.get(chave) or "—"), []).append(r)
    linhas = [f"### {titulo}", "", "| valor | vídeos | views (mediana) | % assistido (média) | retenção 3 s (média) |", "|---|---|---|---|---|"]
    for k, g in sorted(grupos.items(), key=lambda kv: -statistics.median(x["views"] for x in kv[1])):
        ret = [x["retencao_3s"] for x in g if x.get("retencao_3s") is not None]
        linhas.append(
            f"| {k} | {len(g)} | {statistics.median(x['views'] for x in g):.0f} | "
            f"{statistics.mean(x['averageViewPercentage'] for x in g):.0f}% | {(statistics.mean(ret) if ret else 0):.2f} |"
        )
    return linhas + [""]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dias-min", type=int, default=3, help="ignora vídeos públicos há menos de N dias (dados instáveis)")
    ap.add_argument("--max", type=int, default=50, help="máximo de vídeos lidos (mais recentes primeiro)")
    a = ap.parse_args()

    yt, yta = clientes(autenticar())
    por_video = episodios_por_video()
    hoje = date.today()
    rows = []
    for v in videos_do_canal(yt, a.max):
        pub = (v["status"].get("publishAt") or v["snippet"]["publishedAt"])[:10]
        if v["status"].get("privacyStatus") != "public" or (hoje - date.fromisoformat(pub)).days < a.dias_min:
            continue
        dur = segundos(v["contentDetails"]["duration"])
        m = metricas(yta, v["id"], pub, hoje.isoformat(), dur)
        r = {"videoId": v["id"], "titulo": v["snippet"]["title"], "publicado": pub, "duracao_s": dur, **m}
        slug = por_video.get(v["id"])
        if slug:
            r.update(info_episodio(slug))
            (ROOT / "episodes" / slug / "metricas.json").write_text(
                json.dumps({**r, "atualizado": datetime.now(timezone.utc).isoformat(timespec="seconds")}, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        r.setdefault("gancho", r["titulo"])
        rows.append(r)
        print(f"✔ {pub} {r['views']:>7} views  {r['averageViewPercentage']:>5.1f}%  ret3s={r.get('retencao_3s', '—')}  {r['titulo'][:50]}")

    (ROOT / "docs" / "canal_metricas.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    if not rows:
        print("Nenhum vídeo público com dados ainda.")
        return 0

    com_ret = sorted((r for r in rows if r.get("retencao_3s") is not None), key=lambda r: -r["retencao_3s"])
    md = [
        "# Aprendizados do canal (gerado por scripts/yt_analytics.py — não edite à mão)",
        "",
        f"Atualizado em {hoje:%d/%m/%Y}, {len(rows)} vídeos públicos há ≥ {a.dias_min} dias. "
        "Com menos de ~20 vídeos por grupo, trate as diferenças como pistas, não como regra.",
        "",
        "## Ganchos (retenção aos 3 s)",
        "",
        "Use o **mecanismo** dos que seguraram (nunca copie a frase) e evite o padrão dos que perderam.",
        "",
        "### 5 que mais seguraram",
        *[f"- {r['retencao_3s']:.2f} — \"{r['gancho']}\" ({r.get('arco') or '?'}; {r['titulo']})" for r in com_ret[:5]],
        "",
        "### 5 que mais perderam",
        *[f"- {r['retencao_3s']:.2f} — \"{r['gancho']}\" ({r.get('arco') or '?'}; {r['titulo']})" for r in com_ret[::-1][:5]],
        "",
        "## O que rendeu",
        "",
    ]
    do_studio = [r for r in rows if r.get("slug")]
    for chave, titulo in [("arco", "Por arco"), ("moldura", "Por moldura"), ("capa_gatilho", "Por gatilho da capa"),
                          ("capa_arquetipo", "Por arquétipo da capa"), ("capa_rosto", "Capa com rosto reagindo"),
                          ("formato", "Por formato")]:
        if do_studio:
            md += tabela(do_studio, chave, titulo)
    (ROOT / "docs" / "aprendizados.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\n→ docs/aprendizados.md ({len(rows)} vídeos; {len(do_studio)} com episódio no studio)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
