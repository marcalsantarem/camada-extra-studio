/**
 * Folha de contato para o Agente Crítico (skill camada-extra-qa).
 * Renderiza stills do episódio (via Remotion, mesmo motor do `npx remotion still`)
 * e monta uma grade com timestamp + nome da cena, com ou sem overlay de safe zones.
 *
 *   npx tsx scripts/qa_contact_sheet.ts <slug> [--every 1000] [--at 1200,3400] [--safe] [--cols 6]
 *
 * Saída: out/qa/<slug>/frames/*.jpg e out/qa/<slug>/contact_sheet[_safe].jpg + index.json
 */
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { Storyboard } from "../src/schema/storyboard.types";
import { Documental } from "../src/schema/documental.types";

const ROOT = resolve(import.meta.dirname, "..");
const args = process.argv.slice(2);
const slug = args[0];
if (!slug) {
  console.error("uso: npx tsx scripts/qa_contact_sheet.ts <slug> [--every 1000] [--at ms,ms] [--safe] [--cols 6] [--cego] [--cenas] [--scale 0.5] [--diff-texto]");
  process.exit(2);
}
const opt = (name: string) => {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : undefined;
};
const every = Number(opt("--every") ?? 1000);
const cols = Number(opt("--cols") ?? 6);
const safe = args.includes("--safe");
const cego = args.includes("--cego");
const diffTexto = args.includes("--diff-texto");
const tag = diffTexto ? "_diff" : safe ? "_safe" : cego ? "_cego" : "";

const sbPath = `episodes/${slug}/storyboard.json`;
const raw = JSON.parse(readFileSync(resolve(ROOT, sbPath), "utf8"));
const documental = raw.formato === "documental";
const sb = documental ? Documental.parse(raw) : Storyboard.parse(raw);
const fps = sb.fps;

let times: number[];
// --cenas: um quadro por cena (a 65% dela), dois nas cenas com mais de 4,5 s. --scale 0.5: quadros menores, bem mais rápido
if (args.includes("--cenas") || (diffTexto && !opt("--at") && !opt("--every"))) times = sb.scenes.flatMap((s) => (s.endMs - s.startMs > 4500 ? [0.3, 0.85] : [0.65]).map((q) => Math.round(s.startMs + q * (s.endMs - s.startMs))));
else if (opt("--at")) times = opt("--at")!.split(",").map(Number);
else {
  times = [];
  for (let t = Math.min(250, sb.durationMs / 2); t < sb.durationMs; t += every) times.push(Math.round(t));
  // sempre inclui o meio de cada cena e o instante logo após cada transição (exceto na folha cega: ritmo uniforme)
  if (!cego) for (const s of sb.scenes) times.push(Math.round((s.startMs + s.endMs) / 2), s.startMs + 200);
  times = [...new Set(times)].filter((t) => t < sb.durationMs).sort((a, b) => a - b);
}

const outDir = resolve(ROOT, "out/qa", slug);
const framesDir = resolve(outDir, `frames${tag}`);
rmSync(framesDir, { recursive: true, force: true });
mkdirSync(framesDir, { recursive: true });

console.log(`📦 bundle…`);
const serveUrl = await bundle({ entryPoint: resolve(ROOT, "src/index.ts"), publicDir: resolve(ROOT, "public") });
const inputProps = { storyboard: { ...raw, debugSafeZones: safe } };
const gl = process.platform === "linux" && !existsSync("/dev/dri") ? ("swangle" as const) : ("angle" as const);
const chromiumOptions = { gl };
const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE ?? null;
const composition = await selectComposition({ serveUrl, id: documental ? "CamadaExtraDocumental" : "CamadaExtraShort", inputProps, chromiumOptions, browserExecutable });

