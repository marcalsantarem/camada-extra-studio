#!/usr/bin/env python3
"""Portão determinístico (autorrejeitar) ANTES de chamar revisores frios ou QA visual caro.

Roda todas as checagens objetivas disponíveis para o episódio e grava
`episodes/<slug>/qa/autorrejeitar.json`. Só quando `aprovado: true` (zero erros bloqueantes)
vale gastar revisão visual de LLM ou entrega final.

Etapas executadas:
  1. Validação do storyboard (`validate_documental.ts` quando `node_modules` existir; sempre checa estrutura/hold em Python)
  2. Auditoria de recortes 2.5D de qualquer cena `portrait` (`recorte_retrato.py --auditar`)
  3. Legibilidade WCAG + zona segura (`qa_legibilidade.py --dir out/qa/<slug>`, se `frames_diff/` existir)
  4. Repetição visual de cenas (`qa_cenas_iguais.py`, se houver `.mp4` ou `out/qa/<slug>/index.json`)
  5. Conferência do `.mp4` pronto (`qa_video.py`, se `out/<slug>.mp4` existir)

Uso:
  python3 scripts/qa_autorrejeitar.py <slug> [--comparar outro1 outro2] [--estrito]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOLD_MIN_MS = 350


def _checar_hold_python(sb: dict) -> tuple[list[str], list[str]]:
    """Confere se textos e eventos de motion terminam com folga (hold) antes do corte/transição."""
    erros, avisos = [], []
    scenes = sb.get("scenes", [])
    for i, s in enumerate(scenes):
        dur = s["endMs"] - s["startMs"]
        prox = scenes[i + 1] if i + 1 < len(scenes) else None
        ent = prox.get("enter") if prox else None
        come_fim = 0
        if ent:
            d = ent.get("durationMs") or (960 if str(ent.get("type", "")).startswith("cobre:") else 520)
            come_fim = d // 2
        limite_util = dur - come_fim

        if s.get("sceneType") == "motion":
            for li, layer in enumerate(s.get("layers", [])):
                ini = layer.get("fromMs", 0)
                if ini > limite_util - HOLD_MIN_MS:
                    avisos.append(
                        f"hold curto em {s['id']}[{li}] ({layer.get('piece')}): entra em {ini}ms com apenas {limite_util - ini}ms úteis antes da saída"
                    )
                props = layer.get("props") or {}
                for k in ("carimboMs", "marcaMs", "circulaMs", "escolheMs"):
                    v = props.get(k)
                    if isinstance(v, (int, float)) and ini + v > limite_util - HOLD_MIN_MS:
                        avisos.append(
                            f"hold curto em {s['id']} ({layer.get('piece')}.{k}={v}): resta < {HOLD_MIN_MS}ms antes da saída"
                        )
    return erros, avisos


def _rodar(cmd: list[str], nome: str) -> dict:
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return {
        "etapa": nome,
        "ok": r.returncode == 0,
        "codigo": r.returncode,
        "saida": (r.stdout + r.stderr).strip().splitlines()[-12:],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--comparar", nargs="*", default=[], help="outros slugs para cruzar no qa_cenas_iguais")
    ap.add_argument("--estrito", action="store_true", help="exige vídeo renderizado e frames_diff presentes")
    args = ap.parse_args()

    slug = args.slug
    sb_path = ROOT / "episodes" / slug / "storyboard.json"
    if not sb_path.exists():
        print(f"✗ não achei {sb_path}", file=sys.stderr)
        return 2
    sb = json.loads(sb_path.read_text(encoding="utf-8"))

    etapas = []
    bloqueantes = []
    avisos = []

    # 1. Validador TypeScript (se node_modules existir) + checagem de hold em Python
    if (ROOT / "node_modules" / ".bin" / "tsx").exists():
        res = _rodar(["npx", "tsx", "scripts/validate_documental.ts", str(sb_path.relative_to(ROOT))], "validate_documental")
        etapas.append(res)
        if not res["ok"]:
            bloqueantes.append("validate_documental falhou")
    else:
        avisos.append("node_modules ausente: validate_documental.ts pulado (rodado só hold/estrutura em Python)")

    e_hold, a_hold = _checar_hold_python(sb)
    bloqueantes.extend(e_hold)
    avisos.extend(a_hold)

    # 2. Auditoria de recortes 2.5D para cenas portrait
    for s in sb.get("scenes", []):
        if s.get("sceneType") == "portrait":
            fg = ROOT / (s["image"].rsplit(".", 1)[0] + "_fg.webp")
            if fg.exists():
                res = _rodar([sys.executable, "scripts/recorte_retrato.py", "--auditar", str(fg)], f"recorte:{s['id']}")
                etapas.append(res)
                if not res["ok"]:
                    bloqueantes.append(f"recorte 2.5D reprovado em {s['id']}")
            else:
                bloqueantes.append(f"falta recorte {fg.relative_to(ROOT)} para cena {s['id']}")

    # 3. Legibilidade WCAG + zona segura (quando frames_diff foi gerado)
    qa_dir = ROOT / "out" / "qa" / slug
    if (qa_dir / "frames_diff").exists():
        res = _rodar([sys.executable, "scripts/qa_legibilidade.py", "--dir", str(qa_dir)], "qa_legibilidade")
        etapas.append(res)
        if not res["ok"]:
            bloqueantes.append("qa_legibilidade encontrou contraste WCAG ou zona segura reprovados")
    elif args.estrito:
        bloqueantes.append("falta out/qa/<slug>/frames_diff (rode qa_contact_sheet.ts --diff-texto)")
    else:
        avisos.append("frames_diff ausente: rode qa_contact_sheet.ts <slug> --diff-texto para checar WCAG e zona segura")

    # 4. Cenas repetidas
    mp4 = ROOT / "out" / f"{slug}.mp4"
    if mp4.exists() or (qa_dir / "index.json").exists():
        res = _rodar([sys.executable, "scripts/qa_cenas_iguais.py", slug, *args.comparar], "qa_cenas_iguais")
        etapas.append(res)
        if not res["ok"]:
            bloqueantes.append("qa_cenas_iguais detectou cenas repetidas")

    # 5. QA técnico do .mp4
    if mp4.exists():
        res = _rodar([sys.executable, "scripts/qa_video.py", slug], "qa_video")
        etapas.append(res)
        if not res["ok"]:
            bloqueantes.append("qa_video reprovou o .mp4")
    elif args.estrito:
        bloqueantes.append(f"vídeo não renderizado: {mp4.relative_to(ROOT)}")

    rel_dir = ROOT / "episodes" / slug / "qa"
    rel_dir.mkdir(parents=True, exist_ok=True)
    rel = {
        "slug": slug,
        "aprovado": len(bloqueantes) == 0,
        "bloqueantes": bloqueantes,
        "avisos": avisos,
        "etapas": etapas,
    }
    out_file = rel_dir / "autorrejeitar.json"
    out_file.write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for a in avisos:
        print(f"⚠ {a}")
    for b in bloqueantes:
        print(f"✗ {b}")
    print(f"{'✔ AUTORREJEITAR APROVADO — liberado para revisor frio/visual' if rel['aprovado'] else '✗ AUTORREJEITAR BLOQUEOU — corrija antes de chamar revisor'}")
    print(f"  relatório: {out_file.relative_to(ROOT)}")
    return 0 if rel["aprovado"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
