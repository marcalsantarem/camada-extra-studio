import { z } from "zod";
import { BIOMES } from "../components/world/biomes";

/**
 * Storyboard do Camada Extra. Fonte da verdade para a composição CamadaExtraShort.
 * Tempos em milissegundos, relativos ao início do vídeo.
 * O JSON Schema equivalente fica em src/schema/storyboard.schema.json (npm run schema).
 */

export const HOST_VARIANTS = [
  "padrao",
  "explorador",
  "cientista",
  "pirata",
  "jornalista",
  "aviador",
  "astronauta",
  "soldado_romano",
  "soldado_guerra",
  "tanque_guerra",
  "detetive",
] as const;
export const HostVariant = z.enum(HOST_VARIANTS);
export type HostVariant = z.infer<typeof HostVariant>;

export const HOST_EXPRESSIONS = [
  "neutro",
  "curioso",
  "chocado",
  "furioso",
  "desconfiado",
  "suando_frio",
] as const;
export const HostExpression = z.enum(HOST_EXPRESSIONS);
export type HostExpression = z.infer<typeof HostExpression>;

export const HOST_MOVEMENTS = [
  "parado",
  "andando",
  "correndo",
  "pulando",
  "apontando",
  "segurando",
  "em_panico",
  "caindo",
] as const;
export const HostMovement = z.enum(HOST_MOVEMENTS);
export type HostMovement = z.infer<typeof HostMovement>;

