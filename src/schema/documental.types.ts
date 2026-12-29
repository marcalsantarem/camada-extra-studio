import { z } from "zod";
import catalogo from "./motion.catalogo.json";
import { ARCOS, Credit, HOST_MOVEMENTS, HOST_VARIANTS } from "./storyboard.types";

/**
 * Storyboard DOCUMENTAL: Short ou capítulo de vídeo longo no estilo "documentário com maquetes".
 * Foto real, globo e texto discreto contam a história; o 3D entra como maquete de museu com o personagem.
 * Vídeo longo: episodes/<slug>-cNN/storyboard.json com "formato": "documental".
 * Short (padrão do canal): o mesmo formato com "format": "vertical" (docs/estilo-documental.md, "Shorts").
 * Todos os tempos são em ms desde o início do vídeo. O quadro de trabalho é 1280×720 (sai em 1920×1080);
 * na vertical, 720×1280 (sai em 1080×1920).
 */
const Ms = z.number().int().min(0);
const Vec3 = z.tuple([z.number(), z.number(), z.number()]);
const LonLat = z.tuple([z.number().min(-180).max(180), z.number().min(-90).max(90)]).describe("[longitude, latitude]");
const Color = z.string().regex(/^#[0-9A-Fa-f]{6}$/);
const Faixa = z.tuple([z.number(), z.number()]).describe("[começo, fim] ao longo da cena");
/** valor que muda no tempo (interpolação suave entre as chaves). */
const Chaves = z.array(z.object({ atMs: Ms, value: z.number() })).min(1);

export const DOC_VARIANTS = [...HOST_VARIANTS, "piloto"] as const;

/** passagem de uma cena para a outra; sem "enter", as duas se cruzam como sempre. `cobre:*` tampa a tela com formas no meio da troca. */
export const PASSAGENS = ["chicote", "zoom", "giro", "falha", "tinta", "blocos", "cobre:liquido", "cobre:faixas", "cobre:diagonal", "cobre:quadrados", "cobre:circulos", "cobre:iris", "cobre:leque", "cobre:queima"] as const;
const Entrada = z.object({ type: z.enum(PASSAGENS), durationMs: z.number().int().min(300).max(1600).optional().describe("padrão: 520; cobre:* 960. O meio cai no startMs da cena"), colors: z.array(Color).min(1).max(4).optional().describe("cores das formas de cobre:*") });

const Base = z.object({
  id: z.string(),
  startMs: Ms,
  endMs: Ms,
  enter: Entrada.optional(),
  /** mostra "ILUSTRAÇÃO" no canto: obrigatório quando a cena parece um registro do fato (avião na pista, documento refeito). */
  reconstruction: z.boolean().default(false),
  /** quando autoSounds está ligado no storyboard, false silencia os efeitos automáticos desta cena. */
  sfxAuto: z.boolean().default(true),
  note: z.string().optional(),
});

/** Foto real em tela cheia (ou cartão, para foto vertical), sempre com movimento lento e crédito. */
const Photo = Base.extend({
  sceneType: z.literal("photo"),
  image: z.string(),
  credit: Credit,
  /** filme real no lugar da foto (mp4 do inventário); image continua sendo o pôster. */
  video: z.object({ src: z.string(), fromSec: z.number().min(0).default(0), playbackRate: z.number().min(0.25).max(2).default(1) }).optional(),
  layout: z.enum(["full", "card"]).default("full"),
  from: z.object({ x: z.number().min(0).max(1), y: z.number().min(0).max(1), scale: z.number().min(1).max(4) }).default({ x: 0.5, y: 0.5, scale: 1.06 }),
  to: z.object({ x: z.number().min(0).max(1), y: z.number().min(0).max(1), scale: z.number().min(1).max(4) }).default({ x: 0.5, y: 0.5, scale: 1.18 }),
  rotate: Faixa.default([0, 0]),
  look: z.enum(["natural", "escuro", "noite", "noite_duotone", "sepia", "contraste", "vivo", "claro"]).default("natural"),
});

/** Retrato em duas camadas (pessoa na frente, fundo atrás), com palavra-camada opcional entre elas. Gere os recortes com scripts/recorte_retrato.py. */
const Portrait = Base.extend({
  sceneType: z.literal("portrait"),
  image: z.string().describe("foto original; o motor usa <nome>_fg.webp e <nome>_bg.jpg ao lado dela"),
  credit: Credit,
  side: z.enum(["right", "left"]).default("right"),
  /** palavra ou ano gigante renderizado ENTRE o fundo desfocado e a pessoa recortada (o sujeito cobre 10–25% das letras). */
  palavraCamada: z
    .object({
      text: z.string().min(1).max(20),
      color: Color.optional(),
      size: z.number().min(60).max(360).optional(),
      y: z.number().min(0.1).max(0.9).optional(),
      opacity: z.number().min(0.1).max(1).optional(),
      enterMs: Ms.optional(),
    })
    .optional(),
});

/** Voo sobre uma foto de paisagem: a imagem é projetada no chão e a câmera avança de verdade. */
const Flyover = Base.extend({
  sceneType: z.literal("flyover"),
  image: z.string(),
  credit: Credit,
  horizon: z.number().min(0.02).max(0.6).default(0.2).describe("altura do horizonte na foto, de cima para baixo (0–1)"),
  forward: z.number().min(0).max(5).default(2.5),
  sideways: z.number().min(-2).max(2).default(0.5),
  look: z.enum(["dia", "entardecer"]).default("dia"),
  airplane: z.boolean().default(false).describe("avião em maquete voando sobre a foto (marque reconstruction)"),
});

/** Documento/página verdadeira de perto, com luz rasante e foco curto. A página tem 3 unidades de altura, centrada em 0,0. */
const Page = Base.extend({
  sceneType: z.literal("page"),
  image: z.string(),
  credit: Credit,
  camera: z.array(z.object({ atMs: Ms, position: Vec3, target: Vec3 })).min(1),
  light: z.enum(["left", "right"]).default("left"),
});

/** Globo com dia/noite, nuvens e zoom contínuo. */
const Globe = Base.extend({
  sceneType: z.literal("globe"),
  camera: z
    .array(z.object({ atMs: Ms, lon: z.number(), lat: z.number(), alt: z.number().min(0.12).max(4).describe("0.25 = estado; 0.5 = país; 1.5 = continente; 3 = Terra inteira"), tilt: z.number().min(0).max(0.8).default(0) }))
    .min(1),
  /** onde o Sol está a pino. Longe da região = noite com cidades acesas; mudar ao longo da cena = passagem das horas. */
  sun: z.array(z.object({ atMs: Ms, lon: z.number(), lat: z.number() })).min(1),
  clouds: Chaves.default([{ atMs: 0, value: 0.5 }]),
  exposure: z.number().min(0.3).max(2).default(1.1),
  countries: z.array(z.string()).default([]).describe("contorno aceso; nomes em inglês de assets/globo/geo.json (ex.: Brazil, Italy)"),
  brazilDetail: z.boolean().default(false).describe("divisas dos estados e rios do Norte/Nordeste/Centro-Oeste"),
  routes: z
    .array(z.object({ points: z.array(LonLat).min(2), startMs: Ms, endMs: Ms, color: Color.default("#FFE9C4"), airplane: z.boolean().default(false), until: z.number().min(0).max(1).default(1) }))
    .default([]),
  pins: z.array(z.object({ at: LonLat, text: z.string().max(24), atMs: Ms, untilMs: Ms.optional(), side: z.enum(["left", "right"]).default("right"), color: Color.default("#F4EFE6"), size: z.number().min(14).max(34).default(17) })).default([]),
});

const ObjBase = z.object({
  position: Vec3.default([0, 0.02, 0]),
  rotationY: z.number().default(0),
  /** trajetória: o objeto vai de chave em chave (substitui position). */
  moves: z.array(z.object({ atMs: Ms, position: Vec3 })).default([]),
  /** inclinação lateral ao longo do tempo, em radianos (gangorra, prato de balança, avião em curva). */
  tilt: Chaves.optional(),
  fromMs: Ms.optional(),
  untilMs: Ms.optional(),
});
export const MaquetteObject = z.discriminatedUnion("type", [
  ObjBase.extend({ type: z.literal("model"), model: z.string().describe("id de assets/models/catalog.json"), height: z.number().min(0.05).max(6) }),
  ObjBase.extend({
    type: z.literal("host"),
    variant: z.enum(DOC_VARIANTS),
    poses: z.array(z.object({ atMs: Ms, pose: z.enum(HOST_MOVEMENTS) })).min(1),
    scale: z.number().min(0.3).max(2.4).default(1),
    flip: z.boolean().default(false),
    lit: z.number().min(0).max(0.6).default(0.18).describe("brilho próprio: 0 = só a luz da cena (silhueta quando ela está apagada)"),
  }),
  ObjBase.extend({ type: z.literal("panel"), text: z.string().max(28), width: z.number().default(1.4), height: z.number().default(0.44), px: z.number().default(60), background: Color.default("#0F4A2C"), color: Color.default("#F4EFE6"), glow: z.number().default(0.15), post: z.boolean().default(false), border: z.boolean().default(true).describe("moldura em volta; desligue nas placas pequenas (< 0,6 de largura)") }),
  ObjBase.extend({ type: z.literal("airplane"), scale: z.number().default(1), wheels: z.boolean().default(false) }),
  ObjBase.extend({
    type: z.literal("block"),
    shape: z.enum(["box", "cylinder", "sphere"]).default("box"),
    size: Vec3.describe("box: largura, altura, profundidade; cylinder: raio de cima, altura, raio de baixo; sphere: raio, 0, 0"),
    color: Color.default("#333B47"),
    glow: z.number().min(0).max(4).default(0),
    repeat: z.object({ count: z.number().int().min(1).max(60), step: Vec3 }).optional(),
  }),
  ObjBase.extend({ type: z.literal("image"), image: z.string(), height: z.number().default(1.6), lean: z.number().default(0).describe("inclinação para trás, em radianos"), cutout: z.boolean().default(false).describe("recorte PNG transparente, sem moldura nem fundo") }),
  ObjBase.extend({ type: z.literal("book"), left: z.string(), right: z.string(), scale: z.number().default(0.86), lean: z.number().default(-0.62) }),
  ObjBase.extend({ type: z.literal("radar") }),
  ObjBase.extend({ type: z.literal("fan"), scale: z.number().default(1), power: Chaves.default([{ atMs: 0, value: 1 }]).describe("1 = girando forte; 0 = parado (muda ao longo do tempo)") }),
  ObjBase.extend({
    type: z.literal("crowd"),
    models: z.array(z.string()).min(1).max(4),
    height: z.number().default(0.6),
    area: z.tuple([z.number(), z.number()]).describe("largura e profundidade ocupadas (maquete redonda: use o mesmo valor nos dois)"),
    round: z.boolean().default(false),
    max: z.number().int().min(2).max(600).default(150),
    clear: z.number().default(0).describe("raio vazio no centro, para o personagem"),
    natural: z.boolean().default(true).describe("tons naturais de vegetação"),
    /** quantos aparecem ao longo do tempo (contagem visual). */
    count: Chaves.optional(),
  }),
  ObjBase.extend({ type: z.literal("light"), color: Color.default("#FFB35C"), intensity: z.number().default(4), distance: z.number().default(4) }),
]);

/** Maquete de museu: pedestal no escuro, foco de luz, poeira no ar. É onde os personagens vivem. */
const Maquette = Base.extend({
  sceneType: z.literal("maquette"),
  base: z
    .object({ shape: z.enum(["round", "box", "none"]).default("round").describe("none = sem palco nem chão (cena no espaço)"), radius: z.number().default(3.2), size: z.tuple([z.number(), z.number()]).default([6, 3.6]), color: Color.default("#2A313B") })
    .default({ shape: "round", radius: 3.2, size: [6, 3.6], color: "#2A313B" }),
  mood: z
    .object({
      background: Color.default("#0E131B"),
      key: Color.default("#FFE2B8"),
      rim: Color.default("#A9BEDC"),
      /** intensidade do foco no tempo: 1 = aceso; 0.03 = quase apagado. Acender/apagar é o melhor "efeito" da maquete. */
      level: Chaves.default([{ atMs: 0, value: 0.9 }]),
      ambient: z.number().min(0).max(2).default(0.35),
      beam: z.number().min(0).max(0.6).default(0.18),
      angle: z.number().min(0.1).max(0.9).default(0.52),
      focus: Vec3.default([0, 0.6, 0]),
    })
    .default({ background: "#0E131B", key: "#FFE2B8", rim: "#A9BEDC", level: [{ atMs: 0, value: 0.9 }], ambient: 0.35, beam: 0.18, angle: 0.52, focus: [0, 0.6, 0] }),
  camera: z.array(z.object({ atMs: Ms, position: Vec3, target: Vec3 })).min(2).describe("a câmera nunca para: no mínimo 2 chaves cobrindo a cena"),
  fov: z.number().min(18).max(50).default(32),
  blur: z.number().min(0).max(4).default(2).describe("desfoque de fundo"),
  focusAt: Vec3.optional().describe("ponto nítido (padrão: o alvo da câmera)"),
  objects: z.array(MaquetteObject).min(1),
});

/** Documento refeito (ficha, plano de voo, telegrama) sobre uma foto escura. Sempre com o selo ILUSTRAÇÃO. */
const Sheet = Base.extend({
  sceneType: z.literal("sheet"),
  reconstruction: z.boolean().default(true),
  background: z.string().optional().describe("foto real que vira o fundo escuro e desfocado"),
  header: z.tuple([z.string(), z.string()]),
  label: z.string().default(""),
  /** cada caractere aparece no seu tempo (sincronize com a palavra falada). */
  characters: z.array(z.object({ text: z.string().min(1), atMs: Ms, dimAtMs: Ms.optional(), redAtMs: Ms.optional() })).min(1),
  size: z.number().min(40).max(180).default(150),
});

/** Cartela: a pilha de camadas do canal + título do capítulo. Substitui a cartela de capítulo do formato antigo. */
const TitleCard = Base.extend({
  sceneType: z.literal("title_card"),
  layer: z.number().int().min(1).max(4).describe("qual camada acende"),
  title: z.string().max(40),
  eyebrow: z.string().optional().describe("padrão: o selo do canal (ex.: [ + HISTÓRIA ])"),
});

export const PECAS = Object.keys(catalogo) as [string, ...string[]];
/**
 * Uma peça da biblioteca de motion graphics. Nomes e parâmetros: docs/motion-catalogo.md (gerado do código).
 * ATENÇÃO: dentro de `props`, todo tempo (emMs, atMs, marcaMs…) conta a partir da ENTRADA DA PEÇA, não do início do vídeo.
 * Onde a peça pede conteúdo ou função, use um objeto com "$" (ver docs/motion-graphics.md, "No storyboard").
 */
export const Peca = z.object({
  piece: z.enum(PECAS),
  props: z.record(z.string(), z.any()).default({}),
  /** centro da peça no quadro (0–1). Peça de tela cheia ignora, a não ser que mude do padrão. */
  x: z.number().min(-0.5).max(1.5).default(0.5),
  y: z.number().min(-0.5).max(1.5).default(0.5),
  scale: z.number().min(0.1).max(5).default(1),
  /** stop-motion de forma em degraus (9 qps), calibrado por classe; nunca aplicar no fundo inteiro. */
  boil: z.enum(["obj", "paper", "type", "ink", "print"]).optional(),
});
/** Cena inteira de motion graphics: camadas desenhadas em ordem, a última por cima. */
const Motion = Base.extend({
  sceneType: z.literal("motion"),
  background: z.enum(["escuro", "papel", "losangos", "nenhum"]).default("escuro").describe("some atrás das peças de tela cheia"),
  layers: z.array(Peca.extend({ fromMs: Ms.default(0), untilMs: Ms.optional() })).min(1).describe("fromMs/untilMs contam a partir do começo da cena"),
});
/** Peça solta por cima das cenas (rabisco numa foto, seta, carimbo, tarjas de cinema). Tempos em ms do vídeo. */
const Sobreposta = Peca.extend({ startMs: Ms, endMs: Ms });

export const DocScene = z.discriminatedUnion("sceneType", [Photo, Portrait, Flyover, Page, Globe, Maquette, Sheet, TitleCard, Motion]);

export const DocText = z.object({
  /** bottom: canto inferior esquerdo (padrão, sobre foto/globo); top: centro no alto (perguntas); free: x,y em pixels de 1280×720. */
  position: z.enum(["bottom", "top", "free"]).default("bottom"),
  x: z.number().min(0).max(1280).default(64),
  y: z.number().min(0).max(1280).default(236),
  eyebrow: z.string().max(36).optional(),
  /** até ~5 palavras. {n} vira o contador. Sai em caixa alta. */
  text: z.string().min(1).max(44),
  counter: z.object({ from: z.number(), to: z.number(), startMs: Ms, endMs: Ms, decimals: z.number().int().min(0).max(2).default(0), format: z.enum(["numero", "ano", "horas"]).default("numero") }).optional(),
  startMs: Ms,
  endMs: Ms,
  size: z.number().min(28).max(130).default(42),
  color: z.enum(["surface", "primary", "secondary", "accent"]).default("surface"),
  eyebrowColor: z.enum(["surface", "primary", "secondary", "accent"]).default("surface"),
  /** carimbo: moldura vermelha inclinada (só veredictos: "nunca provado"). */
  stamp: z.boolean().default(false),
});

export const Bgm = z.object({ id: z.enum(["bgm_quirky", "bgm_mystery", "bgm_natal"]), volume: z.number().min(0).max(1).default(0.16) });
/** trilha por partes: permite trocar de faixa ou cair em "silencio" na quebra/virada. */
export const BgmPart = z.object({
  startMs: Ms,
  id: z.enum(["bgm_quirky", "bgm_mystery", "bgm_natal", "silencio"]),
  fromSec: z.number().min(0).default(0),
  volume: z.number().min(0).max(1).default(0.14),
  fadeMs: z.number().int().min(0).max(4000).default(600),
});

export const DOC_SOUNDS = ["impacto", "toque", "passagem", "subida", "vento", "motor", "clique", "carimbo", "giz", "papel", "obturador", "corte_ar"] as const;

export const Documental = z
  .object({
    slug: z.string().regex(/^[a-z0-9-]+$/),
    title: z.string(),
    format: z.enum(["horizontal", "vertical"]).default("horizontal"),
    formato: z.literal("documental"),
    /** só no Short tirado de um vídeo longo: slug do longo (o link entra na descrição). */
    longo: z.string().optional(),
    /** trilha com ducking, só no Short (no longo, a trilha é a do longo.json). */
    bgm: Bgm.optional(),
    /** trilha por partes (troca de música ou silêncio na virada); sobrepõe `bgm` quando preenchido. */
    bgmParts: z.array(BgmPart).optional(),
    /** quando true, som_documental.py deriva SFX automáticos das transições e peças (com prioridade e anti-repetição). */
    autoSounds: z.boolean().default(false),
    fps: z.literal(30).default(30),
    badge: z.enum(["HISTORIA", "CIENCIA", "MISTERIOS", "NOTICIA", "QUIZ"]),
    arco: z.enum(ARCOS).optional(),
    durationMs: Ms,
    audio: z.object({
      narration: z.string(),
      captions: z.string(),
      /** silêncio antes da fala (a cartela do capítulo respira). Os tempos do storyboard = tempo da legenda + delayMs. */
      delayMs: Ms.default(0),
      /** gerado por scripts/som_documental.py (grave contínuo + sounds[], já abaixados sob a voz). */
      ambience: z.string().optional(),
    }),
    /** legenda na tela. Padrão desligado: no longo, a legenda é a do YouTube e o quadro fica limpo. */
    burnedCaptions: z.boolean().default(false),
    /** estilo da legenda queimada. "falado": frases grandes no alto, palavra por palavra (dispensa texts em "top"). */
    captionStyle: z.enum(["padrao", "falado"]).default("padrao"),
    /** palavras coloridas na legenda queimada. */
    emphasis: z.array(z.object({ word: z.string(), color: z.enum(["primary", "accent"]) })).default([]),
    /**
     * Assinatura do canal: cada pergunta da abertura acende uma camada (1–3) e a promessa acende a 4ª, vermelha, com "+".
     * O capítulo que responde uma pergunta "paga" a camada (fica âmbar).
     */
    layers: z
      .object({
        already: z.number().int().min(0).max(4).default(0).describe("camadas acesas antes deste capítulo"),
        alreadyPaid: z.array(z.number().int().min(1).max(3)).default([]),
        lightAt: z.array(Ms).max(4).default([]),
        pay: z.array(z.object({ layer: z.number().int().min(1).max(3), atMs: Ms })).default([]),
      })
      .default({ already: 0, alreadyPaid: [], lightAt: [], pay: [] }),
    scenes: z.array(DocScene).min(1),
    texts: z.array(DocText).default([]),
    overlays: z.array(Sobreposta).default([]),
    /** efeitos gravados de assets/sfx (nome sem .mp3), somados aos sounds sintéticos. */
    sfx: z.array(z.object({ file: z.string(), atMs: Ms, volume: z.number().min(0).max(1).default(0.25) })).default([]),
    sounds: z.array(z.object({ id: z.enum(DOC_SOUNDS), atMs: Ms, durationMs: Ms.optional(), volume: z.number().min(0).max(2).default(1) })).default([]),
  })
  .superRefine((sb, ctx) => {
    sb.scenes.forEach((s, i) => {
      if (s.endMs <= s.startMs) ctx.addIssue({ code: "custom", path: ["scenes", i], message: `cena ${s.id}: endMs <= startMs` });
      const prev = sb.scenes[i - 1];
      if (prev && prev.endMs !== s.startMs) ctx.addIssue({ code: "custom", path: ["scenes", i], message: `cena ${s.id} não começa onde ${prev.id} termina (${prev.endMs} ≠ ${s.startMs})` });
    });
    if (sb.scenes[0].startMs !== 0) ctx.addIssue({ code: "custom", path: ["scenes", 0], message: "primeira cena deve começar em 0" });
    if (sb.scenes[sb.scenes.length - 1].endMs !== sb.durationMs) ctx.addIssue({ code: "custom", path: ["durationMs"], message: "durationMs ≠ fim da última cena" });
    if (sb.layers.already + sb.layers.lightAt.length > 4) ctx.addIssue({ code: "custom", path: ["layers"], message: "são no máximo 4 camadas" });
    sb.overlays.forEach((o, i) => { if (o.endMs <= o.startMs) ctx.addIssue({ code: "custom", path: ["overlays", i], message: `${o.piece}: endMs <= startMs` }); });
    sb.texts.forEach((t, i) => {
      if (t.endMs <= t.startMs) ctx.addIssue({ code: "custom", path: ["texts", i], message: `texto "${t.text}": endMs <= startMs` });
      if (t.text.includes("{n}") !== !!t.counter) ctx.addIssue({ code: "custom", path: ["texts", i], message: `texto "${t.text}": {n} e counter andam juntos` });
    });
    if (sb.bgmParts) {
      for (let i = 1; i < sb.bgmParts.length; i++) {
        if (sb.bgmParts[i].startMs <= sb.bgmParts[i - 1].startMs) ctx.addIssue({ code: "custom", path: ["bgmParts", i], message: "bgmParts precisa estar em ordem crescente de startMs" });
      }
    }
  });

export type DocumentalSpec = z.output<typeof Documental>;
export type DocSceneSpec = z.output<typeof DocScene>;
export type SceneOf<T extends DocSceneSpec["sceneType"]> = Extract<DocSceneSpec, { sceneType: T }>;
export type MaquetteObjectSpec = z.output<typeof MaquetteObject>;
export type PecaSpec = z.output<typeof Peca>;
export type DocTextSpec = z.output<typeof DocText>;

/** quadro de trabalho em pixels */
export const quadro = (sb: Pick<DocumentalSpec, "format">) => (sb.format === "vertical" ? { width: 720, height: 1280 } : { width: 1280, height: 720 });
