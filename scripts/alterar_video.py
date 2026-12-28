#!/usr/bin/env python3
"""Muda o horário ou o título de um vídeo já enviado, sem reenviar, e acerta tudo junto:
YouTube, publish.json, arquivos do Short no Drive, data do longo na descrição dos Shorts dele e a planilha da grade.

  python3 scripts/alterar_video.py <slug ou id do vídeo> --quando "2027-01-10 16:00"
  python3 scripts/alterar_video.py <slug ou id do vídeo> --titulo "Título novo"
  (--dry-run só mostra)
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timedelta, timezone

import drive_envio
import grade_planilha
import publish_youtube as P

EPISODIOS = P.ROOT / "episodes"
MANTER_STATUS = ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")
MANTER_SNIPPET = ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")
DATA_DO_LONGO = re.compile(r"(Vídeo completo) \(\d\d/\d\d/\d{4}\)")


def registro(slug: str | None) -> dict | None:
    p = EPISODIOS / slug / "publish.json" if slug else None
    return json.loads(p.read_text(encoding="utf-8")) if p and p.exists() else None


def gravar(slug: str | None, **campos) -> None:
    reg = registro(slug)
    if reg:
        (EPISODIOS / slug / "publish.json").write_text(json.dumps({**reg, **campos}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def shorts_do_longo(slug: str) -> list[str]:
    url = (registro(slug) or {}).get("url")
    return [p.parent.name for p in sorted(EPISODIOS.glob("*/publish.json"))
            if url and p.parent.name != slug and f"): {url}" in (json.loads(p.read_text(encoding="utf-8")).get("description") or "")]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("alvo", help="slug do episódio ou id do vídeo no YouTube")
    ap.add_argument("--quando", help='data e hora em Brasília, ex.: "2027-01-10 16:00"')
    ap.add_argument("--titulo")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not (a.quando or a.titulo):
        ap.error("diga o que mudar: --quando e/ou --titulo")
    slug = a.alvo if registro(a.alvo) else next((p.parent.name for p in EPISODIOS.glob("*/publish.json")
                                                 if json.loads(p.read_text(encoding="utf-8")).get("videoId") == a.alvo), None)
    vid = registro(slug)["videoId"] if slug else a.alvo
    yt = P.cliente(P.autenticar())

    def ler(i: str) -> dict:
        itens = yt.videos().list(part="snippet,status", id=i).execute().get("items")
        if not itens:
            raise SystemExit(f"Vídeo '{i}' não encontrado no canal.")
        return itens[0]

    v = ler(vid)
    sn, st, corpo, mudou, novo = v["snippet"], v["status"], {"id": vid}, {}, {}
    if a.titulo:
        titulo = P.clean_title(a.titulo)
        corpo["snippet"] = {k: sn[k] for k in MANTER_SNIPPET if k in sn}
        corpo["snippet"] |= {"title": titulo, "description": sn["description"].replace(sn["title"], titulo, 1)}
        mudou |= {"title": titulo, "description": corpo["snippet"]["description"]}
        novo["titulo"] = titulo
        print(f"Título : {sn['title']}\n      → {titulo}")
    if a.quando:
        if st["privacyStatus"] != "private":
            raise SystemExit("Esse vídeo já está no ar: não dá para mudar o horário.")
        quando = datetime.strptime(a.quando, "%Y-%m-%d %H:%M").replace(tzinfo=P.FUSO)
        if quando < datetime.now(timezone.utc) + timedelta(minutes=P.MARGEM_MINUTOS):
            raise SystemExit(f"--quando {a.quando}: já passou ou está perto demais.")
        for o in P.fila_do_canal(yt):
            if o["id"] != vid and o["agendado"] and abs(o["quando"] - quando) <= P.DISTANCIA_MINIMA:
                raise SystemExit(f"--quando {a.quando}: ocupado por \"{o['titulo']}\" ({o['quando']:%d/%m %H:%M}).")
        z = quando.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        corpo["status"] = {k: st[k] for k in MANTER_STATUS if k in st} | {"privacyStatus": "private", "publishAt": z}
        mudou |= {"publishAt": z, "publishAtBrasilia": f"{quando:%Y-%m-%d %H:%M} -03"}
        novo["quando"] = quando
        antes = st.get("publishAt")
        print(f"Horário: {datetime.fromisoformat(antes.replace('Z', '+00:00')).astimezone(P.FUSO):%d/%m/%Y %H:%M}" if antes else "Horário: sem data", f"→ {quando:%d/%m/%Y %H:%M}")
    ligados = shorts_do_longo(slug) if slug and a.quando else []
    if ligados:
        print("Shorts deste longo (a data na descrição muda junto; o horário deles, não):", ", ".join(ligados))
    if a.dry_run:
        print("[DRY-RUN] Nada foi alterado.")
        return 0

    yt.videos().update(part=",".join(k for k in ("snippet", "status") if k in corpo), body=corpo).execute()
    gravar(slug, **mudou)
    print("✔ YouTube alterado")
    for s in ligados:
        i = registro(s)["videoId"]
        sn = ler(i)["snippet"]
        texto = DATA_DO_LONGO.sub(rf"\1 ({novo['quando']:%d/%m/%Y})", sn["description"])
        if texto != sn["description"]:
            yt.videos().update(part="snippet", body={"id": i, "snippet": {k: sn[k] for k in MANTER_SNIPPET if k in sn} | {"description": texto}}).execute()
            gravar(s, description=texto)
    for s in [slug, *ligados]:
        if s and (registro(s) or {}).get("drive"):
            drive_envio.aplicar(s)
    grade_planilha.atualizar(yt, {vid: novo})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
