/**
 * Valida um storyboard no ESTILO ANTIGO dos Shorts (cenas 3D) ou capítulo "capitulo": schema Zod + regras editoriais.
 * Storyboard "documental" (o padrão atual) é repassado a validate_documental.ts. Short novo no estilo antigo dá erro:
 * só passam os de scripts/shorts_estilo_antigo.json ou com --estilo-antigo (pedido explícito do dono do canal).
 *   npx tsx scripts/validate_storyboard.ts episodes/<slug>/storyboard.json [--pilot]
 * --pilot: não cobra a duração (pilotos/testes). Vídeos curtos de verdade usam "formato": "curto" (20–45s).
 * Sai com código 1 se houver ERROS; AVISOS não bloqueiam.
 */
import { spawnSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { ARCOS, ESTRUTURA_LEGADA, Storyboard, type StoryboardSpec } from "../src/schema/storyboard.types";
import { PerspectiveCamera, Vector3 } from "three";
import { cameraAt } from "../src/components/world/CameraRig";
import { resolveLayout } from "../src/layout/occupancy";
import { assignBiomes } from "../src/components/world/biomes";
import { floorHeightAt } from "../src/components/world/floor";

const ROOT = resolve(import.meta.dirname, "..");
const file = process.argv[2];
const pilot = process.argv.includes("--pilot");
if (!file) {
  console.error("uso: npx tsx scripts/validate_storyboard.ts episodes/<slug>/storyboard.json [--pilot]");
  process.exit(2);
}

const errors: string[] = [];
const warnings: string[] = [];
const raw = JSON.parse(readFileSync(resolve(ROOT, file), "utf8"));
if (raw.formato === "documental") process.exit(spawnSync("npx", ["tsx", "scripts/validate_documental.ts", file], { cwd: ROOT, stdio: "inherit" }).status ?? 1);
const liberados: string[] = JSON.parse(readFileSync(resolve(ROOT, "scripts/shorts_estilo_antigo.json"), "utf8"));
if ((raw.format ?? "vertical") === "vertical" && file.endsWith("storyboard.json") && !file.endsWith("capa-storyboard.json") && !liberados.includes(raw.slug) && !process.argv.includes("--estilo-antigo")) {
  console.error('✗ Short no estilo antigo (cenas 3D). O padrão do canal é o documental vertical: "formato": "documental", "format": "vertical" (skill camada-extra-diretor; referência em episodes/ano-novo-origem/build_shorts.py).');
  process.exit(1);
}
const parsed = Storyboard.safeParse(raw);
if (!parsed.success) {
  for (const i of parsed.error.issues) console.error(`✗ schema ${i.path.join(".")}: ${i.message}`);
  process.exit(1);
}
const sb: StoryboardSpec = parsed.data;
const pub = (p: string) => resolve(ROOT, p);
const fmt = (ms: number) => `${(ms / 1000).toFixed(2)}s`;

// 1) Arquivos
for (const p of [sb.audio.narration, sb.audio.captions]) if (!existsSync(pub(p))) errors.push(`arquivo não existe: ${p}`);
for (const s of sb.scenes) {
  if (s.sceneType !== "three_3d") {
    if (!existsSync(pub(s.image))) errors.push(`imagem não existe: ${s.image} (cena ${s.id})`);
    if (s.video && !s.video.src.startsWith("http") && !existsSync(pub(s.video.src))) errors.push(`filme não existe: ${s.video.src} (cena ${s.id})`);
    if (s.hostOverlay) {
      const ov = s.hostOverlay;
      const sprite =
        ov.display === "expression"
          ? `assets/characters/sprites/${ov.hostVariant}/expr_${ov.expression ?? "curioso"}.png`
          : `assets/characters/sprites/${ov.hostVariant}/${ov.movement}.png`;
      if (!existsSync(pub(sprite))) errors.push(`sprite do host não existe: ${sprite} (cena ${s.id}; rode python3 scripts/slice_character_sheets.py)`);
    }
  } else {
    for (const c of s.characters) {
      if (c.species === "host" || c.hostVariant !== undefined) {
        const hv = c.hostVariant ?? sb.hostVariant;
        const mov = c.movements?.[0]?.movement ?? "parado";
        const sprite = c.closeUpExpression
          ? `assets/characters/sprites/${hv}/expr_neutro.png`
          : `assets/characters/sprites/${hv}/${mov}.png`;
        if (!existsSync(pub(sprite))) errors.push(`sprite do host não existe: ${sprite} (cena ${s.id})`);
      }
    }
  }
}

// 1b) Inventário de imagens reais (scripts/fetch_broll.py → broll/report.json), feito ANTES da montagem.
//     O que não foi encontrado não pode aparecer como substituto genérico (totem, bloco, silhueta, placa com o nome).
{
  const epDir = resolve(ROOT, file, "..");
  const reportPath = resolve(epDir, "broll/report.json");
  const manifestPath = resolve(epDir, "broll/manifest.json");
  type Item = {
    subject: string; kind: string; essential: boolean; status: "ok" | "parcial" | "faltando"; files: string[]; confidence: string[]; planoB?: string;
    verificado?: boolean; fontesSemResposta?: string[];
  };
  const report: { items: Record<string, Item> } | null = existsSync(reportPath) ? JSON.parse(readFileSync(reportPath, "utf8")) : null;
  const manifest: Record<string, { url: string }> = existsSync(manifestPath) ? JSON.parse(readFileSync(manifestPath, "utf8")) : {};
  const fileName = (p: string) => p.split("/").pop()!;
  const archival = sb.scenes.filter((s) => s.sceneType !== "three_3d");
  if (archival.length && !report)
    warnings.push(`sem inventário de imagens: rode python3 scripts/fetch_broll.py <slug> --from-file ANTES de montar as cenas (gera broll/report.json)`);
  for (const s of sb.scenes) {
    if (s.sceneType === "three_3d" || !report) continue;
    const m = manifest[fileName(s.image)];
    if (!m) warnings.push(`${s.id}: imagem ${fileName(s.image)} não veio do inventário (broll/manifest.json) — procedência/crédito não conferidos`);
    else if (m.url !== s.credit.url) warnings.push(`${s.id}: crédito diferente do manifest para ${fileName(s.image)} — copie do manifest sem alterar`);
    const low = Object.values(report.items).find((it) => it.files.some((f, i) => fileName(f) === fileName(s.image) && it.confidence[i] !== "alta"));
    if (low) warnings.push(`${s.id}: ${fileName(s.image)} tem confiança média de ser "${low.subject}" — abra a imagem e confirme antes de usar`);
  }

  if (report && existsSync(pub(sb.audio.captions))) {
    const caps = JSON.parse(readFileSync(pub(sb.audio.captions), "utf8")) as { text: string; startMs: number; endMs: number }[];
    const n = (w: string) => w.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, "");
    const STOPW = new Set(["de", "da", "do", "das", "dos", "the", "of", "la", "le", "von", "van"]);
    const STANDIN = /totem|placeholder|silhueta|silhouette|retrato|foto|photo|pessoa|person|figura|generic|manequim|dummy|vulto/i;
    for (const [id, it] of Object.entries(report.items)) {
      if (it.status !== "faltando") continue;
      if (it.verificado === false && it.essential)
        warnings.push(`"${it.subject}" (${id}) faltando sem verificação completa (${(it.fontesSemResposta ?? []).join(", ")} não responderam): tente de novo com fetch_broll.py --only ${id}; se continuar faltando, siga o plano B`);
      const toks = it.subject.split(/[\s-]+/).map(n).filter((t) => t.length > 2 && !STOPW.has(t));
      const key = it.kind === "pessoa" ? toks.slice(-1) : toks; // pessoa: o sobrenome basta
      const hits = caps.filter((c) => key.some((t) => n(c.text) === t || n(c.text).startsWith(t)));
      const what = `"${it.subject}" (${id}, sem imagem real)`;
      if (!hits.length) {
        if (it.essential) warnings.push(`${what}: item essencial faltando — confirme que a cena foi redirigida (plano B: ${it.planoB || "não definido"})`);
        continue;
      }
      const named = (txt: string) => key.some((t) => n(txt).includes(t));
      const flagged = new Set<string>();
      for (const h of hits) {
        for (const sc of sb.scenes) {
          if (sc.sceneType !== "three_3d" || h.endMs < sc.startMs || h.startMs > sc.endMs || flagged.has(sc.id)) continue;
          const standIns = sc.props.filter(
            (p) =>
              STANDIN.test(p.id) ||
              named(p.id) ||
              (p.type === "sign" && named(p.text)) ||
              (p.type === "block" && p.size[1] >= 1.2 && Math.max(p.size[0], p.size[2]) <= 0.9),
          );
          const signs = sc.labels.filter((l) => named(l.text));
          if (!standIns.length && !signs.length) continue;
          flagged.add(sc.id);
          errors.push(
            `${sc.id} @ ${fmt(h.startMs)}: a narração cita ${what} e a cena mostra um substituto genérico (${[...standIns.map((p) => p.id), ...signs.map((l) => `rótulo "${l.text}"`)].join(", ")}). ` +
              `Redirija a cena para não precisar da imagem (plano B: ${it.planoB || "defina no broll_queries.json"})`,
          );
        }
      }
    }
  }
}

