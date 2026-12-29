/**
 * Valida o formato documental (Short vertical ou capítulo de vídeo longo): esquema Zod + regras do estilo.
 *   npx tsx scripts/validate_documental.ts <slug> | <slug>-cNN | episodes/<slug>-cNN/storyboard.json
 * Sai com código 1 se houver ERROS; AVISOS não bloqueiam. Os limites vêm da medição do estilo de referência
 * (docs/estilo-documental.md).
 */
import { existsSync, readFileSync } from "node:fs";
import { basename, dirname, resolve } from "node:path";
import * as THREE from "three";
import geo from "../assets/globo/geo.json";
import { globeCamera, lonLat, mix3, project, span, type V3 } from "../src/lib/globo";
import { modelIds } from "../src/lib/modelCatalog";
import { conferePeca, pecasUsadas } from "./motion_tipos";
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
  if (s.sceneType === "photo" && s.video) arquivo(s.video.src, id);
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

// peças de motion graphics: nome, parâmetros, arquivos e efeitos gravados
for (const s of sb.scenes)
  if (s.sceneType === "motion")
    s.layers.forEach((c, i) => {
      errors.push(...conferePeca(c, `cena ${s.id}, camada ${i + 1}:`));
      if (c.fromMs >= s.endMs - s.startMs) errors.push(`cena ${s.id}: ${c.piece} entra (fromMs ${c.fromMs}) depois do fim da cena; fromMs conta do começo da cena`);
    });
for (const o of sb.overlays) errors.push(...conferePeca(o, `overlay em ${s1(o.startMs)}:`));
for (const x of sb.sfx) arquivo(`assets/sfx/${x.file}.mp3`, `efeito em ${s1(x.atMs)}`);

// 2) reconstrução tem de ser identificada; prova é prova
for (const s of sb.scenes) {
  if (s.sceneType === "sheet" && !s.reconstruction) errors.push(`cena ${s.id}: documento refeito precisa de "reconstruction": true (selo ILUSTRAÇÃO)`);
  if (s.sceneType === "flyover" && s.airplane && !s.reconstruction) errors.push(`cena ${s.id}: avião sobre foto real precisa de "reconstruction": true`);
  if (s.sceneType === "maquette" && s.objects.some((o) => o.type === "airplane") && !s.reconstruction) warnings.push(`cena ${s.id}: maquete com avião parece registro do fato; use "reconstruction": true`);
}

const PARECE_REAL = ["Jornal", "Trecho", "Dossie", "Cheque", "Gaveta", "Visor", "GraficoPapel", "GraficoMercado", "AmassarLixeira"];
for (const s of sb.scenes) {
  const p = s.sceneType === "motion" && !s.reconstruction ? pecasUsadas(s.layers).find((x) => PARECE_REAL.includes(x)) : undefined;
  if (p) errors.push(`cena ${s.id}: ${p} parece registro verdadeiro; ponha "reconstruction": true (selo ILUSTRAÇÃO)`);
}
// trava de hold: eventos internos de motion precisam terminar com folga (>= 350 ms) antes da saída / próxima transição
const HOLD_MIN_MS = 350;
sb.scenes.forEach((s, i) => {
  if (s.sceneType !== "motion") return;
  const prox = sb.scenes[i + 1];
  const comeFim = prox?.enter ? Math.round((prox.enter.durationMs ?? (prox.enter.type.startsWith("cobre:") ? 960 : 520)) / 2) : 0;
  const limite = s.endMs - s.startMs - comeFim;
  s.layers.forEach((c) => {
    const ini = c.fromMs ?? 0;
    if (ini > limite - HOLD_MIN_MS) warnings.push(`cena ${s.id}: ${c.piece} entra tarde (${ini} ms), sobra menos de ${HOLD_MIN_MS} ms de hold antes da saída`);
    for (const k of ["carimboMs", "marcaMs", "circulaMs", "escolheMs", "amassaMs"] as const) {
      const v = c.props?.[k];
      if (typeof v === "number" && ini + v > limite - HOLD_MIN_MS) warnings.push(`cena ${s.id}: ${c.piece}.${k} (${v} ms) sem folga de hold antes da saída`);
    }
  });
});
sb.scenes.forEach((s, i) => {
  if (!s.enter) return;
  if (!i) return void warnings.push(`cena ${s.id}: "enter" na primeira cena não faz nada`);
  const d = s.enter.durationMs ?? (s.enter.type.startsWith("cobre:") ? 960 : 520), ant = sb.scenes[i - 1];
  if (d > Math.min(s.endMs - s.startMs, ant.endMs - ant.startMs)) errors.push(`cena ${s.id}: a passagem (${d} ms) é maior que uma das cenas`);
  if (!s.enter.type.startsWith("cobre:") && [s, ant].some((x) => ["globe", "maquette", "flyover", "page"].includes(x.sceneType)) && s.enter.type !== "chicote") warnings.push(`cena ${s.id}: "${s.enter.type}" com 3D desenha a cena mais de uma vez e pesa no render; prefira "chicote" ou "cobre:*"`);
});
const especiais = sb.scenes.filter((s) => s.enter).length;
if (especiais > 3 && new Set(sb.scenes.flatMap((s) => (s.enter ? [s.enter.type] : []))).size === 1) warnings.push("todas as passagens são iguais; varie");
if (sb.captionStyle === "falado" && !sb.burnedCaptions) errors.push('"captionStyle": "falado" precisa de "burnedCaptions": true');
if (sb.captionStyle === "falado" && sb.texts.some((t) => t.position === "top")) errors.push('com "captionStyle": "falado" o alto da tela é da legenda: tire os texts em "top"');

