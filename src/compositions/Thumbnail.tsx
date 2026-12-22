import { AbsoluteFill, type CalculateMetadataFunction, Img, staticFile } from "remotion";
import { z } from "zod";
import { Storyboard, type HostVariant, type ThreeSceneSpec } from "../schema/storyboard.types";
import {
  ResolvedThumbScene,
  THUMB_FORMATS,
  ThumbFormat,
  ThumbnailFile,
  type ThumbLayout,
  type ThumbLine,
  type ThumbVariant,
} from "../schema/thumbnail.types";
import { badges, colors, fonts, type BadgeId } from "../theme/tokens";
import { ThreeSceneView } from "../components/world/ThreeSceneView";
import { hostExpressionSpritePath, hostMovementSpritePath } from "../components/characters/HostSprite";

/**
 * Capa estática (thumbnail 16:9 ou capa de Short 9:16) a partir de episodes/<slug>/thumbnail.json.
 *   npx tsx scripts/render_thumbnail.ts <slug>
 */
export const ThumbnailProps = z.object({
  thumbPath: z.string().optional(),
  variant: z.string().optional(),
  format: ThumbFormat.default("16x9"),
  /** preenchido por calculateMetadata */
  resolved: z.any().optional(),
});
export type ThumbnailProps = z.infer<typeof ThumbnailProps>;

type Resolved = {
  format: ThumbFormat;
  variant: ThumbVariant;
  layout: ThumbLayout;
  scene?: ThreeSceneSpec;
  heroScene?: ThreeSceneSpec;
  badge: BadgeId;
  hostVariant: HostVariant;
};

export const calculateThumbnailMetadata: CalculateMetadataFunction<ThumbnailProps> = async ({ props }) => {
  if (props.resolved) {
    const dims = THUMB_FORMATS[(props.resolved as Resolved).format];
    return { width: dims.width, height: dims.height, durationInFrames: 1, fps: 30 };
  }
  if (!props.thumbPath) throw new Error("Informe thumbPath (episodes/<slug>/thumbnail.json).");
  const file = ThumbnailFile.parse(await fetch(staticFile(props.thumbPath)).then((r) => r.json()));
  const variant = file.variants.find((v) => v.id === (props.variant ?? file.chosen ?? file.variants[0].id));
  if (!variant) throw new Error(`variante ${props.variant} não existe`);
  const format = props.format ?? "16x9";
  const layout = variant.layouts[format];
  if (!layout) throw new Error(`variante ${variant.id} não tem layout ${format}`);

  const cru = await fetch(staticFile(file.storyboard ?? `episodes/${file.slug}/storyboard.json`)).then((r) => r.json());
  // capítulo documental não tem cena 3D dos Shorts: dele a capa só usa o selo (e o fundo vem de fotos)
  const sb = cru.formato === "documental" ? { badge: cru.badge as BadgeId, hostVariant: "padrao" as HostVariant, scenes: [] } : Storyboard.parse(cru);
  const resolveScene = (
    src: { from?: string; scene?: unknown; atMs?: number; patch?: Record<string, unknown> },
    cam: ThumbLayout["camera"],
  ): ThreeSceneSpec => {
    let base: Record<string, unknown>;
    if (src.scene) base = src.scene as Record<string, unknown>;
    else {
      const s = sb.scenes.find((x) => x.id === src.from);
      if (!s || s.sceneType !== "three_3d") throw new Error(`cena 3D "${src.from}" não existe no storyboard`);
      base = s;
    }
    const at = src.atMs ?? (base.startMs as number) ?? 0;
    const merged: Record<string, unknown> = { ...base, ...(src.patch ?? {}), startMs: at, endMs: at + 1000 };
    if (cam) merged.camera = [{ atMs: at, ...cam, ease: "linear" }];
    return ResolvedThumbScene.parse(merged);
  };
  const bg = variant.background;
  const scene = bg.kind === "scene" ? resolveScene(bg, layout.camera) : undefined;
  const heroScene = variant.hero ? resolveScene(variant.hero, layout.heroCamera ?? layout.camera) : undefined;
  const dims = THUMB_FORMATS[format];
  const resolved: Resolved = { format, variant, layout, scene, heroScene, badge: sb.badge, hostVariant: sb.hostVariant };
  return { width: dims.width, height: dims.height, durationInFrames: 1, fps: 30, props: { ...props, format, resolved } };
};

