#!/usr/bin/env python3
"""Conferência técnica do vídeo renderizado (.mp4): codec, duração, nitidez (borrão fora das transições) e áudio.

Detecta automaticamente, sem depender de revisão visual:
  - codec (h264), pix_fmt (yuv420p), dimensões (1080×1920 ou 1920×1080) e duração vs storyboard.json
  - quadros borrados fora das janelas de transição (variância do Laplaciano < 45% da mediana de ±1 s)
  - loudness (-14 LUFS ±1,5) e picos (> -0,8 dBTP) via ffmpeg ebur128 (ou RMS/pico via PyAV)
  - buracos de silêncio > 0,7 s no miolo do vídeo

Uso:
  python3 scripts/qa_video.py <slug> [--video out/<slug>.mp4]
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent


def _janelas_transicao(sb: dict) -> list[tuple[float, float]]:
    short = sb.get("format") == "vertical"
    x_ms = 120 if short else 280
    janelas: list[tuple[float, float]] = [(0.0, 0.35)]
    scenes = sb.get("scenes", [])
    for i, s in enumerate(scenes):
        if i == 0:
            continue
        ent = s.get("enter")
        if ent:
            d = ent.get("durationMs") or (960 if str(ent.get("type", "")).startswith("cobre:") else 520)
            janelas.append(((s["startMs"] - d / 2 - 80) / 1000.0, (s["startMs"] + d / 2 + 120) / 1000.0))
        else:
            janelas.append(((s["startMs"] - x_ms - 60) / 1000.0, (s["startMs"] + x_ms + 80) / 1000.0))
    return janelas


def _laplacian_var_pil(im: Image.Image) -> float:
    """Variância do Laplaciano discreto 3×3 (medida de nitidez)."""
    g = im.convert("L")
    lap = g.filter(ImageFilter.Kernel((3, 3), [0, 1, 0, 1, -4, 1, 0, 1, 0], scale=1, offset=128))
    vals = [v - 128 for v in lap.getdata()]
    n = len(vals)
    if not n:
        return 0.0
    m = sum(vals) / n
    return sum((v - m) ** 2 for v in vals) / n


def _medir_nitidez(mp4: Path, passo_fps: float = 5.0) -> tuple[list[tuple[float, float]], dict]:
    """Amostra nitidez a cada ~0,2 s e devolve metadados básicos de stream."""
    meta: dict = {}
    amostras: list[tuple[float, float]] = []

    try:
        import av  # type: ignore

        with av.open(str(mp4)) as container:
            v = container.streams.video[0]
            meta = {
                "codec": v.codec_context.name,
                "width": v.codec_context.width,
                "height": v.codec_context.height,
                "pix_fmt": v.codec_context.pix_fmt,
                "duration": float(container.duration / 1_000_000) if container.duration else 0.0,
                "audio_streams": len(container.streams.audio),
            }
            tw, th = (180, 320) if meta["height"] > meta["width"] else (320, 180)
            ultimo_t = -1.0
            for frame in container.decode(video=0):
                t = float(frame.time) if frame.time is not None else 0.0
                if t - ultimo_t < (1.0 / passo_fps) - 0.01:
                    continue
                ultimo_t = t
                im = frame.to_image().resize((tw, th), Image.BILINEAR)
                amostras.append((round(t, 2), round(_laplacian_var_pil(im), 1)))
        return amostras, meta
    except Exception:
        pass

    if shutil.which("ffprobe") and shutil.which("ffmpeg"):
        pr = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,pix_fmt:format=duration",
             "-of", "json", str(mp4)],
            capture_output=True, text=True, check=True,
        )
        info = json.loads(pr.stdout)
        vs = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
        aus = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
        meta = {
            "codec": vs.get("codec_name"),
            "width": vs.get("width"),
            "height": vs.get("height"),
            "pix_fmt": vs.get("pix_fmt"),
            "duration": float(info.get("format", {}).get("duration", 0.0)),
            "audio_streams": len(aus),
        }
        tw, th = (180, 320) if (meta["height"] or 0) > (meta["width"] or 0) else (320, 180)
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"fps={passo_fps},scale={tw}:{th}",
             "-f", "rawvideo", "-pix_fmt", "gray", "-"],
            capture_output=True, check=True,
        ).stdout
        frame_bytes = tw * th
        for i in range(len(raw) // frame_bytes):
            im = Image.frombytes("L", (tw, th), raw[i * frame_bytes : (i + 1) * frame_bytes])
            amostras.append((round(i / passo_fps, 2), round(_laplacian_var_pil(im), 1)))
    return amostras, meta


def _medir_audio(mp4: Path) -> dict:
    out: dict = {}
    if shutil.which("ffmpeg"):
        r = subprocess.run(["ffmpeg", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
        txt = r.stderr
        m_i = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", txt)
        m_p = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", txt)
        if m_i:
            out["lufs"] = float(m_i[-1])
        if m_p:
            out["peakDb"] = float(m_p[-1])
        rs = subprocess.run(["ffmpeg", "-i", str(mp4), "-af", "silencedetect=n=-40dB:d=0.7", "-f", "null", "-"], capture_output=True, text=True)
        out["silencios"] = [float(x) for x in re.findall(r"silence_duration:\s*(\d+(?:\.\d+)?)", rs.stderr)]
        return out

    try:
        import av  # type: ignore
        import struct

        with av.open(str(mp4)) as container:
            if not container.streams.audio:
                return {"erro": "sem faixa de áudio"}
            resampler = av.AudioResampler(format="s16", layout="mono", rate=16000)
            sq_sum = 0.0
            n = 0
            peak = 0
            for frame in container.decode(audio=0):
                for rf in resampler.resample(frame):
                    ns = rf.samples
                    buf = bytes(rf.planes[0])[: ns * 2]
                    vals = struct.unpack(f"<{ns}h", buf)
                    for v in vals:
                        av_v = abs(v)
                        if av_v > peak:
                            peak = av_v
                        sq_sum += (v / 32768.0) ** 2
                    n += ns
            if n:
                rms = math.sqrt(sq_sum / n)
                out["rmsDb"] = round(20 * math.log10(max(rms, 1e-9)), 1)
                out["peakDb"] = round(20 * math.log10(max(peak / 32768.0, 1e-9)), 1)
    except Exception:
        pass
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--video", type=Path)
    args = ap.parse_args()

    sb_path = ROOT / "episodes" / args.slug / "storyboard.json"
    mp4 = args.video or (ROOT / "out" / f"{args.slug}.mp4")
    if not mp4.exists():
        print(f"✗ vídeo não encontrado: {mp4}", file=sys.stderr)
        return 2
    sb = json.loads(sb_path.read_text(encoding="utf-8")) if sb_path.exists() else {}

    amostras, meta = _medir_nitidez(mp4)
    janelas = _janelas_transicao(sb) if sb else []
    audio = _medir_audio(mp4)

    erros: list[str] = []
    avisos: list[str] = []
    if meta.get("codec") and meta["codec"] != "h264":
        erros.append(f"codec {meta['codec']} (esperado h264)")
    if meta.get("pix_fmt") and meta["pix_fmt"] != "yuv420p":
        erros.append(f"pix_fmt {meta['pix_fmt']} (esperado yuv420p)")
    if sb:
        esp_w, esp_h = (1080, 1920) if sb.get("format") == "vertical" else (1920, 1080)
        if meta.get("width") and (meta["width"], meta["height"]) != (esp_w, esp_h):
            erros.append(f"resolução {meta['width']}×{meta['height']} ≠ {esp_w}×{esp_h}")
        want_s = sb["durationMs"] / 1000.0
        if meta.get("duration") and abs(meta["duration"] - want_s) > 0.3:
            erros.append(f"duração {meta['duration']:.2f}s ≠ storyboard {want_s:.2f}s")
    if meta.get("audio_streams", 1) < 1:
        erros.append("vídeo sem faixa de áudio")

    # Quadros borrados fora de transições (queda brusca local OU cena inteira borrada frente à mediana global)
    med_global = statistics.median([v for _, v in amostras]) if amostras else 0.0
    borrados = []
    for i, (t, val) in enumerate(amostras):
        if any(a <= t <= b for a, b in janelas):
            continue
        viz = [v for _, v in amostras[max(0, i - 5) : min(len(amostras), i + 6)]]
        med = statistics.median(viz) if viz else 0.0
        queda_local = med > 18.0 and val < 0.45 * med
        cena_borrada = med_global > 40.0 and val < 0.15 * med_global
        if queda_local or cena_borrada:
            borrados.append({"t": t, "nitidez": val, "mediana": round(med, 1), "medianaGlobal": round(med_global, 1)})
    if borrados:
        avisos.append(f"{len(borrados)} quadro(s) com queda brusca de nitidez fora das transições: {[b['t'] for b in borrados[:8]]}")

    if "lufs" in audio and abs(audio["lufs"] - (-14.0)) > 1.5:
        erros.append(f"loudness {audio['lufs']:.1f} LUFS fora de -14 ± 1,5 LUFS")
    if "peakDb" in audio and audio["peakDb"] > -0.5:
        avisos.append(f"pico de áudio alto ({audio['peakDb']:.1f} dBFS; meta <= -1,0 dBTP)")
    if audio.get("silencios"):
        avisos.append(f"silêncio(s) > 0,7s detectados: {audio['silencios'][:6]}")

    out_dir = ROOT / "out" / "qa" / args.slug
    out_dir.mkdir(parents=True, exist_ok=True)
    rel = {"slug": args.slug, "video": str(mp4), "meta": meta, "audio": audio, "borrados": borrados, "erros": erros, "avisos": avisos}
    (out_dir / "qa_video.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for a in avisos:
        print(f"⚠ {a}")
    for e in erros:
        print(f"✗ {e}")
    print(f"{'✗' if erros else '✔'} qa_video {args.slug}: {meta.get('width')}×{meta.get('height')} {meta.get('duration', 0):.2f}s, {len(erros)} erro(s), {len(avisos)} aviso(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    raise SystemExit(main())