export const EXPRESSIONS = [
  "neutro",
  "curioso",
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
  /** Arte do personagem: "host" = explicador oficial do canal (sprites PNG); "stickbean" = figurante/NPC genérico; ou animais. */
  species: z.enum(["stickbean", "host", "emu", "pigeon", "gila"]).default("stickbean"),
  /** Figurino do explicador oficial (quando definido, renderiza os sprites oficiais do canal). */
  hostVariant: HostVariant.optional(),
  /** Poses/movimentos oficiais do explicador (parado, andando, correndo, pulando, apontando, segurando, em_panico, caindo). */
  movements: z.array(z.object({ atMs: Ms, movement: HostMovement })).optional(),
  /** Quando true em species="host", mostra o close da cabeça de expressão (expr_<expression>.png). */
  closeUpExpression: z.boolean().default(false),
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

/* ───────────── Kit de formas (props "shape" e "landmark") ─────────────
 * Peças paramétricas que o storyboard combina para montar qualquer objeto (torres, monumentos,
 * veículos, máquinas) no mesmo estilo toon. Medidas em metros; offset/rotation relativos ao objeto
 * (rotation em radianos, ordem XYZ). Ver docs/shape-kit.md. */
const V2 = z.tuple([z.number(), z.number()]);
const PartBase = z.object({
  offset: Vec3.default([0, 0, 0]),
  rotation: Vec3.default([0, 0, 0]),
  color: HexOrToken.optional().describe("sem cor usa a cor do objeto"),
});
const PRIMITIVE_PARTS = [
  PartBase.extend({ kind: z.literal("box"), size: Vec3 }),
  PartBase.extend({
    kind: z.literal("cylinder"),
    radiusTop: z.number().nonnegative(),
    radiusBottom: z.number().nonnegative(),
    height: z.number().positive(),
    sides: z.number().int().min(3).max(64).default(24),
  }),
  PartBase.extend({ kind: z.literal("sphere"), radius: z.number().positive(), scaleY: z.number().positive().default(1) }),
  PartBase.extend({
    kind: z.literal("lathe").describe("perfil girado: [raio, altura] de baixo pra cima; sides 4 = seção quadrada"),
    profile: z.array(V2).min(2),
    sides: z.number().int().min(3).max(64).default(24),
  }),
  PartBase.extend({
    kind: z.literal("extrude").describe("silhueta 2D (x, y) com espessura no eixo z, centrada em z"),
    outline: z.array(V2).min(3),
    holes: z.array(z.array(V2).min(3)).default([]),
    depth: z.number().positive(),
    bevel: z.number().nonnegative().default(0.02),
  }),
  PartBase.extend({
    kind: z.literal("lattice").describe("treliça em tronco de pirâmide (torres, pernas, guindastes, antenas)"),
    bottom: V2.describe("[largura, profundidade] na base"),
    top: V2,
    height: z.number().positive(),
    levels: z.number().int().min(1).max(40).default(6),
    bar: z.number().positive().default(0.04).describe("espessura das barras"),
    curve: z.number().min(0).max(4).default(0).describe("0 = pernas retas; >0 = pernas côncavas (Torre Eiffel)"),
    braces: z.enum(["x", "z", "none"]).default("x"),
  }),
  PartBase.extend({
    kind: z.literal("tube").describe("curva suave por pontos (cabos, canos, trilhos, órgãos)"),
    points: z.array(Vec3).min(2),
    radius: z.number().positive(),
    closed: z.boolean().default(false),
  }),
] as const;
export const PrimitivePart = z.discriminatedUnion("kind", [...PRIMITIVE_PARTS]);
const ArrayPart = PartBase.extend({
  kind: z.literal("array").describe("repete uma peça em linha (step) ou em círculo (radial = raio)"),
  of: PrimitivePart,
  count: z.number().int().min(2).max(64),
  step: Vec3.optional(),
  radial: z.number().nonnegative().optional(),
});
export const ShapePart = z.discriminatedUnion("kind", [...PRIMITIVE_PARTS, ArrayPart]);
export type ShapePart = z.infer<typeof ShapePart>;
export type PrimitivePart = z.infer<typeof PrimitivePart>;
export const LANDMARKS = [
  "torre_eiffel", "piramide", "cristo_redentor", "big_ben", "farol", "foguete", "navio_vapor", "ponte_suspensa", "predio", "moinho",
] as const;
const ShapeMotion = {
  rotationY: z.number().default(0),
  scale: z.number().positive().default(1),
  popInAtMs: Ms.optional().describe("surge com pop (escala com overshoot)"),
  moveTo: Vec3.optional(),
  moveFromMs: Ms.optional(),
  moveToMs: Ms.optional(),
  spin: z.number().default(0).describe("rotação contínua em Y (voltas por segundo)"),
};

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
    type: z.literal("shape").describe("objeto montado com o kit de formas"),
    id: z.string(),
    position: Vec3,
    color: HexOrToken.default("surface"),
    parts: z.array(ShapePart).min(1).max(80),
    ...ShapeMotion,
  }),
  z.object({
    type: z.literal("landmark").describe("monumento/objeto pronto da biblioteca (feito com o kit)"),
    id: z.string(),
    kind: z.enum(LANDMARKS),
    position: Vec3,
    color: HexOrToken.optional().describe("troca a cor principal"),
    addParts: z.array(ShapePart).max(40).default([]).describe("peças extras (ex.: antena no topo)"),
    ...ShapeMotion,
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
  /**
   * Ambiente do catálogo (src/components/world/biomes.ts, ~56 opções): natureza (deserto, ártico, selva,
   * fundo do mar...), histórico (egito, ruínas, medieval), guerra, cidades, espaço, interiores (casa, cozinha,
   * restaurante, escritório, hospital...) e veículos (carro, avião, trem, nave). Omitido em field/road = o motor
   * escolhe pelo assunto (nota, fala, cenas vizinhas, narração inteira e marcos 3D). Em outros cenários só vale se pedido.
   */
  biome: z.enum(BIOMES).optional(),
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
  /** site principal exibido na linha "Fonte:" embaixo da foto (padrão: derivado de `url`) */
  site: z.string().optional(),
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
  style: z.enum(["marker", "box", "spotlight", "lens", "circle"]).default("box"),
  label: z.string().optional(),
});