const C = (c: keyof typeof colors) => colors[c];

/** largura aproximada de uma linha em Space Grotesk 700 caixa-alta. */
const lineWidth = (l: ThumbLine, size: number) => l.text.length * 0.64 * size * l.scale + (l.box ? size * 0.5 : 0);

const extrude = (fs: number) => {
  const n = Math.max(4, Math.round(fs * 0.07));
  return Array.from({ length: n }, (_, i) => `${i + 1}px ${Math.round((i + 1) * 1.15)}px 0 ${colors.ink}`).join(", ") + `, 0 ${n * 2}px ${n * 2}px rgba(0,0,0,0.45)`;
};

const Headline: React.FC<{ lines: ThumbLine[]; tag?: ThumbVariant["tag"]; layout: ThumbLayout; width: number; height: number; vertical: boolean }> = ({
  lines: textos,
  tag,
  layout,
  width,
  height,
  vertical,
}) => {
  const lines: ThumbLine[] = tag ? [...textos, tag] : textos;
  if (lines.length === 0) return null;
  const maxW = layout.maxWidth * width;
  let size = layout.size ?? (vertical ? 170 : 150);
  // a tarja se ajusta sozinha: um assunto comprido não encolhe o texto principal
  const widest = Math.max(...(textos.length ? textos : lines).map((l) => lineWidth(l, size)));
  if (widest > maxW) size = Math.max(size * 0.6, (size * maxW) / widest);
  const pad = vertical ? width * 0.07 : width * 0.05;

  const a = layout.anchor;
  const pos: React.CSSProperties =
    a === "left"
      ? { left: pad, top: "50%", transform: "translateY(-50%)", alignItems: "flex-start", textAlign: "left" }
      : a === "right"
        ? { right: pad, top: "50%", transform: "translateY(-50%)", alignItems: "flex-end", textAlign: "right" }
        : a === "top"
          ? { left: 0, right: 0, top: vertical ? height * 0.2 : height * 0.1, alignItems: "center", textAlign: "center" }
          : a === "bottom"
            ? { left: 0, right: 0, bottom: vertical ? height * 0.24 : height * 0.1, alignItems: "center", textAlign: "center" }
            : { left: 0, right: 0, top: "50%", transform: "translateY(-50%)", alignItems: "center", textAlign: "center" };

  return (
    <div style={{ position: "absolute", display: "flex", flexDirection: "column", gap: size * 0.08, ...pos, translate: `${layout.textOffset[0] * width}px ${layout.textOffset[1] * height}px` }}>
      {lines.map((l, i) => {
        const ehTarja = tag !== undefined && i === lines.length - 1;
        const fs = Math.round(size * l.scale * (ehTarja ? Math.min(1, maxW / lineWidth(l, size)) : 1));
        return (
          <div
            key={i}
            style={{
              fontFamily: fonts.heading,
              fontWeight: 700,
              fontSize: fs,
              lineHeight: 0.98,
              letterSpacing: -fs * 0.02,
              color: C(l.color),
              whiteSpace: "pre",
              marginTop: tag && i === lines.length - 1 && i > 0 ? size * 0.16 : 0,
              padding: l.box ? `${fs * 0.06}px ${fs * 0.2}px ${fs * 0.1}px` : 0,
              background: l.box ? C(l.box) : undefined,
              transform: `rotate(${l.rotate ?? (l.box ? (i % 2 ? 1.5 : -1.5) : 0)}deg)`,
              boxShadow: l.box ? `${fs * 0.06}px ${fs * 0.08}px 0 ${colors.ink}` : undefined,
              WebkitTextStroke: l.box ? undefined : `${Math.round(fs * 0.14)}px ${colors.ink}`,
              paintOrder: "stroke fill",
              textShadow: l.box ? undefined : layout.textStyle === "extrude" ? extrude(fs) : `0 ${Math.round(fs * 0.07)}px 0 ${colors.ink}`,
            }}
          >
            {l.text}
          </div>
        );
      })}
    </div>
  );
};