// Totem: bloco alto e fino isolado quase sempre é "alguém/algo" que não tinha imagem
for (const sc of sb.scenes) {
  if (sc.sceneType !== "three_3d") continue;
  for (const p of sc.props)
    if (p.type === "block" && p.size[1] >= 1.2 && Math.max(p.size[0], p.size[2]) <= 0.9)
      warnings.push(`${sc.id}: bloco "${p.id}" alto e fino parece um totem/substituto — se representa pessoa ou objeto sem imagem, redirija a cena (nada genérico)`);
}

// 2) Duração
const [minD, maxD] = sb.formato === "curto" ? [20000, 45000] : sb.formato === "capitulo" ? [30000, 180000] : [65000, 80000];
if (sb.formato === "capitulo" && sb.format !== "horizontal") errors.push('formato "capitulo" (vídeo longo) pede "format": "horizontal"');
if (!pilot && (sb.durationMs < minD || sb.durationMs > maxD))
  errors.push(
    `duração ${fmt(sb.durationMs)} fora de ${minD / 1000}–${maxD / 1000}s (formato ${sb.formato})` +
      (sb.formato === "padrao" && sb.durationMs <= 45000 ? ' — vídeo curto? use "formato": "curto"' : ""),
  );

// 3) Ritmo: mudanças de composição (cortes + keyframes de câmera)
const changes: number[] = [];
for (const s of sb.scenes) {
  changes.push(s.startMs);
  if (s.sceneType === "three_3d") {
    // cada keyframe de câmera depois do primeiro = novo enquadramento
    for (const k of s.camera.slice(1)) changes.push(k.atMs);
  } else {
    // no B-roll, cada destaque muda o foco do olhar
    for (const h of s.highlights) changes.push(h.atMs);
  }
}
for (const st of sb.stamps) changes.push(st.atMs); // carimbo batendo muda o quadro
for (const g of sb.graphics) changes.push(g.startMs); // motion graphic entrando muda o quadro
changes.push(sb.durationMs);
// motion graphics: dentro do vídeo, sem dois ao mesmo tempo na mesma faixa vertical
for (const g of sb.graphics) {
  if (g.endMs <= g.startMs || g.endMs > sb.durationMs) errors.push(`graphic ${g.kind} @ ${fmt(g.startMs)} com tempos inválidos`);
  if (g.kind === "pattern_grid" && g.highlightCount > g.total) errors.push(`pattern_grid @ ${fmt(g.startMs)}: highlightCount > total`);
}
// rewind pede rótulo (o ano para onde volta)
// ── Enquadramento dos personagens 3D: pés dentro do piso (palco), pés/cabeça fora do quadro ou atrás da UI do Shorts.
{
  const W = sb.format === "vertical" ? 1080 : 1920;
  const H = sb.format === "vertical" ? 1920 : 1080;
  // UI do Shorts/Reels cobre ~18% de baixo (nome do canal, descrição); legenda fica em ~70%.
  const bottomUi = sb.format === "vertical" ? 1 - 340 / 1920 : 1 - 140 / 1080;
  const cam = new PerspectiveCamera(45, W / H, 0.1, 400);
  const seen = new Set<string>();
  for (const sc of sb.scenes) {
    if (sc.sceneType !== "three_3d") continue;
    for (const c of sc.characters) {
      const host = c.species === "host" || c.hostVariant !== undefined;
      if (c.closeUpExpression) continue;
      const floor = floorHeightAt(sc.setting, c.position[0], c.position[2]);
      if (c.position[1] < floor - 0.02 && !seen.has(`${sc.id}:${c.id}:piso`)) {
        seen.add(`${sc.id}:${c.id}:piso`);
        warnings.push(`${sc.id}: "${c.id}" em y=${c.position[1]} abaixo do piso do cenário ${sc.setting} (${floor} m) — o motor sobe para o piso, ajuste o y e a câmera`);
      }
      const h = (host ? 2.15 * (1 - 24 / 640) : 1.7) * c.scale;
      for (const f of [0.15, 0.5, 0.85]) {
        const ms = Math.round(sc.startMs + (sc.endMs - sc.startMs) * f);
        const st = cameraAt(sc.camera, ms);
        cam.fov = st.fov;
        cam.position.set(...st.position);
        cam.lookAt(new Vector3(...st.lookAt));
        cam.updateProjectionMatrix();
        cam.updateMatrixWorld();
        const k = c.moveTo ? Math.min(1, Math.max(0, (ms - sc.startMs) / Math.max(1, sc.endMs - sc.startMs))) : 0;
        const p = c.moveTo ? c.position.map((v, i) => v + (c.moveTo![i] - v) * k) : [...c.position];
        p[1] = Math.max(p[1], floorHeightAt(sc.setting, p[0], p[2]));
        const feet = new Vector3(p[0], p[1], p[2]).project(cam);
        const head = new Vector3(p[0], p[1] + h, p[2]).project(cam);
        if (feet.z > 1 || head.z > 1 || Math.abs(feet.x) > 1) continue; // atrás da câmera ou fora de quadro de propósito
        const fy = (1 - feet.y) / 2;
        const hy = (1 - head.y) / 2;
        const key = `${sc.id}:${c.id}`;
        if (seen.has(key)) continue;
        if (fy > 1.0 && hy < 0.95) {
          seen.add(key);
          warnings.push(`${sc.id} @ ${fmt(ms)}: "${c.id}" com o corpo cortado na borda de baixo do quadro (pés em ${(fy * 100).toFixed(0)}% da altura) — suba o lookAt/câmera ou afaste`);
        } else if (fy > bottomUi && fy <= 1.0) {
          seen.add(key);
          warnings.push(`${sc.id} @ ${fmt(ms)}: pés de "${c.id}" atrás da UI do Shorts (${(fy * 100).toFixed(0)}% da altura; manter ≤ ${(bottomUi * 100).toFixed(0)}%)`);
        } else if (hy < 0.0 && fy > 0.0) {
          seen.add(key);
          warnings.push(`${sc.id} @ ${fmt(ms)}: cabeça de "${c.id}" cortada no topo do quadro`);
        }
      }
    }
  }
}

