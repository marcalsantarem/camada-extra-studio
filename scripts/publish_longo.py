#!/usr/bin/env python3
"""Publicação agendada de vídeo LONGO (7–10 min, paisagem) no YouTube (@camadaextratv).

Usa o mesmo login, fila e comentário do publish_youtube.py (Shorts), nos horários "longo" da grade, com metadados de vídeo longo:
  - título: episodes/<slug>/longo.json → "titulo";
  - descrição: episodes/<slug>/descricao.md (abertura sem spoiler) + capítulos (capitulos.txt,
    gerado pelo render_longo.ts) + fontes (fatos.json dos capítulos) + créditos do B-roll + hashtags;
  - capa 16:9: out/thumbs/<slug>/<variante escolhida>_16x9.jpg (thumbnail.json → "chosen");
  - comentário-pergunta: episodes/<slug>/comentario.txt (postado e conferido, ou pendente).

  python3 scripts/publish_longo.py <slug> [--dry-run] [--no-comment] [--quando "AAAA-MM-DD HH:MM" | --unlisted]
  python3 scripts/publish_longo.py <slug> --only-thumbnail [--variant b]
  python3 scripts/publish_longo.py <slug> --only-comment

Teste A/B de capa (Test & Compare) não existe na API: o script lista as 3 capas para você
subir no YouTube Studio (Editar vídeo → Miniatura → Testar e comparar).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_youtube as P  # noqa: E402  (login, agenda, capa, comentário)

ROOT = P.ROOT
HASHTAGS = {"HISTORIA": "#Historia", "CIENCIA": "#Ciencia", "MISTERIOS": "#Misterios"}
HASHTAG_ASSUNTO = {"historia": "#CamadaHistoria", "curiosidade": "#CamadaCuriosa", "tecnologia": "#CamadaTech", "games": "#CamadaGames", "misterio": "#CamadaMisterio"}
TAGS = {
    "HISTORIA": ["historia", "documentario", "curiosidades", "camadaextra", "historia real"],
    "MISTERIOS": ["misterios", "documentario", "curiosidades", "camadaextra", "misterio real"],
    "CIENCIA": ["ciencia", "documentario", "curiosidades", "camadaextra", "explicacao"],
}


def ler(p: Path) -> str:
    return p.read_text(encoding="utf-8").strip() if p.exists() else ""


def link_curto(url: str) -> str:
    """flickr.com/photos/<autor>/<id> → flic.kr/p/<id em base58> (link curto oficial do Flickr)."""
    m = re.search(r"flickr\.com/photos/[^/]+/(\d+)", url)
    if not m:
        return re.sub(r"^https?://(www\.)?", "", url)
    alfabeto, n, out = "123456789abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ", int(m[1]), ""
    while n:
        n, r = divmod(n, 58)
        out = alfabeto[r] + out
    return f"flic.kr/p/{out}"


def metadados(slug: str, assunto: str | None = None) -> dict:
    ep = ROOT / "episodes" / slug
    longo = json.loads(ler(ep / "longo.json"))
    titulo = P.clean_title(longo["titulo"])
    badge = longo.get("badge", "HISTORIA")
    assunto = assunto or longo.get("assunto")
    if assunto not in HASHTAG_ASSUNTO:
        raise SystemExit(f"Falta \"assunto\" em episodes/{slug}/longo.json ({', '.join(HASHTAG_ASSUNTO)}): define o dia da semana e a hashtag.")
    abertura = ler(ep / "descricao.md")
    capitulos = ler(ep / "capitulos.txt")
    if not abertura:
        raise SystemExit(f"Falta episodes/{slug}/descricao.md (2–4 linhas que abrem a pergunta, sem spoiler).")
    if not capitulos:
        raise SystemExit(f"Falta episodes/{slug}/capitulos.txt — rode: npx tsx scripts/render_longo.ts {slug}")

    fontes: list[str] = []
    creditos: list[str] = []
    usa_ia = False
    compactos: list[str] = []  # autor · licença · link curto (quando os créditos completos não cabem)
    for c in longo["capitulos"]:
        cap = ROOT / "episodes" / c["slug"]
        for f in json.loads(ler(cap / "fatos.json") or "[]"):
            if f.get("fonte") and f["fonte"] not in fontes:
                fontes.append(f["fonte"])
        man = json.loads(ler(cap / "broll" / "manifest.json") or "{}")
        for item in (man.values() if isinstance(man, dict) else man):
            if not isinstance(item, dict):
                continue
            ia = "gerada por ia" in (item.get("site") or "").lower()
            usa_ia = usa_ia or ia
            campos = [item.get("title"), "imagem gerada por IA (Gemini)"] if ia else [item.get("title"), item.get("author"), item.get("license"), item.get("url")]
            linha = " — ".join(x for x in campos if x)
            if linha and linha not in creditos:
                creditos.append(linha)
                compactos.append(linha if ia else " · ".join(x for x in [item.get("author"), item.get("license"), link_curto(item.get("url") or "")] if x))

    hashtags = f"#CamadaExtra {HASHTAG_ASSUNTO[assunto]} {HASHTAGS.get(badge, '#Historia')} #Documentario"

    def montar(lista: list[str]) -> str:
        partes = [abertura, "", "Capítulos:", capitulos]
        if fontes:
            partes += ["", "Fontes:", *fontes]
        if lista:
            partes += ["", "Imagens:", *lista]
        partes += ["", "Inscreva-se no Camada Extra (@camadaextratv) para mais histórias reais.", "", hashtags]
        return "\n".join(partes)

    descricao = montar(creditos)
    if len(descricao) > 5000:
        descricao = montar(compactos)
    if len(descricao) > 5000:  # limite do YouTube: corta os créditos excedentes, nunca os capítulos nem as hashtags
        corte = descricao.removesuffix(hashtags)[:4990 - len(hashtags)].rsplit("\n", 1)[0].rstrip()
        descricao = f"{corte}\n\n{hashtags}"
    return {
        "title": titulo,
        "description": descricao,
        "categoryId": P.BADGE_CATEGORY.get(badge, "27"),
        "tags": TAGS.get(badge, TAGS["HISTORIA"]),
        "defaultLanguage": "pt-BR",
        "defaultAudioLanguage": "pt-BR",
        "_ia": usa_ia,  # imagem realista gerada por IA: o YouTube exige o aviso de conteúdo sintético
    }


def capas(slug: str) -> tuple[Path | None, list[Path]]:
    """(capa escolhida 16:9, todas as variantes 16:9 para o Testar e comparar)."""
    spec_p = ROOT / "episodes" / slug / "thumbnail.json"
    todas = sorted((ROOT / "out" / "thumbs" / slug).glob("*_16x9.jpg"))
    if not spec_p.exists():
        return (todas[0] if todas else None), todas
    spec = json.loads(spec_p.read_text(encoding="utf-8"))
    escolhida = ROOT / "out" / "thumbs" / slug / f"{spec.get('chosen') or spec['variants'][0]['id']}_16x9.jpg"
    return (escolhida if escolhida.exists() else None), todas


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="reenvia mesmo com publish.json existente")
    ap.add_argument("--no-comment", action="store_true")
    ap.add_argument("--unlisted", action="store_true", help="envia já como não listado (só com o link), sem ocupar horário da grade")
    ap.add_argument("--only-thumbnail", action="store_true")
    ap.add_argument("--variant", help="com --only-thumbnail: aplica outra variante (ex.: b)")
    ap.add_argument("--only-comment", action="store_true")
    ap.add_argument("--quando", help='data e hora exatas em Brasília, ex.: "2027-02-16 12:00" (padrão: próximo horário livre)')
    ap.add_argument("--assunto", choices=sorted(HASHTAG_ASSUNTO), help="padrão: \"assunto\" do longo.json. Dia da semana e hashtag: historia = terça; curiosidade, tecnologia e games = quinta; misterio = sábado")
    ap.add_argument("--sem-planilha", action="store_true", help="não consulta a planilha da grade (só se o Drive estiver fora e o usuário concordar)")
    a = ap.parse_args()
    if a.quando and a.unlisted:
        raise SystemExit("Use --quando ou --unlisted, não os dois.")

    ep = ROOT / "episodes" / a.slug
    reg_p = ep / "publish.json"
    escolhida, todas = capas(a.slug)

    if a.only_thumbnail or a.only_comment:
        if not reg_p.exists():
            raise SystemExit(f"Sem publish.json para '{a.slug}': envie o vídeo primeiro.")
        reg = json.loads(reg_p.read_text(encoding="utf-8"))
        if a.dry_run:
            print(f"[DRY-RUN] {reg['url']}")
            return 0
        creds = P.autenticar()
        yt = P.cliente(creds)
        if a.only_thumbnail:
            capa = ROOT / "out" / "thumbs" / a.slug / f"{a.variant}_16x9.jpg" if a.variant else escolhida
            if not capa or not capa.exists():
                raise SystemExit("Capa 16:9 não encontrada — rode render_thumbnail.ts.")
            if P.aplicar_capa(yt, reg["videoId"], capa):
                reg["thumbnail"] = str(capa.relative_to(ROOT))
        else:
            reg["comment"] = P.postar_comentario(yt, creds, a.slug, reg)
        reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0

    video = ROOT / "out" / f"{a.slug}.mp4"
    if not video.exists():
        raise SystemExit(f"Falta {video.relative_to(ROOT)} — rode: npx tsx scripts/render_longo.ts {a.slug}")
    if reg_p.exists() and not a.force and not a.dry_run:
        prev = json.loads(reg_p.read_text(encoding="utf-8"))
        raise SystemExit(f"'{a.slug}' já foi enviado → {prev.get('url')}. Use --force para reenviar.")
    a.assunto = a.assunto or json.loads(ler(ep / "longo.json")).get("assunto")
    meta = metadados(a.slug, a.assunto)

    print(f"Arquivo   : {video.relative_to(ROOT)}")
    print(f"Título    : {meta['title']} ({len(meta['title'])}/100)")
    print(f"Capa      : {escolhida.relative_to(ROOT) if escolhida else '— (sem capa 16:9!)'}")
    if len(todas) > 1:
        print("Testar e comparar (subir no YouTube Studio): " + ", ".join(str(t.relative_to(ROOT)) for t in todas))
    print(f"Aviso de IA: {'sim' if meta['_ia'] else 'não'}")
    print(f"Comentário: {ler(ep / 'comentario.txt') or '— (sem comentario.txt)'}")
    if a.dry_run:
        print("\n[DRY-RUN] Nada foi enviado. Descrição:\n" + "-" * 50 + f"\n{meta['description']}\n" + "-" * 50)
        return 0

    creds = P.autenticar()
    yt = P.cliente(creds)
    quando = None
    if a.unlisted:
        print("Horário   : — (não listado)")
    else:
        minimo = datetime.now(timezone.utc) + timedelta(minutes=P.MARGEM_MINUTOS)
        ocupados, reservas = P.horarios_ocupados(yt, a.sem_planilha)
        if a.quando:
            quando = datetime.strptime(a.quando, "%Y-%m-%d %H:%M").replace(tzinfo=P.FUSO)
            if quando < minimo:
                raise SystemExit(f"--quando {a.quando} já passou ou está perto demais.")
            if quando.astimezone(timezone.utc) in {o.astimezone(timezone.utc) for o in ocupados}:
                raise SystemExit(f"--quando {a.quando}: já existe um vídeo agendado nesse horário.")
            if quando in reservas:
                print(f"⚠ Esse horário está reservado na planilha: \"{reservas[quando]}\"")
        else:
            ocupados |= set(reservas)
            quando = P.proximo_horario(minimo, ocupados, "longo", P.DIA_DO_ASSUNTO.get(a.assunto))
        print(f"Horário   : {quando:%d/%m/%Y às %H:%M} (Brasília)")
    reg = P.enviar(yt, video, meta, quando)
    reg["formato"] = "longo"
    # antes da espera da capa: uma interrupção não pode perder o registro do envio
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if escolhida and P.aplicar_capa(yt, reg["videoId"], escolhida):
        reg["thumbnail"] = str(escolhida.relative_to(ROOT))
    if not a.no_comment:
        reg["comment"] = P.postar_comentario(yt, creds, a.slug, reg)
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"✔ Registro salvo em {reg_p.relative_to(ROOT)}")
    if quando:
        P.grade_planilha.atualizar(yt, {reg["videoId"]: {"titulo": meta["title"], "quando": quando, "longo": True}})
    if len(todas) > 1:
        print("→ Agora suba as outras capas em Testar e comparar no YouTube Studio (a API não faz o teste A/B).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
