/**
 * Valida um capítulo no formato documental (vídeo longo): esquema Zod + regras do estilo.
 *   npx tsx scripts/validate_documental.ts <slug>-cNN | episodes/<slug>-cNN/storyboard.json
 * Sai com código 1 se houver ERROS; AVISOS não bloqueiam. Os limites vêm da medição do estilo de referência
 * (docs/estilo-documental.md).
 */
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import geo from "../assets/globo/geo.json";
import { globeCamera, lonLat, project } from "../src/lib/globo";
import { modelIds } from "../src/lib/modelCatalog";
import { Documental, type DocSceneSpec, type DocTextSpec, quadro } from "../src/schema/documental.types";

const ROOT = resolve(import.meta.dirname, "..");
const arg = process.argv[2];
if (!arg) {
  console.error("uso: npx tsx scripts/validate_documental.ts <slug>-cNN");
  process.exit(2);
}
const file = arg.endsWith(".json") ? arg : `episodes/${arg}/storyboard.json`;
const errors: string[] = [];
const warnings: string[] = [];
const parsed = Documental.safeParse(JSON.parse(readFileSync(resolve(ROOT, file), "utf8")));
if (!parsed.success) {
  for (const i of parsed.error.issues) console.log(`✗ schema ${i.path.join(".")}: ${i.message}`);
  process.exit(1);
}
const sb = parsed.data;
const vertical = sb.format === "vertical";
const { width: W, height: H } = quadro(sb);
const s1 = (ms: number) => `${(ms / 1000).toFixed(1)}s`;
const arquivo = (p: string, onde: string, dica = "") => {
  if (!existsSync(resolve(ROOT, p))) errors.push(`${onde}: não existe ${p}${dica}`);
};

// 1) arquivos
arquivo(sb.audio.narration, "narração");
arquivo(sb.audio.captions, "legendas");
if (!sb.audio.ambience) warnings.push('sem "audio.ambience": rode python3 scripts/som_documental.py ' + sb.slug);
const modelos = new Set(modelIds);
const paises = new Set(Object.keys(geo.paises));
for (const s of sb.scenes) {
  const id = `cena ${s.id}`;
  if ("image" in s) arquivo(s.image, id);
  if (s.sceneType === "sheet" && s.background) arquivo(s.background, id);
  if (s.sceneType === "portrait")
    for (const suf of ["_fg.webp", "_bg.jpg"]) arquivo(s.image.replace(/\.[a-z]+$/i, "") + suf, id, ` (rode python3 scripts/recorte_retrato.py ${s.image})`);
  if (s.sceneType === "globe") for (const c of s.countries) if (!paises.has(c)) errors.push(`${id}: país "${c}" não está em assets/globo/geo.json (nomes em inglês)`);
  if (s.sceneType === "maquette")
    for (const o of s.objects) {
      if (o.type === "host") for (const p of o.poses) arquivo(`assets/characters/sprites/${o.variant}/${p.pose}.png`, id);
      if (o.type === "model" && !modelos.has(o.model)) errors.push(`${id}: modelo "${o.model}" não está em assets/models/catalog.json`);
      if (o.type === "crowd") for (const m of o.models) if (!modelos.has(m)) errors.push(`${id}: modelo "${m}" não está em assets/models/catalog.json`);
      if (o.type === "image") arquivo(o.image, id);
      if (o.type === "book") [o.left, o.right].forEach((p) => arquivo(p, id));
    }
}

// 2) reconstrução tem de ser identificada; prova é prova
for (const s of sb.scenes) {
  if (s.sceneType === "sheet" && !s.reconstruction) errors.push(`cena ${s.id}: documento refeito precisa de "reconstruction": true (selo ILUSTRAÇÃO)`);
  if (s.sceneType === "flyover" && s.airplane && !s.reconstruction) errors.push(`cena ${s.id}: avião sobre foto real precisa de "reconstruction": true`);
  if (s.sceneType === "maquette" && s.objects.some((o) => o.type === "airplane") && !s.reconstruction) warnings.push(`cena ${s.id}: maquete com avião parece registro do fato; use "reconstruction": true`);
}

// 3) ritmo: imagem trocando, câmera viva, cenas sem pressa
const dur = (s: DocSceneSpec) => s.endMs - s.startMs;
for (const s of sb.scenes) {
  if (dur(s) < 1000) errors.push(`cena ${s.id}: ${s1(dur(s))}, menos que a passagem entre cenas permite (mín. 1 s)`);
  else if (dur(s) > 13_000) warnings.push(`cena ${s.id}: ${s1(dur(s))} na mesma imagem (máx. 13 s, e com o texto mudando)`);
  else if (dur(s) > 6500 && !sb.texts.some((t) => t.startMs > s.startMs + 1200 && t.startMs < s.endMs - 800)) warnings.push(`cena ${s.id}: ${s1(dur(s))} sem nenhuma mudança de texto; corte a cena ou troque o texto no meio`);
  if (s.sceneType === "maquette") {
    const [a, b] = [s.camera[0], s.camera[s.camera.length - 1]];
    if (a.atMs > s.startMs || b.atMs < s.endMs) warnings.push(`cena ${s.id}: a câmera para antes do fim (chaves de ${s1(a.atMs)} a ${s1(b.atMs)}, cena de ${s1(s.startMs)} a ${s1(s.endMs)}); estique ~300 ms para cada lado`);
    if (Math.hypot(...a.position.map((v, i) => v - b.position[i])) < 0.25) warnings.push(`cena ${s.id}: câmera quase parada`);
  }
}
const tipo = { photo: "foto", portrait: "foto", flyover: "foto", page: "foto", globe: "globo", maquette: "maquete", sheet: "documento", title_card: "cartela" } as const;
const tempo: Record<string, number> = {};
for (const s of sb.scenes) tempo[tipo[s.sceneType]] = (tempo[tipo[s.sceneType]] ?? 0) + dur(s);
const pct = (k: string) => Math.round(((tempo[k] ?? 0) / sb.durationMs) * 100);
if (pct("maquete") > 60) warnings.push(`maquetes em ${pct("maquete")}% do capítulo: o 3D está virando o vídeo; a meta é até ~45% (mais foto e globo)`);
let seguidas = 0;
for (const s of sb.scenes) {
  seguidas = ["maquete", "documento"].includes(tipo[s.sceneType]) ? seguidas + 1 : 0;
  if (seguidas === 5) warnings.push(`5 cenas sem foto nem globo até ${s1(s.endMs)}: intercale uma imagem real`);
}

