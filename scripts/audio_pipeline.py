#!/usr/bin/env python3
"""Pipeline de narração do Camada Extra — custo zero por padrão, pronta para escalar.

Entrada : episodes/<slug>/narration.txt  (só o texto falado, pt-BR)
Saída   : episodes/<slug>/audio/narration.mp3   (-14 LUFS, 44.1 kHz)
          episodes/<slug>/audio/captions.json   (formato @remotion/captions, palavra por palavra)

Provedor escolhido por TTS_PROVIDER no .env (ou --provider):
  edge_tts    (padrão, R$ 0, sem chave)     → Microsoft Edge TTS + eventos WordBoundary
  local_file  (R$ 0)                        → usa audio/narration_manual.(mp3|wav|m4a) + WhisperX local
  kokoro      (R$ 0, offline, Apache-2.0)   → Kokoro-82M (lang_code='p') + WhisperX local
  elevenlabs  (pago, futuro)                → /v1/text-to-speech/{voice}/with-timestamps
  openai      (pago, futuro)                → gpt-4o-mini-tts com instructions + whisper-1 (timestamps por palavra)

Variáveis (.env): TTS_PROVIDER, EDGE_TTS_VOICE (auto | brian | ava | <id>), EDGE_TTS_VOICES,
  EDGE_TTS_RATE, EDGE_TTS_PITCH, KOKORO_VOICE, WHISPER_MODEL, ELEVENLABS_API_KEY,
  ELEVENLABS_VOICE_ID, ELEVENLABS_MODEL, OPENAI_API_KEY, OPENAI_TTS_VOICE, OPENAI_TTS_INSTRUCTIONS

Vozes oficiais (edge_tts): brian (en-US-BrianMultilingualNeural) e ava (en-US-AvaMultilingualNeural).
Com EDGE_TTS_VOICE=auto (padrão), cada formato (longo, short, quiz) alterna 1 a 1 em
scripts/vozes_estado.json; capítulos (-cNN) e Shorts derivados herdam a voz do vídeo longo.

Uso:
  python3 scripts/audio_pipeline.py <slug> [--provider edge_tts] [--lead-in-ms 250]
  python3 scripts/audio_pipeline.py <slug> [--voz brian|ava|auto|<id>] [--longo <slug>] [--formato longo|short|quiz]
  python3 scripts/audio_pipeline.py <slug> --nao-registrar   # não grava no estado do rodízio
  python3 scripts/audio_pipeline.py --status-vozes           # mostra última e próxima voz por formato
  Silêncio de propósito (timer de quiz): escreva [pausa 6] ou [pausa 1.2] no narration.txt, em segundos.
  python3 scripts/audio_pipeline.py <slug> --duracao 30   # ajusta a velocidade da fala para o vídeo fechar em ~30s
--duracao: duração-alvo do VÍDEO em segundos (a fala fica ~0,5s mais curta, para o respiro final).
  edge_tts: regera a voz na velocidade calculada (até 4 tentativas, faixa -20% a +40%).
  outros provedores: acelera/desacelera o áudio com atempo (0,85×–1,25×, sem mudar o tom).
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET_LUFS = -14.0

VOZES_OFICIAIS: tuple[tuple[str, str], ...] = (
    ("brian", "en-US-BrianMultilingualNeural"),
    ("ava", "en-US-AvaMultilingualNeural"),
)
VOZ_POR_APELIDO: dict[str, str] = dict(VOZES_OFICIAIS)
APELIDO_POR_VOZ: dict[str, str] = {v: k for k, v in VOZES_OFICIAIS}
ESTADO_VOZES = ROOT / "scripts" / "vozes_estado.json"
FORMATOS_VOZ = ("longo", "short", "quiz")
CAPITULO_RE = re.compile(r"^(.+)-c\d{2,}$")


# ----------------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------------
def load_env() -> dict[str, str]:
    """Lê .env e .env.local (UTF-8, UTF-8 BOM ou UTF-16) sem sobrescrever o ambiente real."""
    env: dict[str, str] = {}
    for name in (".env", ".env.local"):
        path = ROOT / name
        if path.exists():
            raw = path.read_bytes()
            text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
            for line in text.splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k in env or k.startswith(("TTS_", "EDGE_", "KOKORO_", "WHISPER_", "ELEVENLABS_", "OPENAI_"))})
    return env


def log(msg: str) -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL, **kw)


@dataclass
class Word:
    text: str
    start_ms: int
    end_ms: int
    confidence: float | None = None


def norm(w: str) -> str:
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if unicodedata.category(c) != "Mn"))


def to_remotion_captions(words: list[Word]) -> list[dict]:
    """Formato Caption do @remotion/captions. Espaço à esquerda separa palavras
    (createTikTokStyleCaptions é sensível a espaços)."""
    out = []
    for i, w in enumerate(words):
        out.append({
            "text": (" " if i else "") + w.text.strip(),
            "startMs": int(w.start_ms),
            "endMs": int(max(w.end_ms, w.start_ms + 60)),
            "timestampMs": int((w.start_ms + w.end_ms) / 2),
            "confidence": w.confidence,
        })
    return out


def realign_to_script(words: list[Word], script: str) -> list[Word]:
    """Troca o texto reconhecido pelo texto do roteiro (grafia, acentos, pontuação),
    mantendo os tempos. Útil para WhisperX/faster-whisper."""
    script_tokens = script.split()
    a = [norm(w.text) for w in words]
    b = [norm(t) for t in script_tokens]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    out = list(words)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and (i2 - i1) == (j2 - j1)):
            for k in range(i2 - i1):
                out[i1 + k] = Word(script_tokens[j1 + k], words[i1 + k].start_ms, words[i1 + k].end_ms, words[i1 + k].confidence)
    return out


def loudnorm(src: Path, dst: Path, lead_in_ms: int = 0) -> None:
    """Normalização em 2 passadas para -14 LUFS (TP -1.5 dB), saída mp3 44.1 kHz."""
    pre = f"adelay={lead_in_ms}:all=1," if lead_in_ms else ""
    probe = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", f"{pre}loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    ).stderr
    m = json.loads(probe[probe.rfind("{"): probe.rfind("}") + 1])
    af = (
        f"{pre}loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    )
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(src), "-af", af, "-ar", "44100", "-ac", "2", "-b:a", "192k", str(dst)])


PAUSA = re.compile(r"\[pausa\s+(\d+(?:[.,]\d+)?)\]", re.I)


def separa_pausas(texto: str) -> tuple[str, list[tuple[int, int]]]:
    """Tira os [pausa N] do texto e devolve (texto limpo, [(quantas palavras vêm antes, ms)])."""
    limpo: list[str] = []
    pausas: list[tuple[int, int]] = []
    fim = 0
    for m in PAUSA.finditer(texto):
        limpo += texto[fim: m.start()].split()
        pausas.append((len(limpo), round(float(m.group(1).replace(",", ".")) * 1000)))
        fim = m.end()
    return " ".join(limpo + texto[fim:].split()), pausas


def insere_pausas(raw: Path, words: list[Word], pausas: list[tuple[int, int]], td: Path) -> list[Word]:
    """Deixa o respiro entre duas palavras com exatamente N ms (estica com silêncio ou corta o meio) e acerta as legendas seguintes."""
    fim_ms, cortes, antes = duration_ms(raw), [], 0
    for alvo, ms in pausas:
        i = conta = 0
        while i < len(words) and conta < alvo:  # um token pode juntar duas palavras ("Em 1906")
            conta += len(words[i].text.split())
            i += 1
        a = words[i - 1].end_ms if i else 0
        b = words[i].start_ms if i < len(words) else fim_ms
        cortes.append((i, (a + max(a, b)) // 2, ms - max(0, b - a)))  # positivo: falta silêncio; negativo: sobra
    partes, filtros = [], []
    for k, (_, em, ms) in enumerate([*cortes, (None, fim_ms, 0)]):
        corta = max(0, -ms) / 2
        filtros.append(f"[0:a]atrim={antes / 1000}:{(em - corta) / 1000},asetpts=PTS-STARTPTS" + (f",apad=pad_dur={ms / 1000}" if ms > 0 else "") + f"[p{k}]")
        partes.append(f"[p{k}]")
        antes = em + corta
    out = td / "pausas.wav"
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(raw), "-filter_complex", ";".join(filtros) + f";{''.join(partes)}concat=n={len(partes)}:v=0:a=1[a]", "-map", "[a]", str(out)])
    shutil.move(out, raw.with_suffix(".wav"))
    return [Word(w.text, w.start_ms + d, w.end_ms + d, w.confidence) for n, w in enumerate(words) for d in [sum(ms for i, _, ms in cortes if n >= i)]]


def measure_lufs(path: Path) -> float:
    err = subprocess.run(["ffmpeg", "-nostdin", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def duration_ms(path: Path) -> int:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return int(float(out.stdout.strip()) * 1000)


# ----------------------------------------------------------------------------
# Alinhamento local (WhisperX → faster-whisper)
# ----------------------------------------------------------------------------
def align_local(audio: Path, env: dict[str, str], script: str | None) -> list[Word]:
    model_name = env.get("WHISPER_MODEL", "small")
    try:
        import whisperx  # type: ignore

        device = "cuda" if shutil.which("nvidia-smi") else "cpu"
        log(f"  · WhisperX ({model_name}, {device}) transcrevendo em pt-BR…")
        model = whisperx.load_model(model_name, device, compute_type="int8" if device == "cpu" else "float16", language="pt")
        wav = whisperx.load_audio(str(audio))
        result = model.transcribe(wav, language="pt")
        align_model, meta = whisperx.load_align_model(language_code="pt", device=device)
        aligned = whisperx.align(result["segments"], align_model, meta, wav, device)
        words = [
            Word(w["word"], int(w["start"] * 1000), int(w["end"] * 1000), w.get("score"))
            for w in aligned["word_segments"] if "start" in w
        ]
    except ImportError:
        try:
            from faster_whisper import WhisperModel  # type: ignore
        except ImportError:
            sys.exit(
                "Nenhum alinhador local instalado. Instale um deles (gratuitos):\n"
                "  pip install whisperx        # recomendado\n"
                "  pip install faster-whisper  # alternativa leve\n"
                "Os modelos são baixados do Hugging Face no primeiro uso."
            )
        log(f"  · faster-whisper ({model_name}) transcrevendo em pt-BR…")
        model = WhisperModel(model_name, device="auto", compute_type="int8")
        segments, _ = model.transcribe(str(audio), language="pt", word_timestamps=True, vad_filter=True)
        words = [Word(w.word, int(w.start * 1000), int(w.end * 1000), w.probability) for s in segments for w in (s.words or [])]
    if script:
        words = realign_to_script(words, script)
    return words


# ----------------------------------------------------------------------------
# Vozes oficiais e alternância por formato
# ----------------------------------------------------------------------------
@dataclass
class EscolhaVoz:
    voice: str
    formato: str
    chave_grupo: str
    motivo: str
    explicita: bool
    ja_registrada: bool


def normalizar_voz(valor: str) -> str:
    limpo = valor.strip()
    return VOZ_POR_APELIDO.get(limpo.lower(), limpo)


def nome_curto_voz(voice: str) -> str:
    apelido = APELIDO_POR_VOZ.get(voice)
    return apelido.capitalize() if apelido else voice


def vozes_do_rodizio(env: dict[str, str]) -> list[str]:
    bruto = env.get("EDGE_TTS_VOICES", "")
    lista = [normalizar_voz(item) for item in bruto.split(",") if item.strip()]
    return lista or [v for _, v in VOZES_OFICIAIS]


def carregar_estado_vozes(path: Path = ESTADO_VOZES, vozes_padrao: list[str] | None = None) -> dict:
    lista = list(vozes_padrao or [v for _, v in VOZES_OFICIAIS])
    if not path.exists():
        return {
            "vozes": lista,
            "ultimo": {f: {"voz": None, "slug": None} for f in FORMATOS_VOZ},
            "episodios": {},
        }
    estado = json.loads(path.read_text(encoding="utf-8"))
    estado.setdefault("vozes", lista)
    ultimo = estado.setdefault("ultimo", {})
    for fmt in FORMATOS_VOZ:
        item = ultimo.get(fmt)
        if not isinstance(item, dict):
            ultimo[fmt] = {"voz": None, "slug": None}
        else:
            item.setdefault("voz", None)
            item.setdefault("slug", None)
    if not isinstance(estado.get("episodios"), dict):
        estado["episodios"] = {}
    return estado


def salvar_estado_vozes(estado: dict, path: Path = ESTADO_VOZES) -> None:
    estado["episodios"] = dict(sorted(estado.get("episodios", {}).items()))
    path.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def encontrar_longo_pai(slug: str, episodes_dir: Path | None = None) -> str | None:
    eps = episodes_dir or (ROOT / "episodes")
    if (eps / slug / "longo.json").exists():
        return slug
    longos = sorted((p.parent.name for p in eps.glob("*/longo.json")), key=len, reverse=True)
    for parent in longos:
        if slug.startswith(parent + "-"):
            return parent
    m = CAPITULO_RE.match(slug)
    if m:
        return m.group(1)
    return None


def classificar_episodio(
    slug: str,
    longo_explicito: str | None = None,
    formato_explicito: str | None = None,
    episodes_dir: Path | None = None,
) -> tuple[str, str, str | None]:
    eps = episodes_dir or (ROOT / "episodes")
    if longo_explicito:
        return ("longo", longo_explicito, longo_explicito)
    if formato_explicito:
        if formato_explicito == "longo":
            pai = encontrar_longo_pai(slug, eps) or slug
            return ("longo", pai, pai)
        return (formato_explicito, slug, None)
    if (eps / slug / "quiz.json").exists() or slug.startswith(("camada-quiz", "quiz-")) or slug == "exemplo-quiz":
        return ("quiz", slug, None)
    pai = encontrar_longo_pai(slug, eps)
    if pai:
        return ("longo", pai, pai)
    return ("short", slug, None)


def ler_voz_audio_meta(ep_dir: Path) -> str | None:
    meta_path = ep_dir / "audio" / "audio_meta.json"
    if not meta_path.exists():
        return None
    try:
        dados = json.loads(meta_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    voz = dados.get("voice")
    return normalizar_voz(voz) if isinstance(voz, str) and voz.strip() else None


def proxima_voz(ultima: str | None, lista: list[str]) -> str:
    if ultima:
        ultima_norm = normalizar_voz(ultima)
        if ultima_norm in lista:
            return lista[(lista.index(ultima_norm) + 1) % len(lista)]
    return lista[0]


def resolver_voz_edge(
    slug: str,
    env: dict[str, str],
    *,
    voz_cli: str | None = None,
    longo_cli: str | None = None,
    formato_cli: str | None = None,
    estado_path: Path = ESTADO_VOZES,
    episodes_dir: Path | None = None,
) -> EscolhaVoz:
    eps = episodes_dir or (ROOT / "episodes")
    lista = vozes_do_rodizio(env)
    estado = carregar_estado_vozes(estado_path, lista)
    formato, chave_grupo, longo_pai = classificar_episodio(slug, longo_cli, formato_cli, eps)

    voz_env = env.get("EDGE_TTS_VOICE", "").strip()
    if voz_cli is not None and voz_cli.strip():
        if voz_cli.strip().lower() != "auto":
            return EscolhaVoz(
                voice=normalizar_voz(voz_cli),
                formato=formato,
                chave_grupo=chave_grupo,
                motivo="manual --voz",
                explicita=True,
                ja_registrada=chave_grupo in estado["episodios"],
            )
    elif voz_env and voz_env.lower() != "auto":
        return EscolhaVoz(
            voice=normalizar_voz(voz_env),
            formato=formato,
            chave_grupo=chave_grupo,
            motivo="EDGE_TTS_VOICE",
            explicita=True,
            ja_registrada=chave_grupo in estado["episodios"],
        )

    if chave_grupo in estado["episodios"]:
        voz = normalizar_voz(estado["episodios"][chave_grupo])
        motivo = f"herdada do longo '{longo_pai}'" if longo_pai and slug != longo_pai else "mantida de execução anterior"
        return EscolhaVoz(
            voice=voz,
            formato=formato,
            chave_grupo=chave_grupo,
            motivo=motivo,
            explicita=False,
            ja_registrada=True,
        )

    voz_meta = ler_voz_audio_meta(eps / slug)
    origem_meta = slug
    if not voz_meta and longo_pai:
        candidatos = [eps / f"{longo_pai}-c01"] + sorted(p for p in eps.glob(f"{longo_pai}-c*") if p.name != f"{longo_pai}-c01")
        for cand in candidatos:
            if cand.is_dir():
                v = ler_voz_audio_meta(cand)
                if v:
                    voz_meta = v
                    origem_meta = cand.name
                    break
    if voz_meta:
        return EscolhaVoz(
            voice=voz_meta,
            formato=formato,
            chave_grupo=chave_grupo,
            motivo=f"herdada de audio_meta.json ({origem_meta})",
            explicita=False,
            ja_registrada=True,
        )

    ultima = (estado["ultimo"].get(formato) or {}).get("voz")
    voz = proxima_voz(ultima, lista)
    motivo = f"rodízio {formato} (longo '{longo_pai}')" if longo_pai else f"rodízio {formato}"
    return EscolhaVoz(
        voice=voz,
        formato=formato,
        chave_grupo=chave_grupo,
        motivo=motivo,
        explicita=False,
        ja_registrada=False,
    )


def registrar_voz_edge(escolha: EscolhaVoz, env: dict[str, str], estado_path: Path = ESTADO_VOZES) -> None:
    lista = vozes_do_rodizio(env)
    estado = carregar_estado_vozes(estado_path, lista)
    estado["vozes"] = lista
    ja_existia = escolha.chave_grupo in estado["episodios"]
    estado["episodios"][escolha.chave_grupo] = escolha.voice
    ultimo_slug = (estado["ultimo"].get(escolha.formato) or {}).get("slug")
    if escolha.voice in lista and (not ja_existia or (escolha.explicita and ultimo_slug == escolha.chave_grupo)):
        estado["ultimo"][escolha.formato] = {"voz": escolha.voice, "slug": escolha.chave_grupo}
    salvar_estado_vozes(estado, estado_path)


def mostrar_status_vozes(env: dict[str, str], estado_path: Path = ESTADO_VOZES) -> int:
    lista = vozes_do_rodizio(env)
    estado = carregar_estado_vozes(estado_path, lista)
    log("Vozes oficiais do rodízio:")
    for v in lista:
        log(f"  · {nome_curto_voz(v)} ({v})")
    log("Estado por formato:")
    for fmt in FORMATOS_VOZ:
        info = estado["ultimo"].get(fmt) or {}
        ult_voz = info.get("voz")
        ult_slug = info.get("slug")
        prox = proxima_voz(ult_voz, lista)
        ult_txt = f"{nome_curto_voz(ult_voz)} ({ult_slug})" if ult_voz else "nenhuma ainda"
        log(f"  · {fmt:5s}: última = {ult_txt} | próxima = {nome_curto_voz(prox)}")
    log(f"Episódios/longos registrados: {len(estado['episodios'])}")
    return 0


# ----------------------------------------------------------------------------
# Provedores
# ----------------------------------------------------------------------------
def tts_edge(text: str, raw: Path, env: dict[str, str], voice: str | None = None) -> list[Word]:
    import edge_tts  # pip install edge-tts
    import edge_tts.communicate as ec
    import ssl

    # Redes com proxy TLS (ex.: ambientes corporativos/nuvem): usar o CA do sistema.
    if os.environ.get("SSL_CERT_FILE"):
        ec.SSL_CTX = ssl.create_default_context(cafile=os.environ["SSL_CERT_FILE"])

    escolhida = voice if voice is not None else env.get("EDGE_TTS_VOICE", "")
    escolhida = escolhida.strip()
    if not escolhida or escolhida.lower() == "auto":
        escolhida = VOZES_OFICIAIS[0][1]
    voice = normalizar_voz(escolhida)
    rate = env.get("EDGE_TTS_RATE", "+10%")
    pitch = env.get("EDGE_TTS_PITCH", "+0Hz")
    log(f"  · edge-tts voz={voice} rate={rate} pitch={pitch}")

    async def go() -> list[Word]:
        words: list[Word] = []
        com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
        with raw.open("wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    start = ch["offset"] / 10_000  # unidades de 100 ns → ms
                    words.append(Word(ch["text"], int(start), int(start + ch["duration"] / 10_000)))
        return words

    last_err: Exception | None = None
    words: list[Word] = []
    for tentativa in range(1, 4):
        try:
            words = asyncio.run(go())
            if raw.exists() and raw.stat().st_size > 1000 and len(words) > 0:
                break
            raise RuntimeError("áudio vazio ou sem eventos WordBoundary")
        except Exception as e:
            last_err = e
            raw.unlink(missing_ok=True)
            if tentativa < 3:
                espera = 2 * tentativa
                log(f"  ⚠ edge-tts falhou (tentativa {tentativa}/3): {e}; tentando novamente em {espera}s…")
                time.sleep(espera)
    else:
        raise RuntimeError(f"edge-tts falhou após 3 tentativas ({voice}): {last_err}")

    # O WordBoundary pode juntar "Em 1906" num token só: mantém, a legenda mostra junto.
    # Reaplica a pontuação do roteiro (o evento vem sem vírgulas/pontos).
    return attach_punctuation(words, text)


def attach_punctuation(words: list[Word], script: str) -> list[Word]:
    """Copia pontuação do roteiro para os tokens (vírgula, ponto, ?, !)."""
    tokens = script.split()
    out, j = [], 0
    for w in words:
        n = len(w.text.split())
        chunk = tokens[j: j + n]
        if [norm(t) for t in chunk] == [norm(t) for t in w.text.split()]:
            out.append(Word(" ".join(chunk), w.start_ms, w.end_ms, w.confidence))
            j += n
        else:
            out.append(w)
            # ressincroniza procurando a próxima ocorrência
            for k in range(j, min(len(tokens), j + 8)):
                if norm(tokens[k]) == norm(w.text.split()[-1]):
                    j = k + 1
                    break
    return out


def tts_local_file(text: str, raw: Path, env: dict[str, str], audio_dir: Path) -> list[Word]:
    for ext in ("mp3", "wav", "m4a", "flac"):
        manual = audio_dir / f"narration_manual.{ext}"
        if manual.exists():
            log(f"  · usando gravação manual {manual.relative_to(ROOT)}")
            run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(manual), "-ar", "44100", str(raw)])
            return align_local(raw, env, text)
    sys.exit(f"TTS_PROVIDER=local_file, mas não achei {audio_dir.relative_to(ROOT)}/narration_manual.(mp3|wav|m4a|flac)")


def tts_kokoro(text: str, raw: Path, env: dict[str, str]) -> list[Word]:
    try:
        import numpy as np
        import soundfile as sf  # type: ignore
        from kokoro import KPipeline  # type: ignore  # pip install kokoro soundfile
    except ImportError:
        sys.exit("Kokoro não instalado: pip install kokoro soundfile  (modelo Kokoro-82M, Apache-2.0, baixado do Hugging Face)")
    voice = env.get("KOKORO_VOICE", "pm_alex")
    log(f"  · Kokoro-82M lang_code='p' voz={voice}")
    pipe = KPipeline(lang_code="p")
    chunks = [audio for _, _, audio in pipe(text, voice=voice, speed=float(env.get("KOKORO_SPEED", "1.1")))]
    wav = raw.with_suffix(".wav")
    sf.write(wav, np.concatenate(chunks), 24000)
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(wav), "-ar", "44100", str(raw)])
    return align_local(raw, env, text)


def tts_elevenlabs(text: str, raw: Path, env: dict[str, str]) -> list[Word]:
    import requests

    key = env.get("ELEVENLABS_API_KEY") or sys.exit("Defina ELEVENLABS_API_KEY no .env")
    voice = env.get("ELEVENLABS_VOICE_ID") or sys.exit("Defina ELEVENLABS_VOICE_ID no .env")
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps",
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        json={"text": text, "model_id": env.get("ELEVENLABS_MODEL", "eleven_multilingual_v2"), "output_format": "mp3_44100_128"},
        timeout=180,
    )
    r.raise_for_status()
    data = r.json()
    raw.write_bytes(base64.b64decode(data["audio_base64"]))
    al = data["alignment"]
    words: list[Word] = []
    cur, start, end = "", None, 0.0
    for ch, t0, t1 in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            if cur:
                words.append(Word(cur, int(start * 1000), int(end * 1000)))
            cur, start = "", None
        else:
            cur += ch
            start = t0 if start is None else start
            end = t1
    if cur:
        words.append(Word(cur, int(start * 1000), int(end * 1000)))
    return words


def tts_openai(text: str, raw: Path, env: dict[str, str]) -> list[Word]:
    import requests

    key = env.get("OPENAI_API_KEY") or sys.exit("Defina OPENAI_API_KEY no .env")
    h = {"Authorization": f"Bearer {key}"}
    instructions = env.get(
        "OPENAI_TTS_INSTRUCTIONS",
        "Narrador brasileiro eletrizante e espirituoso, ritmo rápido de Shorts, como um amigo contando uma história real inacreditável no café. Pausas curtas antes das viradas.",
    )
    r = requests.post(
        "https://api.openai.com/v1/audio/speech",
        headers=h,
        json={"model": "gpt-4o-mini-tts", "voice": env.get("OPENAI_TTS_VOICE", "ash"), "input": text, "instructions": instructions, "response_format": "mp3"},
        timeout=180,
    )
    r.raise_for_status()
    raw.write_bytes(r.content)
    # Alinhamento: whisper-1 devolve timestamps por palavra
    with raw.open("rb") as f:
        t = requests.post(
            "https://api.openai.com/v1/audio/transcriptions",
            headers=h,
            files={"file": ("narration.mp3", f, "audio/mpeg")},
            data={"model": "whisper-1", "language": "pt", "response_format": "verbose_json", "timestamp_granularities[]": "word"},
            timeout=180,
        )
    t.raise_for_status()
    words = [Word(w["word"], int(w["start"] * 1000), int(w["end"] * 1000)) for w in t.json().get("words", [])]
    return realign_to_script(words, text)


PROVIDERS = {"edge_tts", "local_file", "kokoro", "elevenlabs", "openai"}


def _pct(rate: str) -> float:
    m = re.match(r"([+-]?\d+(?:\.\d+)?)%", rate.strip())
    return float(m.group(1)) if m else 0.0


def fit_edge_rate(
    text: str,
    raw: Path,
    env: dict[str, str],
    words: list[Word],
    target_ms: float,
    voice: str | None = None,
) -> list[Word]:
    """Regera a voz do Edge na velocidade que faz a fala durar ~target_ms (tolerância 0,4s)."""
    rate = _pct(env.get("EDGE_TTS_RATE", "+10%"))
    for _ in range(4):
        dur = duration_ms(raw)
        if abs(dur - target_ms) <= 400:
            break
        speed = (1 + rate / 100) * dur / target_ms
        new = max(-20.0, min(40.0, round((speed - 1) * 100)))
        if new == rate:
            break
        rate = new
        log(f"  · fala com {dur / 1000:.2f}s, alvo {target_ms / 1000:.2f}s → velocidade {rate:+.0f}%")
        words = tts_edge(text, raw, {**env, "EDGE_TTS_RATE": f"{rate:+.0f}%"}, voice=voice)
    dur = duration_ms(raw)
    if abs(dur - target_ms) > 1500:
        n = len(text.split())
        extra = round(n * (dur - target_ms) / dur)
        log(f"  ⚠ mesmo no limite de velocidade a fala tem {dur / 1000:.1f}s: {'corte' if extra > 0 else 'acrescente'} ~{abs(extra)} palavras")
    return words


def fit_atempo(raw: Path, words: list[Word], target_ms: float, td: Path) -> list[Word]:
    """Acelera/desacelera o áudio pronto (sem mudar o tom) e reescala os tempos das palavras."""
    dur = duration_ms(raw)
    k = max(0.85, min(1.25, dur / target_ms))
    if abs(k - 1) < 0.01:
        return words
    log(f"  · fala com {dur / 1000:.2f}s, alvo {target_ms / 1000:.2f}s → atempo {k:.3f}×")
    out = td / "tempo.mp3"
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(raw), "-filter:a", f"atempo={k:.4f}", str(out)])
    shutil.move(out, raw)
    return [Word(w.text, round(w.start_ms / k), round(w.end_ms / k), w.confidence) for w in words]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--provider", choices=sorted(PROVIDERS))
    ap.add_argument("--lead-in-ms", type=int, default=0, help="silêncio no início (desloca as legendas)")
    ap.add_argument("--duracao", type=float, help="duração-alvo do vídeo em segundos (ajusta a velocidade da fala)")
    ap.add_argument("--refinar-ilhas", action="store_true", help="ajusta início de palavras após pausa usando ilhas de fala (RMS 10ms)")
    ap.add_argument("--voz", help="força a voz no edge_tts: brian | ava | auto | <id completo>")
    ap.add_argument("--longo", help="vincula este Short derivado ao vídeo longo <slug> (herda a mesma voz)")
    ap.add_argument("--formato", choices=FORMATOS_VOZ, help="força o formato usado no rodízio de vozes")
    ap.add_argument("--nao-registrar", action="store_true", help="não grava a escolha em scripts/vozes_estado.json")
    ap.add_argument("--status-vozes", action="store_true", help="mostra última e próxima voz de cada formato e sai")
    args = ap.parse_args()

    env = load_env()
    if args.status_vozes:
        return mostrar_status_vozes(env)
    if not args.slug:
        ap.error("informe <slug> ou use --status-vozes")

    provider = args.provider or env.get("TTS_PROVIDER", "edge_tts")
    if provider not in PROVIDERS:
        sys.exit(f"TTS_PROVIDER inválido: {provider}. Opções: {', '.join(sorted(PROVIDERS))}")

    ep = ROOT / "episodes" / args.slug
    text_path = ep / "narration.txt"
    if not text_path.exists():
        sys.exit(f"Não achei {text_path.relative_to(ROOT)} (só o texto falado, sem marcações).")
    text, pausas = separa_pausas(text_path.read_text(encoding="utf-8"))
    audio_dir = ep / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    log(f"Narração '{args.slug}' via {provider} ({len(text.split())} palavras)")
    escolha_voz: EscolhaVoz | None = None
    if provider == "edge_tts":
        escolha_voz = resolver_voz_edge(
            args.slug,
            env,
            voz_cli=args.voz,
            longo_cli=args.longo,
            formato_cli=args.formato,
        )
        log(f"  · voz oficial: {nome_curto_voz(escolha_voz.voice)} ({escolha_voz.voice}) [{escolha_voz.motivo}]")

    with tempfile.TemporaryDirectory() as td:
        raw = Path(td) / "raw.mp3"
        target = (args.duracao * 1000 - 500 - args.lead_in_ms - sum(ms for _, ms in pausas)) if args.duracao else None
        if provider == "edge_tts":
            assert escolha_voz is not None
            words = tts_edge(text, raw, env, voice=escolha_voz.voice)
            if target:
                words = fit_edge_rate(text, raw, env, words, target, voice=escolha_voz.voice)
        elif provider == "local_file":
            words = tts_local_file(text, raw, env, audio_dir)
        elif provider == "kokoro":
            words = tts_kokoro(text, raw, env)
        elif provider == "elevenlabs":
            words = tts_elevenlabs(text, raw, env)
        else:
            words = tts_openai(text, raw, env)
        if target and provider != "edge_tts":
            words = fit_atempo(raw, words, target, Path(td))
        if pausas and provider != "local_file":  # a gravação própria já traz os silêncios dela
            words = insere_pausas(raw, words, pausas, Path(td))
            raw = raw.with_suffix(".wav")

        out_mp3 = audio_dir / "narration.mp3"
        loudnorm(raw, out_mp3, args.lead_in_ms)
        # Ajuste fino: o loudnorm erra ~1 LU em trechos curtos; corrige o ganho com limitador.
        diff = TARGET_LUFS - measure_lufs(out_mp3)
        if abs(diff) > 0.3:
            fixed = Path(td) / "fixed.mp3"
            run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(out_mp3), "-af", f"volume={diff:.2f}dB,alimiter=limit=0.84:level=false",
                 "-ar", "44100", "-ac", "2", "-b:a", "192k", str(fixed)])
            shutil.move(fixed, out_mp3)

    if args.lead_in_ms:
        words = [Word(w.text, w.start_ms + args.lead_in_ms, w.end_ms + args.lead_in_ms, w.confidence) for w in words]
    caps = to_remotion_captions(words)
    # Em provedores alinhados por Whisper, refina palavras que caíram dentro de pausas (ilhas de fala)
    if args.refinar_ilhas or provider in ("local_file", "kokoro", "openai"):
        try:
            sys.path.insert(0, str(ROOT / "scripts"))
            from ilhas_fala import refinar_captions

            caps, qtd_ilhas = refinar_captions(out_mp3, caps)
            if qtd_ilhas:
                log(f"  · ilhas_fala: {qtd_ilhas} palavra(s) realinhada(s) ao início real da voz")
        except Exception as e:
            log(f"  ⚠ ilhas_fala pulado: {e}")
    (audio_dir / "captions.json").write_text(json.dumps(caps, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    dur = duration_ms(out_mp3)
    lufs = measure_lufs(out_mp3)
    meta: dict = {
        "provider": provider,
        "durationMs": dur,
        "lufs": lufs,
        "words": len(caps),
        "wordsPerSecond": round(len(caps) / (dur / 1000), 2),
    }
    if escolha_voz is not None:
        meta["voice"] = escolha_voz.voice
        if escolha_voz.voice in APELIDO_POR_VOZ:
            meta["voiceAlias"] = APELIDO_POR_VOZ[escolha_voz.voice]
        meta["formato"] = escolha_voz.formato
        meta["voiceGroup"] = escolha_voz.chave_grupo
    (audio_dir / "audio_meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    if escolha_voz is not None and not args.nao_registrar and args.slug != "smoke-test":
        registrar_voz_edge(escolha_voz, env)
    log(f"✔ {out_mp3.relative_to(ROOT)}  {dur / 1000:.2f}s  {lufs} LUFS  {len(caps)} palavras ({meta['wordsPerSecond']}/s)")
    log(f"✔ {(audio_dir / 'captions.json').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