if (diffTexto) {
  if (!documental) {
    console.error("--diff-texto só vale para episódios no formato documental");
    process.exit(2);
  }
  const inputCom = { storyboard: raw, hideText: false };
  const inputSem = { storyboard: raw, hideText: true };
  const compCom = await selectComposition({ serveUrl, id: "CamadaExtraDocumental", inputProps: inputCom, chromiumOptions, browserExecutable });
  const compSem = await selectComposition({ serveUrl, id: "CamadaExtraDocumental", inputProps: inputSem, chromiumOptions, browserExecutable });
  for (const [i, ms] of times.entries()) {
    const frame = Math.min(compCom.durationInFrames - 1, Math.round((ms / 1000) * fps));
    const base = `${String(i).padStart(3, "0")}_${ms}`;
    await renderStill({ serveUrl, composition: compCom, frame, output: resolve(framesDir, `${base}_com.jpg`), inputProps: inputCom, chromiumOptions, browserExecutable, imageFormat: "jpeg", jpegQuality: 92, scale: Number(opt("--scale") ?? 1) });
    await renderStill({ serveUrl, composition: compSem, frame, output: resolve(framesDir, `${base}_sem.jpg`), inputProps: inputSem, chromiumOptions, browserExecutable, imageFormat: "jpeg", jpegQuality: 92, scale: Number(opt("--scale") ?? 1) });
    process.stdout.write(`\r🔎 ${i + 1}/${times.length}`);
  }
  console.log("");
  const py = process.platform === "win32" ? "python" : "python3";
  execFileSync(py, ["scripts/qa_legibilidade.py", "--dir", outDir], { cwd: ROOT, stdio: "inherit" });
  process.exit(0);
}

const index: { ms: number; frame: number; scene: string; file: string }[] = [];
for (const [i, ms] of times.entries()) {
  const frame = Math.min(composition.durationInFrames - 1, Math.round((ms / 1000) * fps));
  const scene = sb.scenes.find((s) => ms >= s.startMs && ms < s.endMs);
  const file = resolve(framesDir, `${String(i).padStart(3, "0")}_${ms}.jpg`);
  await renderStill({ serveUrl, composition, frame, output: file, inputProps, chromiumOptions, browserExecutable, imageFormat: "jpeg", jpegQuality: 85, scale: Number(opt("--scale") ?? 1) });
  index.push({ ms, frame, scene: `${scene?.sceneType}:${scene?.id}`, file });
  process.stdout.write(`\r🖼  ${i + 1}/${times.length}`);
}
console.log("");

// Grade com rótulo (tempo + cena) desenhado pelo ffmpeg
const labelled = index.map((f, i) => {
  const out = resolve(framesDir, `lbl_${String(i).padStart(3, "0")}.jpg`);
  const text = (cego ? `${(f.ms / 1000).toFixed(1)}s` : `${(f.ms / 1000).toFixed(2)}s  ${f.scene}`).replace(/:/g, "\\:");
  execFileSync("ffmpeg", [
    "-nostdin", "-v", "error", "-y", "-i", f.file,
    "-vf", `${documental ? "scale=480:-2,pad=iw:ih+30:0:30:0x0D1117" : "scale=360:-2"},drawtext=text='${text}':x=8:y=${documental ? 4 : 8}:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=6`,
    out,
  ]);
  return out;
});
// folha cega: páginas de até 24 quadros (legível quando o revisor abre a imagem)
const perPage = cego ? 24 : labelled.length;
const pages = Math.ceil(labelled.length / perPage);
const sheets: string[] = [];
for (let p = 0; p < pages; p++) {
  const chunk = labelled.slice(p * perPage, (p + 1) * perPage);
  const listFile = resolve(framesDir, `page_${p}.txt`);
  writeFileSync(listFile, chunk.map((f) => `file '${f}'`).join("\n"));
  const rows = Math.ceil(chunk.length / cols);
  const sheet = resolve(outDir, `contact_sheet${tag}${pages > 1 ? `_${p + 1}` : ""}.jpg`);
  execFileSync("ffmpeg", [
    "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", listFile,
    "-vf", `tile=${cols}x${rows}:padding=6:color=0x0D1117`, "-frames:v", "1", sheet,
  ]);
  sheets.push(sheet);
}
const sheet = sheets.join(", ");
writeFileSync(resolve(outDir, `index${tag}.json`), JSON.stringify(index, null, 1));
console.log(`✔ ${sheet.replaceAll(ROOT + "/", "")} (${index.length} quadros)`);
