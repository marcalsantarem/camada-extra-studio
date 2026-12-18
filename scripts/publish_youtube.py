#!/usr/bin/env python3
"""Publicação agendada de Shorts no YouTube (@camadaextratv) — slots normais 12h, 17h e 20h30 (Brasília);
especial diário (9h) e curinga diário (15h) só com --slot.

O script:
  1. Resolve o vídeo a partir de um <slug> (out/<slug>.mp4) ou caminho/nome de arquivo .mp4.
  2. Monta título (≤ 100 chars), descrição com créditos de B-roll, tags e categoria a partir
     de episodes/<slug>/storyboard.json (quando existir), permitindo sobrescrever via CLI.
  3. Consulta a fila do canal (youtube.readonly) e calcula o próximo horário livre (7h ou 18h).
  4. Envia como privado agendado (publishAt) em blocos de 4 MB e registra em publish.json.
  5. Aplica a capa (thumbnails.set) de out/thumbs/<slug>/ quando existir — 9:16 para Shorts,
     16:9 para vídeo longo (gerada por scripts/render_thumbnail.ts). Falha na capa não
     desfaz o envio: só avisa (capa em Shorts depende da elegibilidade do canal).

Dependências (uma vez):
  pip install google-api-python-client google-auth-oauthlib tzdata

Credenciais (nunca versionar no Git):
  client_secret.json e token.json na raiz do repositório.

Uso:
  python3 scripts/publish_youtube.py <slug_ou_video.mp4> --dry-run
  python3 scripts/publish_youtube.py <slug_ou_video.mp4> [--title "Título"] [--force]
  python3 scripts/publish_youtube.py <slug> --only-thumbnail     # aplica a capa num vídeo já enviado
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

try:  # ambiente com proxy HTTP (ex.: VM): httplib2 não atravessa o proxy
    import google_auth_httplib2
    import httplib2
    import requests as _requests

    class _RequestsHttp:
        """Transporte compatível com httplib2 usando requests (respeita *_proxy)."""

        def __init__(self):
            self._session = _requests.Session()

        def request(self, uri, method="GET", body=None, headers=None, **kwargs):
            resp = self._session.request(method, uri, data=body, headers=headers or {}, timeout=120)
            info = httplib2.Response({k.lower(): v for k, v in resp.headers.items()})
            info.status = resp.status_code
            info.reason = resp.reason
            return info, resp.content

except ImportError:  # pragma: no cover
    google_auth_httplib2 = None
    httplib2 = None
    _RequestsHttp = None

ROOT = Path(__file__).resolve().parent.parent
# horários (Brasília) em que os vídeos ficam públicos, por tipo
HORARIOS = {
    "especial": [(9, 0)],   # especial diário — só com --slot especial
    "normal": [(12, 0), (17, 0), (20, 30)],  # padrão do agendamento automático
    "curinga": [(15, 0)],   # curinga diário — só com --slot curinga
}
FUSO = ZoneInfo("America/Sao_Paulo")
MARGEM_MINUTOS = 30
VIDEOS_CONSULTADOS = 50

CLIENT_SECRET = ROOT / "client_secret.json"
TOKEN = ROOT / "token.json"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]

BADGE_CATEGORY = {
    "HISTORIA": "27",   # Education
    "MISTERIOS": "27",  # Education
    "CIENCIA": "28",    # Science & Technology
}

BADGE_TAGS = {
    "HISTORIA": ["historia", "curiosidades", "shorts", "camadaextra", "fatosreais"],
    "MISTERIOS": ["misterios", "curiosidades", "shorts", "camadaextra", "fatosreais"],
    "CIENCIA": ["ciencia", "curiosidades", "shorts", "camadaextra", "explicacao"],
}


def autenticar() -> Credentials:
    creds: Credentials | None = None
    if TOKEN.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError as err:
                if not os.environ.get("DISPLAY") and sys.platform.startswith("linux"):
                    raise SystemExit(
                        f"token.json expirado ou revogado ({err}).\n"
                        "Gere um novo token.json localmente com client_secret.json ou reautentique em máquina com navegador."
                    ) from err
                creds = None
        if not creds or not creds.valid:
            if not CLIENT_SECRET.exists():
                raise SystemExit(f"Credencial não encontrada: {CLIENT_SECRET}")
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN.write_text(creds.to_json(), encoding="utf-8")
        try:
            os.chmod(TOKEN, 0o600)
        except OSError:
            pass
    return creds


def resolve_video_and_slug(target: str) -> tuple[Path, str | None]:
    """Resolve um slug ou nome/caminho de arquivo .mp4."""
    p = Path(target)
    candidates = [
        p,
        ROOT / target,
        ROOT / "out" / target,
        ROOT / "out" / f"{target}.mp4",
        ROOT / f"{target}.mp4",
    ]
    video_path = next((c.resolve() for c in candidates if c.exists() and c.is_file()), None)
    if not video_path:
        raise SystemExit(
            f"Vídeo não encontrado para '{target}'.\n"
            f"Procurei em: out/{target}.mp4, {target} e caminhos relativos à raiz."
        )
    stem = video_path.stem
    ep_dir = ROOT / "episodes" / stem
    slug = stem if (ep_dir / "storyboard.json").exists() else None
    return video_path, slug


def clean_title(raw: str) -> str:
    t = re.sub(r"\s*\(piloto[^)]*\)\s*", "", raw, flags=re.I).strip()
    if len(t) <= 100:
        return t
    return t[:97].rstrip() + "..."


def build_metadata(video_path: Path, slug: str | None, title_override: str | None, desc_override: str | None) -> dict:
    """Monta título, descrição, tags e categoria a partir do storyboard (se existir)."""
    title = title_override
    badge = "HISTORIA"

    if slug:
        sb_path = ROOT / "episodes" / slug / "storyboard.json"
        if sb_path.exists():
            sb = json.loads(sb_path.read_text(encoding="utf-8"))
            badge = sb.get("badge", "HISTORIA")
            if not title:
                title = sb.get("title") or slug.replace("-", " ").capitalize()

    if not title:
        title = video_path.stem.replace("-", " ").replace("_", " ").strip().capitalize()
    title = clean_title(title)

    if desc_override is not None:
        description = desc_override
    else:
        hashtags = "#Shorts #CamadaExtra " + (
            "#Ciencia" if badge == "CIENCIA" else "#Misterios" if badge == "MISTERIOS" else "#Historia"
        )
        description = "\n".join([
            title,
            "",
            "Acompanhe o Camada Extra (@camadaextratv) para mais histórias reais e curiosidades.",
            "",
            hashtags,
        ])

    return {
        "title": title,
        "description": description,
        "categoryId": BADGE_CATEGORY.get(badge, "27"),
        "tags": BADGE_TAGS.get(badge, ["shorts", "curiosidades", "camadaextra"]),
        "defaultLanguage": "pt-BR",
        "defaultAudioLanguage": "pt-BR",
    }


def agendamentos(youtube) -> set[datetime]:
    """Retorna os publishAt futuros já ocupados no canal."""
    canal = youtube.channels().list(part="contentDetails,snippet", mine=True).execute()
    items = canal.get("items") or []
    if not items:
        raise SystemExit("Nenhum canal do YouTube encontrado para a conta autenticada no token.json.")
    canal_nome = items[0].get("snippet", {}).get("title", "Canal")
    print(f"Canal autenticado: {canal_nome}")
    playlist = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]

    itens = (
        youtube.playlistItems()
        .list(part="contentDetails", playlistId=playlist, maxResults=VIDEOS_CONSULTADOS)
        .execute()
        .get("items", [])
    )
    ids = [i["contentDetails"]["videoId"] for i in itens]
    if not ids:
        print("Nenhum vídeo encontrado no canal.")
        return set()

    videos = youtube.videos().list(part="status,snippet", id=",".join(ids)).execute()
    agora = datetime.now(timezone.utc)
    ocupados: set[datetime] = set()
    ultimo: datetime | None = None
    titulo = ""
    for v in videos.get("items", []):
        publish_at = v["status"].get("publishAt")
        if not publish_at:
            continue
        data = datetime.fromisoformat(publish_at.replace("Z", "+00:00"))
        if data > agora:
            ocupados.add(data.astimezone(FUSO))
            if ultimo is None or data > ultimo:
                ultimo = data
                titulo = v["snippet"]["title"]

    if ultimo:
        print(f"Último agendado: '{titulo}' em {ultimo.astimezone(FUSO):%d/%m/%Y %H:%M} (Brasília)")
    else:
        print("Nenhum vídeo agendado no futuro no momento.")
    return ocupados


def proximo_horario(depois_de: datetime, ocupados: set[datetime] | None = None, slot: str = "normal") -> datetime:
    """Primeiro horário do tipo 'slot' em HORARIOS depois de 'depois_de' que não esteja ocupado."""
    base = depois_de.astimezone(FUSO)
    ocupados = ocupados or set()
    dia = base.date()
    for _ in range(366):
        for h, m in sorted(HORARIOS[slot]):
            candidato = datetime(dia.year, dia.month, dia.day, h, m, tzinfo=FUSO)
            if candidato > base and candidato not in ocupados:
                return candidato
        dia += timedelta(days=1)
    raise RuntimeError("Não achei horário livre.")


def resolve_thumbnail(slug: str | None, escolha: str | None) -> Path | None:
    """auto → out/thumbs/<slug>/<variante escolhida>_<9x16|16x9>.jpg; none → sem capa; senão, caminho."""
    if escolha == "none":
        return None
    if escolha and escolha != "auto":
        p = Path(escolha)
        if not p.is_absolute():
            p = ROOT / p
        if not p.exists():
            raise SystemExit(f"Capa não encontrada: {p}")
        return p
    if not slug:
        return None
    spec_path = ROOT / "episodes" / slug / "thumbnail.json"
    if not spec_path.exists():
        return None
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    variante = spec.get("chosen") or spec["variants"][0]["id"]
    sb_path = ROOT / "episodes" / slug / "storyboard.json"
    vertical = True
    if sb_path.exists():
        vertical = json.loads(sb_path.read_text(encoding="utf-8")).get("format", "vertical") == "vertical"
    ordem = ["9x16", "16x9"] if vertical else ["16x9"]
    for fmt in ordem:
        p = ROOT / "out" / "thumbs" / slug / f"{variante}_{fmt}.jpg"
        if p.exists():
            return p
    return None


def aplicar_capa(youtube, video_id: str, capa: Path) -> bool:
    tamanho = capa.stat().st_size
    if tamanho > 2 * 1024 * 1024:
        print(f"⚠ Capa com {tamanho // 1024} KB (> 2 MB): reexporte em JPG menor.")
        return False
    try:
        youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(capa), mimetype="image/jpeg")).execute()
    except Exception as e:  # noqa: BLE001 — capa é opcional, não derruba a publicação
        print(f"⚠ Capa não aplicada ({capa.name}): {e}")
        return False
    print(f"✔ Capa aplicada: {capa.relative_to(ROOT) if capa.is_relative_to(ROOT) else capa}")
    return True


def enviar(youtube, caminho: Path, meta: dict, quando: datetime) -> dict:
    corpo = {
        "snippet": {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta["tags"],
            "categoryId": meta["categoryId"],
            "defaultLanguage": meta["defaultLanguage"],
            "defaultAudioLanguage": meta["defaultAudioLanguage"],
        },
        "status": {
            "privacyStatus": "private",
            "publishAt": quando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "selfDeclaredMadeForKids": False,
        },
    }
    media = MediaFileUpload(str(caminho), mimetype="video/mp4", chunksize=4 * 1024 * 1024, resumable=True)
    pedido = youtube.videos().insert(part="snippet,status", body=corpo, media_body=media)

    resposta = None
    while resposta is None:
        status, resposta = pedido.next_chunk()
        if status:
            print(f"Enviando... {int(status.progress() * 100)}%", flush=True)

    video_id = resposta["id"]
    url = f"https://youtu.be/{video_id}"
    print(f"✔ Publicado e agendado: {url}")
    print(f"  Fica público em {quando:%d/%m/%Y às %H:%M} (Brasília)")
    return {
        "videoId": video_id,
        "url": url,
        "title": meta["title"],
        "publishAt": corpo["status"]["publishAt"],
        "publishAtBrasilia": quando.strftime("%Y-%m-%d %H:%M %Z"),
        "file": str(caminho.relative_to(ROOT)) if caminho.is_relative_to(ROOT) else str(caminho),
        "uploadedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="slug do episódio (ex.: caneta-emagrecedora) ou caminho/nome do arquivo .mp4")
    ap.add_argument("--title", help="sobrescreve o título escolhido (máx. 100 caracteres)")
    ap.add_argument("--description", help="sobrescreve a descrição completa")
    ap.add_argument("--dry-run", action="store_true", help="simula metadados e próximo horário sem enviar o vídeo")
    ap.add_argument("--slot", choices=list(HORARIOS), default="normal",
                    help="tipo de horário: normal (12h, 17h, 20h30 — padrão), especial (9h) ou curinga (15h)")
    ap.add_argument("--force", action="store_true", help="permite reenviar mesmo se episodes/<slug>/publish.json já existir")
    ap.add_argument("--thumbnail", default="auto", help="auto (padrão: out/thumbs/<slug>/), none, ou caminho de um .jpg")
    ap.add_argument("--only-thumbnail", action="store_true", help="só aplica a capa ao vídeo já registrado em publish.json")
    args = ap.parse_args()

    if args.only_thumbnail:
        slug = args.target
        pub_record = ROOT / "episodes" / slug / "publish.json"
        if not pub_record.exists():
            raise SystemExit(f"Sem publish.json para '{slug}': envie o vídeo primeiro.")
        registro = json.loads(pub_record.read_text(encoding="utf-8"))
        capa = resolve_thumbnail(slug, args.thumbnail)
        if not capa:
            raise SystemExit(f"Nenhuma capa em out/thumbs/{slug}/ — rode: npx tsx scripts/render_thumbnail.ts {slug}")
        print(f"Vídeo : {registro['url']}\nCapa  : {capa.relative_to(ROOT) if capa.is_relative_to(ROOT) else capa}")
        if args.dry_run:
            print("[DRY-RUN] Nenhuma capa foi enviada.")
            return 0
        creds = autenticar()
        if _RequestsHttp is not None and (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")):
            http = google_auth_httplib2.AuthorizedHttp(creds, http=_RequestsHttp())
            youtube = build("youtube", "v3", http=http)
        else:
            youtube = build("youtube", "v3", credentials=creds)
        if aplicar_capa(youtube, registro["videoId"], capa):
            registro["thumbnail"] = str(capa.relative_to(ROOT)) if capa.is_relative_to(ROOT) else str(capa)
            pub_record.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0

    video_path, slug = resolve_video_and_slug(args.target)
    pub_record = (ROOT / "episodes" / slug / "publish.json") if slug else None
    if pub_record and pub_record.exists() and not args.force and not args.dry_run:
        prev = json.loads(pub_record.read_text(encoding="utf-8"))
        raise SystemExit(
            f"O episódio '{slug}' já foi enviado em {prev.get('uploadedAt')} → {prev.get('url')}.\n"
            "Use --force se realmente quiser enviar novamente."
        )

    meta = build_metadata(video_path, slug, args.title, args.description)
    creds = autenticar()
    if _RequestsHttp is not None and (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")):
        http = google_auth_httplib2.AuthorizedHttp(creds, http=_RequestsHttp())
        youtube = build("youtube", "v3", http=http)
    else:
        youtube = build("youtube", "v3", credentials=creds)

    minimo = datetime.now(timezone.utc) + timedelta(minutes=MARGEM_MINUTOS)
    ocupados = agendamentos(youtube)
    quando = proximo_horario(minimo, ocupados, args.slot)

    print(f"Arquivo   : {video_path}")
    print(f"Título    : {meta['title']} ({len(meta['title'])}/100)")
    print(f"Categoria : {meta['categoryId']} | Tags: {', '.join(meta['tags'])}")
    print(f"Horário   : {quando:%d/%m/%Y às %H:%M} (Brasília)")
    capa = resolve_thumbnail(slug, args.thumbnail)
    print(f"Capa      : {capa.relative_to(ROOT) if capa and capa.is_relative_to(ROOT) else (capa or '— (frame automático do YouTube)')}")

    if args.dry_run:
        print("\n[DRY-RUN] Nenhum vídeo foi enviado. Descrição gerada:")
        print("-" * 50)
        print(meta["description"])
        print("-" * 50)
        return 0

    result = enviar(youtube, video_path, meta, quando)
    if capa and aplicar_capa(youtube, result["videoId"], capa):
        result["thumbnail"] = str(capa.relative_to(ROOT)) if capa.is_relative_to(ROOT) else str(capa)
    if pub_record:
        pub_record.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"✔ Registro salvo em {pub_record.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
