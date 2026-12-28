#!/usr/bin/env python3
"""Ambiente sonoro do formato documental (Short e vídeo longo):
grave contínuo + sons do storyboard + SFX automáticos derivados das cenas/peças.

Uso: python3 scripts/som_documental.py <slug> [--auto]
Lê  : episodes/<slug>/storyboard.json ("sounds", "autoSounds", "scenes", "overlays") e a narração
Grava: episodes/<slug>/audio/ambiente.wav  e  episodes/<slug>/audio/sfx_map.json

Sons disponíveis (sintetizados em numpy/scipy, custo zero, sem arquivo de terceiros):
  impacto    grave curto: revelação, virada          toque      sino suave: pergunta/camada/contador
  passagem   sopro na troca de cena importante       subida     tensão crescente até o instante seguinte
  vento / motor  ambiente (use durationMs)           clique / carimbo  sons curtos de objeto
  giz        traço contínuo de caneta/rabisco        papel      folhear/rasgar/amassar documento
  obturador  clique discreto de foto/galeria         corte_ar   ar curto com 4 variações para trocas

Regras anti-"metralhadora" (inspiradas em engenharia de áudio editorial):
  - Prioridade por instante: dois efeitos na mesma janela (90 ms) → fica só o de maior prioridade.
  - Espaçamento mínimo por classe: o mesmo som não repete antes do cooldown.
  - Micro-variação determinística de pitch (±6%) e nível (±1,2 dB) por ocorrência.
  - Calibração relativa à voz (dB medido) + limitador oversampled (-1,5 dBTP antes do AAC).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
rng = np.random.default_rng(7)

# Prioridade quando dois eventos colidem na janela de 90 ms (maior vence)
PRIORIDADE = {
    "impacto": 6,
    "carimbo": 5,
    "subida": 5,
    "passagem": 4,
    "corte_ar": 3,
    "papel": 3,
    "obturador": 3,
    "toque": 2,
    "clique": 2,
    "giz": 1,
    "vento": 0,
    "motor": 0,
}

# Intervalo mínimo (ms) entre duas ocorrências da mesma classe
COOLDOWN_MS = {
    "impacto": 650,
    "carimbo": 500,
    "passagem": 450,
    "corte_ar": 320,
    "papel": 380,
    "obturador": 420,
    "toque": 400,
    "clique": 260,
    "giz": 450,
}

# Peças de motion que disparam som automaticamente quando autoSounds está ativo
PECA_SOM = {
    "Carimbo": ("carimbo", "carimbo", 0.9),
    "Cheque": ("papel", "papel", 0.85),
    "Gaveta": ("papel", "papel", 0.95),
    "Jornal": ("papel", "papel", 0.85),
    "Calendario": ("papel", "papel", 0.85),
    "AmassarLixeira": ("papel", "papel", 1.05),
    "JanelaRasgada": ("papel", "papel", 0.95),
    "Descasca": ("papel", "papel", 0.95),
    "Rabisco": ("giz", "giz", 0.9),
    "Seta": ("giz", "giz", 0.85),
    "Fluxo": ("giz", "giz", 0.85),
    "Proibido": ("giz", "giz", 0.95),
    "FotoImpressa": ("obturador", "obturador", 0.9),
    "Alvo": ("clique", "clique", 0.85),
    "RotuloFio": ("clique", "clique", 0.8),
    "FichaFatos": ("clique", "clique", 0.8),
    "Baloes": ("clique", "clique", 0.75),
    "NumeroNoticia": ("toque", "toque", 0.85),
    "Contador": ("toque", "toque", 0.8),
}


def carregar(p: Path) -> np.ndarray:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)


def banda(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x, axis=0)


def grave(x, hi):
    return sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x, axis=0)


def ruido(d, g=None):
    ger = g or rng
    return ger.standard_normal((max(1, int(d * SR)), 2))


def tempo(d):
    return np.arange(max(1, int(d * SR))) / SR


def pico(x, p):
    return x / max(1e-9, np.abs(x).max()) * p


def borda(x, a, b):
    e = np.ones(len(x))
    a, b = min(int(a * SR), len(x) // 2), min(int(b * SR), len(x) // 2)
    if a > 0:
        e[:a] = np.linspace(0, 1, a) ** 1.5
    if b > 0:
        e[len(x) - b :] = np.linspace(1, 0, b) ** 1.5
    return x * e[:, None]


def continuo(d, f=49.0):
    t = tempo(d)
    x = sum(a * np.sin(2 * np.pi * f * m * t + q) * (1 + 0.35 * np.sin(2 * np.pi * r * t + q)) for m, a, q, r in [(1, 1, 0, 0.07), (1.5, 0.45, 1, 0.11), (2.004, 0.4, 2, 0.05), (3.01, 0.12, 3, 0.13)])
    return pico(np.stack([x, np.roll(x, 400)], 1) + grave(ruido(d)[: len(t)], 180) * 1.5, 0.10)


_ir = ruido(2.2) * np.exp(-tempo(2.2) * 3)[:, None]
_ir = grave(_ir, 4500)
_ir /= np.sqrt((_ir**2).sum(0))


def sala(x, w=0.35):
    """reverberação passa-alta (> 180 Hz) para manter o grave firme sem embolar"""
    cauda = np.zeros((len(_ir), 2))
    seco = np.vstack([x, cauda])
    envio = sosfilt(butter(2, 180, "high", fs=SR, output="sos"), seco, axis=0)
    return seco + w * np.stack([fftconvolve(envio[:, c], _ir[:, c])[: len(seco)] for c in (0, 1)], 1)


def _variar_tom(x: np.ndarray, sem: int, espalha: float = 0.06) -> np.ndarray:
    """Micro-variação determinística de pitch e nível por ocorrência (evita efeito metralhadora)."""
    g = np.random.default_rng(1009 + sem * 97)
    fator = float(g.uniform(1.0 - espalha, 1.0 + espalha))
    up = max(80, int(round(100 * fator)))
    y = resample_poly(x, up, 100, axis=0)
    ganho = 10.0 ** (float(g.uniform(-1.2, 1.0)) / 20.0)
    return y * ganho


def som(tipo: str, d: float | None, ocorrencia: int = 0) -> np.ndarray:
    g = np.random.default_rng(313 + ocorrencia * 73)
    if tipo == "impacto":
        t = tempo(2.6)
        x = np.sin(2 * np.pi * (34 * t + 26 * (1 - np.exp(-t * 7)) / 7 * 1.6)) * np.exp(-t * 1.9)
        return _variar_tom(sala(pico(np.stack([x, x], 1) + grave(ruido(2.6, g), 220) * (np.exp(-t * 7) * 1.2)[:, None], 0.38)), ocorrencia, 0.04)
    if tipo == "toque":
        t = tempo(1.8)
        x = (np.sin(2 * np.pi * 587 * t) + 0.5 * np.sin(2 * np.pi * 880 * t) + 0.25 * np.sin(2 * np.pi * 1174 * t)) * np.exp(-t * 3.4)
        return _variar_tom(sala(pico(np.stack([x, x], 1), 0.15)), ocorrencia, 0.05)
    if tipo == "passagem":
        x = banda(ruido(d or 0.9, g), 250, 2200)
        return _variar_tom(pico(x * (np.sin(np.linspace(0, np.pi, len(x))) ** 2.5)[:, None], 0.12), ocorrencia, 0.08)
    if tipo == "corte_ar":
        # 4 assinaturas sutis alternadas para transições de cena
        faixas = [(260, 1900, 0.34), (340, 2600, 0.28), (210, 1500, 0.40), (420, 3100, 0.24)]
        lo, hi, dur = faixas[ocorrencia % len(faixas)]
        x = banda(ruido(d or dur, g), lo, hi)
        env = (np.sin(np.linspace(0, np.pi, len(x))) ** 2.1)[:, None]
        return pico(x * env, 0.10)
    if tipo == "subida":
        x = banda(ruido(d or 1.4, g), 500, 5000)
        return pico(x * (np.linspace(0, 1, len(x)) ** 3)[:, None], 0.14)
    if tipo == "vento":
        d = d or 4
        x = banda(ruido(d, g), 180, 900)
        return borda(pico(x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * np.arange(len(x)) / SR))[:, None], 0.08), 0.8, 1)
    if tipo == "motor":
        d = d or 4
        t = tempo(d)
        n = ruido(d, g)[: len(t)]
        x = grave(n, 320) * 2 + banda(n, 900, 2200) * 0.25 + (np.sin(2 * np.pi * 88 * t) * 0.10 + np.sin(2 * np.pi * 91 * t) * 0.10)[:, None]
        return borda(pico(x, 0.09), 0.6, 0.9)
    if tipo == "giz":
        # Som contínuo de caneta/giz no papel (para Rabisco, Seta, Fluxo, Proibido)
        dur = min(1.4, max(0.25, d or 0.45))
        t = tempo(dur)
        n = ruido(dur, g)[: len(t)]
        raspa = banda(n, 1600, 5600) * (0.65 + 0.35 * np.sin(2 * np.pi * 17 * t + g.uniform(0, 6)))[:, None]
        corpo = banda(n, 500, 1400) * 0.25
        return _variar_tom(borda(pico(raspa + corpo, 0.10), 0.03, 0.08), ocorrencia, 0.07)
    if tipo == "papel":
        # Folhear / rasgar / amassar papel
        dur = min(1.0, max(0.22, d or 0.38))
        t = tempo(dur)
        n = ruido(dur, g)[: len(t)]
        estalos = (np.abs(n[:, 0]) > 2.2).astype(float)[:, None] * 0.65
        folha = banda(n, 700, 4200) * (np.sin(np.linspace(0, np.pi, len(t))) ** 1.4)[:, None]
        return _variar_tom(borda(pico(folha + banda(n * estalos, 1200, 6000), 0.13), 0.02, 0.08), ocorrencia, 0.07)
    if tipo == "obturador":
        # Clique discreto mecânico de foto/galeria (dois pulsos curtos de 35 ms)
        dur = 0.14
        t = tempo(dur)
        n = ruido(dur, g)[: len(t)]
        p1 = np.exp(-((t - 0.012) / 0.006) ** 2)
        p2 = 0.65 * np.exp(-((t - 0.052) / 0.008) ** 2)
        x = banda(n, 900, 5200) * (p1 + p2)[:, None]
        return _variar_tom(pico(x, 0.11), ocorrencia, 0.05)
    if tipo == "clique":
        arq = ROOT / "assets/sfx/camera_click.mp3"
        if arq.exists():
            return _variar_tom(pico(carregar(arq), 0.12), ocorrencia, 0.05)
        return som("obturador", d, ocorrencia)
    if tipo == "carimbo":
        arq = ROOT / "assets/sfx/stamp_hit.mp3"
        if arq.exists():
            return _variar_tom(sala(pico(carregar(arq), 0.34)), ocorrencia, 0.04)
        return som("impacto", 0.35, ocorrencia)
    raise SystemExit(f"som desconhecido: {tipo}")


def derivar_auto_sons(sb: dict) -> list[dict]:
    """Lê cenas, transições (`enter`) e peças de motion/overlays para gerar SFX sincronizados."""
    eventos: list[dict] = []
    for i, s in enumerate(sb.get("scenes", [])):
        if s.get("sfxAuto") is False:
            continue
        a = int(s["startMs"])
        # Troca de cena
        if i > 0:
            if s.get("enter"):
                eventos.append({"id": "corte_ar", "atMs": max(0, a - 140), "volume": 0.9, "motivo": f"enter:{s['id']}"})
            elif s["sceneType"] in ("photo", "portrait"):
                eventos.append({"id": "obturador", "atMs": a, "volume": 0.75, "motivo": f"foto:{s['id']}"})
            elif s["sceneType"] == "page":
                eventos.append({"id": "papel", "atMs": a, "volume": 0.85, "motivo": f"page:{s['id']}"})
        # Peças de motion dentro da cena
        if s["sceneType"] == "motion":
            for layer in s.get("layers", []):
                peca = layer.get("piece", "")
                if peca not in PECA_SOM:
                    continue
                sid, _, vol = PECA_SOM[peca]
                base_ms = a + int(layer.get("fromMs", 0))
                props = layer.get("props") or {}
                # Se a peça tem instante exato de carimbo/batida, ancora nela
                if peca == "Cheque" and props.get("carimbo") and isinstance(props.get("carimboMs"), (int, float)):
                    eventos.append({"id": "carimbo", "atMs": base_ms + int(props["carimboMs"]), "volume": 0.95, "motivo": f"{s['id']}:Cheque.carimbo"})
                eventos.append({"id": sid, "atMs": base_ms, "volume": vol, "motivo": f"{s['id']}:{peca}"})
    # Overlays (rabisco, seta, carimbo, fluxo, rotulo)
    for o in sb.get("overlays", []):
        peca = o.get("piece", "")
        if peca in PECA_SOM:
            sid, _, vol = PECA_SOM[peca]
            eventos.append({"id": sid, "atMs": int(o["startMs"]), "volume": vol, "motivo": f"overlay:{peca}"})
    return eventos


def resolver_colisoes(manuais: list[dict], automaticos: list[dict]) -> list[dict]:
    """Combina eventos manuais (sempre têm precedência em empate) + automáticos, aplicando prioridade e cooldown."""
    todos = [dict(e, origem="manual") for e in manuais] + [dict(e, origem="auto") for e in automaticos]
    todos.sort(key=lambda e: (int(e["atMs"]), 0 if e["origem"] == "manual" else 1, -PRIORIDADE.get(e["id"], 0)))

    escolhidos: list[dict] = []
    ultimo_por_tipo: dict[str, int] = {}
    for ev in todos:
        t = int(ev["atMs"])
        sid = ev["id"]
        # Ambiente contínuo (vento/motor) não bloqueia nem é bloqueado por pontuais
        if sid in ("vento", "motor"):
            escolhidos.append(ev)
            continue
        cd = COOLDOWN_MS.get(sid, 250)
        if ev["origem"] == "auto" and sid in ultimo_por_tipo and (t - ultimo_por_tipo[sid]) < cd:
            continue
        # Colisão de janela (90 ms): só mantém o de maior prioridade (manual vence empate)
        col = next((x for x in reversed(escolhidos) if x["id"] not in ("vento", "motor") and abs(int(x["atMs"]) - t) < 90), None)
        if col is not None:
            p_novo = (PRIORIDADE.get(sid, 0), 1 if ev["origem"] == "manual" else 0)
            p_ant = (PRIORIDADE.get(col["id"], 0), 1 if col["origem"] == "manual" else 0)
            if p_novo <= p_ant:
                continue
            escolhidos.remove(col)
        escolhidos.append(ev)
        ultimo_por_tipo[sid] = t
    escolhidos.sort(key=lambda e: int(e["atMs"]))
    return escolhidos


def limitador_4x(x: np.ndarray, teto_dbtp: float = -1.5) -> np.ndarray:
    """Limitador suave em 4× oversampling para impedir picos inter-amostra acima de -1,5 dBTP no AAC."""
    teto = 10.0 ** (teto_dbtp / 20.0)
    up = resample_poly(x, 4, 1, axis=0)
    mag = np.max(np.abs(up), axis=1, keepdims=True)
    ganho = np.where(mag > teto, teto / np.maximum(mag, 1e-9), 1.0)
    # Suaviza a curva de ganho para não distorcer transientes
    ganho = np.minimum(ganho, sosfilt(butter(2, 120, "low", fs=SR * 4, output="sos"), ganho, axis=0))
    return resample_poly(up * ganho, 1, 4, axis=0)[: len(x)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--auto", action="store_true", help="deriva SFX automaticamente das cenas e peças mesmo se autoSounds não estiver no JSON")
    args = ap.parse_args()

    ep = ROOT / "episodes" / args.slug
    sb = json.loads((ep / "storyboard.json").read_text(encoding="utf-8"))
    dur = sb["durationMs"] / 1000
    n = int(dur * SR)
    mix = borda(continuo(dur)[:n], 1, 2)
    if len(mix) < n:
        mix = np.vstack([mix, np.zeros((n - len(mix), 2))])

    usar_auto = args.auto or bool(sb.get("autoSounds", False))
    autos = derivar_auto_sons(sb) if usar_auto else []
    eventos = resolver_colisoes(sb.get("sounds", []), autos)

    mapa_log = []
    contagem: dict[str, int] = {}
    for ev in eventos:
        sid = ev["id"]
        oc = contagem.get(sid, 0)
        contagem[sid] = oc + 1
        x = som(sid, ev["durationMs"] / 1000 if ev.get("durationMs") else None, ocorrencia=oc) * ev.get("volume", 1)
        i = max(0, int(ev["atMs"] / 1000 * SR))
        k = min(len(x), n - i)
        if k > 0:
            mix[i : i + k] += x[:k]
            mapa_log.append({
                "atMs": int(ev["atMs"]),
                "id": sid,
                "origem": ev["origem"],
                "volume": round(float(ev.get("volume", 1)), 3),
                "motivo": ev.get("motivo", "manual"),
            })

    # Abaixa sob a voz: segue a envoltória da narração e calibra teto relativo
    voz = np.zeros((n, 2))
    v = carregar(ROOT / sb["audio"]["narration"])
    a0 = int(sb["audio"].get("delayMs", 0) / 1000 * SR)
    v = v[: max(0, n - a0)]
    voz[a0 : a0 + len(v)] = v
    env = np.sqrt(np.maximum(grave(np.square(voz).mean(1, keepdims=True), 4), 1e-9))
    mix *= 0.68 * (0.55 + 0.45 / (1 + env / 0.03 * 0.9))

    # Calibração de segurança: mantém ambiente/SFX pelo menos 12 dB abaixo da voz (faixa 12–19 dB)
    voz_rms = float(np.sqrt((voz**2).mean()))
    mix_rms = float(np.sqrt((mix**2).mean()))
    dif = 20 * np.log10(max(voz_rms, 1e-9) / max(mix_rms, 1e-9))
    if dif < 12.0 and mix_rms > 1e-9:
        ajuste = 10.0 ** ((dif - 12.0) / 20.0)
        mix *= ajuste
        dif = 12.0

    mix = limitador_4x(mix, teto_dbtp=-1.5)
    out = ep / "audio" / "ambiente.wav"
    wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    (ep / "audio" / "sfx_map.json").write_text(
        json.dumps({"slug": args.slug, "autoSounds": usar_auto, "vozAcimaDb": round(dif, 1), "eventos": mapa_log}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"✔ {out.relative_to(ROOT)}  {dur:.1f}s, {len(mapa_log)} sons ({sum(1 for e in mapa_log if e['origem'] == 'auto')} auto), voz {dif:.1f} dB acima do ambiente")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