// 3) ritmo: imagem trocando, câmera viva, cenas sem pressa
const dur = (s: DocSceneSpec) => s.endMs - s.startMs;
for (const s of sb.scenes) {
  if (dur(s) < (s.enter ? 700 : 1000)) errors.push(`cena ${s.id}: ${s1(dur(s))}, menos que a passagem entre cenas permite (mín. 1 s)`);
  else if (dur(s) > 13_000 && sb.badge !== "QUIZ") warnings.push(`cena ${s.id}: ${s1(dur(s))} na mesma imagem (máx. 13 s, e com o texto mudando)`);
  else if (dur(s) > 6500 && s.sceneType !== "motion" && !sb.texts.some((t) => t.startMs > s.startMs + 1200 && t.startMs < s.endMs - 800)) warnings.push(`cena ${s.id}: ${s1(dur(s))} sem nenhuma mudança de texto; corte a cena ou troque o texto no meio`);
  if (s.sceneType === "maquette") {
    const [a, b] = [s.camera[0], s.camera[s.camera.length - 1]];
    if (a.atMs > s.startMs || b.atMs < s.endMs) warnings.push(`cena ${s.id}: a câmera para antes do fim (chaves de ${s1(a.atMs)} a ${s1(b.atMs)}, cena de ${s1(s.startMs)} a ${s1(s.endMs)}); estique ~300 ms para cada lado`);
    if (Math.hypot(...a.position.map((v, i) => v - b.position[i])) < 0.25) warnings.push(`cena ${s.id}: câmera quase parada`);
  }
}
const tipo = { photo: "foto", portrait: "foto", flyover: "foto", page: "foto", globe: "globo", maquette: "maquete", sheet: "documento", title_card: "cartela", motion: "motion" } as const;
const tempo: Record<string, number> = {};
for (const s of sb.scenes) tempo[tipo[s.sceneType]] = (tempo[tipo[s.sceneType]] ?? 0) + dur(s);
const pct = (k: string) => Math.round(((tempo[k] ?? 0) / sb.durationMs) * 100);
// no Short a maquete carrega mais: a tela é pequena e a história é uma só (as referências têm 25% e 79%)
if (pct("maquete") > (vertical ? 80 : 60)) warnings.push(`maquetes em ${pct("maquete")}% do vídeo: o 3D está virando o vídeo; a meta é até ~${vertical ? 70 : 45}% (mais foto e globo)`);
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