const Shade: React.FC<{ side: string; strength: number }> = ({ side, strength }) => {
  if (side === "none") return null;
  const dir = { left: "to right", right: "to left", top: "to bottom", bottom: "to top" }[side];
  return (
    <AbsoluteFill
      style={{ background: `linear-gradient(${dir}, rgba(13,17,23,${strength}) 0%, rgba(13,17,23,${strength * 0.55}) 38%, rgba(13,17,23,0) 70%)` }}
    />
  );
};

const Arrow: React.FC<{ spec: NonNullable<ThumbLayout["arrow"]>; width: number; height: number }> = ({ spec, width, height }) => {
  const [x1, y1] = [spec.from[0] * width, spec.from[1] * height];
  const [x2, y2] = [spec.to[0] * width, spec.to[1] * height];
  const dx = x2 - x1;
  const dy = y2 - y1;
  const len = Math.hypot(dx, dy);
  const cx = (x1 + x2) / 2 - dy * spec.bend;
  const cy = (y1 + y2) / 2 + dx * spec.bend;
  // direção final = tangente no fim da curva
  const tx = x2 - cx;
  const ty = y2 - cy;
  const tl = Math.hypot(tx, ty) || 1;
  const ux = tx / tl;
  const uy = ty / tl;
  const head = Math.max(34, len * 0.22);
  const w = Math.max(14, Math.min(width, height) * 0.028);
  const bx = x2 - ux * head;
  const by = y2 - uy * head;
  const pts = `${x2},${y2} ${bx - uy * head * 0.6},${by + ux * head * 0.6} ${bx + uy * head * 0.6},${by - ux * head * 0.6}`;
  const d = `M ${x1} ${y1} Q ${cx} ${cy} ${bx} ${by}`;
  return (
    <svg width={width} height={height} style={{ position: "absolute", inset: 0 }}>
      <path d={d} stroke={colors.ink} strokeWidth={w + 12} fill="none" strokeLinecap="round" />
      <polygon points={pts} fill={colors.ink} stroke={colors.ink} strokeWidth={12} strokeLinejoin="round" />
      <path d={d} stroke={C(spec.color)} strokeWidth={w} fill="none" strokeLinecap="round" />
      <polygon points={pts} fill={C(spec.color)} />
    </svg>
  );
};

const Host: React.FC<{ spec: NonNullable<ThumbLayout["host"]>; fallback: HostVariant; width: number; height: number }> = ({
  spec,
  fallback,
  width,
  height,
}) => {
  const variant = spec.variant ?? fallback;
  const src = spec.display === "expression" ? hostExpressionSpritePath(variant, spec.expression) : hostMovementSpritePath(variant, spec.movement);
  const h = spec.height * height;
  const w = spec.display === "expression" ? h : (h * 512) / 640;
  return (
    <Img
      src={staticFile(src)}
      style={{
        position: "absolute",
        left: spec.at[0] * width - w / 2,
        top: spec.at[1] * height - h,
        width: w,
        height: h,
        objectFit: "contain",
        transform: `rotate(${spec.rotate}deg)${spec.flip ? " scaleX(-1)" : ""}`,
        filter: spec.outline ? stickerFilter(Math.min(width, height) * 0.008, C(spec.outline)) : "drop-shadow(0 10px 14px rgba(13,17,23,0.6))",
      }}
    />
  );
};