// ── Sobreposições: o motor (resolveLayout) move gráficos/carimbos/legenda para fora do personagem;
// aqui lista o que foi movido e o que ficou sem solução.
{
  // ambiente (bioma) de cada cena aberta: escolhido no storyboard ou deduzido do assunto
  let caps: { text: string; startMs: number; endMs: number }[] = [];
  try {
    caps = JSON.parse(readFileSync(resolve(ROOT, sb.audio.captions), "utf8"));
  } catch {
    caps = [];
  }
  for (const b of assignBiomes(sb, caps).report)
    console.log(`🌍 ${b.sceneId}: ${b.biome}${b.auto ? ` (automático — ${b.reason})` : ""}`);
  const lay = resolveLayout(sb);
  for (const m of lay.moves) console.log(`↪ layout: ${m}`);
  for (const c of lay.conflicts) warnings.push(`sobreposição: ${c}`);
}
for (const s of sb.scenes) if (s.transitionIn === "rewind" && !s.transitionLabel) warnings.push(`rewind em ${s.id} sem transitionLabel (ex.: "1994")`);
for (const st of sb.stamps)
  if (st.x < 0.2 || st.x > 0.75 || st.y < 0.12 || st.y > 0.62)
    warnings.push(`carimbo "${st.text}" @ ${fmt(st.atMs)} perto da borda/legenda (x 0.2–0.75, y 0.12–0.62)`);