// 5) Short: legenda queimada, ritmo, inventário e enquadramento da maquete em 720×1280
if (vertical) {
  const quiz = sb.badge === "QUIZ"; // pergunta e alternativas já estão escritas na tela; a legenda cobriria as opções (docs/quiz.md)
  if (!sb.burnedCaptions && !quiz) errors.push('Short sem legenda: use "burnedCaptions": true');
  if (quiz && !pecasUsadas(sb).includes("QuizTimer")) errors.push("Short de quiz sem QuizTimer");
  if (!sb.arco && !quiz) errors.push('Short sem "arco" (skill camada-extra-roteiro)');
  if (!sb.bgm && !sb.bgmParts?.length) warnings.push('Short sem trilha: ponha "bgm" ou "bgmParts"');
  const teto = quiz ? 180_000 : sb.badge === "NOTICIA" ? 90_000 : 75_000; // o Short jornalístico vai de 70 a 90 s; o quiz só tem o limite do YouTube (3 min)
  if (sb.durationMs > teto || sb.durationMs < 20_000) errors.push(`Short com ${s1(sb.durationMs)}; o limite é 20–${teto / 1000} s`);
  else if (sb.badge !== "NOTICIA" && !quiz && sb.durationMs > 60_000) warnings.push(`Short com ${s1(sb.durationMs)}; a meta é 30–50 s`);
  if (!quiz && sb.durationMs / sb.scenes.length > 4500) warnings.push(`cenas longas para Short (média ${s1(sb.durationMs / sb.scenes.length)}); a meta é ~3–3,5 s`);
  for (const s of sb.scenes) if (["title_card", "sheet", "flyover"].includes(s.sceneType)) errors.push(`cena ${s.id}: na vertical, use só photo, portrait, page, globe, maquette e motion (${s.sceneType} é do vídeo longo)`);
  if (!quiz && !sb.scenes.some((s) => s.sceneType === "photo" || s.sceneType === "portrait" || s.sceneType === "page")) (pct("motion") >= 60 ? warnings : errors).push(`Short sem nenhuma foto real: a prova é parte do estilo${pct("motion") >= 60 ? " (aceito em Short de motion graphics, se os fatos estiverem conferidos)" : ""}`);
  if (sb.layers.already || sb.layers.lightAt.length) errors.push("a pilha de camadas é do vídeo longo; no Short, tire layers");

  // o que o inventário não achou não pode virar cena sem plano B
  const pasta = resolve(ROOT, dirname(file), "broll");
  const ler = (f: string) => (existsSync(resolve(pasta, f)) ? JSON.parse(readFileSync(resolve(pasta, f), "utf8")) : null);
  const manifesto = ler("manifest.json") as Record<string, { url: string; clipSec?: number }> | null;
  const itens = Object.entries((ler("report.json")?.items ?? {}) as Record<string, { subject: string; status: string; essential: boolean; planoB?: string }>);
  for (const [id, it] of itens) if (it.status === "faltando" && it.essential) warnings.push(`"${it.subject}" (${id}) não foi encontrado: confirme que a cena seguiu o plano B (${it.planoB || "não definido"})`);
  if (!manifesto) warnings.push("sem broll/manifest.json: rode python3 scripts/fetch_broll.py <slug> --from-file antes de montar");
  for (const s of sb.scenes) {
    if (s.sceneType !== "photo" && s.sceneType !== "portrait" && s.sceneType !== "page") continue;
    const m = manifesto?.[basename(s.image)];
    if (manifesto && !m) warnings.push(`cena ${s.id}: ${basename(s.image)} não veio do inventário; procedência não conferida`);
    else if (m && m.url !== s.credit.url) errors.push(`cena ${s.id}: crédito diferente do inventário para ${basename(s.image)}`);
    if (s.sceneType === "photo" && s.video && m?.clipSec && (dur(s) / 1000 + 0.6) * s.video.playbackRate + s.video.fromSec > m.clipSec) warnings.push(`cena ${s.id}: o filme tem ${m.clipSec}s e acaba antes da cena`);
  }

  // quem está na maquete cabe no quadro e não briga com o título nem com a legenda (faixa de 850 a 940 px)
  for (const s of sb.scenes) {
    if (s.sceneType !== "maquette") continue;
    const visto = new Set<string>();
    const avisa = (chave: string, msg: string) => void (visto.has(chave) || (visto.add(chave), warnings.push(`cena ${s.id}: ${msg}`)));
    for (const f of [0.12, 0.5, 0.88]) {
      const ms = s.startMs + f * dur(s);
      const { a, b, t } = span(s.camera, ms, s.camera.length === 2 ? (x) => x : undefined);
      const cam = new THREE.PerspectiveCamera(s.fov, W / H, 0.1, 200);
      cam.position.set(...mix3(a.position, b.position, t));
      cam.lookAt(...mix3(a.target, b.target, t));
      cam.updateMatrixWorld();
      const px = (p: V3) => {
        const v = new THREE.Vector3(...p).project(cam);
        return { x: ((v.x + 1) / 2) * W, y: ((1 - v.y) / 2) * H };
      };
      const titulo = sb.texts.find((x) => x.position === "top" && ms >= x.startMs && ms < x.endMs);
      const fimTitulo = titulo ? 140 + (titulo.eyebrow ? 36 : 0) + titulo.size : 0;
      for (const o of s.objects) {
        if (ms < (o.fromMs ?? 0) || ms >= (o.untilMs ?? Infinity)) continue;
        const k = o.moves.length ? span(o.moves, ms) : null;
        const [x, y, z] = k ? mix3(k.a.position, k.b.position, k.t) : o.position;
        if (o.type === "host") {
          const [pe, topo] = [px([x, y, z]), px([x, y + 2 * o.scale, z])];
          const meia = (pe.y - topo.y) * 0.2;
          if (pe.x - meia < -8 || pe.x + meia > W + 8) avisa("host", `personagem cortado na borda ${pe.x < W / 2 ? "esquerda" : "direita"} (${s1(ms)}); traga para o centro ou afaste a câmera`);
          if (pe.y > 1060) avisa("pes", `pés do personagem atrás dos botões do app (${s1(ms)})`);
          if (titulo && topo.y < fimTitulo) avisa("titulo", `o título "${titulo.text}" cobre a cabeça do personagem (${s1(ms)})`);
        }
        if (o.type === "panel" && o.text) {
          const cy = y + (o.post ? 1.4 : o.height / 2); // a posição da placa é a base dela
          const [e, d] = [px([x - o.width / 2, cy, z]), px([x + o.width / 2, cy, z])];
          const [c1, c2] = [px([x, cy + o.height / 2, z]).y, px([x, cy - o.height / 2, z]).y];
          if (e.x < -4 || d.x > W + 4) avisa(`p${o.text}`, `placa "${o.text}" cortada na borda (${s1(ms)})`);
          if ((c1 + c2) / 2 > 845 && (c1 + c2) / 2 < 935) avisa(`l${o.text}`, `a legenda cobre a placa "${o.text}" (${s1(ms)}); suba a maquete`);
          if (titulo && c1 < fimTitulo - 6 && c2 > 140) avisa(`t${o.text}`, `o título "${titulo.text}" encosta na placa "${o.text}" (${s1(ms)})`);
        }
      }
    }
  }
}
for (const t of sb.texts) if (vertical && t.position === "top" && t.text.length * t.size * 0.58 > 640) warnings.push(`texto "${t.text}": não cabe em uma linha com ${t.size}px`);

// 6) assinatura
sb.layers.pay.forEach((p) => {
  if (p.layer > sb.layers.already + sb.layers.lightAt.length) errors.push(`camada ${p.layer} é paga sem ter sido acesa`);
});

console.log(`Documental ${sb.slug}: ${s1(sb.durationMs)}, ${sb.scenes.length} cenas (média ${s1(sb.durationMs / sb.scenes.length)}), foto ${pct("foto")}% · globo ${pct("globo")}% · maquete ${pct("maquete")}% · motion ${pct("motion")}%, ${sb.texts.length} textos`);
for (const w of warnings) console.log(`⚠ ${w}`);
for (const e of errors) console.log(`✗ ${e}`);
console.log(errors.length ? `\n✗ ${errors.length} erro(s)` : `\n✔ válido (${warnings.length} aviso(s))`);
process.exit(errors.length ? 1 : 0);
