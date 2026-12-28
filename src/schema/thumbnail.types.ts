import { z } from "zod";
import { HostExpression, HostMovement, HostVariant, ThreeScene } from "./storyboard.types";

/**
 * Capas do Camada Extra (episodes/<slug>/thumbnail.json).
 * Uma capa = 1 fundo (cena 3D, B-roll ou antes/depois) + até 3 palavras + tarja com o assunto.
 * Regra: a capa funciona SOZINHA — quem não lê o título sabe do que é o vídeo (`subject`).
 * Cada variante sai em 16:9 (1280×720, vídeo longo/compartilhamento) e/ou 9:16 (1080×1920, capa de Short).
 */
const Vec2 = z.tuple([z.number(), z.number()]);
const Vec3 = z.tuple([z.number(), z.number(), z.number()]);

export const THUMB_FORMATS = { "16x9": { width: 1280, height: 720 }, "9x16": { width: 1080, height: 1920 } } as const;
export const ThumbFormat = z.enum(["16x9", "9x16"]);
export type ThumbFormat = z.infer<typeof ThumbFormat>;

const BrandColor = z.enum(["primary", "accent", "secondary", "surface", "ink"]);

export const ThumbLine = z.object({
  text: z.string().min(1),
  color: BrandColor.default("surface"),
  /** caixa de cor atrás da linha (a "cor da marca" da série). */
  box: BrandColor.optional(),
  /** multiplicador de tamanho desta linha (1 = tamanho base do layout). */
  scale: z.number().min(0.4).max(2.5).default(1),
  /** inclinação da linha em graus (capas com energia: -6 a 6). */
  rotate: z.number().min(-15).max(15).optional(),
});
export type ThumbLine = z.infer<typeof ThumbLine>;

const SplitSide = z.object({
  src: z.string(),
  focus: Vec2.default([0.5, 0.5]),
  zoom: z.number().min(1).max(4).default(1),
  /** "vivo" = cor forte (o lado da surpresa); "seco" = desbotado e quente; "frio" = azulado e escuro. */
  look: z.enum(["natural", "vivo", "seco", "frio"]).default("natural"),
});

export const ThumbBackground = z.discriminatedUnion("kind", [
  z.object({
    kind: z.literal("scene"),
    /** id de uma cena three_3d do storyboard do episódio (reaproveita cenário, props e personagens). */
    from: z.string().optional(),
    /** instante (ms absolutos do vídeo) usado para expressões/props; padrão = início da cena. */
    atMs: z.number().int().nonnegative().optional(),
    /** campos da cena substituídos só na capa (ex.: characters, props, sky, look). */
    patch: z.record(z.string(), z.any()).optional(),
    /** cena completa inline (quando não há cena boa para reaproveitar). */
    scene: z.any().optional(),
  }),
  z.object({
    kind: z.literal("image"),
    /** relativo a public/, ex.: episodes/<slug>/broll/foto.jpg */
    src: z.string(),
    /** ponto de foco (0–1) e zoom do recorte. */
    focus: Vec2.default([0.5, 0.5]),
    zoom: z.number().min(1).max(4).default(1),
    grayscale: z.boolean().default(false),
    /** duotom: [sombra, luz] (ex.: ["#0D1117", "#06B6D4"]) — deixa o B-roll com cara de marca. */
    duotone: z.tuple([z.string(), z.string()]).optional(),
  }),
  z.object({
    kind: z.literal("split"),
    /** antes → depois / isto × aquilo: no 16:9 [esquerda, direita]; no 9:16 [cima, baixo]. */
    sides: z.tuple([SplitSide, SplitSide]),
    /** posição da divisa (0–1) e inclinação (fração do quadro). */
    at: z.number().min(0.25).max(0.75).default(0.5),
    slant: z.number().min(-0.3).max(0.3).default(0.07),
  }),
  z.object({
    kind: z.literal("burst"),
    /** raios alternados [fundo, raio] e centro (0–1). */
    colors: z.tuple([z.string(), z.string()]).default(["#0D1117", "#1B2A4A"]),
    center: Vec2.default([0.65, 0.45]),
    rays: z.number().int().min(6).max(48).default(18),
    /** brilho radial no centro. */
    glow: z.string().default("#F59E0B"),
  }),
]);

/** Tratamento do fundo (só quando há herói recortado na frente). */
export const BackdropFx = z.object({
  blur: z.number().min(0).max(40).default(0),
  darken: z.number().min(0).max(0.9).default(0),
  saturate: z.number().min(0).max(2).default(1),
});