const Badge: React.FC<{ badge: BadgeId; width: number; vertical: boolean }> = ({ badge, width, vertical }) => {
  const fs = vertical ? 44 : 30;
  return (
    <div
      style={{
        position: "absolute",
        left: vertical ? width * 0.07 : 28,
        top: vertical ? 200 : 24,
        fontFamily: fonts.mono,
        fontWeight: 600,
        fontSize: fs,
        letterSpacing: 2,
        color: colors.surface,
        background: "rgba(13,17,23,0.85)",
        border: `3px solid ${colors.primary}`,
        padding: `${fs * 0.15}px ${fs * 0.4}px`,
      }}
    >
      <span style={{ color: colors.primary }}>{badges[badge].slice(0, 3)}</span>
      {badges[badge].slice(3)}
    </div>
  );
};

const LOOK = { natural: "contrast(1.08) saturate(1.1)", vivo: "saturate(1.5) contrast(1.08) brightness(1.05)", seco: "sepia(.55) saturate(1.5) contrast(1.15) brightness(.86)", frio: "saturate(.6) contrast(1.15) brightness(.7) hue-rotate(-12deg)" };
/** antes/depois: duas fotos com divisa inclinada (lado a lado no 16:9, uma sobre a outra no 9:16). */
const Split: React.FC<{ spec: Extract<ThumbVariant["background"], { kind: "split" }>; vertical: boolean }> = ({ spec, vertical }) => {
  const p = (v: number) => `${(v * 100).toFixed(2)}%`;
  const [a, b] = [spec.at + spec.slant, spec.at - spec.slant];
  const e = 0.006;
  const corte = vertical ? `polygon(0 0,100% 0,100% ${p(b)},0 ${p(a)})` : `polygon(0 0,${p(a)} 0,${p(b)} 100%,0 100%)`;
  const faixa = vertical ? `polygon(0 ${p(a - e)},100% ${p(b - e)},100% ${p(b + e)},0 ${p(a + e)})` : `polygon(${p(a - e)} 0,${p(a + e)} 0,${p(b + e)} 100%,${p(b - e)} 100%)`;
  // cada foto ocupa só a sua metade (com folga para a inclinação), para o foco valer dentro dela
  const folga = Math.abs(spec.slant);
  const caixa = (i: number): React.CSSProperties => {
    const [ini, fim] = i === 0 ? [0, spec.at + folga] : [spec.at - folga, 1];
    return vertical ? { position: "absolute", left: 0, width: "100%", top: p(ini), height: p(fim - ini), overflow: "hidden" } : { position: "absolute", top: 0, height: "100%", left: p(ini), width: p(fim - ini), overflow: "hidden" };
  };
  const foto = (i: 0 | 1) => {
    const s = spec.sides[i];
    const f = `${s.focus[0] * 100}% ${s.focus[1] * 100}%`;
    return <div style={caixa(i)}><Img src={staticFile(s.src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: f, transform: `scale(${s.zoom})`, transformOrigin: f, filter: LOOK[s.look] }} /></div>;
  };
  return (
    <AbsoluteFill>
      {foto(1)}
      <AbsoluteFill style={{ clipPath: corte }}>{foto(0)}</AbsoluteFill>
      <AbsoluteFill style={{ clipPath: faixa, background: colors.surface }} />
    </AbsoluteFill>
  );
};