const uniq = [...new Set(changes)].sort((a, b) => a - b);
const gaps = uniq.slice(1).map((t, i) => [uniq[i], t - uniq[i]] as const);
// capítulo de vídeo longo: ritmo de minutos (nova composição a cada 3–6 s, nada parado por mais de 8 s)
const paradoMax = sb.formato === "capitulo" ? 8000 : 4000;
for (const [at, g] of gaps)
  if (g > paradoMax)
    warnings.push(`composição parada por ${fmt(g)} a partir de ${fmt(at)} (guia: nova composição a cada ${sb.formato === "capitulo" ? "3–6s" : "1,5–3,5s"})`);
const median = [...gaps.map((g) => g[1])].sort((a, b) => a - b)[Math.floor(gaps.length / 2)] ?? 0;

// 4) B-roll: proporção e créditos
const brollMs = sb.scenes.filter((s) => s.sceneType !== "three_3d").reduce((a, s) => a + (s.endMs - s.startMs), 0);
const brollPct = (brollMs / sb.durationMs) * 100;
// no longo a meta de B-roll é do vídeo inteiro (validate_longo.ts); um capítulo pode ser quase todo 3D ou quase todo foto
if (!pilot && sb.formato !== "capitulo" && (brollPct < 30 || brollPct > 40)) warnings.push(`B-roll ocupa ${brollPct.toFixed(0)}% (alvo 30–40%)`);
for (const s of sb.scenes) {
  if (s.sceneType === "three_3d") continue;
  const d = s.endMs - s.startMs;
  if (d < 1500 || d > 3500) warnings.push(`B-roll ${s.id} dura ${fmt(d)} (alvo 1,5–3,5s por foto)`);
  if (/teste|desconhecido|pendente/i.test(s.credit.license + s.credit.author)) warnings.push(`crédito incompleto em ${s.id}`);
}

