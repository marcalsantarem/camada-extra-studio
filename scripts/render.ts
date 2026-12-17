/**
 * Render de um episódio em um comando: valida o storyboard e renderiza out/<slug>.mp4.
 *   npm run render <slug> [-- --force] [--out caminho.mp4] [--frames 0-90]
 * --force: renderiza mesmo com erros no validador (avisos nunca bloqueiam).
 * O navegador vem de REMOTION_BROWSER_EXECUTABLE ou, se existir, /opt/pw-browsers/chromium_headless_shell.
 */
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";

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
const curto = sb.formato === "curto" || args.includes("--pilot");
console.log(`▶ validando ${sbPath}`);
const v = spawnSync("npx", ["tsx", "scripts/validate_storyboard.ts", sbPath, ...(args.includes("--pilot") ? ["--pilot"] : [])], { cwd: ROOT, encoding: "utf8" });
const lines = (v.stdout + v.stderr).split("\n").filter((l) => l && !l.startsWith("↪"));
console.log(lines.slice(-12).join("\n"));
if (v.status !== 0 && !args.includes("--force")) {
  console.error(`\n✗ o storyboard tem erros — corrija ou use --force${curto ? "" : ' (vídeo curto? ponha "formato": "curto" no storyboard)'}`);
  process.exit(1);
}

const browser =
  process.env.REMOTION_BROWSER_EXECUTABLE ?? (existsSync("/opt/pw-browsers/chromium_headless_shell") ? "/opt/pw-browsers/chromium_headless_shell" : undefined);
const out = opt("--out") ?? `out/${slug}.mp4`;
const cmd = [
  "remotion", "render", "src/index.ts", "CamadaExtraShort", out,
  `--props=${JSON.stringify({ storyboardPath: sbPath })}`,
  ...(browser ? [`--browser-executable=${browser}`] : []),
  ...(opt("--frames") ? [`--frames=${opt("--frames")}`] : []),
];
console.log(`\n▶ renderizando ${out} (${(sb.durationMs / 1000).toFixed(1)}s)`);
const r = spawnSync("npx", cmd, { cwd: ROOT, stdio: "inherit" });
if (r.status !== 0) process.exit(r.status ?? 1);
const probe = spawnSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], { cwd: ROOT, encoding: "utf8" });
const secs = parseFloat(probe.stdout);
const want = sb.durationMs / 1000;
if (!opt("--frames") && Math.abs(secs - want) > 0.2) {
  console.error(`✗ o arquivo tem ${secs.toFixed(2)}s, mas o storyboard pede ${want.toFixed(2)}s`);
  process.exit(1);
}
console.log(`✔ ${out}  ${secs.toFixed(2)}s`);
