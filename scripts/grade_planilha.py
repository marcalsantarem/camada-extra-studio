#!/usr/bin/env python3
"""Planilha da grade (grade-camada-extra.xlsx no Google Drive), refeita a partir da fila real do YouTube.

  python3 scripts/grade_planilha.py               atualiza a planilha no Drive (mesmo arquivo, mesmo link)
  python3 scripts/grade_planilha.py --local X.xlsx  só grava uma cópia local, sem tocar no Drive

publish_youtube.py, publish_longo.py e alterar_video.py chamam isto sozinhos. Mudança feita à mão no YouTube Studio
só aparece na próxima atualização. O que o dono do canal escrever num horário vazio é mantido como anotação (em roxo),
reserva o horário (o agendador automático pula) e fica
até ele apagar ou até um vídeo ocupar o horário no YouTube. Outras abas do arquivo não são tocadas.
"""
from __future__ import annotations

import argparse
import io
from datetime import date, datetime, timedelta
from pathlib import Path

ARQUIVO = "1pmwDtol6ExJqF0kgbq1bglb6-vVWmDLc"
TIPO = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
ABA_NOVA, ABA_ANTERIOR, ABA_BASE = "Grade nova", "Até 01-01", "_base"
VAZIO, DEMANDA, NADA = "VAZIO", "sob demanda", "—"
AUTOMATICOS = {VAZIO, DEMANDA, NADA, "já passou", ""}
CORES = {"short": "DDEBF7", "longo": "FFD966", "nota": "E4DFEC", VAZIO: "F4B6B6", DEMANDA: "EDEDED", NADA: "FFFFFF"}
SEMANA = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
NOMES = {(8, 0): "Assunto do dia", (10, 0): "Notícia da manhã", (12, 0): "Vídeo longo", (16, 0): "Short normal",
         (19, 0): "Notícia da noite", (21, 30): "Short normal"}
ATRASO = timedelta(minutes=5)  # o vídeo pode entrar no ar uns minutos depois do horário marcado


def ler_notas(wb) -> dict[datetime, str]:
    """O que foi escrito à mão nos horários vazios desde a última atualização (compara com a aba oculta _base)."""
    if ABA_BASE not in wb.sheetnames:
        return {}
    notas = {}
    for aba, rotulo, coluna, quando, valor, era_nota in wb[ABA_BASE].iter_rows(min_row=2, values_only=True):
        if aba not in wb.sheetnames:
            continue
        ws = wb[aba]
        linha = next((r for r in range(1, ws.max_row + 1) if ws.cell(r, 1).value == rotulo), None)
        atual = str(ws.cell(linha, coluna).value or "").strip() if linha else ""
        if atual not in AUTOMATICOS and (era_nota or atual != str(valor)):
            notas[datetime.fromisoformat(quando)] = atual
    return notas


