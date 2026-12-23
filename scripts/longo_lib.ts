/**
 * Vídeo longo (7–10 min, paisagem): um episódio = episodes/<slug>/longo.json + N capítulos.
 * Cada capítulo é um episódio comum em episodes/<slug>-cNN/ (narration.txt, audio/, broll/, storyboard.json
 * com "format": "horizontal" e "formato": "capitulo"), para reaproveitar todo o pipeline sem mudanças:
 * audio_pipeline.py, fetch_broll.py, validate_storyboard.ts, qa_contact_sheet.ts e render.ts.
 */
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { spawnSync } from "node:child_process";
import { z } from "zod";
import { Bgm } from "../src/schema/documental.types";

export const ROOT = resolve(import.meta.dirname, "..");

export const Longo = z.object({
  slug: z.string().regex(/^[a-z0-9-]+$/),
  /** título do vídeo no YouTube (≤ 100 caracteres; ideal ≤ 60). */
  titulo: z.string().max(100),
  badge: z.enum(["HISTORIA", "CIENCIA", "MISTERIOS"]),
  /** trilha contínua sob o vídeo inteiro (mixada na junção, com ducking sob a voz). Os capítulos ficam sem bgm. */
  bgm: Bgm.optional(),
  /** faixa de duração pedida para este vídeo, em minutos [mín, máx]. Padrão: 7–10. */
  duracaoMin: z.tuple([z.number().min(3), z.number().max(20)]).optional(),
  capitulos: z
    .array(
      z.object({
        /** slug do capítulo: <slug>-c01, <slug>-c02… */
        slug: z.string().regex(/^[a-z0-9-]+-c\d{2}$/),
        /** nome do capítulo na descrição do YouTube (marcação de tempo). */
        titulo: z.string().max(60),
        /** papel do capítulo na curva (ver skill camada-extra-longo-roteiro). */
        papel: z.enum(["gancho", "contexto", "desenvolvimento", "virada", "climax", "fechamento"]).default("desenvolvimento"),
      }),
    )
    .min(3),
});
export type LongoSpec = z.infer<typeof Longo>;

export function lerLongo(slug: string): LongoSpec {
  const p = resolve(ROOT, "episodes", slug, "longo.json");
  if (!existsSync(p)) throw new Error(`não achei episodes/${slug}/longo.json`);
  const r = Longo.safeParse(JSON.parse(readFileSync(p, "utf8")));
  if (!r.success) throw new Error("longo.json inválido:\n" + r.error.issues.map((i) => `  - ${i.path.join(".")}: ${i.message}`).join("\n"));
  if (r.data.slug !== slug) throw new Error(`longo.json: slug "${r.data.slug}" ≠ pasta "${slug}"`);
  r.data.capitulos.forEach((c, i) => {
    const want = `${slug}-c${String(i + 1).padStart(2, "0")}`;
    if (c.slug !== want) throw new Error(`capítulo ${i + 1}: slug "${c.slug}" — esperado "${want}"`);
  });
  return r.data;
}

/** mm:ss ou h:mm:ss, no formato que o YouTube reconhece como capítulo. */
export const marca = (s: number) => {
  const t = Math.floor(s);
  const h = Math.floor(t / 3600);
  const m = Math.floor((t % 3600) / 60);
  const ss = String(t % 60).padStart(2, "0");
  return h ? `${h}:${String(m).padStart(2, "0")}:${ss}` : `${String(m).padStart(2, "0")}:${ss}`;
};

/** mixa a trilha em loop, abaixada pela voz (sidechain), e normaliza em -14 LUFS; o vídeo não é recodificado. */
export function mixaTrilha(entrada: string, saida: string, segundos: number, bgm?: z.infer<typeof Bgm>) {
  const audio = ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"];
  const args = bgm
    ? ["-stream_loop", "-1", "-i", resolve(ROOT, "assets/bgm", `${bgm.id}.mp3`), "-filter_complex",
        `[0:a]asplit=2[voz][chave];` +
        `[1:a]volume=${bgm.volume},afade=t=in:d=2,afade=t=out:st=${Math.max(0, segundos - 4).toFixed(2)}:d=4[trilha];` +
        `[trilha][chave]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=450[abaixada];` +
        `[voz][abaixada]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]`,
        "-map", "0:v", "-map", "[a]", ...audio, "-shortest"]
    : ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11", ...audio];
  const r = spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-i", entrada, ...args, saida], { cwd: ROOT, stdio: "inherit" });
  if (r.status !== 0) throw new Error("ffmpeg falhou na mixagem da trilha");
}
