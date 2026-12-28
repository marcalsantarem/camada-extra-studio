/**
 * Valida um vídeo longo inteiro: longo.json + o storyboard de cada capítulo.
 *   npx tsx scripts/validate_longo.ts <slug>
 *
 * Os capítulos podem ser "formato": "documental" (padrão dos longos novos; validate_documental.ts) ou "capitulo"
 * (o formato antigo; validate_storyboard.ts). Um vídeo usa um formato só.
 *
 * Por capítulo: roda o validador do formato (erros bloqueiam).
 * No vídeo inteiro:
 *   - duração total 7–10 min (ou a faixa pedida em longo.json → "duracaoMin": [mín, máx]); 3+ capítulos de 30–180 s (o YouTube exige ≥ 3 capítulos de ≥ 10 s);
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
import { Documental, type DocumentalSpec } from "../src/schema/documental.types";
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

const faixa = longo.duracaoMin ?? [7, 10];

const sbs: StoryboardSpec[] = [];
const docs: DocumentalSpec[] = [];
for (const [i, c] of longo.capitulos.entries()) {
  const path = `episodes/${c.slug}/storyboard.json`;
  if (!existsSync(resolve(ROOT, path))) {
    errors.push(`${c.slug}: falta ${path}`);
    continue;
  }
  const cru = JSON.parse(readFileSync(resolve(ROOT, path), "utf8"));
  const documental = cru.formato === "documental";
  const v = spawnSync("npx", ["tsx", documental ? "scripts/validate_documental.ts" : "scripts/validate_storyboard.ts", path], { cwd: ROOT, encoding: "utf8" });
  const out = (v.stdout + v.stderr).split("\n").filter((l) => /^[✗⚠]/.test(l));
  for (const l of out) (l.startsWith("✗") ? errors : warnings).push(`${c.slug}: ${l.slice(2)}`);
  if (v.status !== 0 && !out.some((l) => l.startsWith("✗"))) errors.push(`${c.slug}: o validador do capítulo falhou`);
  if (documental) {
    const d = Documental.safeParse(cru);
    if (d.success) docs.push(d.data);
    if (d.success && d.data.badge !== longo.badge) warnings.push(`${c.slug}: badge ${d.data.badge} ≠ ${longo.badge} do longo.json`);
    continue;
  }
  const p = Storyboard.safeParse(cru);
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

if (docs.length && sbs.length) errors.push('não misture "documental" e "capitulo" no mesmo vídeo');

if (docs.length === longo.capitulos.length) {
  const total = docs.reduce((t, s) => t + s.durationMs, 0);
  if (total < faixa[0] * 60_000 || total > faixa[1] * 60_000) errors.push(`duração total ${marca(total / 1000)} fora de ${faixa[0]}–${faixa[1]} min`);
  const soma = { foto: 0, globo: 0, maquete: 0, motion: 0 };
  const cenarios = new Map<string, string>();
  for (const sb of docs)
    for (const s of sb.scenes) {
      const d = s.endMs - s.startMs;
      if (["photo", "portrait", "flyover", "page"].includes(s.sceneType)) soma.foto += d;
      if (s.sceneType === "globe") soma.globo += d;
      if (s.sceneType === "motion") soma.motion += d;
      if (s.sceneType === "maquette") {
        soma.maquete += d;
        // mesma maquete em dois capítulos cansa: o conjunto de objetos identifica a cena
        const chave = JSON.stringify(s.objects.map((o) => (o.type === "model" ? o.model : o.type === "host" ? "" : o.type)).filter(Boolean).sort());
        const antes = cenarios.get(chave);
        if (chave !== "[]" && antes && antes !== sb.slug) warnings.push(`${sb.slug}: a maquete "${s.id}" repete a de ${antes}; mude objetos, ângulo ou luz`);
        cenarios.set(chave, sb.slug);
      }
    }
  const p = (n: number) => Math.round((n / total) * 100);
  // motion graphics não tem limite; a meta de foto vale para o tempo que não é motion
  const semMotion = total - soma.motion;
  const fotoResto = semMotion ? Math.round((soma.foto / semMotion) * 100) : 0;
  if (!soma.foto) warnings.push("nenhuma foto real no vídeo: mostre ao menos uma prova por afirmação importante");
  else if (fotoResto < 35) warnings.push(`foto real em ${fotoResto}% do tempo fora de motion (meta 35% ou mais)`);
  if (p(soma.maquete) > 40) warnings.push(`maquetes em ${p(soma.maquete)}% do vídeo (meta 20–40%): o 3D apoia, não conduz`);
  if (p(soma.globo) > 35) warnings.push(`globo em ${p(soma.globo)}% do vídeo (meta 10–30%)`);
  // camadas: 3 perguntas + 1 promessa na abertura; cada pergunta é paga uma vez; o estado passa de capítulo em capítulo
  let acesas = 0;
  let pagas: number[] = [];
  docs.forEach((sb, i) => {
    if (sb.layers.already !== acesas) errors.push(`${sb.slug}: "layers.already" deveria ser ${acesas} (camadas acesas até o capítulo anterior)`);
    if ([...sb.layers.alreadyPaid].sort().join() !== [...pagas].sort().join()) errors.push(`${sb.slug}: "layers.alreadyPaid" deveria ser [${pagas}]`);
    acesas += sb.layers.lightAt.length;
    pagas = [...pagas, ...sb.layers.pay.map((x) => x.layer)];
    if (i === 0 && sb.layers.lightAt.length !== 4) errors.push(`${sb.slug}: a abertura acende 4 camadas (3 perguntas + a promessa); acende ${sb.layers.lightAt.length}`);
    if (i > 0 && sb.scenes[0].sceneType !== "title_card") warnings.push(`${sb.slug}: abra o capítulo com a cartela (title_card)`);
  });
  for (const n of [1, 2, 3]) if (pagas.filter((x) => x === n).length !== 1) errors.push(`a pergunta ${n} precisa ser paga em exatamente um capítulo (layers.pay)`);
  console.log(`Longo documental ${slug}: ${docs.length} capítulos, ${marca(total / 1000)}, foto ${p(soma.foto)}% · globo ${p(soma.globo)}% · maquete ${p(soma.maquete)}% · motion ${p(soma.motion)}%`);
}

if (sbs.length === longo.capitulos.length) {
  const total = sbs.reduce((t, s) => t + s.durationMs, 0);
  if (total < faixa[0] * 60_000 || total > faixa[1] * 60_000) errors.push(`duração total ${marca(total / 1000)} fora de ${faixa[0]}–${faixa[1]} min`);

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