/** Herói recortado: render 3D só dos personagens/props escolhidos, com contorno de adesivo. */
export const ThumbHero = z.object({
  from: z.string().optional().describe("id da cena three_3d do storyboard"),
  atMs: z.number().int().nonnegative().optional(),
  patch: z.record(z.string(), z.any()).optional(),
  scene: z.any().optional(),
  /** ids de props/personagens que entram no recorte (vazio = todos). */
  ids: z.array(z.string()).default([]),
  outline: BrandColor.default("surface"),
  outlineWidth: z.number().min(0).max(24).default(9),
  /** brilho atrás do herói. */
  glow: BrandColor.optional(),
  /** contraluz colorida (hex) para separar o herói do fundo. */
  rim: z.string().default("#06B6D4"),
  /** inclinação do recorte em graus (mergulho/ação). */
  tilt: z.number().min(-45).max(45).default(0),
});

export const ThumbLayout = z.object({
  /** câmera da capa (substitui os keyframes da cena). */
  camera: z.object({ position: Vec3, lookAt: Vec3, fov: z.number().min(10).max(110).default(42) }).optional(),
  /** onde fica o bloco de texto. */
  anchor: z.enum(["left", "right", "top", "middle", "bottom"]).default("left"),
  /** tamanho base do texto em px no canvas do formato (16:9 ≥ 120, 9:16 ≥ 150). */
  size: z.number().min(60).max(400).optional(),
  /** deslocamento do bloco de texto (fração do quadro, ex.: [0, -0.12] sobe 12%). */
  textOffset: Vec2.default([0, 0]),
  /** largura máx. do bloco de texto (fração da largura). */
  maxWidth: z.number().min(0.2).max(1).default(0.5),
  /** gradiente escuro atrás do texto. */
  shade: z.object({ side: z.enum(["left", "right", "top", "bottom", "none"]), strength: z.number().min(0).max(1).default(0.75) }).optional(),
  /** seta direcional (coordenadas 0–1 do quadro) apontando o elemento principal. */
  arrow: z.object({ from: Vec2, to: Vec2, color: BrandColor.default("accent"), bend: z.number().min(-1).max(1).default(0.25) }).optional(),
  /** câmera do herói recortado (padrão = camera). */
  heroCamera: z.object({ position: Vec3, lookAt: Vec3, fov: z.number().min(10).max(110).default(42) }).optional(),
  /** efeitos 2D entre fundo e herói (rays/speed_lines) ou por cima (sparkles/circle). */
  fx: z
    .array(
      z.object({
        kind: z.enum(["speed_lines", "sparkles", "circle", "impact"]),
        at: Vec2.default([0.5, 0.5]),
        size: z.number().min(0.02).max(2).default(0.3),
        /** direção das linhas de velocidade em graus. */
        angle: z.number().default(0),
        color: BrandColor.default("surface"),
      }),
    )
    .default([]),
  /** "prova real": recorte circular/quadro de B-roll histórico. */
  inset: z
    .object({
      src: z.string(),
      at: Vec2,
      size: z.number().min(0.1).max(0.7).default(0.32),
      shape: z.enum(["circle", "polaroid"]).default("circle"),
      focus: Vec2.default([0.5, 0.5]),
      zoom: z.number().min(1).max(4).default(1),
      ring: BrandColor.default("primary"),
      rotate: z.number().default(-4),
    })
    .optional(),
  /** apresentador 2D (sprite) — só se a expressão/olhar acrescentar contexto. */
  host: z
    .object({
      variant: HostVariant.optional(),
      display: z.enum(["sprite", "expression"]).default("sprite"),
      movement: HostMovement.default("apontando"),
      expression: HostExpression.default("chocado"),
      /** centro-base do sprite (0–1). */
      at: Vec2,
      /** altura em fração da altura do quadro. */
      height: z.number().min(0.15).max(1).default(0.55),
      flip: z.boolean().default(false),
      /** contorno de adesivo (separa o personagem de fundo de foto). */
      outline: BrandColor.optional(),
      rotate: z.number().min(-30).max(30).default(0),
    })
    .optional(),
  /** selo editorial ([ + HISTÓRIA ]) — mesmo canto em todas as capas da série. */
  badge: z.boolean().default(true),
  /** estilo do texto: "extrude" = volume 3D em tinta (padrão), "flat" = só contorno. */
  textStyle: z.enum(["extrude", "flat"]).default("extrude"),
  /** vinheta final (0–1). */
  vignette: z.number().min(0).max(1).default(0.35),
});
export type ThumbLayout = z.infer<typeof ThumbLayout>;

