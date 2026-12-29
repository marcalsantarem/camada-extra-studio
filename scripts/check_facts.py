#!/usr/bin/env python3
"""Checagem de fatos do roteiro contra as fontes — episodes/<slug>/fatos.json.

Cada afirmação do roteiro (nome, data, número, causa) tem uma fonte e o TRECHO
copiado dela que a sustenta:

  [
    {"afirmacao": "O voo decolou de Marabá em 3/9/1989",
     "fonte": "https://pt.wikipedia.org/wiki/Voo_Varig_254",
     "trecho": "em 3 de setembro de 1989",
     "status": "consenso"}          # ou "disputa" (o roteiro não afirma como fato)
  ]

O script baixa cada fonte (Wikipedia pela API de texto puro; outros sites, HTML sem tags)
e confere:
  1. o trecho existe na fonte (ignorando acento, caixa e espaços);
  2. todo número da afirmação aparece na fonte (exceto em "calculo": "336 + …" — número derivado de dados da fonte,
     com a conta escrita para o revisor frio conferir);
  3. todo número e nome próprio da narration.txt está coberto por alguma afirmação.

  python3 scripts/check_facts.py <slug> [--offline]

Saída: episodes/<slug>/fatos_check.json. Sai com código 1 se algum fato falhar.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import time
import html
import json
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _ua() -> str:
    """Mesmo padrão do fetch_broll.py; WIKIMEDIA_CONTACT (env ou .env.local) é opcional."""
    contato = os.environ.get("WIKIMEDIA_CONTACT", "")
    env = ROOT / ".env.local"
    if not contato and env.exists():
        for linha in env.read_text(encoding="utf-8").splitlines():
            if linha.startswith("WIKIMEDIA_CONTACT="):
                contato = linha.split("=", 1)[1].strip().strip('"')
    return f"CamadaExtraStudio/1.1 (fact checker{'; ' + contato if contato else ''})"


UA = _ua()


def _get(url: str) -> urllib.request.addinfourl:
    """GET com espera e nova tentativa quando o site pede calma (429/503)."""
    for tentativa in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30)
        except urllib.error.HTTPError as err:
            if err.code not in (429, 503) or tentativa == 3:
                raise
            time.sleep(int(err.headers.get("Retry-After") or 0) or 3 * 2**tentativa)
    raise RuntimeError("inalcançável")


# números por extenso (a narração escreve "quarenta e oito"): convertidos para algarismos
_UNID = {"zero": 0, "um": 1, "uma": 1, "dois": 2, "duas": 2, "tres": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
         "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13, "catorze": 14, "quatorze": 14,
         "quinze": 15, "dezesseis": 16, "dezessete": 17, "dezoito": 18, "dezenove": 19, "vinte": 20, "trinta": 30,
         "quarenta": 40, "cinquenta": 50, "sessenta": 60, "setenta": 70, "oitenta": 80, "noventa": 90, "cem": 100,
         "cento": 100, "duzentos": 200, "duzentas": 200, "trezentos": 300, "trezentas": 300, "quatrocentos": 400,
         "quatrocentas": 400, "quinhentos": 500, "quinhentas": 500, "seiscentos": 600, "seiscentas": 600,
         "setecentos": 700, "setecentas": 700, "oitocentos": 800, "oitocentas": 800, "novecentos": 900,
         "novecentas": 900}
_MULT = {"mil": 1000, "milhao": 10**6, "milhoes": 10**6, "bilhao": 10**9, "bilhoes": 10**9}


def por_extenso(texto: str) -> str:
    """'quarenta e oito minutos' → '48 minutos'; dígitos soletrados ('zero, dois, sete') ficam como estão."""
    palavras = re.findall(r"\w+|\W+", texto)
    out, i = [], 0
    while i < len(palavras):
        w = norm(palavras[i])
        if w in _UNID or w in _MULT:
            total, atual, j, fim = 0, 0, i, i
            livre = True  # pode entrar outra palavra-número (início, depois de "e" ou de "mil")
            while j < len(palavras):
                bruto = palavras[j]
                t = norm(bruto)
                if t in _MULT:
                    total += max(atual, 1) * _MULT[t]
                    atual, fim, livre = 0, j, True
                elif t in _UNID and livre:
                    atual += _UNID[t]
                    fim, livre = j, False
                elif t == "e" and (not livre or atual == 0 < total):
                    livre = True  # "quarenta e oito", "mil e setecentos"
                elif bruto.isspace():
                    pass
                else:
                    break  # pontuação ou outra palavra encerra o número
                j += 1
            if fim == i and w in ("um", "uma"):  # artigo, não número
                out.append(palavras[i])
                i += 1
                continue
            out.append(str(total + atual))
            i = fim + 1
        else:
            out.append(palavras[i])
            i += 1
    return "".join(out)

# palavras capitalizadas que não são nomes próprios (início de frase etc.)
COMUNS = set(
    "a o as os um uma e é em no na nos nas de do da dos das que se mas só com por para pra ele ela eles elas isso "
    "isto esse essa este esta aquele aquela foi era ser são não sim já até quando onde como porque então depois "
    "antes agora hoje ontem aí lá aqui ninguém todo toda todos todas cada mais menos muito pouco nem ou sem sobre "
    "você vocês eu nós meu minha seu sua dele dela mesmo também ainda nunca sempre tudo nada algo alguém quem qual "
    "olha imagina spoiler pois bom bem calma espera".split()
)


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"[“”\"'’‘«»]", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[^\w%.,/ -]", " ", s)).strip()


def numeros(s: str) -> list[str]:
    """Números relevantes (anos, quantidades, datas) normalizados: 1.500 → 1500, 3,5 → 3.5."""
    out = []
    for m in re.findall(r"\d[\d.,]*", s):
        m = m.rstrip(".,")
        if re.fullmatch(r"\d{1,3}(\.\d{3})+", m):
            m = m.replace(".", "")
        m = m.replace(",", ".")
        out.append(m)
    return out


def tem_numero(n: str, texto_norm: str) -> bool:
    variantes = {n, n.replace(".", ",")}
    if n.isdigit() and len(n) > 3:
        variantes |= {f"{int(n):,}", f"{int(n):,}".replace(",", "."), f"{int(n):,}".replace(",", " ")}
    return any(re.search(rf"(?<![\d]){re.escape(v)}(?![\d])", texto_norm) for v in variantes)


def baixar(url: str, cache: Path, offline: bool) -> str:
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".txt")
    if f.exists():
        return f.read_text(encoding="utf-8")
    if offline:
        raise RuntimeError("fonte não está no cache (rode sem --offline)")
    u = urllib.parse.urlparse(url)
    wiki = re.match(r"^([a-z\-]+)\.(m\.)?wikipedia\.org$", u.netloc)
    if wiki and u.path.startswith("/wiki/"):
        titulo = urllib.parse.unquote(u.path[len("/wiki/"):])
        api = f"https://{wiki.group(1)}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1, "titles": titulo, "format": "json"}
        )
        with _get(api) as r:
            pages = json.load(r)["query"]["pages"]
        texto = "\n".join(p.get("extract", "") for p in pages.values())
        if not texto.strip():
            raise RuntimeError("página da Wikipedia não encontrada")
    else:
        with _get(url) as r:
            dados = r.read(20_000_000)
            charset = r.headers.get_content_charset() or "utf-8"
        if dados[:5] == b"%PDF-":  # artigo em PDF: precisa do pdftotext (poppler-utils)
            texto = subprocess.run(["pdftotext", "-", "-"], input=dados, capture_output=True, check=True, timeout=60).stdout.decode("utf-8", "replace")
            texto = re.sub(r"-\n(?=[a-zà-ú])", "", texto)
            f.write_text(texto, encoding="utf-8")
            return texto
        bruto = dados[:5_000_000].decode(charset, "replace")
        bruto = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", bruto)
        # a legenda de foto (alt) também é texto da página: guarda antes de tirar as marcações
        bruto = re.sub(r'(?is)<img\b[^>]*?\balt="([^"]+)"[^>]*>', r" \1 ", bruto)
        texto = html.unescape(re.sub(r"(?s)<[^>]+>", " ", bruto))
    f.write_text(texto, encoding="utf-8")
    return texto


def nomes_proprios(texto: str) -> set[str]:
    """Palavras capitalizadas que não abrem frase (candidatas a nome próprio)."""
    out = set()
    for frase in re.split(r"(?<=[.!?…])\s+|\n", texto):
        palavras = re.findall(r"[\wÀ-ÿ]+", frase)
        for i, w in enumerate(palavras):
            if i == 0 or not w[0].isupper() or w.lower() in COMUNS or len(w) < 3:
                continue
            out.add(w)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--offline", action="store_true", help="usa só o cache de fontes já baixadas")
    a = ap.parse_args()

    ep = ROOT / "episodes" / a.slug
    fatos_path = ep / "fatos.json"
    if not fatos_path.exists():
        print(f"✖ falta {fatos_path.relative_to(ROOT)} (ver skill camada-extra-roteiro, 'Checagem de fatos')")
        return 1
    fatos = json.loads(fatos_path.read_text(encoding="utf-8"))
    cache = ep / ".fontes"

    resultados, falhas = [], 0
    for i, f in enumerate(fatos, 1):
        r = {"n": i, "afirmacao": f.get("afirmacao", ""), "fonte": f.get("fonte", ""), "problemas": []}
        if not r["fonte"] or not f.get("trecho"):
            r["problemas"].append("sem fonte ou sem trecho")
        else:
            try:
                fonte = norm(baixar(r["fonte"], cache, a.offline))
                if norm(f["trecho"]) not in fonte:
                    r["problemas"].append("trecho não encontrado na fonte")
                for n in [] if f.get("calculo") else numeros(r["afirmacao"]):
                    if not tem_numero(n, fonte):
                        r["problemas"].append(f"número {n} não aparece na fonte")
            except Exception as err:  # noqa: BLE001 — relatar e seguir
                r["problemas"].append(f"fonte inacessível: {err}")
        if f.get("status") == "disputa":
            r["aviso"] = "disputa: o roteiro não pode afirmar como fato"
        r["ok"] = not r["problemas"]
        falhas += not r["ok"]
        resultados.append(r)
        print(("✔" if r["ok"] else "✖"), f"{i}. {r['afirmacao'][:90]}", *(f"\n     - {p}" for p in r["problemas"]))

    # cobertura: números e nomes falados precisam estar em alguma afirmação
    descobertos: list[str] = []
    narr = ep / "narration.txt"
    if narr.exists():
        falado = por_extenso(re.sub(r"\[pausa [\d.,]+\]", " ", narr.read_text(encoding="utf-8")))
        base = norm(por_extenso(" ".join(f.get("afirmacao", "") + " " + f.get("trecho", "") for f in fatos)))
        for n in sorted(set(numeros(falado))):
            if n in ("0", "1"):  # ruído ("um zero", dígitos soletrados)
                continue
            if not tem_numero(n, base):
                descobertos.append(f"número {n}")
        for nome in sorted(nomes_proprios(falado)):
            if norm(nome) not in base:
                descobertos.append(f"nome {nome}")
        for d in descobertos:
            print(f"⚠ falado sem fato com fonte: {d}")
    else:
        print("⚠ sem narration.txt — cobertura não conferida")

    (ep / "fatos_check.json").write_text(
        json.dumps({"fatos": resultados, "sem_fonte": descobertos}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\n{len(fatos) - falhas}/{len(fatos)} fatos conferidos; {len(descobertos)} itens falados sem fonte.")
    return 1 if falhas or descobertos else 0


if __name__ == "__main__":
    sys.exit(main())
