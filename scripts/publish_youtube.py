#!/usr/bin/env python3
"""Publicação agendada de Shorts no YouTube (@camadaextratv) — horários da
GRADE_SEMANAL (Brasília); especial e notícia só com --slot; prévia e vd-longo, com --slot e --longo <slug>.

O script:
  1. Resolve o vídeo a partir de um <slug> (out/<slug>.mp4) ou caminho/nome de arquivo .mp4.
  2. Monta título (≤ 100 chars), descrição com créditos de B-roll, tags e categoria a partir
     de episodes/<slug>/storyboard.json (quando existir), permitindo sobrescrever via CLI.
  3. Consulta a fila do canal (youtube.readonly) e calcula o próximo horário livre da grade.
  4. Envia como privado agendado (publishAt) em blocos de 4 MB e registra em publish.json.
  5. Aplica a capa (thumbnails.set) de out/thumbs/<slug>/ quando existir — 9:16 para Shorts,
     16:9 para vídeo longo (gerada por scripts/render_thumbnail.ts). Falha na capa não
     desfaz o envio: só avisa (capa em Shorts depende da elegibilidade do canal).
  6. Copia o vídeo, a capa e um .json com título e descrição para o Google Drive do canal (scripts/drive_envio.py), com a data e a
     hora do agendamento no nome. Falha aqui também não desfaz o envio: fica pendente.

Dependências (uma vez):
  pip install google-api-python-client google-auth-oauthlib tzdata

Credenciais (nunca versionar no Git):
  client_secret.json e token.json na raiz do repositório; ou, em sessão na nuvem, a variável
  de ambiente YOUTUBE_TOKEN_JSON com o conteúdo do token.json (texto ou base64). O arquivo tem
  prioridade; o token da variável nunca é gravado em disco.

Uso:
  python3 scripts/publish_youtube.py <slug_ou_video.mp4> --dry-run
  python3 scripts/publish_youtube.py <slug_ou_video.mp4> [--title "Título"] [--force]
  python3 scripts/publish_youtube.py <slug> --only-thumbnail     # aplica a capa num vídeo já enviado
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

import drive_envio
import grade_planilha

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
# Grade semanal (Brasília): horário → tipo de vídeo em cada dia, de segunda a domingo. Fonte: planilha do dono do canal.
# "normal" é o automático dos Shorts; "longo", o dos vídeos longos (publish_longo.py);
# "especial" (assunto do dia, ligado à data) e "noticia" (sob demanda, nunca obrigatória) só entram com --slot;
# "previa" (véspera do longo) e "vd-longo" (depois do longo) são Shorts derivados: --slot + --longo <slug>;
# desde 02/01/2027 eles usam os horários normais, de preferência o das 21:30.
E, N, C, L, P, V, M = "especial", "normal", "curinga", "longo", "previa", "vd-longo", "noticia"
GRADE_SEMANAL = {
    #          seg ter qua qui sex sáb dom
    (8, 0):   (E,  E,  E,  E,  E,  E,  E),
    (10, 0):  (M,  M,  M,  M,  M,  M,  M),   # notícia da manhã: fato do dia anterior
    (12, 0):  (None, L, None, L, None, L, None),
    (16, 0):  (N,  N,  N,  N,  N,  N,  N),
    (19, 0):  (M,  M,  M,  M,  M,  M,  M),   # notícia da noite: fato do próprio dia
    (21, 30): (N,  N,  N,  N,  N,  N,  N),
}
HORA_DERIVADOS = (21, 30)
# Assunto do vídeo longo → dia da semana (0 = segunda) em que ele sai.
DIA_DO_ASSUNTO = {"historia": 1, "curiosidade": 3, "tecnologia": 3, "games": 3, "misterio": 5}
SEM_LONGO = {date(2027, 1, 2)}  # a pedido do dono do canal: o primeiro longo da grade nova é o de 05/01
INICIO_GRADE_NOVA = date(2027, 1, 2)
GRADE_SEMANAL_ANTERIOR = {  # até 01/01/2027 (pode ser apagada depois)
    (8, 30):  (E,  E,  E,  E,  E,  E,  E),
    (11, 30): (L,  N,  L,  N,  L,  N,  N),
    (16, 0):  (N,  C,  N,  C,  N,  N,  C),
    (19, 30): (N,  N,  N,  N,  N,  N,  N),
    (22, 0):  (V,  P,  V,  P,  V,  N,  P),
}
SLOTS_SHORTS = (N, E, M, P, V)
# Vídeo na fila a até 1h de um horário ocupa esse horário (ex.: agendado às 12:00 na grade antiga ocupa 11:30).
DISTANCIA_MINIMA = timedelta(minutes=60)
FUSO = ZoneInfo("America/Sao_Paulo")
MARGEM_MINUTOS = 30
TAMANHOS_DE_PAGINA = (50, 37, 49, 43, 31, 41, 29, 47)
ESPERA_CAPA_S = 15 * 60  # máximo de espera pelo processamento antes de aplicar a capa

CLIENT_SECRET = ROOT / "client_secret.json"
TOKEN = ROOT / "token.json"
TOKEN_ENV = "YOUTUBE_TOKEN_JSON"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/youtube.force-ssl",  # postar o comentário-pergunta do canal
]
ESCOPO_COMENTARIO = "https://www.googleapis.com/auth/youtube.force-ssl"

BADGE_CATEGORY = {
    "HISTORIA": "27",   # Education
    "MISTERIOS": "27",  # Education
    "NOTICIA": "25",    # News & Politics
    "CIENCIA": "28",    # Science & Technology
    "QUIZ": "27",       # Education
}

BADGE_TAGS = {
    "NOTICIA": ["noticias", "mundo", "shorts", "camadaextra", "jornalismo"],
    "QUIZ": ["quiz", "perguntas", "curiosidades", "shorts", "camadaextra"],
    "HISTORIA": ["historia", "curiosidades", "shorts", "camadaextra", "fatosreais"],
    "MISTERIOS": ["misterios", "curiosidades", "shorts", "camadaextra", "fatosreais"],
    "CIENCIA": ["ciencia", "curiosidades", "shorts", "camadaextra", "explicacao"],
}


def _credencial_do_ambiente(bruto: str) -> Credentials:
    """Lê o token da variável de ambiente. As mensagens de erro nunca mostram o conteúdo."""
    texto = bruto.strip().strip("'").strip()
    try:
        if not texto.startswith("{"):
            texto = base64.b64decode(texto, validate=True).decode("utf-8")
        creds = Credentials.from_authorized_user_info(json.loads(texto))
    except (ValueError, AttributeError):
        raise SystemExit(
            f"{TOKEN_ENV} não é um token.json válido: cole o conteúdo inteiro do arquivo, em uma linha, ou em base64."
        ) from None
    if not creds.valid:
        try:
            creds.refresh(Request())
        except RefreshError:
            raise SystemExit(
                f"O token de {TOKEN_ENV} expirou ou foi revogado: gere um token.json novo e atualize a variável."
            ) from None
    return creds


def autenticar() -> Credentials:
    if not TOKEN.exists() and os.environ.get(TOKEN_ENV, "").strip():
        return _credencial_do_ambiente(os.environ[TOKEN_ENV])
    creds: Credentials | None = None
    interativo = bool(os.environ.get("DISPLAY")) or not sys.platform.startswith("linux")
    if TOKEN.exists():
        # carrega com as permissões que o token realmente tem (não força as novas)
        creds = Credentials.from_authorized_user_file(str(TOKEN))
        if ESCOPO_COMENTARIO not in (creds.scopes or []) and interativo:
            print("O token não tem permissão para comentar: autorize de novo (inclui youtube.force-ssl).")
            creds = None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except RefreshError as err:
                if not interativo:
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


def cliente(creds: Credentials):
    if _RequestsHttp is not None and (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")):
        return build("youtube", "v3", http=google_auth_httplib2.AuthorizedHttp(creds, http=_RequestsHttp()))
    return build("youtube", "v3", credentials=creds)


def _limpo(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip().casefold()


def _comentarios_do_canal(youtube, video_id: str, canal_id: str) -> list[dict]:
    """Comentários de primeiro nível do próprio canal no vídeo."""
    out, token = [], None
    while True:
        r = youtube.commentThreads().list(
            part="snippet", videoId=video_id, maxResults=100, textFormat="plainText", pageToken=token
        ).execute()
        for th in r.get("items", []):
            c = th["snippet"]["topLevelComment"]
            if c["snippet"].get("authorChannelId", {}).get("value") == canal_id:
                out.append({"id": c["id"], "texto": c["snippet"].get("textOriginal") or c["snippet"].get("textDisplay", "")})
        token = r.get("nextPageToken")
        if not token:
            return out


def postar_comentario(youtube, creds: Credentials, slug: str, registro: dict) -> dict:
    """Posta o comentário-pergunta (episodes/<slug>/comentario.txt) do próprio canal no vídeo.

    Não duplica (confere os comentários do canal antes), confere depois de postar e devolve o
    estado para o publish.json: postado (com commentId) ou pendente (com o motivo).
    Nunca diz que postou sem conferir.
    """
    arq = ROOT / "episodes" / slug / "comentario.txt"
    agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not arq.exists():
        print(f"⚠ Sem {arq.relative_to(ROOT)}: escreva o gancho de comentário (skill camada-extra-roteiro §8).")
        return {"status": "pendente", "motivo": "sem comentario.txt", "em": agora}
    texto = arq.read_text(encoding="utf-8").strip()
    estado = {"texto": texto, "em": agora}
    if ESCOPO_COMENTARIO not in (creds.scopes or []):
        print("⚠ Comentário pendente: o token não tem a permissão youtube.force-ssl. "
              "Reautorize numa máquina com navegador e rode --only-comment.")
        return {**estado, "status": "pendente", "motivo": "token sem permissão youtube.force-ssl"}
    video_id = registro["videoId"]
    try:
        canal_id = youtube.channels().list(part="id", mine=True).execute()["items"][0]["id"]
        existentes = _comentarios_do_canal(youtube, video_id, canal_id)
        igual = next((c for c in existentes if _limpo(c["texto"]) == _limpo(texto)), None)
        if igual:
            print(f"✔ Comentário já estava no vídeo (id {igual['id']}); não dupliquei.")
            return {**estado, "status": "postado", "commentId": igual["id"]}
        r = youtube.commentThreads().insert(
            part="snippet",
            body={"snippet": {"videoId": video_id, "topLevelComment": {"snippet": {"textOriginal": texto}}}},
        ).execute()
        novo = r["snippet"]["topLevelComment"]["id"]
        if not any(c["id"] == novo for c in _comentarios_do_canal(youtube, video_id, canal_id)):
            print("⚠ O YouTube aceitou o comentário, mas ele ainda não aparece no vídeo; ficou como pendente de conferência.")
            return {**estado, "status": "pendente", "motivo": "postado mas não conferido", "commentId": novo}
    except HttpError as err:
        motivo = getattr(err, "reason", None) or str(err)
        print(f"⚠ Comentário pendente ({err.resp.status}): {motivo}")
        if registro.get("publishAt") and registro["publishAt"] > agora:
            print(f"  O vídeo só fica público em {registro.get('publishAtBrasilia')}; rode depois: "
                  f"python3 scripts/publish_youtube.py {slug} --only-comment")
        return {**estado, "status": "pendente", "motivo": f"{err.resp.status}: {motivo}"[:300]}
    print(f"✔ Comentário postado e conferido (id {novo}). Fixar não é possível pela API: fixe no app, se quiser.")
    return {**estado, "status": "postado", "commentId": novo}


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


def link_do_longo(longo: str | None) -> list[str]:
    """Short derivado: linha da descrição com o vídeo longo de onde ele saiu (se já foi enviado)."""
    pub = ROOT / "episodes" / longo / "publish.json" if longo else None
    if not pub or not pub.exists():
        return []
    dados = json.loads(pub.read_text(encoding="utf-8"))
    if not dados.get("url"):
        return []
    # a prévia sai antes do longo: a data explica o link que ainda não abre
    ao_ar = dados.get("publishAt")
    dia = f" ({datetime.fromisoformat(ao_ar.replace('Z', '+00:00')).astimezone(FUSO):%d/%m/%Y})" if ao_ar else ""
    return [f"Vídeo completo{dia}: {dados['url']}", ""]


def build_metadata(video_path: Path, slug: str | None, title_override: str | None, desc_override: str | None) -> dict:
    """Monta título, descrição, tags e categoria a partir do storyboard (se existir)."""
    title = title_override
    badge = "HISTORIA"
    completo: list[str] = []

    if slug:
        sb_path = ROOT / "episodes" / slug / "storyboard.json"
        if sb_path.exists():
            sb = json.loads(sb_path.read_text(encoding="utf-8"))
            badge = sb.get("badge", "HISTORIA")
            completo = link_do_longo(sb.get("longo"))
            if not title:
                title = sb.get("title") or slug.replace("-", " ").capitalize()

    if not title:
        title = video_path.stem.replace("-", " ").replace("_", " ").strip().capitalize()
    title = clean_title(title)

    if desc_override is not None:
        description = desc_override
    else:
        hashtags = "#Shorts #CamadaExtra " + (
            "#Noticias" if badge == "NOTICIA" else "#Quiz" if badge == "QUIZ" else "#Ciencia" if badge == "CIENCIA" else "#Misterios" if badge == "MISTERIOS" else "#Historia"
        )
        description = "\n".join([
            title,
            "",
            *completo,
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


def fila_do_canal(youtube) -> list[dict]:
    """Vídeos do canal com hora marcada ou já públicos: id, titulo, quando (Brasília), agendado (ainda vai ao ar) e longo."""
    items = youtube.channels().list(part="contentDetails", mine=True).execute().get("items") or []
    if not items:
        raise SystemExit("Nenhum canal do YouTube encontrado para a conta autenticada no token.json.")
    playlist = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    # a lista de envios repete uns vídeos e pula outros entre as páginas: relê com páginas de outro tamanho até bater o total
    ids: list[str] = []
    total = 0
    for tamanho in TAMANHOS_DE_PAGINA:
        pagina = None
        while True:
            r = youtube.playlistItems().list(part="contentDetails", playlistId=playlist, maxResults=tamanho, pageToken=pagina).execute()
            ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
            total, pagina = r["pageInfo"]["totalResults"], r.get("nextPageToken")
            if not pagina:
                break
        if len(set(ids)) >= total:
            break
    else:
        print(f"⚠ O YouTube mostrou {len(set(ids))} de {total} vídeos do canal: confira o horário no YouTube Studio.")
    ids += [json.loads(reg.read_text(encoding="utf-8")).get("videoId") for reg in (ROOT / "episodes").glob("*/publish.json")]
    ids = list(dict.fromkeys(i for i in ids if i))

    agora, fila = datetime.now(timezone.utc), []
    for i in range(0, len(ids), 50):
        for v in youtube.videos().list(part="status,snippet,contentDetails", id=",".join(ids[i:i + 50])).execute().get("items", []):
            quando = v["status"].get("publishAt") or (v["snippet"]["publishedAt"] if v["status"]["privacyStatus"] == "public" else None)
            if not quando:
                continue
            quando = datetime.fromisoformat(quando.replace("Z", "+00:00"))
            fila.append({"id": v["id"], "titulo": v["snippet"]["title"], "quando": quando.astimezone(FUSO),
                         "agendado": bool(v["status"].get("publishAt")) and quando > agora,
                         "longo": _segundos(v["contentDetails"].get("duration", "")) > 180})  # Short tem no máximo 3 min
    return sorted(fila, key=lambda v: v["quando"])


def _segundos(iso: str) -> int:
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def agendamentos(youtube) -> set[datetime]:
    """Retorna os publishAt futuros já ocupados no canal."""
    fila = [v for v in fila_do_canal(youtube) if v["agendado"]]
    if fila:
        print(f"Último agendado: '{fila[-1]['titulo']}' em {fila[-1]['quando']:%d/%m/%Y %H:%M} (Brasília)")
    else:
        print("Nenhum vídeo agendado no futuro no momento.")
    return {v["quando"] for v in fila}


def horarios_ocupados(youtube, sem_planilha: bool = False) -> tuple[set[datetime], dict[datetime, str]]:
    """(horários com vídeo no YouTube, horários reservados na planilha da grade). O agendador só usa o que está livre nos dois."""
    ocupados = agendamentos(youtube)
    if sem_planilha:
        print("⚠ Planilha da grade ignorada (--sem-planilha).")
        return ocupados, {}
    try:
        reservas = {q: t for q, t in grade_planilha.reservados().items() if q not in ocupados and q > datetime.now(FUSO)}
    except Exception as e:  # noqa: BLE001
        raise SystemExit(f"Não consegui ler a planilha da grade, então não escolhi horário: {str(e)[:200]}\n"
                         "Resolva o acesso ao Drive ou, se o usuário concordar, use --sem-planilha.") from None
    print(f"Planilha  : {len(reservas)} horário(s) reservado(s)" + "".join(f"\n  {q:%d/%m %H:%M} — {t}" for q, t in sorted(reservas.items())))
    return ocupados, reservas


def horarios_do_dia(dia: date, slot: str) -> list[tuple[int, int]]:
    """Horários do tipo 'slot' nesse dia, pela grade semanal, na ordem de preferência."""
    nova = dia >= INICIO_GRADE_NOVA
    if slot == L and dia in SEM_LONGO:
        return []
    derivado = nova and slot in (P, V)
    grade = GRADE_SEMANAL if nova else GRADE_SEMANAL_ANTERIOR
    horas = sorted(hora for hora, tipos in grade.items() if tipos[dia.weekday()] == (N if derivado else slot))
    return sorted(horas, key=lambda h: h != HORA_DERIVADOS) if derivado else horas


def proximo_horario(depois_de: datetime, ocupados: set[datetime] | None = None, slot: str = "normal", dia_semana: int | None = None) -> datetime:
    """Primeiro horário livre do tipo 'slot' na grade depois de 'depois_de' (só no dia da semana pedido, se houver)."""
    base = depois_de.astimezone(FUSO)
    ocupados = ocupados or set()
    dia = base.date()
    for _ in range(366):
        for h, m in horarios_do_dia(dia, slot) if dia_semana in (None, dia.weekday()) else ():
            candidato = datetime(dia.year, dia.month, dia.day, h, m, tzinfo=FUSO)
            if candidato > base and all(abs(candidato - o) > DISTANCIA_MINIMA for o in ocupados):
                return candidato
        dia += timedelta(days=1)
    raise RuntimeError("Não achei horário livre.")


def horario_derivado(slug_longo: str, slot: str, minimo: datetime, ocupados: set[datetime]) -> datetime:
    """Horário do Short derivado de um longo: prévia só na véspera dele; vd-longo, no primeiro livre depois dele."""
    reg_p = ROOT / "episodes" / slug_longo / "publish.json"
    publish_at = json.loads(reg_p.read_text(encoding="utf-8")).get("publishAt") if reg_p.exists() else None
    if not publish_at:
        raise SystemExit(f"'{slug_longo}' ainda não tem data: agende o vídeo longo antes dos Shorts derivados.")
    estreia = datetime.fromisoformat(publish_at.replace("Z", "+00:00")).astimezone(FUSO)
    if slot == V:
        return proximo_horario(max(minimo, estreia), ocupados, V)
    vespera = estreia.date() - timedelta(days=1)
    inicio = datetime(vespera.year, vespera.month, vespera.day, tzinfo=FUSO)
    quando = proximo_horario(max(minimo, inicio), ocupados, P)
    if quando.date() != vespera:
        raise SystemExit(f"Sem horário de prévia livre em {vespera:%d/%m/%Y}, véspera de '{slug_longo}'.")
    return quando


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


def esperar_processamento(youtube, video_id: str) -> bool:
    """Capa aplicada antes de o YouTube terminar de processar é aceita, mas pode sumir (vira um quadro automático)."""
    limite, avisou = time.monotonic() + ESPERA_CAPA_S, False
    while True:
        try:
            itens = youtube.videos().list(part="processingDetails", id=video_id).execute().get("items", [])
            if itens and itens[0].get("processingDetails", {}).get("processingStatus") == "succeeded":
                return True
        except Exception as e:  # noqa: BLE001 — falha passageira da consulta: tenta de novo até o limite
            print(f"⚠ Consulta do processamento falhou: {str(e)[:120]}")
        if time.monotonic() >= limite:
            return False
        if not avisou:
            print("Esperando o YouTube processar o vídeo para aplicar a capa...")
            avisou = True
        time.sleep(10)


def aplicar_capa(youtube, video_id: str, capa: Path) -> bool:
    tamanho = capa.stat().st_size
    if tamanho > 2 * 1024 * 1024:
        print(f"⚠ Capa com {tamanho // 1024} KB (> 2 MB): reexporte em JPG menor.")
        return False
    processado = esperar_processamento(youtube, video_id)
    try:
        youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(capa), mimetype="image/jpeg")).execute()
    except Exception as e:  # noqa: BLE001 — capa é opcional, não derruba a publicação
        print(f"⚠ Capa não aplicada ({capa.name}): {e}")
        return False
    print(f"✔ Capa aplicada: {capa.relative_to(ROOT) if capa.is_relative_to(ROOT) else capa}")
    if not processado:
        print("⚠ O vídeo ainda estava processando e a capa pode sumir: reaplique mais tarde com --only-thumbnail.")
    return True


def enviar(youtube, caminho: Path, meta: dict, quando: datetime | None) -> dict:
    """Envia o vídeo: agendado para `quando`, ou não listado (só com o link) quando `quando` é None."""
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
            "privacyStatus": "private" if quando else "unlisted",
            "selfDeclaredMadeForKids": False,
            **({"containsSyntheticMedia": True} if meta.get("_ia") else {}),
        },
    }
    if quando:
        corpo["status"]["publishAt"] = quando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    media = MediaFileUpload(str(caminho), mimetype="video/mp4", chunksize=4 * 1024 * 1024, resumable=True)
    pedido = youtube.videos().insert(part="snippet,status", body=corpo, media_body=media)

    resposta = None
    while resposta is None:
        status, resposta = pedido.next_chunk()
        if status:
            print(f"Enviando... {int(status.progress() * 100)}%", flush=True)

    video_id = resposta["id"]
    url = f"https://youtu.be/{video_id}"
    if quando:
        print(f"✔ Publicado e agendado: {url}")
        print(f"  Fica público em {quando:%d/%m/%Y às %H:%M} (Brasília)")
    else:
        print(f"✔ Enviado como não listado: {url}")
    return {
        "videoId": video_id,
        "url": url,
        "title": meta["title"],
        "description": meta["description"],
        "tags": meta["tags"],
        **({"publishAt": corpo["status"]["publishAt"], "publishAtBrasilia": quando.strftime("%Y-%m-%d %H:%M %Z")} if quando else {"privacyStatus": "unlisted"}),
        "file": str(caminho.relative_to(ROOT)) if caminho.is_relative_to(ROOT) else str(caminho),
        "uploadedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", help="slug do episódio (ex.: caneta-emagrecedora) ou caminho/nome do arquivo .mp4")
    ap.add_argument("--title", help="sobrescreve o título escolhido (máx. 100 caracteres)")
    ap.add_argument("--description", help="sobrescreve a descrição completa")
    ap.add_argument("--dry-run", action="store_true", help="simula metadados e próximo horário sem enviar o vídeo")
    ap.add_argument("--slot", choices=SLOTS_SHORTS, default="normal",
                    help="tipo de horário: normal (padrão), especial, noticia, previa ou vd-longo — ver GRADE_SEMANAL")
    ap.add_argument("--longo", metavar="SLUG", help="vídeo longo de onde o Short saiu (obrigatório com --slot previa ou vd-longo)")
    ap.add_argument("--quando", help='data e hora exatas em Brasília, ex.: "2027-01-05 08:30" (no lugar do horário automático)')
    ap.add_argument("--force", action="store_true", help="permite reenviar mesmo se episodes/<slug>/publish.json já existir")
    ap.add_argument("--thumbnail", default="auto", help="auto (padrão: out/thumbs/<slug>/), none, ou caminho de um .jpg")
    ap.add_argument("--only-thumbnail", action="store_true", help="só aplica a capa ao vídeo já registrado em publish.json")
    ap.add_argument("--only-comment", action="store_true", help="só posta o comentário-pergunta no vídeo já registrado em publish.json")
    ap.add_argument("--pending-comments", action="store_true",
                    help="posta os comentários pendentes de todos os episódios cujo vídeo já está público")
    ap.add_argument("--no-comment", action="store_true", help="não posta o comentário-pergunta ao publicar")
    ap.add_argument("--no-drive", action="store_true", help="não copia o vídeo, a capa e o .json para o Google Drive")
    ap.add_argument("--sem-planilha", action="store_true", help="não consulta a planilha da grade (só se o Drive estiver fora e o usuário concordar)")
    args = ap.parse_args()
    if not args.target and not args.pending_comments:
        ap.error("informe o slug/arquivo (ou use --pending-comments)")
    if (args.slot in (P, V)) != bool(args.longo):
        ap.error("--slot previa/vd-longo e --longo <slug> andam juntos")

    if args.only_comment or args.pending_comments:
        if args.pending_comments:
            agora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            alvos = []
            for p in sorted((ROOT / "episodes").glob("*/publish.json")):
                reg = json.loads(p.read_text(encoding="utf-8"))
                if (reg.get("comment") or {}).get("status") != "postado" and reg.get("publishAt", "") <= agora:
                    alvos.append(p.parent.name)
            print("Pendentes:", ", ".join(alvos) or "nenhum")
        else:
            alvos = [args.target]
        if args.dry_run or not alvos:
            return 0
        creds = autenticar()
        youtube = cliente(creds)
        for slug in alvos:
            pub_record = ROOT / "episodes" / slug / "publish.json"
            if not pub_record.exists():
                print(f"⚠ Sem publish.json para '{slug}'.")
                continue
            registro = json.loads(pub_record.read_text(encoding="utf-8"))
            print(f"— {slug}: {registro['url']}")
            registro["comment"] = postar_comentario(youtube, creds, slug, registro)
            pub_record.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0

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
        youtube = cliente(autenticar())
        if aplicar_capa(youtube, registro["videoId"], capa):
            registro["thumbnail"] = str(capa.relative_to(ROOT)) if capa.is_relative_to(ROOT) else str(capa)
            pub_record.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            if registro.get("drive"):
                drive_envio.aplicar(slug)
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
    youtube = cliente(creds)

    minimo = datetime.now(timezone.utc) + timedelta(minutes=MARGEM_MINUTOS)
    ocupados, reservas = horarios_ocupados(youtube, args.sem_planilha)
    if args.quando:
        quando = datetime.strptime(args.quando, "%Y-%m-%d %H:%M").replace(tzinfo=FUSO)
        if quando < minimo or any(abs(quando - o) <= DISTANCIA_MINIMA for o in ocupados):
            raise SystemExit(f"--quando {args.quando}: horário já passou ou já está ocupado.")
        if quando in reservas:
            print(f"⚠ Esse horário está reservado na planilha: \"{reservas[quando]}\"")
    else:
        ocupados |= set(reservas)
        quando = horario_derivado(args.longo, args.slot, minimo, ocupados) if args.longo else proximo_horario(minimo, ocupados, args.slot)

    print(f"Arquivo   : {video_path}")
    print(f"Título    : {meta['title']} ({len(meta['title'])}/100)")
    print(f"Categoria : {meta['categoryId']} | Tags: {', '.join(meta['tags'])}")
    print(f"Horário   : {quando:%d/%m/%Y às %H:%M} (Brasília)")
    capa = resolve_thumbnail(slug, args.thumbnail)
    print(f"Capa      : {capa.relative_to(ROOT) if capa and capa.is_relative_to(ROOT) else (capa or '— (frame automático do YouTube)')}")
    com = ROOT / "episodes" / slug / "comentario.txt" if slug else None
    print(f"Comentário: {com.read_text(encoding='utf-8').strip() if com and com.exists() else '— (sem comentario.txt)'}")

    if args.dry_run:
        print("\n[DRY-RUN] Nenhum vídeo foi enviado. Descrição gerada:")
        print("-" * 50)
        print(meta["description"])
        print("-" * 50)
        return 0

    result = enviar(youtube, video_path, meta, quando)
    if pub_record:  # antes da espera da capa: uma interrupção não pode perder o registro do envio
        pub_record.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if capa and aplicar_capa(youtube, result["videoId"], capa):
        result["thumbnail"] = str(capa.relative_to(ROOT)) if capa.is_relative_to(ROOT) else str(capa)
    if slug and not args.no_comment:
        result["comment"] = postar_comentario(youtube, creds, slug, result)
    if pub_record:
        pub_record.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"✔ Registro salvo em {pub_record.relative_to(ROOT)}")
        if not args.no_drive:
            drive_envio.aplicar(slug)
    grade_planilha.atualizar(youtube, {result["videoId"]: {"titulo": meta["title"], "quando": quando}})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