// 5) SFX
const sfxManifest = JSON.parse(readFileSync(pub("assets/sfx/manifest.json"), "utf8")).items as Record<string, { status: string }>;
const STRONG = new Set(["crash_car", "cannon_boom", "sub_bass_drop", "vine_boom_soft", "wood_splinter", "metal_clang", "record_scratch"]);
for (const c of sb.sfx) {
  if (!sfxManifest[c.id]) errors.push(`SFX desconhecido: ${c.id} @ ${fmt(c.atMs)}`);
  else if (sfxManifest[c.id].status !== "real") warnings.push(`SFX ${c.id} é placeholder`);
  if (c.atMs > sb.durationMs) errors.push(`SFX ${c.id} depois do fim (${fmt(c.atMs)})`);
}
const strong = sb.sfx.filter((c) => STRONG.has(c.id)).sort((a, b) => a.atMs - b.atMs);
strong.forEach((c, i) => {
  if (i && c.atMs - strong[i - 1].atMs < 500) warnings.push(`dois SFX fortes em <0,5s: ${strong[i - 1].id} e ${c.id} @ ${fmt(c.atMs)}`);
});

// 6) Legendas vs storyboard
if (existsSync(pub(sb.audio.captions))) {
  const caps = JSON.parse(readFileSync(pub(sb.audio.captions), "utf8")) as { text: string; startMs: number; endMs: number }[];
  const last = caps[caps.length - 1];
  if (last && last.endMs > sb.durationMs) errors.push(`narração termina em ${fmt(last.endMs)}, depois do fim do vídeo (${fmt(sb.durationMs)})`);
  const norm = (w: string) => w.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9-]/g, "");
  const words = new Set(caps.flatMap((c) => c.text.trim().split(/\s+/).map(norm)));
  for (const e of sb.emphasis) if (!words.has(norm(e.word))) warnings.push(`palavra de destaque "${e.word}" não aparece na narração`);
  for (const c of sb.sfx) {
    if (c.word && !caps.some((k) => Math.abs(k.startMs - c.atMs) < 250 && norm(k.text).includes(norm(c.word!)))) {
      warnings.push(`SFX ${c.id} @ ${fmt(c.atMs)} não está a <250ms da palavra "${c.word}"`);
    }
  }
}

