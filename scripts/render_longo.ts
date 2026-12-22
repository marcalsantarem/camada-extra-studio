/**
 * Render de vídeo longo por capítulo + junção.
 *   npx tsx scripts/render_longo.ts <slug> [--only c03] [--refazer] [--sem-juntar] [--force] [--nitidez 1.5]
 *
 * 1. valida tudo (validate_longo.ts; --force segue mesmo com erros);
 * Aceita capítulos "documental" (estilo padrão dos longos novos) e "capitulo" (formato antigo).
 *
 * 2. renderiza cada capítulo em out/longo/<slug>/<slug>-cNN.mp4 — só os que mudaram desde o último
 *    render (storyboard, narração ou legendas mais novos que o mp4), salvo --refazer;
 * 3. junta na ordem, mixa a trilha contínua do longo.json com ducking sob a voz e normaliza o volume
 *    (-14 LUFS) → out/<slug>.mp4;
 * 4. escreve as marcações de capítulo para a descrição: episodes/<slug>/capitulos.txt.
 */
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, statSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { ROOT, lerLongo, marca } from "./longo_lib";

const args = process.argv.slice(2);
const slug = args.find((a) => !a.startsWith("--") && !/^c\d{2}$/.test(a));
const opt = (k: string) => {
  const i = args.indexOf(k);
  return i >= 0 ? args[i + 1] : undefined;
};
if (!slug) {
  console.error("uso: npx tsx scripts/render_longo.ts <slug> [--only c03] [--refazer] [--sem-juntar] [--force]");
  process.exit(2);
}
const longo = lerLongo(slug);
const run = (cmd: string, a: string[], quiet = false) => {
  const r = spawnSync(cmd, a, { cwd: ROOT, stdio: quiet ? "pipe" : "inherit", encoding: "utf8" });
  if (r.status !== 0) {
    if (quiet) console.error(r.stdout, r.stderr);
    throw new Error(`${cmd} ${a.slice(0, 3).join(" ")}… falhou`);
  }
  return r.stdout ?? "";
};
const dur = (f: string) => parseFloat(run("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], true));

console.log(`▶ validando ${slug}`);
const v = spawnSync("npx", ["tsx", "scripts/validate_longo.ts", slug], { cwd: ROOT, encoding: "utf8" });
console.log((v.stdout + v.stderr).trim().split("\n").slice(-15).join("\n"));
if (v.status !== 0 && !args.includes("--force")) {
  console.error("\n✗ corrija os erros (ou use --force)");
  process.exit(1);
}

const dir = resolve(ROOT, "out/longo", slug);
mkdirSync(dir, { recursive: true });
const so = opt("--only");
const partes: string[] = [];
for (const c of longo.capitulos) {
  const mp4 = resolve(dir, `${c.slug}.mp4`);
  partes.push(mp4);
  if (so && !c.slug.endsWith(`-${so}`)) continue;
  const fontes = ["storyboard.json", "audio/narration.mp3", "audio/captions.json"].map((f) => resolve(ROOT, "episodes", c.slug, f));
  const novo = existsSync(mp4) && fontes.every((f) => !existsSync(f) || statSync(f).mtimeMs < statSync(mp4).mtimeMs);
  if (novo && !args.includes("--refazer")) {
    console.log(`= ${c.slug} já renderizado`);
    continue;
  }
  console.log(`\n▶ capítulo ${c.slug} — ${c.titulo}`);
  run("npx", ["tsx", "scripts/render.ts", c.slug, "--out", `out/longo/${slug}/${c.slug}.mp4`, ...(args.includes("--force") ? ["--force"] : []), ...(opt("--nitidez") ? ["--nitidez", opt("--nitidez")!] : [])]);
}
if (args.includes("--sem-juntar") || so) {
  console.log("\n(sem junção)");
  process.exit(0);
}
const faltando = partes.filter((p) => !existsSync(p));
if (faltando.length) {
  console.error(`✗ faltam capítulos renderizados: ${faltando.join(", ")}`);
  process.exit(1);
}

// junção: mesmo codec em todos (mesma composição) → concat sem recodificar o vídeo
const lista = resolve(dir, "concat.txt");
writeFileSync(lista, partes.map((p) => `file '${p}'`).join("\n") + "\n");
const junto = resolve(dir, "junto.mp4");
run("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", junto]);

const out = resolve(ROOT, "out", `${slug}.mp4`);
const total = dur(junto);
if (longo.bgm) {
  // trilha em loop; comprimida pela voz (sidechain) para abrir espaço; entra e sai em fade
  const bgm = resolve(ROOT, "assets/bgm", `${longo.bgm.id}.mp3`);
  const fc =
    `[0:a]asplit=2[voz][chave];` +
    `[1:a]volume=${longo.bgm.volume},afade=t=in:d=2,afade=t=out:st=${Math.max(0, total - 4).toFixed(2)}:d=4[trilha];` +
    `[trilha][chave]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=450[abaixada];` +
    `[voz][abaixada]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]`;
  run("ffmpeg", ["-y", "-loglevel", "error", "-i", junto, "-stream_loop", "-1", "-i", bgm, "-filter_complex", fc,
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out]);
} else {
  run("ffmpeg", ["-y", "-loglevel", "error", "-i", junto, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]);
}

// marcações de capítulo (YouTube: começa em 00:00, ≥ 3 capítulos, cada um ≥ 10 s)
let t = 0;
const linhas = longo.capitulos.map((c, i) => {
  const l = `${marca(t)} ${c.titulo}`;
  t += dur(partes[i]);
  return l;
});
writeFileSync(resolve(ROOT, "episodes", slug, "capitulos.txt"), linhas.join("\n") + "\n");
console.log(`\n✔ out/${slug}.mp4  ${marca(dur(out))}\n✔ episodes/${slug}/capitulos.txt\n${linhas.join("\n")}`);
