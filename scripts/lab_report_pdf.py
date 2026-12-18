#!/usr/bin/env python3
"""Relatório PDF dos episódios de laboratório (sem render de vídeo).

Lê episodes/<slug>/relatorio/relatorio.json de cada slug e monta um PDF para o
dono do canal validar as escolhas do studio: versões, leitor frio, arco/moldura,
roteiro, título/descrição, capas, revisores e 3 quadros de prévia.

  python3 scripts/lab_report_pdf.py lab-a lab-b ... --out out/relatorio-lab.pdf
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("DV", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVB", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")

INK = colors.HexColor("#111827")
MUTED = colors.HexColor("#6B7280")
ACCENT = colors.HexColor("#EF4444")
LIGHT = colors.HexColor("#F3F4F6")
OK = colors.HexColor("#16A34A")
WARN = colors.HexColor("#D97706")

S = {
    "h1": ParagraphStyle("h1", fontName="DVB", fontSize=17, leading=21, textColor=INK, spaceAfter=2),
    "h2": ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, textColor=ACCENT, spaceBefore=8, spaceAfter=3),
    "p": ParagraphStyle("p", fontName="DV", fontSize=8.6, leading=11.6, textColor=INK),
    "small": ParagraphStyle("small", fontName="DV", fontSize=7.4, leading=9.6, textColor=MUTED),
    "cell": ParagraphStyle("cell", fontName="DV", fontSize=7.6, leading=9.8, textColor=INK),
    "cellb": ParagraphStyle("cellb", fontName="DVB", fontSize=7.6, leading=9.8, textColor=INK),
    "cap": ParagraphStyle("cap", fontName="DV", fontSize=7, leading=9, textColor=MUTED, alignment=TA_CENTER),
    "big": ParagraphStyle("big", fontName="DVB", fontSize=12, leading=15, textColor=INK),
    "cover": ParagraphStyle("cover", fontName="DVB", fontSize=24, leading=29, textColor=INK),
}
W = A4[0] - 30 * mm


def t(x) -> str:
    return escape("" if x is None else str(x)).replace("\n", "<br/>")


def P(x, st="p") -> Paragraph:
    return Paragraph(x if isinstance(x, str) else t(x), S[st])


def nota_cor(n) -> str:
    try:
        n = float(n)
    except (TypeError, ValueError):
        return "#6B7280"
    return "#16A34A" if n >= 8 else ("#D97706" if n >= 6.5 else "#DC2626")


def img(base: Path, rel: str | None, w: float, h: float | None = None):
    if not rel:
        return P("(sem imagem)", "small")
    p = (base / rel) if not Path(rel).is_absolute() else Path(rel)
    if not p.exists():
        return P(f"(faltou {t(rel)})", "small")
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(str(p)).getSize()
    scale = w / iw
    if h and ih * scale > h:
        scale = h / ih
    return Image(str(p), width=iw * scale, height=ih * scale)


def grid(rows, widths, head=True, style_extra=()):
    tb = Table(rows, colWidths=widths, repeatRows=1 if head else 0)
    st = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]
    if head:
        st.append(("BACKGROUND", (0, 0), (-1, 0), LIGHT))
    tb.setStyle(TableStyle(st + list(style_extra)))
    return tb


def bullets(items) -> str:
    return "<br/>".join(f"• {t(i)}" for i in (items or [])) or "—"


def episodio(slug: str) -> list:
    base = ROOT / "episodes" / slug
    r = json.loads((base / "relatorio" / "relatorio.json").read_text(encoding="utf-8"))
    out: list = []
    orig = r.get("videoOriginal") or {}
    out.append(P(t(r.get("tituloFinal") or slug), "h1"))
    out.append(P(f"<b>Assunto:</b> {t(r.get('assunto'))}<br/>"
                 f"<b>Vídeo original no canal:</b> {t(orig.get('titulo'))} ({t(orig.get('id'))}) — só o assunto foi reaproveitado", "small"))
    if r.get("aviso"):
        out.append(Spacer(1, 3))
        out.append(P(f"<font color='#D97706'><b>⚠ {t(r['aviso'])}</b></font>"))

    # Decisões
    out.append(P("Decisões do studio", "h2"))
    dec = [
        [P("Formato", "cellb"), P(f"{t(r.get('formato'))} · {t(r.get('duracaoS'))} s — {t(r.get('formatoMotivo'))}", "cell")],
        [P("Arco", "cellb"), P(f"<b>{t(r.get('arco'))}</b> — {t(r.get('arcoMotivo'))}", "cell")],
        [P("Moldura", "cellb"), P(f"<b>{t(r.get('moldura'))}</b>" + (f" — motivo: {t(r.get('molduraMotivo'))}" if r.get("molduraMotivo") else " — nenhuma fantasia: o assunto não pede"), "cell")],
    ]
    d = r.get("direcao") or {}
    dec.append([P("Direção", "cellb"), P(f"{t(d.get('resumo'))}<br/><font color='#6B7280'>{t(d.get('cenas'))} cenas · biomas: {t(', '.join(d.get('biomas') or []))} · host: {t(d.get('hostVariant'))} · gag principal: {t(d.get('gagPrincipal'))}</font>", "cell")])
    out.append(grid(dec, [24 * mm, W - 24 * mm], head=False))

    # Versões + leitor frio
    out.append(P("Roteirista: 3 versões → leitor frio (sem contexto)", "h2"))
    lf = r.get("leitorFrio") or {}
    notas = lf.get("notas") or {}
    rows = [[P(h, "cellb") for h in ("", "Título", "Arco / moldura", "Ângulo", "Nota")]]
    extra = []
    for i, v in enumerate(r.get("versoes") or [], start=1):
        n = notas.get(v.get("letra"))
        esc = v.get("letra") == lf.get("escolha")
        rows.append([
            P(f"<b>{t(v.get('letra'))}</b>{' ✔' if esc else ''}", "cell"), P(t(v.get("titulo")), "cell"),
            P(f"{t(v.get('arco'))} / {t(v.get('moldura'))}", "cell"), P(t(v.get("angulo")), "cell"),
            P(f"<font color='{nota_cor(n)}'><b>{t(n)}</b></font>", "cell"),
        ])
        if esc:
            extra.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#FEF2F2")))
    out.append(grid(rows, [10 * mm, 48 * mm, 34 * mm, W - 108 * mm, 16 * mm], style_extra=extra))
    out.append(Spacer(1, 3))
    out.append(P(f"<b>Escolha do leitor:</b> {t(lf.get('escolha'))} — {t(lf.get('motivo'))}"))
    out.append(P(f"<b>Correções pedidas:</b><br/>{bullets(lf.get('correcoes'))}", "cell"))
    if lf.get("aplicadas"):
        out.append(P(f"<b>Aplicadas:</b><br/>{bullets(lf.get('aplicadas'))}", "cell"))
    for k, rl in enumerate(r.get("releituras") or [], start=2):
        out.append(P(f"<b>Leitura {k}:</b> <font color='{nota_cor(rl.get('nota'))}'><b>{t(rl.get('nota'))}</b></font> — {t(rl.get('resumo'))}", "cell"))

    # Textos das versões (compacto)
    vt = [[P("Versão", "cellb"), P("Texto falado", "cellb")]]
    for v in r.get("versoes") or []:
        vt.append([P(f"<b>{t(v.get('letra'))}</b>", "cell"), P(t(v.get("texto")), "small")])
    out.append(Spacer(1, 4))
    out.append(grid(vt, [14 * mm, W - 14 * mm]))

    # Roteiro final
    out.append(P("Roteiro final", "h2"))
    nt = r.get("naTela") or []
    if nt:
        rows = [[P("Fala", "cellb"), P("Na tela (mudo)", "cellb")]] + [[P(t(a), "cell"), P(t(b), "cell")] for a, b in nt]
        out.append(grid(rows, [W * 0.52, W * 0.48]))
    else:
        out.append(P(t(r.get("roteiroFinal"))))

    # Título e descrição
    out.append(P("Título e descrição", "h2"))
    tit = "<br/>".join(f"{'✔ ' if x == r.get('tituloFinal') else '· '}{t(x)}" for x in (r.get("titulos") or []))
    out.append(grid([
        [P("Candidatos", "cellb"), P(tit, "cell")],
        [P("Título final", "cellb"), P(f"<b>{t(r.get('tituloFinal'))}</b> ({len(r.get('tituloFinal') or '')} caracteres)", "cell")],
        [P("Descrição", "cellb"), P(t(r.get("descricaoFinal")), "cell")],
    ], [24 * mm, W - 24 * mm], head=False))

    out.append(PageBreak())

    # Capa
    out.append(P(f"{t(r.get('tituloFinal') or slug)} — capa, revisores e prévia", "big"))
    out.append(P("Capa: 3 conceitos → revisor frio do feed", "h2"))
    cp = r.get("capa") or {}
    cl = (cp.get("revisor") or {}).get("clicaria") or {}
    cells, caps = [], []
    for v in cp.get("variantes") or []:
        esc = v.get("id") == cp.get("escolhida")
        cells.append(img(base, v.get("img"), 30 * mm, 53 * mm))
        caps.append(P(f"<b>{t(v.get('id'))}{' ✔ escolhida' if esc else ''}</b> · clicaria {t(cl.get(v.get('id'), '?'))}/3<br/>{t(v.get('arquetipo'))}: {t(v.get('conceito'))}", "cap"))
    final = img(base, "relatorio/capa.jpg", 40 * mm, 70 * mm)
    if cells:
        n = len(cells)
        inner = Table([cells, caps], colWidths=[38 * mm] * n)
        inner.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        right = Table([[final], [P("<b>Capa final (com ajustes)</b>", "cap")]], colWidths=[50 * mm])
        right.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
        row = Table([[inner, right]], colWidths=[W - 52 * mm, 52 * mm])
        row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
        out.append(row)
    out.append(P(f"<b>Revisor da capa:</b> {t((cp.get('revisor') or {}).get('resumo'))}", "cell"))
    if cp.get("ajustes"):
        out.append(P(f"<b>Ajustes aplicados:</b> {t('; '.join(cp['ajustes']))}", "cell"))
    wide = base / "relatorio" / "capa_16x9.jpg"
    if wide.exists():
        out.append(Spacer(1, 3))
        out.append(KeepTogether([img(base, "relatorio/capa_16x9.jpg", 70 * mm), P("thumbnail 16:9", "cap")]))

    # Revisores
    out.append(P("Revisores frios", "h2"))
    im = r.get("imagens") or {}
    rows = [[P("Imagens", "cellb"), P(f"{t(im.get('revisor'))}<br/><b>Rejeitadas:</b> {t('; '.join(im.get('rejeitadas') or []) or 'nenhuma')}<br/><b>Faltando → plano B:</b> {t('; '.join(im.get('faltando') or []) or 'nada')}<br/><b>B-roll:</b> {t(im.get('brollPct'))}% do tempo", "cell")]]
    for m in r.get("videoMudo") or []:
        rows.append([P(f"Vídeo mudo<br/>rodada {t(m.get('rodada'))}<br/><font color='{nota_cor(m.get('nota'))}'><b>nota {t(m.get('nota'))}</b></font>", "cellb"),
                     P(f"{t(m.get('resumo'))}" + (f"<br/><b>Ajustes:</b> {t('; '.join(m.get('ajustes') or []))}" if m.get("ajustes") else ""), "cell")])
    out.append(grid(rows, [24 * mm, W - 24 * mm], head=False))

    # Quadros
    out.append(P("Como o vídeo ficaria (3 quadros, sem render)", "h2"))
    fr = r.get("frames") or []
    if fr:
        row = [img(base, f.get("img"), 38 * mm, 60 * mm) for f in fr]
        cap = [P(f"{t(round((f.get('ms') or 0) / 1000, 1))} s — {t(f.get('legenda'))}", "cap") for f in fr]
        tb = Table([row, cap], colWidths=[W / len(fr)] * len(fr))
        tb.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        out.append(tb)
    if r.get("bugsStudio"):
        out.append(P("Problemas do studio encontrados", "h2"))
        out.append(P(bullets(r["bugsStudio"]), "cell"))
    if r.get("fontes"):
        out.append(P(f"<b>Fontes:</b> {t(' · '.join(r['fontes']))}", "small"))
    out.append(PageBreak())
    return out, r


def capa_do_relatorio(resumos: list[tuple[str, dict]]) -> list:
    out = [P("Camada Extra — teste do studio", "cover"), Spacer(1, 4),
           P(f"{len(resumos)} assuntos de vídeos do canal refeitos do zero pelo processo atual: pesquisa, 3 versões, leitor frio, "
             "arco e moldura, título, capa com revisor, direção e revisor do vídeo mudo. Nenhum vídeo foi renderizado: "
             "as imagens são capas e quadros soltos do storyboard.", "p"), Spacer(1, 8)]
    rows = [[P(h, "cellb") for h in ("#", "Título final", "Arco", "Moldura", "Leitor", "Mudo", "Capa")]]
    for i, (slug, r) in enumerate(resumos, 1):
        lf = r.get("leitorFrio") or {}
        ns = [x.get("nota") for x in (r.get("releituras") or []) if x.get("nota") is not None]
        ln = ns[-1] if ns else (lf.get("notas") or {}).get(lf.get("escolha"))
        mn = ((r.get("videoMudo") or [{}])[-1]).get("nota")
        cp = r.get("capa") or {}
        cl = ((cp.get("revisor") or {}).get("clicaria") or {}).get(cp.get("escolhida"))
        rows.append([P(str(i), "cell"), P(t(r.get("tituloFinal")), "cell"), P(t(r.get("arco")), "cell"), P(t(r.get("moldura")), "cell"),
                     P(f"<font color='{nota_cor(ln)}'><b>{t(ln)}</b></font>", "cell"), P(f"<font color='{nota_cor(mn)}'><b>{t(mn)}</b></font>", "cell"),
                     P(f"{t(cl)}/3", "cell")])
    out.append(grid(rows, [7 * mm, W - 102 * mm, 26 * mm, 22 * mm, 15 * mm, 15 * mm, 17 * mm]))
    out.append(Spacer(1, 6))
    out.append(P("Meta: nota ≥ 8 no leitor frio e no vídeo mudo, capa escolhida com “clicaria 3/3”. Verde ≥ 8 · laranja 6,5–7,9 · vermelho &lt; 6,5.", "small"))
    out.append(PageBreak())
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--out", default="out/relatorio-lab.pdf")
    a = ap.parse_args()
    corpo, resumos = [], []
    for s in a.slugs:
        if not (ROOT / "episodes" / s / "relatorio" / "relatorio.json").exists():
            print(f"⚠ {s}: sem relatorio.json, pulei")
            continue
        flow, r = episodio(s)
        corpo += flow
        resumos.append((s, r))
    story = capa_do_relatorio(resumos) + corpo
    if story and isinstance(story[-1], PageBreak):
        story.pop()
    out = Path(a.out) if Path(a.out).is_absolute() else ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)

    def rodape(c, doc):
        c.setFont("DV", 7)
        c.setFillColor(MUTED)
        c.drawString(15 * mm, 8 * mm, "Camada Extra · relatório do studio (sem render)")
        c.drawRightString(A4[0] - 15 * mm, 8 * mm, str(doc.page))

    SimpleDocTemplate(str(out), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=13 * mm, bottomMargin=14 * mm,
                      title="Camada Extra — teste do studio").build(story, onFirstPage=rodape, onLaterPages=rodape)
    print(f"✔ {out} ({len(resumos)} episódios)")


if __name__ == "__main__":
    main()
