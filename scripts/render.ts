/**
 * Render de um episódio em um comando: valida o storyboard e renderiza out/<slug>.mp4.
 *   npm run render <slug> [-- --force] [--out caminho.mp4] [--frames 0-90]
 * Capítulo de vídeo longo no estilo documental ("formato": "documental"): mesma linha de comando; valida com
 * validate_documental.ts, regera o ambiente sonoro se o storyboard mudou e sai em 1920×1080.
 * Short (o padrão: "documental" + "format": "vertical"): sai em 1080×1920, com a trilha do storyboard mixada.
 *   [--nitidez 1.5] 3D em 1080p nativo (bem mais lento sem placa de vídeo) · [--concurrency 4]
 * --force: renderiza mesmo com erros no validador (avisos nunca bloqueiam).
 * O navegador vem de REMOTION_BROWSER_EXECUTABLE ou, se existir, /opt/pw-browsers/chromium_headless_shell.
 */
import { spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, renameSync, rmSync, statSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { mixaTrilha } from "./longo_lib";

const ROOT = resolve(import.meta.dirname, "..");
const args = process.argv.slice(2);
const slug = args.find((a) => !a.startsWith("--") && !/^\d/.test(a));
const opt = (k: string) => {
  const i = args.indexOf(k);
  return i >= 0 ? args[i + 1] : undefined;
};
if (!slug) {
  console.error("uso: npm run render <slug> [-- --force] [--out out/x.mp4] [--frames 0-90]");
  process.exit(2);
}
const sbPath = `episodes/${slug}/storyboard.json`;
if (!existsSync(resolve(ROOT, sbPath))) {
  console.error(`não achei ${sbPath}`);
  process.exit(2);
}

const sb = JSON.parse(readFileSync(resolve(ROOT, sbPath), "utf8"));
const documental = sb.formato === "documental";
const curto = sb.formato === "curto" || args.includes("--pilot");
console.log(`▶ validando ${sbPath}`);
const v = spawnSync("npx", ["tsx", documental ? "scripts/validate_documental.ts" : "scripts/validate_storyboard.ts", sbPath, ...["--pilot", "--estilo-antigo"].filter((k) => args.includes(k))], { cwd: ROOT, encoding: "utf8" });
const lines = (v.stdout + v.stderr).split("\n").filter((l) => l && !l.startsWith("↪"));
console.log(lines.slice(-12).join("\n"));
if (v.status !== 0 && !args.includes("--force")) {
  console.error(`\n✗ o storyboard tem erros — corrija ou use --force${curto ? "" : ' (vídeo curto? ponha "formato": "curto" no storyboard)'}`);
  process.exit(1);
}

if (documental && sb.audio.ambience) {
  const amb = resolve(ROOT, sb.audio.ambience);
  const velho = !existsSync(amb) || [sbPath, sb.audio.narration].some((f) => existsSync(resolve(ROOT, f)) && statSync(resolve(ROOT, f)).mtimeMs > statSync(amb).mtimeMs);
  if (velho) {
    const py = spawnSync(process.platform === "win32" ? "python" : "python3", ["scripts/som_documental.py", slug], { cwd: ROOT, stdio: "inherit" });
    if (py.status !== 0) {
      console.error("✗ não gerou o ambiente sonoro (pip install numpy scipy)");
      process.exit(1);
    }
  }
}

const browser =
  process.env.REMOTION_BROWSER_EXECUTABLE ?? (existsSync("/opt/pw-browsers/chromium_headless_shell") ? "/opt/pw-browsers/chromium_headless_shell" : undefined);
const out = opt("--out") ?? `out/${slug}.mp4`;
// Short: a trilha entra depois do render (no longo, ela entra na junção dos capítulos)
const short = documental && sb.format === "vertical";
const bruto = short ? out.replace(/\.mp4$/, ".sem-trilha.mp4") : out;
const cmd = [
  "remotion", "render", "src/index.ts", documental ? "CamadaExtraDocumental" : "CamadaExtraShort", bruto,
  `--props=${JSON.stringify({ storyboardPath: sbPath, ...(documental ? { sharpness: Number(opt("--nitidez") ?? 1) } : {}) })}`,
  ...(browser ? [`--browser-executable=${browser}`] : []),
  ...(documental ? ["--scale=1.5"] : []),
  ...(opt("--concurrency") ? [`--concurrency=${opt("--concurrency")}`] : []),
  ...(opt("--frames") ? [`--frames=${opt("--frames")}`] : []),
];
console.log(`\n▶ renderizando ${out} (${(sb.durationMs / 1000).toFixed(1)}s)`);
if (documental && !short && !opt("--frames")) {
  // Capítulo de longo: sai em pedaços de 10 s. Se a máquina reiniciar, o próximo render só refaz o pedaço que faltava.
  const fps = 30, bloco = 300;
  const total = Math.round((sb.durationMs / 1000) * fps);
  const fontes = [sbPath, sb.audio.narration, sb.audio.captions, sb.audio.ambience].filter(Boolean).map((f: string) => resolve(ROOT, f)).filter((f) => existsSync(f));
  const limite = Math.max(...fontes.map((f) => statSync(f).mtimeMs));
  const dir = resolve(ROOT, `${bruto}.pedacos`);
  mkdirSync(dir, { recursive: true });
  const partes: string[] = [];
  for (let ini = 0; ini < total; ini += bloco) {
    const fim = Math.min(ini + bloco, total) - 1;
    const parte = resolve(dir, `${String(ini).padStart(5, "0")}-${String(fim).padStart(5, "0")}.mkv`);
    partes.push(parte);
    if (existsSync(parte) && statSync(parte).mtimeMs > limite) {
      console.log(`= quadros ${ini}-${fim} já prontos`);
      continue;
    }
    console.log(`▶ quadros ${ini}-${fim} de ${total}`);
    const tmp = parte.replace(/\.mkv$/, ".tmp.mkv");
    const c = cmd.map((x) => (x === bruto ? tmp : x));
    const p = spawnSync("npx", [...c, "--codec=h264-mkv", "--audio-codec=pcm-16", "--enforce-audio-track", `--frames=${ini}-${fim}`], { cwd: ROOT, stdio: "inherit" });
    if (p.status !== 0) process.exit(p.status ?? 1);
    renameSync(tmp, parte);
  }
  writeFileSync(resolve(dir, "lista.txt"), partes.map((p) => `file '${p}'`).join("\n") + "\n");
  const j = spawnSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", resolve(dir, "lista.txt"), "-c:v", "copy", "-video_track_timescale", "90000", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", resolve(ROOT, bruto)], { cwd: ROOT, stdio: "inherit" });
  if (j.status !== 0) process.exit(j.status ?? 1);
  rmSync(dir, { recursive: true });
} else {
  const r = spawnSync("npx", cmd, { cwd: ROOT, stdio: "inherit" });
  if (r.status !== 0) process.exit(r.status ?? 1);
}
const probe = spawnSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", bruto], { cwd: ROOT, encoding: "utf8" });
const secs = parseFloat(probe.stdout);
const want = sb.durationMs / 1000;
if (!opt("--frames") && Math.abs(secs - want) > 0.2) {
  console.error(`✗ o arquivo tem ${secs.toFixed(2)}s, mas o storyboard pede ${want.toFixed(2)}s`);
  process.exit(1);
}
if (short) {
  mixaTrilha(resolve(ROOT, bruto), resolve(ROOT, out), secs, sb.bgm, sb.bgmParts);
  rmSync(resolve(ROOT, bruto));
}
console.log(`✔ ${out}  ${secs.toFixed(2)}s`);