def montar(wb, fila: list[dict], notas: dict[datetime, str], agora: datetime) -> list[str]:
    """Refaz as abas da grade dentro de wb. Devolve avisos."""
    import publish_youtube as P
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter as letra

    borda = Border(*[Side(style="thin", color="BFBFBF")] * 4)

    def celula(ws, r, c, valor, cor=None, **fonte):
        z = ws.cell(r, c, valor)
        if isinstance(valor, str):
            z.data_type = "s"  # título começado por "=" é texto, não fórmula
        z.font, z.border = Font(name="Arial", **{"size": 10, **fonte}), borda
        z.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        if cor:
            z.fill = PatternFill("solid", fgColor=cor)

    def tipo_vazio(q: datetime, grade) -> str:
        k = grade[(q.hour, q.minute)][q.weekday()]
        if k == P.M:
            return DEMANDA
        return NADA if q < agora or k is None or (k == P.L and q.date() in P.SEM_LONGO) else VAZIO

    for nome in (ABA_NOVA, ABA_ANTERIOR, ABA_BASE):
        if nome in wb.sheetnames:
            del wb[nome]
    avisos, base = [], []
    ultimo = max([v["quando"].date() for v in fila] + [q.date() for q in notas] + [agora.date()])
    ultimo += timedelta(days=6 - ultimo.weekday())
    inicio = agora.date() - timedelta(days=agora.weekday())
    corte = P.INICIO_GRADE_NOVA
    partes = [(ABA_NOVA, max(inicio, corte), max(ultimo, corte), P.GRADE_SEMANAL)]
    if inicio < corte:
        partes.append((ABA_ANTERIOR, inicio, corte - timedelta(days=1), P.GRADE_SEMANAL_ANTERIOR))
    for posicao, (aba, d, fim, grade) in enumerate(partes):
        ws = wb.create_sheet(aba, posicao)
        horas = sorted(grade)
        n = len(horas)
        ws["A1"], ws["A1"].font = f"Grade do Camada Extra: {d:%d/%m/%Y} a {fim:%d/%m/%Y}", Font(name="Arial", bold=True, size=14)
        ws["A2"] = (f"Atualizada sozinha em {agora:%d/%m/%Y às %H:%M} (Brasília), a partir do YouTube. Escreva só nos horários vazios: "
                    "sua anotação fica em roxo e reserva o horário, mas não agenda nada.")
        ws["A2"].font = Font(name="Arial", size=9, italic=True)
        for c, (texto, cor) in enumerate((("Short", "short"), ("Vídeo longo", "longo"), ("Vazio (buraco)", VAZIO),
                                          ("Reservado por você (não agendado)", "nota"), ("Notícia: só quando você pedir", DEMANDA)), 2):
            celula(ws, 3, c, texto, CORES[cor], size=9)
        for c, h in enumerate(["Dia", *(f"{h:02d}:{m:02d}\n{NOMES.get((h, m), '') if aba == ABA_NOVA else ''}".strip() for h, m in horas), "Fora da grade", "Vazios"], 1):
            celula(ws, 5, c, h, "1F2937", bold=True, color="FFFFFF")
        r, totais = 6, [0] * n
        while d <= fim:
            rotulo, vazios, usados = f"{SEMANA[d.weekday()]} {d:%d/%m}", 0, set()
            celula(ws, r, 1, rotulo, bold=True)
            for c, (h, m) in enumerate(horas, 2):
                q = datetime(d.year, d.month, d.day, h, m, tzinfo=P.FUSO)
                v = next((v for v in fila if v["id"] not in usados and timedelta(0) <= v["quando"] - q <= ATRASO), None)
                nota = notas.get(q)
                if v:
                    usados.add(v["id"])
                    valor, tipo = v["titulo"], "longo" if v["longo"] else "short"
                    if nota and nota != valor:
                        avisos.append(f"{q:%d/%m %H:%M}: a anotação \"{nota}\" saiu, porque o horário tem \"{valor}\" no YouTube")
                    nota = None
                elif nota and q >= agora:
                    valor, tipo = nota, "nota"
                else:
                    valor = tipo = tipo_vazio(q, grade)
                    nota = None
                    if valor == VAZIO:
                        vazios += 1
                        totais[c - 2] += 1
                celula(ws, r, c, valor, CORES[tipo], bold=tipo in (VAZIO, "longo"), italic=tipo == "nota",
                       color={VAZIO: "9C0006", DEMANDA: "7F7F7F", NADA: "BFBFBF", "nota": "5B3A8C"}.get(tipo, "000000"))
                base.append((aba, rotulo, c, q.isoformat(), valor, bool(nota)))
            fora = [v for v in fila if v["quando"].date() == d and v["id"] not in usados]
            celula(ws, r, n + 2, "\n".join(f"{v['quando']:%H:%M} {v['titulo']}" for v in fora) or None, CORES["short"] if fora else None)
            celula(ws, r, n + 3, vazios)
            ws.row_dimensions[r].height = max(44, 30 * len(fora))
            r, d = r + 1, d + timedelta(days=1)
        for c, valor in enumerate(["Vazios", *totais, None, sum(totais)], 1):
            celula(ws, r, c, valor, "D9D9D9", bold=True)
        for c in range(1, n + 4):
            ws.column_dimensions[letra(c)].width = 11 if c in (1, n + 3) else 27
        ws.row_dimensions[3].height, ws.row_dimensions[5].height = 28, 34
        ws.freeze_panes, ws.sheet_view.showGridLines = "B6", False
        ws.page_setup.orientation, ws.page_setup.fitToHeight = "landscape", 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_title_rows = "5:5"
    ws = wb.create_sheet(ABA_BASE)
    ws.sheet_state = "hidden"
    ws.append(["aba", "dia", "coluna", "quando", "valor", "anotacao"])
    for linha in base:
        ws.append(linha)
        ws.cell(ws.max_row, 5).data_type = "s"
    wb.active = 0
    return avisos


