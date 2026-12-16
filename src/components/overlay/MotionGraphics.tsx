import { useCurrentFrame, useVideoConfig } from "remotion";
import type { GraphicSpec } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { clamp01, easings, segmentAt } from "../../lib/time";

/**
 * Motion graphics 2D (contadores, cartelas, barra de mistura, números, barras, setas).
 * Todos entram com "pop" (escala + overshoot) e saem com encolhida rápida de 160ms.
 * Estética: caixas off-white com contorno de tinta grosso e sombra dura (mesmo traço dos personagens).
 */
const INK = colors.ink;
const tok = (c: string) => (c in colors ? colors[c as keyof typeof colors] : c);

function popIn(ms: number, start: number, end: number) {
  const tin = clamp01((ms - start) / 220);
  const tout = clamp01((end - ms) / 160);
  const over = tin < 1 ? 1 + Math.sin(tin * Math.PI) * 0.12 : 1;
  return { s: easings.out(tin) * over * easings.out(tout), o: Math.min(1, tin * 3) * tout };
}

const fmt = (v: number, d: number) =>
  v.toLocaleString("pt-BR", { minimumFractionDigits: d, maximumFractionDigits: d });

export const MotionGraphics: React.FC<{ graphics: GraphicSpec[] }> = ({ graphics }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const sx = width / 1080;
  const box = (extra: React.CSSProperties = {}): React.CSSProperties => ({
    background: colors.surface,
    border: `${7 * sx}px solid ${INK}`,
    borderRadius: 18 * sx,
    boxShadow: `${10 * sx}px ${12 * sx}px 0 ${INK}`,
    ...extra,
  });

  return (
    <>
      {graphics.map((g, i) => {
        if (ms < g.startMs || ms > g.endMs) return null;
        const { s, o } = popIn(ms, g.startMs, g.endMs);
        const wrap = (child: React.ReactNode, x = 0.5, origin = "50% 50%") => (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x * width,
              top: g.y * height,
              transform: `translate(-50%, -50%) scale(${s})`,
              transformOrigin: origin,
              opacity: o,
            }}
          >
            {child}
          </div>
        );

        switch (g.kind) {
          case "year_counter": {
            const t = easings.inOut(clamp01((ms - g.startMs) / g.countMs));
            const v = Math.round(g.from + (g.to - g.from) * t);
            const settled = t >= 1;
            const digits = String(v).split("");
            const jitter = settled ? 0 : Math.sin(ms / 23) * 3 * sx;
            return wrap(
              <div style={{ textAlign: "center" }}>
                <div style={{ display: "flex", gap: 10 * sx, justifyContent: "center", transform: `translateY(${jitter}px)` }}>
                  {digits.map((d, k) => (
                    <div
                      key={k}
                      style={box({
                        width: 150 * sx,
                        height: 200 * sx,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        fontFamily: fonts.mono,
                        fontWeight: 600,
                        fontSize: 160 * sx,
                        color: settled ? colors.primary : INK,
                        background: settled ? colors.surface : "#E7E1D4",
                        boxShadow: `${8 * sx}px ${10 * sx}px 0 ${INK}`,
                      })}
                    >
                      {d}
                    </div>
                  ))}
                </div>
                {g.label && (
                  <div
                    style={{
                      marginTop: 26 * sx,
                      fontFamily: fonts.heading,
                      fontWeight: 700,
                      fontSize: 52 * sx,
                      color: colors.surface,
                      WebkitTextStroke: `${10 * sx}px ${INK}`,
                      paintOrder: "stroke fill",
                      letterSpacing: 2 * sx,
                    }}
                  >
                    {g.label}
                  </div>
                )}
              </div>,
            );
          }
          case "title_card": {
            const c = tok(g.color);
            return wrap(
              <div style={{ textAlign: "center", transform: "rotate(-3deg)" }}>
                <div
                  style={box({
                    background: c,
                    padding: `${14 * sx}px ${40 * sx}px`,
                    fontFamily: fonts.heading,
                    fontWeight: 700,
                    fontSize: 104 * sx,
                    lineHeight: 1,
                    color: colors.surface,
                    WebkitTextStroke: `${3 * sx}px ${INK}`,
                    whiteSpace: "pre",
                  })}
                >
                  {g.title}
                </div>
                {g.subtitle && (
                  <div
                    style={box({
                      display: "inline-block",
                      marginTop: 18 * sx,
                      padding: `${8 * sx}px ${26 * sx}px`,
                      fontFamily: fonts.mono,
                      fontWeight: 600,
                      fontSize: 44 * sx,
                      color: INK,
                      transform: "rotate(4deg)",
                    })}
                  >
                    {g.subtitle}
                  </div>
                )}
              </div>,
            );
          }
          case "volume": {
            // OSD de TV: rótulo + 10 tracinhos verdes; o nível anda entre as keys
            const { a, b, t } = segmentAt(g.keys, ms, () => easings.inOut);
            const v = a.value + (b.value - a.value) * t;
            const lit = Math.round(v);
            const mute = lit <= 0;
            return wrap(
              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  gap: 22 * sx,
                  padding: `${18 * sx}px ${30 * sx}px`,
                  background: "rgba(8,10,14,0.88)",
                  border: `${5 * sx}px solid ${INK}`,
                  borderRadius: 14 * sx,
                  boxShadow: `${8 * sx}px ${10 * sx}px 0 ${INK}`,
                  fontFamily: fonts.mono,
                }}
              >
                <div style={{ fontSize: 58 * sx, fontWeight: 700, color: g.color, letterSpacing: 4 * sx, textShadow: `0 0 ${14 * sx}px ${g.color}` }}>
                  {g.label}
                </div>
                <div style={{ display: "flex", gap: 9 * sx, alignItems: "flex-end" }}>
                  {Array.from({ length: 10 }, (_, k) => (
                    <div
                      key={k}
                      style={{
                        width: 26 * sx,
                        height: (34 + k * 5) * sx,
                        background: k < lit ? g.color : "rgba(255,255,255,0.14)",
                        boxShadow: k < lit ? `0 0 ${10 * sx}px ${g.color}` : "none",
                      }}
                    />
                  ))}
                </div>
                <div style={{ fontSize: 52 * sx, fontWeight: 700, color: mute ? "#EF4444" : colors.surface, minWidth: 90 * sx, textAlign: "right" }}>
                  {mute ? "MUDO" : String(lit).padStart(2, "0")}
                </div>
              </div>,
            );
          }
          case "mix_bar": {
            const { a, b, t } = segmentAt(g.keys, ms, () => easings.inOut);
            const v = a.value + (b.value - a.value) * t;
            const W = 820 * sx;
            const H = 96 * sx;
            const pct = (x: number) => `${Math.round(x * 100)}%`;
            return wrap(
              <div style={{ width: W }}>
                {g.title && (
                  <div
                    style={{
                      textAlign: "center",
                      marginBottom: 16 * sx,
                      fontFamily: fonts.heading,
                      fontWeight: 700,
                      fontSize: 50 * sx,
                      color: colors.surface,
                      WebkitTextStroke: `${10 * sx}px ${INK}`,
                      paintOrder: "stroke fill",
                    }}
                  >
                    {g.title}
                  </div>
                )}
                <div style={box({ position: "relative", height: H, overflow: "hidden", padding: 0 })}>
                  <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: `${v * 100}%`, background: g.left.color }} />
                  <div style={{ position: "absolute", right: 0, top: 0, bottom: 0, width: `${(1 - v) * 100}%`, background: g.right.color }} />
                  {/* divisor */}
                  <div
                    style={{
                      position: "absolute",
                      left: `calc(${v * 100}% - ${4 * sx}px)`,
                      top: 0,
                      bottom: 0,
                      width: 8 * sx,
                      background: INK,
                    }}
                  />
                  {/* brilho */}
                  <div
                    style={{
                      position: "absolute",
                      left: 0,
                      right: 0,
                      top: 6 * sx,
                      height: 16 * sx,
                      background: "rgba(255,255,255,0.35)",
                      borderRadius: 8 * sx,
                      margin: `0 ${12 * sx}px`,
                    }}
                  />
                </div>
                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    marginTop: 14 * sx,
                    fontFamily: fonts.heading,
                    fontWeight: 700,
                    fontSize: 46 * sx,
                    color: colors.surface,
                    WebkitTextStroke: `${9 * sx}px ${INK}`,
                    paintOrder: "stroke fill",
                  }}
                >
                  <span>
                    {g.left.label} {pct(v)}
                  </span>
                  <span>
                    {pct(1 - v)} {g.right.label}
                  </span>
                </div>
              </div>,
            );
          }
          case "stat": {
            const t = easings.out(clamp01((ms - g.startMs) / g.countMs));
            const v = g.value * t;
            const c = tok(g.color);
            return wrap(
              <div style={box({ padding: `${18 * sx}px ${44 * sx}px`, textAlign: "center", transform: "rotate(-2deg)" })}>
                <div style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 132 * sx, lineHeight: 1, color: c, WebkitTextStroke: `${3 * sx}px ${INK}` }}>
                  {g.prefix}
                  {fmt(v, g.decimals)}
                  {g.suffix}
                </div>
                <div style={{ fontFamily: fonts.body, fontWeight: 500, fontSize: 40 * sx, color: INK, marginTop: 6 * sx }}>{g.label}</div>
              </div>,
            );
          }
          case "bars": {
            const W = 760 * sx;
            return wrap(
              <div style={box({ width: W, padding: `${24 * sx}px ${30 * sx}px` })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 46 * sx, color: INK, marginBottom: 14 * sx }}>{g.title}</div>
                )}
                {g.items.map((it, k) => {
                  const start = it.atMs ?? g.startMs + 150 + k * 260;
                  const t = easings.out(clamp01((ms - start) / 600));
                  const frac = (it.value / g.max) * t;
                  const show = ms >= start;
                  return (
                    <div key={k} style={{ display: "flex", alignItems: "center", gap: 18 * sx, margin: `${12 * sx}px 0` }}>
                      <div style={{ width: 130 * sx, fontFamily: fonts.mono, fontWeight: 600, fontSize: 40 * sx, color: INK }}>{it.label}</div>
                      <div style={{ flex: 1, height: 64 * sx, position: "relative" }}>
                        <div
                          style={{
                            position: "absolute",
                            left: 0,
                            top: 0,
                            bottom: 0,
                            width: `${Math.max(frac * 100, show ? 2 : 0)}%`,
                            background: it.color ?? colors.primary,
                            border: `${5 * sx}px solid ${INK}`,
                            borderRadius: 10 * sx,
                          }}
                        />
                      </div>
                      <div
                        style={{
                          width: 150 * sx,
                          textAlign: "right",
                          fontFamily: fonts.heading,
                          fontWeight: 700,
                          fontSize: 50 * sx,
                          color: INK,
                          opacity: show ? 1 : 0,
                        }}
                      >
                        {fmt(it.value * t, 0)}
                        {g.suffix}
                      </div>
                    </div>
                  );
                })}
              </div>,
            );
          }
          case "callout": {
            // rótulo + seta até (x, targetY)
            const tx = g.x * width;
            const ty = g.targetY * height;
            const lx = g.side === "right" ? tx + 120 * sx : tx - 120 * sx;
            const ly = g.y * height;
            const draw = clamp01((ms - g.startMs) / 260);
            const ex = lx + (tx - lx) * draw;
            const ey = ly + (ty - ly) * draw;
            const ang = Math.atan2(ty - ly, tx - lx);
            const ah = 30 * sx;
            return (
              <div key={i} style={{ position: "absolute", inset: 0, opacity: o }}>
                <svg width={width} height={height} style={{ position: "absolute", inset: 0 }}>
                  <line x1={lx} y1={ly} x2={ex} y2={ey} stroke={INK} strokeWidth={16 * sx} strokeLinecap="round" />
                  <line x1={lx} y1={ly} x2={ex} y2={ey} stroke={colors.accent} strokeWidth={8 * sx} strokeLinecap="round" />
                  {draw >= 1 && (
                    <polygon
                      points={`${tx},${ty} ${tx - ah * Math.cos(ang - 0.5)},${ty - ah * Math.sin(ang - 0.5)} ${tx - ah * Math.cos(ang + 0.5)},${ty - ah * Math.sin(ang + 0.5)}`}
                      fill={colors.accent}
                      stroke={INK}
                      strokeWidth={5 * sx}
                      strokeLinejoin="round"
                    />
                  )}
                </svg>
                <div
                  style={{
                    position: "absolute",
                    left: lx,
                    top: ly,
                    transform: `translate(${g.side === "right" ? "0" : "-100%"}, -50%) scale(${s})`,
                    transformOrigin: g.side === "right" ? "0% 50%" : "100% 50%",
                    ...box({ padding: `${10 * sx}px ${24 * sx}px`, background: colors.accent }),
                    fontFamily: fonts.heading,
                    fontWeight: 700,
                    fontSize: 46 * sx,
                    color: INK,
                    whiteSpace: "pre",
                  }}
                >
                  {g.text}
                </div>
              </div>
            );
          }
        }
      })}
    </>
  );
};
