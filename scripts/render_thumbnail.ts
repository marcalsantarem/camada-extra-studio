/**
 * Renderiza as capas de um episódio a partir de episodes/<slug>/thumbnail.json:
 * cada variante em 16:9 (1280×720) e/ou 9:16 (1080×1920), depois monta a folha de QA
 * (tamanho real do feed 168×94, 320px, preto e branco, selo de duração).
 *
 *   npx tsx scripts/render_thumbnail.ts <slug> [--variant a] [--format 16x9|9x16]
 *
 * Saída: out/thumbs/<slug>/<variante>_<formato>.png + .jpg (≤ 2 MB, para envio) e qa_sheet.jpg
 */
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { ThumbnailFile, type ThumbFormat } from "../src/schema/thumbnail.types";

const ROOT = resolve(import.meta.dirname, "..");
const args = process.argv.slice(2);
const slug = args[0];
if (!slug) {
  console.error("uso: npx tsx scripts/render_thumbnail.ts <slug> [--variant id] [--format 16x9|9x16]");
  process.exit(2);
}
const opt = (n: string) => {
  const i = args.indexOf(n);
  return i >= 0 ? args[i + 1] : undefined;
};

const thumbPath = `episodes/${slug}/thumbnail.json`;
const bruto = JSON.parse(readFileSync(resolve(ROOT, thumbPath), "utf8"));
if (bruto.serie === "quiz") {
  // capa de série (docs/quiz.md): não segue o schema das capas de foto; cada variante só escolhe o estilo de QuizCapa
  mkdirSync(resolve(ROOT, "out/thumbs", slug), { recursive: true });
  for (const v of bruto.variants as { id: string; estilo: string }[]) {
    if (opt("--variant") && opt("--variant") !== v.id) continue;
    const saida = `out/thumbs/${slug}/${v.id}_9x16.jpg`, exe = process.env.REMOTION_BROWSER_EXECUTABLE;
    execFileSync("npx", ["remotion", "still", "src/index.ts", "QuizCapa", saida, "--image-format=jpeg", "--jpeg-quality=95", "--log=error", `--props=${JSON.stringify({ numero: bruto.numero ?? null, frase: bruto.frase, estilo: v.estilo })}`, ...(exe ? [`--browser-executable=${exe}`] : [])], { stdio: "inherit", cwd: ROOT });
    console.log(`✔ ${v.id} → ${saida}`);
  }
  process.exit(0);
}
const parsed = ThumbnailFile.safeParse(JSON.parse(readFileSync(resolve(ROOT, thumbPath), "utf8")));
if (!parsed.success) {
  console.error("✖ thumbnail.json inválido:");
  for (const i of parsed.error.issues) console.error(`  - ${i.path.join(".")}: ${i.message}`);
  process.exit(1);
}
const file = parsed.data;

// rosto reagindo: capa com rosto expressivo olhando para o objeto tende a ganhar o clique
const FORTES = new Set(["chocado", "furioso", "suando_frio", "gritando", "em_panico", "desconfiado", "olhar_fixo", "triste"]);
const temReacao = (v: (typeof file.variants)[number]) => {
  const hostOk = Object.values(v.layouts).some(
    (L) => L?.host && (L.host.display === "expression" ? FORTES.has(L.host.expression) : L.host.movement === "em_panico"),
  );
  const chars = (v.hero?.patch?.characters ?? []) as Array<{ expressions?: Array<{ expression?: string }>; expression?: string }>;
  const heroOk = chars.some((c) => FORTES.has(c.expression ?? "") || (c.expressions ?? []).some((e) => FORTES.has(e.expression ?? "")));
  return hostOk || heroOk;
};
if (!file.subject) console.warn('⚠ thumbnail.json sem "subject": a capa precisa dizer do que é o vídeo sem o título (camada-extra-capa §1)');
for (const v of file.variants) {
  if (!temReacao(v))
    console.warn(`⚠ variante ${v.id}: sem rosto reagindo (expressão forte no host ou no personagem do herói) — veja camada-extra-capa §4 "Rosto que reage"`);
  if (!v.note || !/gatilho/i.test(v.note)) console.warn(`⚠ variante ${v.id}: note sem o gatilho/arquétipo (venha de embalagem.md)`);
}
if (!existsSync(resolve(ROOT, "episodes", slug, "embalagem.md")))
  console.warn("⚠ sem episodes/" + slug + "/embalagem.md — a capa deve nascer antes do roteiro (camada-extra-capa §5)");
const outDir = resolve(ROOT, "out/thumbs", slug);
mkdirSync(outDir, { recursive: true });

console.log("📦 bundle…");
const serveUrl = await bundle({ entryPoint: resolve(ROOT, "src/index.ts"), publicDir: resolve(ROOT, "public") });
const gl = process.platform === "linux" && !existsSync("/dev/dri") ? ("swangle" as const) : ("angle" as const);
const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE ?? null;

const rendered: string[] = [];
for (const v of file.variants) {
  if (opt("--variant") && opt("--variant") !== v.id) continue;
  for (const fmt of ["16x9", "9x16"] as ThumbFormat[]) {
    if (!v.layouts[fmt] || (opt("--format") && opt("--format") !== fmt)) continue;
    const inputProps = { thumbPath, variant: v.id, format: fmt };
    const composition = await selectComposition({ serveUrl, id: "Thumbnail", inputProps, chromiumOptions: { gl }, browserExecutable });
    const png = resolve(outDir, `${v.id}_${fmt}.png`);
    await renderStill({ serveUrl, composition, inputProps: composition.props, output: png, imageFormat: "png", chromiumOptions: { gl }, browserExecutable });
    const jpg = png.replace(/\.png$/, ".jpg");
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", png, "-q:v", "3", jpg]);
    const kb = Math.round(statSync(jpg).size / 1024);
    console.log(`✔ ${v.id} ${fmt} → out/thumbs/${slug}/${v.id}_${fmt}.jpg (${kb} KB)${kb > 2000 ? "  ⚠ > 2 MB" : ""}`);
    rendered.push(png);
  }
}

execFileSync("python3", [resolve(ROOT, "scripts/thumb_qa_sheet.py"), slug, thumbPath], { stdio: "inherit", cwd: ROOT });