def reservados() -> dict[datetime, str]:
    """Horários que o dono do canal reservou escrevendo na planilha do Drive. Erro de leitura sobe para quem chamou."""
    import drive_envio as D
    from openpyxl import load_workbook
    r = D.sessao().get(f"{D.API}/{ARQUIVO}", params={"alt": "media"})
    if r.status_code != 200:
        D._ok(r)
    wb = load_workbook(io.BytesIO(r.content))
    if ABA_BASE not in wb.sheetnames:
        raise RuntimeError("a planilha perdeu a aba oculta _base: rode python3 scripts/grade_planilha.py")
    return ler_notas(wb)


def atualizar(youtube, novos: dict[str, dict] | None = None, notas: dict | None = None, local: Path | None = None, limpar: bool = False) -> bool:
    """Refaz a planilha no Drive. Nunca interrompe quem chamou: o erro vira aviso.

    novos: {videoId: {"titulo", "quando"}} do que acabou de mudar (o YouTube demora a devolver o valor novo).
    """
    try:
        import drive_envio as D
        import publish_youtube as P
        from openpyxl import Workbook, load_workbook

        agora = datetime.now(P.FUSO)
        fila = [v for v in P.fila_do_canal(youtube) if v["quando"].date() >= agora.date() - timedelta(days=agora.weekday())]
        por_id = {v["id"]: v for v in fila}
        for vid, dados in (novos or {}).items():
            if vid in por_id:
                por_id[vid].update(dados)
            elif dados.get("quando") and dados.get("titulo"):
                fila.append({"id": vid, "longo": False, **dados})
        if not fila:
            raise RuntimeError("o YouTube não devolveu nenhum vídeo: a planilha ficou como estava")
        if local:
            wb = Workbook()
            montar(wb, fila, notas or {}, agora)
            del wb["Sheet"]
            wb.save(local)
            print(f"✔ Planilha da grade salva em {local}")
            return True
        s = D.sessao()
        campos = {"fields": "id,name,trashed,headRevisionId"}
        antes = D._ok(s.get(f"{D.API}/{ARQUIVO}", params=campos))
        if antes.get("trashed"):
            raise RuntimeError("a planilha está na lixeira do Drive")
        r = s.get(f"{D.API}/{ARQUIVO}", params={"alt": "media"})
        if r.status_code != 200:
            D._ok(r)
        wb = load_workbook(io.BytesIO(r.content))
        escritas = ler_notas(wb)
        if limpar:
            for q, texto in escritas.items():
                print(f"Anotação apagada: {q:%d/%m %H:%M} {texto}")
            escritas = {}
        for aviso in montar(wb, fila, {**escritas, **(notas or {})}, agora):
            print("⚠ Planilha:", aviso)
        saida = io.BytesIO()
        wb.save(saida)
        if D._ok(s.get(f"{D.API}/{ARQUIVO}", params=campos))["headRevisionId"] != antes["headRevisionId"]:
            raise RuntimeError("alguém editou a planilha agora mesmo: rode de novo")
        D._ok(s.patch(f"{D.UPLOAD}/{ARQUIVO}", params={"uploadType": "media", "fields": "id"}, data=saida.getvalue(), headers={"Content-Type": TIPO}, timeout=120))
        print(f"✔ Planilha da grade atualizada no Drive ({antes['name']}, {sum(v['quando'] > agora for v in fila)} vídeos agendados)")
        return True
    except Exception as e:  # noqa: BLE001
        print(f"⚠ Planilha da grade não atualizada: {str(e)[:300]}\n  Rode depois: python3 scripts/grade_planilha.py")
        return False


def main() -> int:
    import publish_youtube as P
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--local", type=Path, metavar="ARQUIVO.xlsx")
    ap.add_argument("--limpar-anotacoes", action="store_true", help="apaga o que foi escrito à mão nos horários (só a pedido do usuário)")
    a = ap.parse_args()
    return 0 if atualizar(P.cliente(P.autenticar()), local=a.local, limpar=a.limpar_anotacoes) else 1


if __name__ == "__main__":
    raise SystemExit(main())
