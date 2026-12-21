/**
 * Valida um vídeo longo inteiro: longo.json + o storyboard de cada capítulo.
 *   npx tsx scripts/validate_longo.ts <slug>
 *
 * Por capítulo: roda o validate_storyboard.ts (erros bloqueiam).
 * No vídeo inteiro:
 *   - duração total 7–10 min; 3+ capítulos de 30–180 s (o YouTube exige ≥ 3 capítulos de ≥ 10 s);
 *   - todos em paisagem e "formato": "capitulo"; selo só no 1º; card de marca só no último;
 *   - sem trilha nos capítulos quando o longo.json tem trilha contínua;
 *   - variedade visual: nenhum cenário 3D em mais de 35% do tempo, nem por mais de 90 s seguidos;
 *     capítulos vizinhos não abrem com o mesmo tipo de cena + cenário;
 *   - ritmo: B-roll real em 25–45% do tempo; sem trecho de 25 s sem mudança de composição.
 */
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { Storyboard, type StoryboardSpec } from "../src/schema/storyboard.types";
import { ROOT, lerLongo, marca } from "./longo_lib";

const slug = process.argv[2];
if (!slug) {
  console.error("uso: npx tsx scripts/validate_longo.ts <slug>");
  process.exit(2);
}
const errors: string[] = [];
const warnings: string[] = [];
let longo;
try {
  longo = lerLongo(slug);
} catch (e) {
  console.error(`✗ ${(e as Error).message}`);
  process.exit(1);
}

const sbs: StoryboardSpec[] = [];
for (const [i, c] of longo.capitulos.entries()) {
  const path = `episodes/${c.slug}/storyboard.json`;
  if (!existsSync(resolve(ROOT, path))) {
    errors.push(`${c.slug}: falta ${path}`);
    continue;
  }
  const v = spawnSync("npx", ["tsx", "scripts/validate_storyboard.ts", path], { cwd: ROOT, encoding: "utf8" });
  const out = (v.stdout + v.stderr).split("\n").filter((l) => /^[✗⚠]/.test(l));
  for (const l of out) (l.startsWith("✗") ? errors : warnings).push(`${c.slug}: ${l.slice(2)}`);
  if (v.status !== 0 && !out.some((l) => l.startsWith("✗"))) errors.push(`${c.slug}: validate_storyboard falhou`);
  const p = Storyboard.safeParse(JSON.parse(readFileSync(resolve(ROOT, path), "utf8")));
  if (!p.success) continue;
  const sb = p.data;
  sbs.push(sb);
  if (sb.format !== "horizontal") errors.push(`${c.slug}: use "format": "horizontal"`);
  if (sb.formato !== "capitulo") errors.push(`${c.slug}: use "formato": "capitulo"`);
  if (sb.badge !== longo.badge) warnings.push(`${c.slug}: badge ${sb.badge} ≠ ${longo.badge} do longo.json`);
  if (i > 0 && sb.badgeVisible) warnings.push(`${c.slug}: selo só no 1º capítulo ("badgeVisible": false)`);
  if (i < longo.capitulos.length - 1 && sb.brandOutro) errors.push(`${c.slug}: card de marca (brandOutro) só no último capítulo`);
  if (longo.bgm && sb.audio.bgm) errors.push(`${c.slug}: tire "audio.bgm" — a trilha contínua do longo.json entra na junção`);
}

if (sbs.length === longo.capitulos.length) {
  const total = sbs.reduce((t, s) => t + s.durationMs, 0);
  if (total < 420_000 || total > 600_000) errors.push(`duração total ${marca(total / 1000)} fora de 7–10 min`);

  // tempo por cenário 3D e maior sequência contínua
  const porCenario = new Map<string, number>();
  let run = { setting: "", ms: 0 };
  let pior = { setting: "", ms: 0 };
  let changesAt: number[] = [];
  let off = 0;
  const visuais: [number, number][] = []; // cenas de B-roll real
  for (const sb of sbs) {
    for (const s of sb.scenes) {
      const d = s.endMs - s.startMs;
      changesAt.push(off + s.startMs);
      if (s.sceneType === "three_3d") {
        porCenario.set(s.setting, (porCenario.get(s.setting) ?? 0) + d);
        run = run.setting === s.setting ? { setting: s.setting, ms: run.ms + d } : { setting: s.setting, ms: d };
        if (run.ms > pior.ms) pior = { ...run };
        for (const k of s.camera.slice(1)) changesAt.push(off + k.atMs);
      } else {
        visuais.push([off + s.startMs, off + s.endMs]);
        run = { setting: "", ms: 0 };
        for (const h of s.highlights) changesAt.push(off + h.atMs);
      }
    }
    for (const g of sb.graphics) {
      changesAt.push(off + g.startMs);
    }
    for (const st of sb.stamps) changesAt.push(off + st.atMs);
    off += sb.durationMs;
  }
  for (const [k, ms] of porCenario)
    if (ms / total > 0.35) warnings.push(`cenário "${k}" em ${Math.round((ms / total) * 100)}% do vídeo — varie (máx. 35%)`);
  if (pior.ms > 90_000) warnings.push(`cenário "${pior.setting}" por ${Math.round(pior.ms / 1000)} s seguidos — troque de lugar antes de 90 s`);
  visuais.sort((a, b) => a[0] - b[0]);
  let visual = 0;
  let fim = 0;
  for (const [a, b] of visuais) {
    if (b <= fim) continue;
    visual += b - Math.max(a, fim);
    fim = b;
  }
  const pct = (visual / total) * 100;
  if (pct < 25 || pct > 45) warnings.push(`B-roll real em ${pct.toFixed(0)}% do tempo (meta 25–45%)`);
  changesAt = [...new Set(changesAt)].sort((a, b) => a - b);
  changesAt.push(total);
  for (let i = 1; i < changesAt.length; i++)
    if (changesAt[i] - changesAt[i - 1] > 25_000)
      warnings.push(`${marca(changesAt[i - 1] / 1000)}–${marca(changesAt[i] / 1000)}: ${Math.round((changesAt[i] - changesAt[i - 1]) / 1000)} s sem mudar a composição`);

  // capítulos vizinhos abrindo igual
  const abre = (sb: StoryboardSpec) => {
    const s = sb.scenes[0];
    return s.sceneType === "three_3d" ? `3D:${s.setting}` : s.sceneType;
  };
  for (let i = 1; i < sbs.length; i++)
    if (abre(sbs[i]) === abre(sbs[i - 1])) warnings.push(`${longo.capitulos[i].slug} abre igual ao anterior (${abre(sbs[i])})`);

  console.log(
    `Longo ${slug}: ${sbs.length} capítulos, ${marca(total / 1000)}, B-roll ${pct.toFixed(0)}%, ` +
      `cenários: ${[...porCenario].map(([k, ms]) => `${k} ${Math.round((ms / total) * 100)}%`).join(", ")}`,
  );
}

for (const w of warnings) console.log(`⚠ ${w}`);
for (const e of errors) console.log(`✗ ${e}`);
console.log(errors.length ? `\n✗ ${errors.length} erro(s)` : `\n✔ válido (${warnings.length} aviso(s))`);
process.exit(errors.length ? 1 : 0);