export const HostOverlay = z.object({
  corner: z.enum(["bottom-left", "top-left"]).default("bottom-left"),
  hostVariant: HostVariant.default("padrao"),
  expression: HostExpression.optional(),
  movement: HostMovement.default("apontando"),
  /** Keyframes opcionais de expressão durante o B-roll. */
  expressions: z.array(z.object({ atMs: Ms, expression: HostExpression })).optional(),
  /** Keyframes opcionais de movimento durante o B-roll. */
  movements: z.array(z.object({ atMs: Ms, movement: HostMovement })).optional(),
  /** "sprite" = corpo inteiro no movimento escolhido; "expression" = close da cabeça de expressão. */
  display: z.enum(["sprite", "expression"]).default("sprite"),
  scale: z.number().min(0.5).max(1.8).default(1),
});
export type HostOverlaySpec = z.infer<typeof HostOverlay>;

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
  /** Explicador oficial do canal comentando/apontando no canto seguro do B-roll. */
  hostOverlay: HostOverlay.optional(),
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

/** LEGADO: lista antiga que misturava ordem, formato e fantasia. Use `arco` + `moldura`. */
export const ESTRUTURAS = ["classica", "prova_primeiro", "transmissao", "contagem", "antes_depois", "fim_primeiro", "dialogo", "dossie"] as const;

/** Arco: a ORDEM em que a história é contada (obrigatório; ver skill camada-extra-roteiro → Arco e moldura). */
export const ARCOS = ["cronologico", "fim_primeiro", "prova_primeiro", "investigacao", "contagem", "comparacao"] as const;

/**
 * Moldura: fantasia opcional sobre o arco. Quase sempre "nenhuma".
 * Só entra se o ASSUNTO tem isso de verdade (disputa real → transmissao; crime/documento → dossie; conflito entre 2 partes → dialogo).
 */
export const MOLDURAS = ["nenhuma", "transmissao", "dossie", "dialogo"] as const;

/** Tradução da `estrutura` antiga para arco + moldura (storyboards antigos continuam válidos). */
export const ESTRUTURA_LEGADA: Record<(typeof ESTRUTURAS)[number], { arco: (typeof ARCOS)[number]; moldura: (typeof MOLDURAS)[number] }> = {
  classica: { arco: "cronologico", moldura: "nenhuma" },
  prova_primeiro: { arco: "prova_primeiro", moldura: "nenhuma" },
  transmissao: { arco: "cronologico", moldura: "transmissao" },
  contagem: { arco: "contagem", moldura: "nenhuma" },
  antes_depois: { arco: "comparacao", moldura: "nenhuma" },
  fim_primeiro: { arco: "fim_primeiro", moldura: "nenhuma" },
  dialogo: { arco: "cronologico", moldura: "dialogo" },
  dossie: { arco: "investigacao", moldura: "dossie" },
};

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