export const ThumbVariant = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  /** o que essa variante testa (uma variável por vez). */
  note: z.string().optional(),
  background: ThumbBackground,
  backdropFx: BackdropFx.optional(),
  hero: ThumbHero.optional(),
  /** 0–3 palavras no total, divididas em 1–2 linhas. Vazio = capa só com imagem. */
  lines: z.array(ThumbLine).max(3).default([]),
  /** exceção às 3 palavras, só a pedido do dono do canal: a capa é uma fala famosa inteira (até 7 palavras). Diga de quem é. */
  famousQuote: z.string().min(5).optional(),
  /** exceção às 3 palavras, só a pedido do dono do canal: a capa é uma manchete que explica o assunto (até 9 palavras). */
  manchete: z.boolean().optional(),
  /** tarja abaixo do texto: em geral é ela que nomeia o assunto ("É O EL NIÑO"). Até 4 palavras. */
  tag: z.object({ text: z.string().min(1), color: BrandColor.default("surface"), box: BrandColor.default("primary"), scale: z.number().min(0.4).max(1.5).default(0.7), rotate: z.number().min(-15).max(15).default(-2) }).optional(),
  /** só quando a IMAGEM sozinha identifica o assunto sem dúvida (ex.: o Titanic afundando): diga por quê. */
  subjectInImage: z.string().min(12).optional(),
  layouts: z.object({ "16x9": ThumbLayout.optional(), "9x16": ThumbLayout.optional() }),
});
export type ThumbVariant = z.infer<typeof ThumbVariant>;

export const ThumbnailFile = z
  .object({
    slug: z.string().regex(/^[a-z0-9-]+$/),
    /** título que vai junto da capa (a capa MOSTRA, o título CONTA — não é cópia). */
    videoTitle: z.string(),
    /** promessa em uma frase (o vídeo precisa entregar). */
    promise: z.string(),
    /** assunto do vídeo em 1–3 palavras ("El Niño", "Spielberg"): precisa estar escrito em toda variante. */
    subject: z.string().optional(),
    storyboard: z.string().optional(),
    /** variante escolhida para envio. */
    chosen: z.string().optional(),
    variants: z.array(ThumbVariant).min(1).max(3),
  })
  .superRefine((t, ctx) => {
    const norm = (s: string) =>
      s
        .toLowerCase()
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/[^a-z0-9 ]/g, " ");
    const titleWords = new Set(norm(t.videoTitle).split(/\s+/).filter((w) => w.length > 3));
    t.variants.forEach((v, i) => {
      const words = v.lines.flatMap((l) => norm(l.text).split(/\s+/).filter(Boolean));
      const maxWords = v.manchete ? 9 : v.famousQuote ? 7 : 3;
      if (words.length > maxWords) ctx.addIssue({ code: "custom", path: ["variants", i, "lines"], message: `variante ${v.id}: ${words.length} palavras (máx. ${maxWords})` });
      const tag = norm(v.tag?.text ?? "").split(/\s+/).filter(Boolean);
      if (tag.length > 4) ctx.addIssue({ code: "custom", path: ["variants", i, "tag"], message: `variante ${v.id}: tarja com ${tag.length} palavras (máx. 4)` });
      // repetir palavras do título é permitido (a capa funciona sozinha); copiar o título inteiro, não
      const todas = new Set([...words, ...tag]);
      if (titleWords.size > 1 && [...titleWords].every((w) => todas.has(w)))
        ctx.addIssue({ code: "custom", path: ["variants", i, "lines"], message: `variante ${v.id}: copia o título inteiro — a capa mostra, o título conta` });
      if (t.subject && !v.subjectInImage) {
        const falta = norm(t.subject).split(/\s+/).filter((w) => w && !todas.has(w));
        if (falta.length > 0)
          ctx.addIssue({ code: "custom", path: ["variants", i, "tag"], message: `variante ${v.id}: a capa não diz o assunto "${t.subject}" — ponha em lines ou tag (ou explique em subjectInImage por que a imagem basta)` });
      }
      if (!v.layouts["16x9"] && !v.layouts["9x16"]) ctx.addIssue({ code: "custom", path: ["variants", i, "layouts"], message: `variante ${v.id}: sem layout` });
    });
    if (t.chosen && !t.variants.some((v) => v.id === t.chosen))
      ctx.addIssue({ code: "custom", path: ["chosen"], message: `chosen "${t.chosen}" não existe` });
  });
export type ThumbnailFileSpec = z.output<typeof ThumbnailFile>;

/** Valida a cena resolvida (storyboard + patch) com o mesmo schema do vídeo. */
export const ResolvedThumbScene = ThreeScene;