// 4) textos: curtos, com respiro entre eles, sem disputar com nada
const meio = (t: DocTextSpec) => (t.startMs + t.endMs) / 2;
const ordenados = [...sb.texts].sort((a, b) => a.startMs - b.startMs);
for (const t of ordenados) {
  const d = t.endMs - t.startMs;
  const palavras = `${t.eyebrow ?? ""} ${t.text}`.trim().split(/\s+/).length;
  if (d < Math.max(900, palavras * 230)) warnings.push(`texto "${t.text}" (${s1(t.startMs)}): ${s1(d)} é pouco para ${palavras} palavras`);
  if (t.text.split(/\s+/).length > 8) warnings.push(`texto "${t.text}": use até ~5 palavras`);
  if (t.position === "bottom" && /\?$/.test(t.text) === false && t.size > (vertical ? 110 : 60)) warnings.push(`texto "${t.text}": ${t.size}px é grande para o estilo (36–56)`);
}
for (const pos of ["bottom", "top"] as const) {
  const l = ordenados.filter((t) => t.position === pos && !t.stamp);
  for (let i = 1; i < l.length; i++) {
    const folga = l[i].startMs - l[i - 1].endMs;
    if (folga < 0) errors.push(`textos "${l[i - 1].text}" e "${l[i].text}" se sobrepõem (${pos})`);
    else if (folga < 120) warnings.push(`textos "${l[i - 1].text}" → "${l[i].text}": ${folga} ms de respiro (use 150–250)`);
  }
}
// rótulos do globo × texto do rodapé
for (const s of sb.scenes)
  if (s.sceneType === "globe")
    for (const t of sb.texts.filter((x) => x.position !== "top" && x.endMs > s.startMs && x.startMs < s.endMs)) {
      const ms = Math.min(Math.max(meio(t), s.startMs), s.endMs);
      const cam = globeCamera(s.camera, ms);
      const larg = Math.max(t.text.length * t.size * 0.66, (t.eyebrow ?? "").length * 13);
      const cx = { x0: t.position === "bottom" ? 64 : t.x, y0: t.position === "bottom" ? H - (vertical ? 470 : 58) - t.size - 34 : t.y };
      for (const p of s.pins.filter((q) => ms >= q.atMs && ms < (q.untilMs ?? Infinity))) {
        const q = project(cam, lonLat(p.at[0], p.at[1], 1.004), W, H);
        const lw = p.text.length * p.size * 0.72 + 26;
        const [a, b] = p.side === "right" ? [q.x - 8, q.x + lw] : [q.x - lw, q.x + 8];
        if (b > cx.x0 && a < cx.x0 + larg && q.y + p.size > cx.y0 && q.y - p.size < cx.y0 + t.size + 34) warnings.push(`globo ${s.id}: o rótulo "${p.text}" encosta no texto "${t.text}" em ${s1(ms)}`);
        else if (p.atMs < s.endMs && (Math.min(a, b) < 10 || Math.max(a, b) > W - 10 || q.y < 10 || q.y > H - 10)) warnings.push(`globo ${s.id}: "${p.text}" fora do quadro em ${s1(ms)}`);
      }
    }

// 5) Short derivado: legenda queimada, duração e ligação com o longo
if (vertical) {
  if (!sb.burnedCaptions) errors.push('Short sem legenda: use "burnedCaptions": true');
  if (!sb.longo) errors.push('Short derivado sem "longo": informe o slug do vídeo longo');
  if (sb.durationMs > 60_000 || sb.durationMs < 20_000) warnings.push(`Short com ${s1(sb.durationMs)}; a meta é 30–50 s`);
  if (sb.scenes.some((s) => s.sceneType === "title_card" || s.sceneType === "sheet" || s.sceneType === "portrait" || s.sceneType === "flyover")) errors.push("na vertical, use só photo, page, globe e maquette");
}

// 6) assinatura
sb.layers.pay.forEach((p) => {
  if (p.layer > sb.layers.already + sb.layers.lightAt.length) errors.push(`camada ${p.layer} é paga sem ter sido acesa`);
});

console.log(`Documental ${sb.slug}: ${s1(sb.durationMs)}, ${sb.scenes.length} cenas (média ${s1(sb.durationMs / sb.scenes.length)}), foto ${pct("foto")}% · globo ${pct("globo")}% · maquete ${pct("maquete")}%, ${sb.texts.length} textos`);
for (const w of warnings) console.log(`⚠ ${w}`);
for (const e of errors) console.log(`✗ ${e}`);
console.log(errors.length ? `\n✗ ${errors.length} erro(s)` : `\n✔ válido (${warnings.length} aviso(s))`);
process.exit(errors.length ? 1 : 0);