/** raios radiais (estilo cartaz) + brilho central. */
const Burst: React.FC<{ spec: Extract<ThumbVariant["background"], { kind: "burst" }>; width: number; height: number }> = ({ spec, width, height }) => {
  const cx = spec.center[0] * width;
  const cy = spec.center[1] * height;
  const R = Math.hypot(width, height);
  const paths = Array.from({ length: spec.rays }, (_, i) => {
    const a0 = (i / spec.rays) * Math.PI * 2;
    const a1 = a0 + (Math.PI / spec.rays) * 0.9;
    return `M ${cx} ${cy} L ${cx + Math.cos(a0) * R} ${cy + Math.sin(a0) * R} L ${cx + Math.cos(a1) * R} ${cy + Math.sin(a1) * R} Z`;
  });
  return (
    <svg width={width} height={height} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <radialGradient id="burstGlow" cx={spec.center[0]} cy={spec.center[1]} r="0.55">
          <stop offset="0" stopColor={spec.glow} stopOpacity="0.85" />
          <stop offset="0.35" stopColor={spec.glow} stopOpacity="0.25" />
          <stop offset="1" stopColor={spec.glow} stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect width={width} height={height} fill={spec.colors[0]} />
      {paths.map((d, i) => (
        <path key={i} d={d} fill={spec.colors[1]} />
      ))}
      <rect width={width} height={height} fill="url(#burstGlow)" />
    </svg>
  );
};

/** filtro SVG de duotom (sombra → luz). */
const hexRgb = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
const DuotoneFilter: React.FC<{ id: string; colors: [string, string] }> = ({ id, colors: [a, b] }) => {
  const A = hexRgb(a);
  const B = hexRgb(b);
  return (
    <svg width={0} height={0} style={{ position: "absolute" }}>
      <filter id={id} colorInterpolationFilters="sRGB">
        <feColorMatrix type="matrix" values="0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0.33 0.33 0.33 0 0  0 0 0 1 0" />
        <feComponentTransfer>
          <feFuncR type="table" tableValues={`${A[0]} ${B[0]}`} />
          <feFuncG type="table" tableValues={`${A[1]} ${B[1]}`} />
          <feFuncB type="table" tableValues={`${A[2]} ${B[2]}`} />
        </feComponentTransfer>
      </filter>
    </svg>
  );
};

type Fx = ThumbLayout["fx"][number];
const FxLayer: React.FC<{ fx: Fx[]; width: number; height: number }> = ({ fx, width, height }) => {
  if (fx.length === 0) return null;
  const S = Math.min(width, height);
  return (
    <svg width={width} height={height} style={{ position: "absolute", inset: 0 }}>
      {fx.map((f, k) => {
        const cx = f.at[0] * width;
        const cy = f.at[1] * height;
        const col = C(f.color);
        if (f.kind === "speed_lines") {
          const a = (f.angle * Math.PI) / 180;
          const len = f.size * width;
          return (
            <g key={k} opacity={0.85}>
              {Array.from({ length: 14 }, (_, i) => {
                const off = ((i * 37) % 14) / 13 - 0.5;
                const ox = -Math.sin(a) * off * f.size * height * 1.2;
                const oy = Math.cos(a) * off * f.size * height * 1.2;
                const l = len * (0.45 + ((i * 53) % 10) / 18);
                const sx = cx + ox - (Math.cos(a) * l) / 2;
                const sy = cy + oy - (Math.sin(a) * l) / 2;
                return (
                  <line key={i} x1={sx} y1={sy} x2={sx + Math.cos(a) * l} y2={sy + Math.sin(a) * l} stroke={col} strokeWidth={S * (0.006 + ((i * 7) % 4) * 0.003)} strokeLinecap="round" />
                );
              })}
            </g>
          );
        }
        if (f.kind === "impact") {
          const n = 14;
          const R = f.size * S;
          const pts = Array.from({ length: n * 2 }, (_, i) => {
            const r = i % 2 ? R * 0.55 : R * (0.9 + ((i * 13) % 5) * 0.05);
            const a = (i / (n * 2)) * Math.PI * 2;
            return `${cx + Math.cos(a) * r},${cy + Math.sin(a) * r}`;
          }).join(" ");
          return <polygon key={k} points={pts} fill={col} stroke={colors.ink} strokeWidth={S * 0.012} strokeLinejoin="round" />;
        }
        if (f.kind === "circle") {
          const rx = f.size * S;
          return (
            <g key={k}>
              <ellipse cx={cx} cy={cy} rx={rx} ry={rx * 0.82} fill="none" stroke={colors.ink} strokeWidth={S * 0.028} transform={`rotate(-8 ${cx} ${cy})`} />
              <ellipse cx={cx} cy={cy} rx={rx} ry={rx * 0.82} fill="none" stroke={col} strokeWidth={S * 0.016} transform={`rotate(-8 ${cx} ${cy})`} />
            </g>
          );
        }
        // sparkles
        return (
          <g key={k}>
            {[0, 1, 2, 3].map((i) => {
              const r = f.size * S * (i === 0 ? 0.22 : 0.12);
              const x = cx + Math.cos(i * 2.1) * f.size * S * (i === 0 ? 0 : 0.6);
              const y = cy + Math.sin(i * 2.1) * f.size * S * (i === 0 ? 0 : 0.5);
              const d = `M ${x} ${y - r} Q ${x} ${y} ${x + r} ${y} Q ${x} ${y} ${x} ${y + r} Q ${x} ${y} ${x - r} ${y} Q ${x} ${y} ${x} ${y - r} Z`;
              return <path key={i} d={d} fill={col} stroke={colors.ink} strokeWidth={S * 0.004} />;
            })}
          </g>
        );
      })}
    </svg>
  );
};

