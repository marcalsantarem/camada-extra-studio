#!/usr/bin/env python3
"""Cópia dos Shorts agendados para a pasta camada-extra/videos do Google Drive do canal.

O publish_youtube.py chama isto sozinho depois de agendar. O nome é a data e a hora do agendamento
em Brasília: 20261229-2200.mp4, 20261229-2200.jpg (capa) e 20261229-2200.json (título, descrição,
pergunta-gancho do comentário, tags, horário e link). Vídeo longo não vai para o Drive.

  python3 scripts/drive_envio.py <slug>        envia, ou acerta o nome e a capa se algo mudou
  python3 scripts/drive_envio.py --pendentes   tenta de novo os que ficaram pendentes
  python3 scripts/drive_envio.py --autorizar   imprime o link de autorização
  python3 scripts/drive_envio.py --codigo "<endereço http://localhost/?... colado pelo usuário>"

Credencial (nunca versionar nem imprimir): token_drive.json na raiz ou a variável DRIVE_TOKEN_JSON.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
FUSO = ZoneInfo("America/Sao_Paulo")
PASTA = "1voI8NgDv28XNeSQ8OPOzqpq3QcSuez2O"  # camada-extra/videos
TOKEN, TOKEN_ENV = ROOT / "token_drive.json", "DRIVE_TOKEN_JSON"
CLIENT_SECRET = ROOT / "client_secret.json"
PEDIDO = ROOT / "token_drive_pedido.json"  # estado da autorização em andamento (ignorado pelo Git, como todo token*.json)
ESCOPOS = ["https://www.googleapis.com/auth/drive"]
API = "https://www.googleapis.com/drive/v3/files"
UPLOAD = "https://www.googleapis.com/upload/drive/v3/files"


def _grava_privado(p: Path, texto: str) -> None:
    with os.fdopen(os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        f.write(texto)


def autorizar() -> str:
    from google_auth_oauthlib.flow import Flow
    f = Flow.from_client_secrets_file(str(CLIENT_SECRET), scopes=ESCOPOS, redirect_uri="http://localhost", autogenerate_code_verifier=True)
    url, estado = f.authorization_url(access_type="offline", prompt="consent")
    _grava_privado(PEDIDO, json.dumps({"state": estado, "verifier": f.code_verifier}))
    return url


def concluir(endereco: str) -> None:
    from google_auth_oauthlib.flow import Flow
    pedido, q = json.loads(PEDIDO.read_text()), parse_qs(urlparse(endereco).query)
    if q.get("state", [""])[0] != pedido["state"] or "code" not in q:
        raise SystemExit("Esse endereço não é o da última autorização: gere outro link com --autorizar.")
    f = Flow.from_client_secrets_file(str(CLIENT_SECRET), scopes=ESCOPOS, redirect_uri="http://localhost", state=pedido["state"])
    f.code_verifier = pedido["verifier"]
    f.fetch_token(code=q["code"][0])
    _grava_privado(TOKEN, f.credentials.to_json())
    PEDIDO.unlink()


def sessao():
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2.credentials import Credentials
    bruto = TOKEN.read_text() if TOKEN.exists() else os.environ.get(TOKEN_ENV, "").strip()
    if not bruto:
        raise RuntimeError("sem acesso ao Drive nesta sessão (autorize com --autorizar)")
    try:
        info = json.loads(bruto)
    except ValueError:
        raise RuntimeError("credencial do Drive inválida") from None
    return AuthorizedSession(Credentials.from_authorized_user_info(info, ESCOPOS))


def _ok(r) -> dict:
    if r.status_code != 200:
        try:
            msg = r.json()["error"]["message"]
        except Exception:  # noqa: BLE001
            msg = "resposta inesperada do Google"
        raise RuntimeError(f"{r.status_code}: {msg[:300]}")
    return r.json()


def _md5(p: Path) -> str:
    h = hashlib.md5()
    with p.open("rb") as f:
        while bloco := f.read(1 << 20):
            h.update(bloco)
    return h.hexdigest()


def _envia(s, arquivo: Path, nome: str, tipo: str, fid: str | None) -> dict:
    """Cria o arquivo (fid=None) ou troca o conteúdo do que já é nosso."""
    cab = {"X-Upload-Content-Type": tipo, "X-Upload-Content-Length": str(arquivo.stat().st_size)}
    corpo = {"name": nome} if fid else {"name": nome, "parents": [PASTA]}
    r = s.request("PATCH" if fid else "POST", f"{UPLOAD}/{fid}" if fid else UPLOAD, params={"uploadType": "resumable", "fields": "id,name,md5Checksum"}, json=corpo, headers=cab)
    if r.status_code != 200:
        _ok(r)
    with arquivo.open("rb") as f:
        return _ok(s.put(r.headers["Location"], data=f, headers={"Content-Type": tipo}, timeout=600))


def texto_do_short(registro: dict, pergunta: str | None = None) -> str | None:
    """Conteúdo do .json que acompanha o vídeo. None se o registro não tem a descrição (envio antigo)."""
    if not registro.get("description"):
        return None
    quando = datetime.fromisoformat(registro["publishAt"].replace("Z", "+00:00")).astimezone(FUSO)
    return json.dumps({
        "titulo": registro["title"],
        "descricao": registro["description"],
        **({"perguntaGancho": pergunta} if pergunta else {}),
        "tags": registro.get("tags", []),
        "agendadoPara": quando.isoformat(),
        "youtube": registro["url"],
    }, ensure_ascii=False, indent=2) + "\n"


def sincronizar(registro: dict, pergunta: str | None = None) -> dict:
    """Deixa o vídeo, a capa e o .json na pasta com o nome do agendamento."""
    with tempfile.TemporaryDirectory() as tmp:
        texto = texto_do_short(registro, pergunta)
        if texto:
            (Path(tmp) / "short.json").write_text(texto, encoding="utf-8")
        return _sincronizar(registro, Path(tmp) / "short.json" if texto else None)


def _sincronizar(registro: dict, texto: Path | None) -> dict:
    """Deixa os arquivos na pasta com o nome do agendamento. Devolve o que vai em publish.json["drive"]."""
    base = f"{datetime.fromisoformat(registro['publishAt'].replace('Z', '+00:00')).astimezone(FUSO):%Y%m%d-%H%M}"
    antes, s = registro.get("drive") or {}, sessao()
    lista = _ok(s.get(API, params={"q": f"'{PASTA}' in parents and trashed=false", "fields": "files(id,name,md5Checksum)", "pageSize": 1000}))["files"]
    por_id, por_nome = {f["id"]: f for f in lista}, {f["name"]: f for f in lista}
    ids = {}
    locais = {c: ROOT / registro[c] if registro.get(c) else None for c in ("file", "thumbnail")}
    for chave, local, ext, tipo in (("video", locais["file"], "mp4", "video/mp4"), ("capa", locais["thumbnail"], "jpg", "image/jpeg"),
                                    ("texto", texto, "json", "application/json")):
        nome = f"{base}.{ext}"
        local = local if local and local.exists() else None
        nosso, homonimo = por_id.get(antes.get(chave)), por_nome.get(nome)
        if homonimo and (not nosso or homonimo["id"] != nosso["id"]):
            if nosso or not local or homonimo["md5Checksum"] != _md5(local):
                raise RuntimeError(f"já existe outro {nome} na pasta: confira antes de substituir")
            nosso = homonimo
        if not nosso and not local:
            if chave == "video":
                raise RuntimeError(f"o arquivo {registro.get('file')} não está nesta máquina")
            continue  # Short sem capa própria ou sem descrição no registro
        if not nosso or (local and nosso["md5Checksum"] != _md5(local)):
            nosso = _envia(s, local, nome, tipo, nosso and nosso["id"])
            if nosso["md5Checksum"] != _md5(local):
                raise RuntimeError(f"{nome} chegou diferente do original")
        elif nosso["name"] != nome:
            nosso = _ok(s.patch(f"{API}/{nosso['id']}", params={"fields": "id,name,md5Checksum"}, json={"name": nome}))
        ids[chave] = nosso["id"]
    return {"status": "enviado", "nome": base, **ids}


def aplicar(slug: str) -> bool:
    """Sincroniza e registra em publish.json. Nunca interrompe quem chamou: erro vira pendência."""
    p = ROOT / "episodes" / slug / "publish.json"
    if not p.exists():
        print(f"⚠ Drive: sem publish.json para '{slug}'.")
        return False
    if (p.parent / "longo.json").exists():
        print(f"Drive: '{slug}' é vídeo longo, não vai para a pasta.")
        return True
    registro = json.loads(p.read_text(encoding="utf-8"))
    com = p.parent / "comentario.txt"
    pergunta = com.read_text(encoding="utf-8").strip() if com.exists() else None
    if not pergunta:
        print(f"⚠ Drive: '{slug}' sem comentario.txt, o .json vai sem a pergunta-gancho.")
    try:
        registro["drive"] = sincronizar(registro, pergunta)
        print(f"✔ Drive: {registro['drive']['nome']} (vídeo{', capa' if 'capa' in registro['drive'] else ', SEM capa'}{', título e descrição' if 'texto' in registro['drive'] else ', SEM título e descrição'})")
    except Exception as e:  # noqa: BLE001
        registro["drive"] = {**(registro.get("drive") or {}), "status": "pendente", "motivo": str(e)[:300]}
        print(f"⚠ Drive pendente: {str(e)[:300]}\n  Rode depois: python3 scripts/drive_envio.py {slug}")
    p.write_text(json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return registro["drive"]["status"] == "enviado"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="*")
    ap.add_argument("--pendentes", action="store_true")
    ap.add_argument("--autorizar", action="store_true")
    ap.add_argument("--codigo", metavar="ENDEREÇO")
    a = ap.parse_args()
    if a.autorizar:
        print(autorizar())
        return 0
    if a.codigo:
        concluir(a.codigo)
        print("✔ Acesso ao Drive salvo.")
        return 0
    slugs = list(a.slug)
    if a.pendentes:
        slugs += [p.parent.name for p in sorted((ROOT / "episodes").glob("*/publish.json"))
                  if (json.loads(p.read_text(encoding="utf-8")).get("drive") or {}).get("status") == "pendente"]
        print("Pendentes:", ", ".join(slugs) or "nenhum")
    elif not slugs:
        ap.error("informe o slug (ou use --pendentes)")
    return 0 if all([aplicar(x) for x in slugs]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