// 6) Variedade: mesmo estilo, montagens diferentes. Compara com os 3 episódios mais recentes.
// Arco (ordem da história) + moldura (fantasia opcional). A moldura nunca é cobrada por variedade:
// ela só entra quando o assunto tem aquilo de verdade.
const arcoDe = (b: StoryboardSpec) => b.arco ?? (b.estrutura ? ESTRUTURA_LEGADA[b.estrutura].arco : undefined);
const molduraDe = (b: StoryboardSpec) => (b.arco || !b.estrutura ? b.moldura : ESTRUTURA_LEGADA[b.estrutura].moldura);
const TYPE = { three_3d: "3D", archival_broll: "FOTO", hybrid_pip: "PIP" } as const;
const sceneSig = (s: StoryboardSpec["scenes"][number]) => {
  if (s.sceneType !== "three_3d") return TYPE[s.sceneType];
  const sign = s.props.some((p) => p.type === "sign") ? "placa" : "";
  const parts = [...new Set(s.particles.map((x) => x.kind))].sort();
  return ["3D", s.sky[s.sky.length - 1].preset, sign, ...parts].filter(Boolean).join("+");
};
const fingerprint = (b: StoryboardSpec) => {
  // runs consecutivos do mesmo tipo contam uma vez: "3D 3D PIP 3D 3D" → "3D PIP 3D"
  const types = b.scenes.map((s) => TYPE[s.sceneType]).filter((x, i, a) => x !== a[i - 1]);
  const firstReal = b.scenes.find((s) => s.sceneType !== "three_3d");
  return {
    arco: arcoDe(b),
    sequencia: types.join(" "),
    abertura: sceneSig(b.scenes[0]).split("+").slice(0, 1).join("") + (b.scenes[0].sceneType === "three_3d" && b.scenes[0].props.some((p) => p.type === "sign") ? "+placa" : ""),
    final: sceneSig(b.scenes[b.scenes.length - 1]),
    primeiraFoto: firstReal ? Math.floor((firstReal.startMs / b.durationMs) * 4) : -1,
    placaQueVira: b.scenes.some((s) => s.sceneType === "three_3d" && s.props.some((p) => p.type === "sign" && p.flipAtMs !== undefined)),
  };
};
const capitulo = sb.formato === "capitulo"; // vídeo longo: arco e variedade são do vídeo inteiro (validate_longo.ts)
if (!capitulo && !arcoDe(sb)) warnings.push(`defina "arco" (${ARCOS.join(", ")}); "moldura" é opcional`);
if (!sb.arco && sb.estrutura) warnings.push(`"estrutura" é legado: use arco "${ESTRUTURA_LEGADA[sb.estrutura].arco}" + moldura "${ESTRUTURA_LEGADA[sb.estrutura].moldura}"`);
const moldura = molduraDe(sb);
if (sb.arco && moldura !== "nenhuma" && !sb.molduraMotivo?.trim())
  warnings.push(`moldura "${moldura}" sem "molduraMotivo": diga qual fato do assunto justifica a moldura, ou use "nenhuma"`);