/** Carimbo que "bate" na tela (moldura dossiê, documentos, vereditos). Posição normalizada no quadro. */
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
  y: z.number().min(0.08).max(0.72).default(0.3),
  /** centro horizontal (0–1); normalmente omitido — o motor desloca para desviar do personagem */
  cx: z.number().min(0).max(1).optional(),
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
    /** desenho de linhas traço a traço (diagramas, mapas, silhuetas, esquemas) */
    kind: z.literal("line_draw"),
    title: z.string().optional(),
    viewBox: V2.default([100, 100]).describe("[largura, altura] do sistema de coordenadas dos paths"),
    width: z.number().min(0.3).max(0.95).default(0.7).describe("largura do quadro (fração da tela)"),
    paths: z
      .array(
        z.object({
          d: z.string().describe("path SVG (M/L/C/Q/A/Z) nas coordenadas do viewBox"),
          color: z.string().default("#F4EFE6"),
          strokeWidth: z.number().positive().default(2.5),
          fill: z.string().optional().describe("preenchimento que aparece depois do traço"),
          atMs: Ms.optional(),
          drawMs: Ms.default(600),
        }),
      )
      .min(1)
      .max(24),
    labels: z
      .array(z.object({ text: z.string(), x: z.number(), y: z.number(), atMs: Ms.optional(), color: z.string().optional() }))
      .default([]),
    dark: z.boolean().default(true),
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
  GraphicBase.extend({
    /** diagrama de causa e efeito (Flowing paths): pulsos percorrem as conexões e acendem cada nó */
    kind: z.literal("flow_nodes"),
    title: z.string().optional(),
    nodes: z
      .array(
        z.object({
          label: z.string(),
          color: z.string().optional(),
          atMs: Ms.optional(),
        }),
      )
      .min(2)
      .max(4),
    accentColor: GColor.default("secondary"),
  }),
  GraphicBase.extend({
    /** comparativo Antes × Depois (Vox Before/After) com virada animada de chip */
    kind: z.literal("before_after"),
    title: z.string().optional(),
    before: z.object({ label: z.string(), value: z.string(), color: z.string().default("#06B6D4") }),
    after: z.object({ label: z.string(), value: z.string(), color: z.string().default("#EF4444") }),
    switchAtMs: Ms.optional(),
  }),
  GraphicBase.extend({
    /** barras verticais que se afinam e se transformam em linha contínua pelos mesmos valores (Chart morph) */
    kind: z.literal("chart_morph"),
    title: z.string().optional(),
    items: z
      .array(z.object({ label: z.string(), value: z.number().min(0) }))
      .min(3)
      .max(7),
    suffix: z.string().default(""),
    morphAtMs: Ms.optional(),
    accentColor: GColor.default("primary"),
  }),
  GraphicBase.extend({
    /** grade simétrica onde todos os itens são iguais exceto a exceção destacada (Vox Grid) */
    kind: z.literal("pattern_grid"),
    title: z.string().optional(),
    total: z.number().int().min(4).max(25),
    highlightCount: z.number().int().min(1).max(10),
    highlightLabel: z.string().optional(),
    highlightColor: GColor.default("primary"),
  }),
  GraphicBase.extend({
    /** camadas planas que se separam em perspectiva revelando a "Camada Extra" (Perspective shift) */
    kind: z.literal("layer_stack"),
    title: z.string().optional(),
    layers: z
      .array(z.object({ label: z.string(), detail: z.string().optional(), color: z.string().optional() }))
      .min(2)
      .max(3),
    spreadAtMs: Ms.optional(),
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
    /** Figurino principal do explicador oficial do canal neste episódio (default: "padrao"). */
    hostVariant: HostVariant.default("padrao"),
    /** Assinatura discreta de avatar no canto superior e/ou card rápido de encerramento com logo oficial. */
    brandWatermark: z.boolean().default(false),
    brandOutro: z
      .object({
        durationMs: Ms.default(1200),
        tagline: z.string().optional(),
      })
      .optional(),
    estrutura: z.enum(ESTRUTURAS).optional().describe("LEGADO: use arco + moldura"),
    arco: z.enum(ARCOS).optional().describe("ordem da história; o validador avisa se os 3 últimos episódios usaram o mesmo"),
    moldura: z.enum(MOLDURAS).default("nenhuma").describe("fantasia opcional; só com motivo real no assunto"),
    molduraMotivo: z.string().optional().describe("o fato do assunto que justifica a moldura (obrigatório se moldura ≠ nenhuma)"),
    /** "padrao" = 65–80s; "curto" = 20–45s; "capitulo" = 30–180s, um trecho de vídeo longo em paisagem (episodes/<slug>/longo.json) */
    formato: z.enum(["padrao", "curto", "capitulo"]).default("padrao"),
    /** selo editorial ([ + HISTÓRIA ]) no início — em vídeo longo, só no 1º capítulo */
    badgeVisible: z.boolean().default(true),
    scoreboard: Scoreboard.optional(),
    stamps: z.array(Stamp).default([]),
    graphics: z.array(Graphic).default([]),
    durationMs: Ms,
    audio: z.object({
      narration: z.string(),
      captions: z.string(),
      bgm: z.object({ id: z.enum(["bgm_quirky", "bgm_mystery", "bgm_natal"]), volume: z.number().min(0).max(1).default(0.25) }).optional(),
    }),
    /** Palavras (minúsculas, sem pontuação) destacadas nas legendas. */
    emphasis: z
      .array(z.object({ word: z.string(), color: z.enum(["primary", "accent"]).default("primary") }))
      .default([]),
    scenes: z.array(Scene).min(1),
    sfx: z.array(SfxCue).default([]),
    debugSafeZones: z.boolean().default(false),
    /** desvio automático de legenda/gráficos/carimbos para fora do personagem (false = posições cruas, só para comparação) */
    autoLayout: z.boolean().default(true),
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
