#!/usr/bin/env python3
"""Registra o estúdio na API do Openverse (grátis) e grava as chaves no .env.local, sem imprimi-las.

Sem chave, o Openverse limita os acessos anônimos e responde 429 depressa. Com chave (e o e-mail
confirmado pelo link que o Openverse envia), o limite sobe bastante.

Uso:
  python3 scripts/openverse_register.py --email voce@exemplo.com
Depois: abra o e-mail do Openverse e clique no link de verificação.
"""
from __future__ import annotations

import argparse
import os
import secrets
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env.local"


def set_keys(values: dict[str, str]) -> None:
    lines = ENV.read_text(encoding="utf-8").splitlines() if ENV.exists() else []
    lines = [l for l in lines if l.split("=", 1)[0].strip() not in values]
    lines += [f"{k}={v}" for k, v in values.items()]
    ENV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.chmod(ENV, 0o600)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--email", required=True, help="e-mail para a verificação do Openverse")
    ap.add_argument("--name", default=f"CamadaExtraStudio-{secrets.token_hex(3)}")
    a = ap.parse_args()
    r = requests.post(
        "https://api.openverse.org/v1/auth_tokens/register/",
        json={"name": a.name, "description": "Busca de imagens de domínio público para vídeos educativos", "email": a.email},
        headers={"User-Agent": "CamadaExtraStudio/1.1 (broll fetcher)"},
        timeout=40,
    )
    if r.status_code >= 400:
        sys.exit(f"Openverse recusou o registro (HTTP {r.status_code}): {r.text[:200]}")
    j = r.json()
    set_keys({"OPENVERSE_CLIENT_ID": j["client_id"], "OPENVERSE_CLIENT_SECRET": j["client_secret"]})
    print(f"✔ chaves do Openverse gravadas em {ENV.name} (não impressas). Confirme o e-mail que o Openverse enviou.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
