import { z } from "zod";

/**
 * Storyboard do Camada Extra. Fonte da verdade para a composição CamadaExtraShort.
 * Tempos em milissegundos, relativos ao início do vídeo.
 * O JSON Schema equivalente fica em src/schema/storyboard.schema.json (npm run schema).
 */

export const EXPRESSIONS = [
  "neutro",
  "desconfiado",
  "furioso",
  "chocado",
  "sorrindo",
  "suando_frio",
  "olhar_fixo",
  "triste",
  "pensativo",
  "gritando",
] as const;
export const Expression = z.enum(EXPRESSIONS);
export type Expression = z.infer<typeof Expression>;

export const ACTIONS = ["idle", "walk", "run", "point", "hold", "panic", "fall", "wave", "cheer"] as const;
export const Action = z.enum(ACTIONS);
export type Action = z.infer<typeof Action>;

export const PROPS = ["none", "bone", "cartola", "chapeu_coco", "quepe", "boina", "oculos", "bigode", "touca_chef", "capacete_aviador"] as const;
export const Accessory = z.enum(PROPS);

const Vec3 = z.tuple([z.number(), z.number(), z.number()]);
const Ms = z.number().int().nonnegative();
const ColorToken = z.enum(["primary", "accent", "secondary", "surface", "background"]);
const HexOrToken = z.union([ColorToken, z.string().regex(/^#[0-9a-fA-F]{6}$/)]);

export const Keyframe = <T extends z.ZodTypeAny>(value: T) => z.object({ atMs: Ms, value });

export const Character = z.object({
  id: z.string(),
  name: z.string().optional(),
  /** Arte do personagem: Stick-Bean (padrão) ou emu (mesmas expressões/ações; acessórios ignorados). */
  species: z.enum(["stickbean", "emu", "pigeon", "gila"]).default("stickbean"),
  position: Vec3.describe("posição no chão (y=0)"),
  /** Para onde o personagem anda ao longo da cena (opcional). */
  moveTo: Vec3.optional(),
  bodyColor: HexOrToken.default("primary"),
  accessories: z.array(Accessory).default([]),
  outfit: z.enum(["liso", "listras", "colete", "gravata", "macacao", "uniforme"]).default("liso"),
  outfitColor: z.string().optional().describe("cor da roupa (listras, colete, gravata, macacão, faixa)"),
  scale: z.number().positive().default(1),
  facing: z.enum(["left", "right", "camera"]).default("camera"),
  expressions: z.array(z.object({ atMs: Ms, expression: Expression })).min(1),
  actions: z.array(z.object({ atMs: Ms, action: Action })).default([{ atMs: 0, action: "idle" }]),
});
export type Character = z.infer<typeof Character>;

export const CameraKey = z.object({
  atMs: Ms,
  position: Vec3,
  lookAt: Vec3,
  fov: z.number().min(10).max(110).default(45),
  /** Como chegar NESTE keyframe a partir do anterior. */
  ease: z.enum(["linear", "inOut", "out", "whip"]).default("inOut"),
});
export type CameraKey = z.infer<typeof CameraKey>;

export const PropItem = z.discriminatedUnion("type", [
  z.object({
    type: z.literal("sign"),
    id: z.string(),
    position: Vec3,
    rotationY: z.number().default(0),
    text: z.string(),
    backText: z.string().optional().describe("texto que aparece quando a placa vira"),
    flipAtMs: Ms.optional(),
    color: HexOrToken.default("accent"),
    popInAtMs: Ms.optional(),
  }),
  z.object({
    type: z.literal("face_prop"),
    id: z.string(),
    kind: z.enum(["box", "barrel", "balloon", "airplane", "rock", "paper", "ac_unit", "pen", "brain", "stomach", "pancreas"]),
    position: Vec3,
    rotationY: z.number().default(0),
    scale: z.number().positive().default(1),
    color: HexOrToken.default("surface"),
    expressions: z.array(z.object({ atMs: Ms, expression: Expression })).default([{ atMs: 0, expression: "neutro" }]),
    /** Animação de voo/rota (posição final). */
    moveTo: Vec3.optional(),
    moveFromMs: Ms.optional(),
    moveToMs: Ms.optional(),
  }),
  z.object({
    type: z.literal("block"),
    id: z.string(),
    shape: z.enum(["box", "cylinder", "cone", "sphere"]),
    position: Vec3,
    size: Vec3,
    rotationY: z.number().default(0),
    color: HexOrToken,
  }),
]);
export type PropItem = z.infer<typeof PropItem>;

export const TRANSITIONS = ["cut", "layer_wipe", "whip", "rewind", "zoom", "flash"] as const;

export const ParticleCue = z.object({
  atMs: Ms,
  kind: z.enum(["smoke", "impact", "sparkle", "dust"]),
  position: Vec3,
  count: z.number().int().min(4).max(200).default(24),
  scale: z.number().positive().default(1),
});

export const SkyKey = z.object({ atMs: Ms, preset: z.enum(["day", "sunset", "night", "storm"]) });

const SceneBase = z.object({
  id: z.string(),
  startMs: Ms,
  endMs: Ms,
  transitionIn: z.enum(TRANSITIONS).default("cut"),
  transitionLabel: z.string().optional().describe("texto do OSD na transição rewind (ex.: ◀◀ 2003)"),
  note: z.string().optional().describe("intenção do plano / trecho do roteiro"),
});

export const ThreeScene = SceneBase.extend({
  sceneType: z.literal("three_3d"),
  setting: z.enum(["field", "road", "city_street", "hangar", "stage", "workshop", "gas_station"]),
  /** monta o cenário com modelos da biblioteca (árvores, prédios, carros, móveis). */
  dressing: z.boolean().default(true),
  /** HDRI de assets/hdri para a luz ambiente (padrão: escolhido pela atmosfera/cenário). */
  hdri: z.string().optional(),
  look: z
    .object({
      bloom: z.number().min(0).max(3).default(0.6),
      ao: z.boolean().default(true),
      saturation: z.number().min(-1).max(1).default(0.04),
      contrast: z.number().min(-1).max(1).default(0.08),
      vignette: z.number().min(0).max(1).default(0.45),
    })
    .prefault({}),
  /** modelos da biblioteca CC0 (assets/models/catalog.json) colocados nesta cena */
  models: z
    .array(
      z.object({
        id: z.string(),
        model: z.string().describe("id do catálogo, ex.: lp.taxi, furn.desk"),
        position: Vec3,
        rotationY: z.number().default(0),
        scale: z.number().positive().optional(),
        height: z.number().positive().optional().describe("altura final em metros"),
        moveTo: Vec3.optional(),
        moveFromMs: Ms.optional(),
        moveToMs: Ms.optional(),
      }),
    )
    .default([]),
  /** textos dentro do mundo (letreiros, cartazes, faixas) */
  labels: z
    .array(
      z.object({
        text: z.string(),
        position: Vec3,
        rotationY: z.number().default(0),
        rotationX: z.number().default(0).describe("-1.5708 deita o texto (sobre mesa/chão)"),
        size: z.tuple([z.number().positive(), z.number().positive()]),
        bg: z.string().default("#F4EFE6").describe('"transparent" = só as letras'),
        fg: z.string().default("#0D1117"),
        border: z.string().optional(),
        glow: z.boolean().default(false),
        font: z.enum(["heading", "mono"]).default("heading"),
      }),
    )
    .default([]),
  sky: z.array(SkyKey).min(1),
  camera: z.array(CameraKey).min(1),
  characters: z.array(Character).default([]),
  props: z.array(PropItem).default([]),
  particles: z.array(ParticleCue).default([]),
});
export type ThreeSceneSpec = z.infer<typeof ThreeScene>;

export const Credit = z.object({
  title: z.string(),
  author: z.string(),
  source: z.string().describe("Wikimedia Commons, Internet Archive..."),
  license: z.string(),
  url: z.string().url(),
  year: z.string().optional(),
});
export type Credit = z.infer<typeof Credit>;

export const KenBurns = z.object({
  /** Centro do enquadramento (0–1) e zoom. */
  from: z.object({ x: z.number().min(0).max(1), y: z.number().min(0).max(1), scale: z.number().min(1).max(6) }),
  to: z.object({ x: z.number().min(0).max(1), y: z.number().min(0).max(1), scale: z.number().min(1).max(6) }),
});

export const Highlight = z.object({
  atMs: Ms,
  /** Retângulo normalizado na imagem original: [x, y, w, h] em 0–1. */
  rect: z.tuple([z.number(), z.number(), z.number(), z.number()]),
  color: z.enum(["primary", "accent"]).default("primary"),
  style: z.enum(["marker", "box", "spotlight"]).default("box"),
  label: z.string().optional(),
});

export const ArchivalScene = SceneBase.extend({
  sceneType: z.literal("archival_broll"),
  image: z.string().describe("caminho relativo a public/, ex.: episodes/<slug>/broll/foto.jpg"),
  /** trecho de filme real (mp4 sem áudio) no lugar da foto; `image` vira o pôster/fundo e define a proporção */
  video: z
    .object({
      src: z.string(),
      fromSec: z.number().nonnegative().default(0),
      playbackRate: z.number().min(0.25).max(2).default(1),
    })
    .optional(),
  credit: Credit,
  label: z.string().describe("rótulo técnico, ex.: [ PARIS · 1906 ]"),
  kenBurns: KenBurns,
  highlights: z.array(Highlight).default([]),
  grain: z.number().min(0).max(1).default(0.35),
});

export const PipCharacter = z.object({
  corner: z.enum(["bottom-left", "top-left"]).default("bottom-left"),
  bodyColor: HexOrToken.default("primary"),
  accessories: z.array(Accessory).default([]),
  expressions: z.array(z.object({ atMs: Ms, expression: Expression })).min(1),
  actions: z.array(z.object({ atMs: Ms, action: Action })).default([{ atMs: 0, action: "point" }]),
});

export const HybridPipScene = ArchivalScene.extend({
  sceneType: z.literal("hybrid_pip"),
  pip: PipCharacter,
});

export const Scene = z.discriminatedUnion("sceneType", [ThreeScene, ArchivalScene, HybridPipScene]);
export type Scene = z.infer<typeof Scene>;
export type ArchivalSceneSpec = z.infer<typeof ArchivalScene> | z.infer<typeof HybridPipScene>;

export const SfxCue = z.object({
  id: z.string().describe("ID de assets/sfx/manifest.json"),
  atMs: Ms,
  volume: z.number().min(0).max(2).default(0.8),
  /** Palavra da legenda que motivou o SFX (rastreabilidade). */
  word: z.string().optional(),
});
export type SfxCue = z.infer<typeof SfxCue>;

/** Estruturas narrativas/visuais do canal. Mesmo estilo, montagens diferentes: ver skill camada-extra-roteiro. */
export const ESTRUTURAS = ["classica", "prova_primeiro", "transmissao", "contagem", "antes_depois", "fim_primeiro", "dialogo", "dossie"] as const;

/** Placar ao vivo (lower third de transmissão esportiva) sobreposto ao vídeo. */
export const Scoreboard = z.object({
  left: z.string(),
  right: z.string(),
  leftColor: HexOrToken.default("secondary"),
  rightColor: HexOrToken.default("accent"),
  fromMs: Ms,
  toMs: Ms.optional(),
  live: z.boolean().default(true).describe("mostra o selo ● AO VIVO"),
  keys: z
    .array(
      z.object({
        atMs: Ms,
        left: z.number().int().min(0),
        right: z.number().int().min(0),
        caption: z.string().optional().describe("ex.: 1º ROUND, FIM DE JOGO"),
        final: z.boolean().default(false),
      }),
    )
    .min(1),
});
export type ScoreboardSpec = z.infer<typeof Scoreboard>;

/** Carimbo que "bate" na tela (estrutura dossiê, documentos, vereditos). Posição normalizada no quadro. */
export const Stamp = z.object({
  atMs: Ms,
  toMs: Ms.optional().describe("some depois disso; sem toMs fica até o fim da cena em que entrou"),
  text: z.string(),
  color: z.enum(["primary", "accent", "secondary"]).default("primary"),
  x: z.number().min(0).max(1).default(0.5),
  y: z.number().min(0).max(1).default(0.35),
  rotation: z.number().min(-30).max(30).default(-8),
  size: z.number().min(40).max(160).default(84).describe("px da fonte no 1080x1920"),
});
export type StampSpec = z.infer<typeof Stamp>;

/** Motion graphics 2D por cima da cena. y é o centro vertical normalizado (0–1). */
const GraphicBase = z.object({
  startMs: Ms,
  endMs: Ms,
  y: z.number().min(0.08).max(0.66).default(0.3),
});
const GColor = z.enum(["primary", "accent", "secondary", "surface"]);
export const Graphic = z.discriminatedUnion("kind", [
  GraphicBase.extend({
    kind: z.literal("year_counter"),
    from: z.number().int(),
    to: z.number().int(),
    countMs: Ms.default(900).describe("tempo da contagem a partir de startMs"),
    label: z.string().optional(),
  }),
  GraphicBase.extend({
    kind: z.literal("title_card"),
    title: z.string(),
    subtitle: z.string().optional(),
    color: GColor.default("primary"),
  }),
  GraphicBase.extend({
    kind: z.literal("mix_bar"),
    left: z.object({ label: z.string(), color: z.string().default("#22C55E") }),
    right: z.object({ label: z.string(), color: z.string().default("#F59E0B") }),
    /** fração do lado esquerdo (0–1) ao longo do tempo */
    keys: z.array(z.object({ atMs: Ms, value: z.number().min(0).max(1) })).min(1),
    title: z.string().optional(),
  }),
  GraphicBase.extend({
    kind: z.literal("stat"),
    value: z.number(),
    decimals: z.number().int().min(0).max(2).default(0),
    prefix: z.string().default(""),
    suffix: z.string().default(""),
    label: z.string(),
    countMs: Ms.default(1000),
    color: GColor.default("accent"),
  }),
  GraphicBase.extend({
    kind: z.literal("bars"),
    title: z.string().optional(),
    max: z.number().positive().default(100),
    suffix: z.string().default("%"),
    items: z
      .array(z.object({ label: z.string(), value: z.number().min(0), color: z.string().optional(), atMs: Ms.optional() }))
      .min(1)
      .max(5),
  }),
  GraphicBase.extend({
    /** barra de volume estilo TV (OSD): "FOME ▮▮▮▮▯▯" subindo ou descendo */
    kind: z.literal("volume"),
    label: z.string(),
    /** nível 0–10 ao longo do tempo (interpolado) */
    keys: z.array(z.object({ atMs: Ms, value: z.number().min(0).max(10) })).min(1),
    color: z.string().default("#22C55E"),
  }),
  GraphicBase.extend({
    kind: z.literal("callout"),
    text: z.string(),
    /** ponto apontado (normalizado) */
    x: z.number().min(0).max(1),
    targetY: z.number().min(0).max(1),
    side: z.enum(["left", "right"]).default("right"),
  }),
]);
export type GraphicSpec = z.infer<typeof Graphic>;

export const Storyboard = z
  .object({
    slug: z.string().regex(/^[a-z0-9-]+$/),
    title: z.string(),
    format: z.enum(["vertical", "horizontal"]).default("vertical"),
    fps: z.literal(30).default(30),
    badge: z.enum(["HISTORIA", "CIENCIA", "MISTERIOS"]),
    estrutura: z.enum(ESTRUTURAS).optional().describe("estrutura do episódio; o validador avisa se repetir os últimos episódios"),
    scoreboard: Scoreboard.optional(),
    stamps: z.array(Stamp).default([]),
    graphics: z.array(Graphic).default([]),
    durationMs: Ms,
    audio: z.object({
      narration: z.string(),
      captions: z.string(),
      bgm: z.object({ id: z.enum(["bgm_quirky", "bgm_mystery"]), volume: z.number().min(0).max(1).default(0.25) }).optional(),
    }),
    /** Palavras (minúsculas, sem pontuação) destacadas nas legendas. */
    emphasis: z
      .array(z.object({ word: z.string(), color: z.enum(["primary", "accent"]).default("primary") }))
      .default([]),
    scenes: z.array(Scene).min(1),
    sfx: z.array(SfxCue).default([]),
    debugSafeZones: z.boolean().default(false),
  })
  .superRefine((sb, ctx) => {
    sb.scenes.forEach((s, i) => {
      if (s.endMs <= s.startMs) ctx.addIssue({ code: "custom", path: ["scenes", i], message: `cena ${s.id}: endMs <= startMs` });
      const prev = sb.scenes[i - 1];
      if (prev && prev.endMs !== s.startMs)
        ctx.addIssue({ code: "custom", path: ["scenes", i], message: `cena ${s.id} não começa onde ${prev.id} termina (${prev.endMs} ≠ ${s.startMs})` });
    });
    const last = sb.scenes[sb.scenes.length - 1];
    if (sb.scenes[0].startMs !== 0) ctx.addIssue({ code: "custom", path: ["scenes", 0], message: "primeira cena deve começar em 0" });
    if (last.endMs !== sb.durationMs)
      ctx.addIssue({ code: "custom", path: ["durationMs"], message: `durationMs (${sb.durationMs}) ≠ fim da última cena (${last.endMs})` });
  });

export type StoryboardInput = z.input<typeof Storyboard>;
export type StoryboardSpec = z.output<typeof Storyboard>;

export const parseStoryboard = (data: unknown): StoryboardSpec => Storyboard.parse(data);