/** contorno de "adesivo" em volta do recorte 3D (drop-shadows encadeados respeitam o alfa). */
const stickerFilter = (w: number, outline: string, glow?: string) => {
  const dirs = [
    [1, 0],
    [-1, 0],
    [0, 1],
    [0, -1],
    [0.7, 0.7],
    [-0.7, -0.7],
  ];
  const ring = dirs.map(([x, y]) => `drop-shadow(${(x * w).toFixed(1)}px ${(y * w).toFixed(1)}px 0 ${outline})`).join(" ");
  const ink = [
    [1, 0],
    [-1, 0],
    [0, 1],
    [0, -1],
  ]
    .map(([x, y]) => `drop-shadow(${x * 3}px ${y * 3}px 0 ${colors.ink})`)
    .join(" ");
  return `${ring} ${ink} drop-shadow(0 ${w * 1.6}px ${w * 2.2}px rgba(0,0,0,0.55))${glow ? ` drop-shadow(0 0 ${w * 4}px ${glow})` : ""}`;
};

const Inset: React.FC<{ spec: NonNullable<ThumbLayout["inset"]>; width: number; height: number }> = ({ spec, width, height }) => {
  const S = Math.min(width, height);
  const size = spec.size * S * (width > height ? 1 : 1.3);
  const circle = spec.shape === "circle";
  const w = circle ? size : size * 1.25;
  const h = size;
  const pad = circle ? 0 : size * 0.06;
  return (
    <div
      style={{
        position: "absolute",
        left: spec.at[0] * width - w / 2,
        top: spec.at[1] * height - h / 2,
        width: w,
        height: h + (circle ? 0 : pad * 2.5),
        padding: pad,
        background: circle ? undefined : colors.surface,
        borderRadius: circle ? "50%" : 6,
        border: circle ? `${S * 0.016}px solid ${C(spec.ring)}` : undefined,
        outline: circle ? `${S * 0.008}px solid ${colors.ink}` : undefined,
        transform: `rotate(${spec.rotate}deg)`,
        boxShadow: `${S * 0.012}px ${S * 0.016}px 0 ${colors.ink}, 0 ${S * 0.03}px ${S * 0.05}px rgba(0,0,0,0.5)`,
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile(spec.src)}
        style={{
          width: "100%",
          height: circle ? "100%" : h - pad * 2,
          objectFit: "cover",
          borderRadius: circle ? "50%" : 2,
          objectPosition: `${spec.focus[0] * 100}% ${spec.focus[1] * 100}%`,
          transform: `scale(${spec.zoom})`,
          transformOrigin: `${spec.focus[0] * 100}% ${spec.focus[1] * 100}%`,
          filter: "contrast(1.25) brightness(1.05)",
        }}
      />
    </div>
  );
};

export const Thumbnail: React.FC<ThumbnailProps> = ({ resolved }) => {
  const r = resolved as Resolved;
  const { width, height } = THUMB_FORMATS[r.format];
  const vertical = r.format === "9x16";
  const bg = r.variant.background;
  const L = r.layout;
  const bfx = r.variant.backdropFx;
  const hero = r.variant.hero;
  const behind = L.fx.filter((f) => f.kind === "speed_lines" || f.kind === "impact");
  const front = L.fx.filter((f) => f.kind === "sparkles" || f.kind === "circle");
  const duoId = `duo-${r.variant.id}-${r.format}`;
  return (
    <AbsoluteFill style={{ backgroundColor: colors.background }}>
      <AbsoluteFill
        style={{
          filter: bfx ? `blur(${bfx.blur}px) saturate(${bfx.saturate})` : undefined,
          transform: bfx && bfx.blur > 0 ? "scale(1.04)" : undefined,
        }}
      >
        {r.scene ? (
          <ThreeSceneView scene={r.scene} sfx={[]} defaultHostVariant={r.hostVariant} />
        ) : bg.kind === "image" ? (
          <>
            {bg.duotone && <DuotoneFilter id={duoId} colors={bg.duotone} />}
            <Img
              src={staticFile(bg.src)}
              style={{
                width: "100%",
                height: "100%",
                objectFit: "cover",
                objectPosition: `${bg.focus[0] * 100}% ${bg.focus[1] * 100}%`,
                transform: `scale(${bg.zoom})`,
                transformOrigin: `${bg.focus[0] * 100}% ${bg.focus[1] * 100}%`,
                filter: bg.duotone ? `url(#${duoId})` : bg.grayscale ? "grayscale(1) contrast(1.15)" : "contrast(1.08) saturate(1.1)",
              }}
            />
          </>
        ) : bg.kind === "split" ? (
          <Split spec={bg} vertical={vertical} />
        ) : bg.kind === "burst" ? (
          <Burst spec={bg} width={width} height={height} />
        ) : null}
      </AbsoluteFill>
      {bfx && bfx.darken > 0 && <AbsoluteFill style={{ background: `rgba(13,17,23,${bfx.darken})` }} />}
      {L.shade && <Shade side={L.shade.side} strength={L.shade.strength} />}
      <FxLayer fx={behind} width={width} height={height} />
      {r.heroScene && hero && (
        <AbsoluteFill style={{ transform: `rotate(${hero.tilt}deg)`, filter: stickerFilter(hero.outlineWidth * (vertical ? 1.3 : 1), C(hero.outline), hero.glow ? C(hero.glow) : undefined) }}>
          <ThreeSceneView scene={r.heroScene} sfx={[]} defaultHostVariant={r.hostVariant} layer="hero" heroIds={hero.ids} rimColor={hero.rim} />
        </AbsoluteFill>
      )}
      {L.inset && <Inset spec={L.inset} width={width} height={height} />}
      {L.host && <Host spec={L.host} fallback={r.hostVariant} width={width} height={height} />}
      <FxLayer fx={front} width={width} height={height} />
      {L.arrow && <Arrow spec={L.arrow} width={width} height={height} />}
      <Headline lines={r.variant.lines} tag={r.variant.tag} layout={L} width={width} height={height} vertical={vertical} />
      {L.badge && <Badge badge={r.badge} width={width} vertical={vertical} />}
      {L.vignette > 0 && (
        <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,${L.vignette}) 100%)` }} />
      )}
    </AbsoluteFill>
  );
};