if (sb.scoreboard && moldura !== "transmissao")
  warnings.push(`"scoreboard" (placar) sem moldura "transmissao": placar só quando o assunto é uma disputa de verdade`);
const mine = fingerprint(sb);
const epDir = resolve(ROOT, "episodes");
const others = readdirSync(epDir)
  .filter((d) => d !== sb.slug && d !== "smoke-test" && d !== "shape-kit-demo" && existsSync(resolve(epDir, d, "storyboard.json")))
  // capítulos de vídeo longo não contam na variedade dos Shorts (nem o contrário)
  .filter((d) => (JSON.parse(readFileSync(resolve(epDir, d, "storyboard.json"), "utf8")).formato === "capitulo") === capitulo)
  .map((d) => ({ d, f: resolve(epDir, d, "storyboard.json") }))
  .sort((a, b) => statSync(b.f).mtimeMs - statSync(a.f).mtimeMs)
  .slice(0, 3);
for (const { d, f } of capitulo ? [] : others) {
  const o = Storyboard.safeParse(JSON.parse(readFileSync(f, "utf8")));
  if (!o.success) continue;
  const fp = fingerprint(o.data);
  const same: string[] = [];
  if (mine.arco && mine.arco === fp.arco) same.push(`arco "${fp.arco}"`);
  if (mine.sequencia === fp.sequencia) same.push(`sequência de cenas (${fp.sequencia})`);
  if (mine.abertura === fp.abertura) same.push(`abertura (${fp.abertura})`);
  if (mine.final === fp.final) same.push(`final (${fp.final})`);
  if (mine.primeiraFoto === fp.primeiraFoto) same.push("primeira foto real no mesmo quarto do vídeo");
  if (mine.placaQueVira && fp.placaQueVira) same.push("gag de placa que vira");
  if (same.length >= 3) warnings.push(`montagem parecida demais com "${d}": ${same.join(", ")}. Mude a montagem (ver skill camada-extra-roteiro → Arco e moldura)`);
}
{
  const recentes = others.map(({ f }) => Storyboard.safeParse(JSON.parse(readFileSync(f, "utf8")))).filter((o) => o.success).map((o) => arcoDe(o.data!));
  const a = arcoDe(sb);
  if (!capitulo && a && recentes.length >= 3 && recentes.every((x) => x === a)) warnings.push(`arco "${a}" nos 3 últimos episódios e neste: troque o arco (a moldura não conta)`);
}

console.log(`Storyboard ${sb.slug}: ${sb.scenes.length} cenas, ${fmt(sb.durationMs)}, B-roll ${brollPct.toFixed(0)}%, ${sb.sfx.length} SFX, mediana entre composições ${fmt(median)}`);
for (const w of warnings) console.log(`⚠ ${w}`);
for (const e of errors) console.log(`✗ ${e}`);
console.log(errors.length ? `\n✗ ${errors.length} erro(s)` : `\n✔ válido (${warnings.length} aviso(s))`);
process.exit(errors.length ? 1 : 0);
