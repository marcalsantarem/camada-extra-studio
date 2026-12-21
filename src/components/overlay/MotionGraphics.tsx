import { useCurrentFrame, useVideoConfig } from "remotion";
import type { GraphicSpec } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { clamp01, easings, segmentAt } from "../../lib/time";
import { uiScale } from "../../theme/uiScale";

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
  const sx = uiScale(width, height);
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
        const wrap = (child: React.ReactNode, x = g.cx ?? 0.5, origin = "50% 50%") => (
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
          case "line_draw": {
            // desenho traço a traço: cada path aparece em drawMs (pathLength normalizado), depois o preenchimento
            const W = g.width * width;
            const [vw, vh] = g.viewBox;
            const H = (W * vh) / vw;
            const step = 380;
            return wrap(
              <div style={box({ padding: `${20 * sx}px ${24 * sx}px`, background: g.dark ? "rgba(13,17,23,0.92)" : colors.surface })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 32 * sx, color: g.dark ? colors.accent : INK, letterSpacing: 2 * sx, marginBottom: 12 * sx, textAlign: "center" }}>
                    {g.title}
                  </div>
                )}
                <svg width={W} height={H} viewBox={`0 0 ${vw} ${vh}`} style={{ display: "block", overflow: "visible" }}>
                  {g.paths.map((pth, k) => {
                    const t0 = pth.atMs ?? g.startMs + 120 + k * step;
                    const t = easings.inOut(clamp01((ms - t0) / Math.max(1, pth.drawMs)));
                    const f = pth.fill ? clamp01((ms - t0 - pth.drawMs) / 220) : 0;
                    if (t <= 0) return null;
                    return (
                      <path
                        key={k}
                        d={pth.d}
                        pathLength={1}
                        fill={pth.fill ?? "none"}
                        fillOpacity={f}
                        stroke={tok(pth.color)}
                        strokeWidth={pth.strokeWidth}
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeDasharray="1 1"
                        strokeDashoffset={1 - t}
                        style={{ filter: g.dark ? `drop-shadow(0 0 ${3 * sx}px ${tok(pth.color)})` : undefined }}
                      />
                    );
                  })}
                  {g.labels.map((l, k) => {
                    const t0 = l.atMs ?? g.startMs + 300 + k * 200;
                    const lt = easings.out(clamp01((ms - t0) / 200));
                    if (lt <= 0) return null;
                    return (
                      <text
                        key={`l${k}`}
                        x={l.x}
                        y={l.y}
                        textAnchor="middle"
                        dominantBaseline="middle"
                        fontFamily={fonts.heading}
                        fontWeight={700}
                        fontSize={vw * 0.07}
                        fill={l.color ? tok(l.color) : g.dark ? colors.surface : INK}
                        opacity={lt}
                        style={{ paintOrder: "stroke", stroke: g.dark ? "#0D1117" : colors.surface, strokeWidth: vw * 0.012 }}
                      >
                        {l.text}
                      </text>
                    );
                  })}
                </svg>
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
            const startV = g.keys[0].value;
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
                  {/* ghost tracejado do ponto de partida */}
                  {Math.abs(v - startV) > 0.03 && (
                    <div
                      style={{
                        position: "absolute",
                        left: `${startV * 100}%`,
                        top: 0,
                        bottom: 0,
                        borderLeft: `${4 * sx}px dashed rgba(13,17,23,0.45)`,
                      }}
                    />
                  )}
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
            const holdPulse = t >= 1 ? 1 + Math.sin(((ms - g.startMs - g.countMs) / 1000) * 5) * 0.015 : 1;
            return wrap(
              <div style={box({ padding: `${18 * sx}px ${44 * sx}px`, textAlign: "center", transform: `rotate(-2deg) scale(${holdPulse})` })}>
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
          case "flow_nodes": {
            // Flowing paths (#15): pulsos percorrem os conectores e acendem cada nó com resposta de anel
            const W = 820 * sx;
            const accent = tok(g.accentColor);
            const n = g.nodes.length;
            const stepMs = 340;
            const wavePhase = ((ms - g.startMs) % 1800) / 1800;
            // fonte encolhe para todos os nós caberem no cartão (antes o último vazava pela borda)
            const chars = g.nodes.reduce((a, nd) => a + nd.label.length, 0);
            const avail = W - 52 * sx - n * 44 * sx - (n - 1) * 40 * sx;
            const nodeFont = Math.min((n >= 4 ? 30 : 36) * sx, avail / Math.max(1, chars * 0.6));
            return wrap(
              <div style={box({ width: W, padding: `${22 * sx}px ${26 * sx}px`, background: "rgba(13,17,23,0.92)" })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 32 * sx, color: colors.accent, letterSpacing: 2 * sx, marginBottom: 18 * sx, textAlign: "center" }}>
                    {g.title}
                  </div>
                )}
                <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 6 * sx }}>
                  {g.nodes.map((node, k) => {
                    const tAt = node.atMs ?? g.startMs + 140 + k * stepMs;
                    const lit = easings.out(clamp01((ms - tAt) / 260));
                    const nodeCol = node.color ? tok(node.color) : k === n - 1 ? colors.primary : accent;
                    const pulse = lit >= 1 ? 0.5 + 0.5 * Math.sin((wavePhase * Math.PI * 2) - k * 1.1) : 0;
                    const lineT = k < n - 1 ? easings.inOut(clamp01((ms - (tAt + 120)) / 240)) : 0;
                    return (
                      <div key={k} style={{ display: "flex", alignItems: "center", flex: k < n - 1 ? 1 : 0 }}>
                        <div
                          style={{
                            position: "relative",
                            padding: `${12 * sx}px ${18 * sx}px`,
                            borderRadius: 14 * sx,
                            background: lit > 0.2 ? nodeCol : "rgba(244,239,230,0.12)",
                            border: `${4 * sx}px solid ${lit > 0.2 ? colors.surface : "rgba(244,239,230,0.3)"}`,
                            boxShadow: lit > 0.5 ? `0 0 ${(12 + pulse * 10) * sx}px ${nodeCol}` : "none",
                            fontFamily: fonts.heading,
                            fontWeight: 700,
                            fontSize: nodeFont,
                            color: lit > 0.2 ? colors.ink : colors.surface,
                            whiteSpace: "nowrap",
                            transform: `scale(${0.92 + 0.08 * lit})`,
                          }}
                        >
                          {node.label}
                        </div>
                        {k < n - 1 && (
                          <div style={{ flex: 1, height: 10 * sx, margin: `0 ${6 * sx}px`, position: "relative", minWidth: 28 * sx }}>
                            <div style={{ position: "absolute", left: 0, right: 0, top: 3 * sx, height: 4 * sx, background: "rgba(244,239,230,0.2)", borderRadius: 2 * sx }} />
                            <div
                              style={{
                                position: "absolute",
                                left: 0,
                                top: 2 * sx,
                                height: 6 * sx,
                                width: `${lineT * 100}%`,
                                background: accent,
                                borderRadius: 3 * sx,
                                boxShadow: `0 0 ${8 * sx}px ${accent}`,
                              }}
                            />
                            {lineT > 0 && lineT < 1 && (
                              <div
                                style={{
                                  position: "absolute",
                                  left: `${lineT * 100}%`,
                                  top: -1 * sx,
                                  width: 12 * sx,
                                  height: 12 * sx,
                                  borderRadius: "50%",
                                  background: colors.surface,
                                  transform: "translateX(-50%)",
                                }}
                              />
                            )}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>,
            );
          }
          case "before_after": {
            // Vox Before/After: mesmo card com virada limpa de chip temporal/estado
            const W = 780 * sx;
            const sw = g.switchAtMs ?? g.startMs + Math.round((g.endMs - g.startMs) * 0.45);
            const flipT = easings.inOut(clamp01((ms - sw) / 360));
            const isAfter = flipT >= 0.5;
            const active = isAfter ? g.after : g.before;
            const scaleY = Math.max(0.08, Math.abs(Math.cos(flipT * Math.PI)));
            return wrap(
              <div style={box({ width: W, padding: `${22 * sx}px ${30 * sx}px`, textAlign: "center" })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 32 * sx, color: INK, opacity: 0.72, marginBottom: 12 * sx }}>
                    {g.title}
                  </div>
                )}
                <div style={{ display: "flex", justifyContent: "center", gap: 14 * sx, marginBottom: 16 * sx }}>
                  {[
                    { item: g.before, on: !isAfter },
                    { item: g.after, on: isAfter },
                  ].map(({ item, on }, idx) => (
                    <div
                      key={idx}
                      style={{
                        padding: `${6 * sx}px ${20 * sx}px`,
                        borderRadius: 10 * sx,
                        border: `${4 * sx}px solid ${INK}`,
                        background: on ? tok(item.color) : "#E5DFD2",
                        color: on ? colors.surface : INK,
                        fontFamily: fonts.mono,
                        fontWeight: 600,
                        fontSize: 34 * sx,
                        opacity: on ? 1 : 0.55,
                      }}
                    >
                      {item.label}
                    </div>
                  ))}
                </div>
                <div
                  style={{
                    transform: `scaleY(${scaleY})`,
                    fontFamily: fonts.heading,
                    fontWeight: 700,
                    fontSize: 78 * sx,
                    lineHeight: 1.05,
                    color: tok(active.color),
                    WebkitTextStroke: `${2.5 * sx}px ${INK}`,
                    paintOrder: "stroke fill",
                  }}
                >
                  {active.value}
                </div>
              </div>,
            );
          }
          case "chart_morph": {
            // Chart morph (#05): barras se afinam em cascata e viram linha contínua pelos mesmos valores
            const W = 780 * sx;
            const plotW = 680 * sx;
            const plotH = 220 * sx;
            const accent = tok(g.accentColor);
            const maxVal = Math.max(...g.items.map((it) => it.value), 1);
            const morphStart = g.morphAtMs ?? g.startMs + 650;
            const morphT = easings.inOut(clamp01((ms - morphStart) / 650));
            const lineDraw = easings.out(clamp01((ms - (morphStart + 220)) / 520));
            const n = g.items.length;
            const pts = g.items.map((it, k) => {
              const x = (plotW / (n + 1)) * (k + 1);
              const grow = easings.out(clamp01((ms - (g.startMs + 100 + k * 70)) / 360));
              const h = (it.value / maxVal) * (plotH - 36 * sx) * grow;
              const y = plotH - h;
              return { x, y, h, it };
            });
            const pathD = pts.map((p, k) => `${k === 0 ? "M" : "L"} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(" ");
            const last = pts[pts.length - 1];
            return wrap(
              <div style={box({ width: W, padding: `${22 * sx}px ${32 * sx}px` })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 42 * sx, color: INK, marginBottom: 12 * sx }}>
                    {g.title}
                  </div>
                )}
                <svg width={plotW} height={plotH + 46 * sx} style={{ display: "block", margin: "0 auto", overflow: "visible" }}>
                  {/* linha de base */}
                  <line x1={0} y1={plotH} x2={plotW} y2={plotH} stroke={INK} strokeWidth={4 * sx} />
                  {/* barras afinando até virar haste guia */}
                  {pts.map((p, k) => {
                    const barW = Math.max(4 * sx, (54 * sx) * (1 - morphT * 0.92));
                    return (
                      <g key={k}>
                        <rect
                          x={p.x - barW / 2}
                          y={p.y}
                          width={barW}
                          height={Math.max(0, p.h)}
                          rx={6 * sx * (1 - morphT)}
                          fill={k === n - 1 ? accent : colors.secondary}
                          stroke={INK}
                          strokeWidth={(4 * (1 - morphT * 0.6)) * sx}
                          opacity={1 - morphT * 0.55}
                        />
                        <text
                          x={p.x}
                          y={plotH + 34 * sx}
                          textAnchor="middle"
                          fontFamily={fonts.mono}
                          fontWeight={600}
                          fontSize={28 * sx}
                          fill={INK}
                        >
                          {p.it.label}
                        </text>
                      </g>
                    );
                  })}
                  {/* linha desenhada pelos mesmos topos */}
                  {lineDraw > 0 && (
                    <path
                      d={pathD}
                      fill="none"
                      stroke={accent}
                      strokeWidth={9 * sx}
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      pathLength={1}
                      strokeDasharray={1}
                      strokeDashoffset={1 - lineDraw}
                    />
                  )}
                  {/* pontos da curva */}
                  {lineDraw > 0.1 &&
                    pts.map((p, k) => {
                      const dotOn = lineDraw >= k / Math.max(1, n - 1);
                      if (!dotOn) return null;
                      const isLast = k === n - 1;
                      return (
                        <circle
                          key={`d-${k}`}
                          cx={p.x}
                          cy={p.y}
                          r={(isLast ? 13 : 9) * sx}
                          fill={isLast ? accent : colors.surface}
                          stroke={INK}
                          strokeWidth={4 * sx}
                        />
                      );
                    })}
                  {/* tag do valor final */}
                  {lineDraw >= 0.95 && (
                    <g transform={`translate(${last.x}, ${Math.max(18 * sx, last.y - 26 * sx)})`}>
                      <rect x={-52 * sx} y={-26 * sx} width={104 * sx} height={42 * sx} rx={8 * sx} fill={accent} stroke={INK} strokeWidth={4 * sx} />
                      <text x={0} y={6 * sx} textAnchor="middle" fontFamily={fonts.heading} fontWeight={700} fontSize={30 * sx} fill={colors.surface}>
                        {fmt(last.it.value, 0)}
                        {g.suffix}
                      </text>
                    </g>
                  )}
                </svg>
              </div>,
            );
          }
          case "pattern_grid": {
            // Vox Grid: grade simétrica onde todos são iguais, exceto a exceção destacada
            const W = 740 * sx;
            const cols = g.total <= 6 ? g.total : g.total <= 12 ? 4 : 5;
            const hiColor = tok(g.highlightColor);
            const hlStart = g.startMs + 420;
            return wrap(
              <div style={box({ width: W, padding: `${22 * sx}px ${28 * sx}px`, textAlign: "center" })}>
                {g.title && (
                  <div style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 42 * sx, color: INK, marginBottom: 16 * sx }}>
                    {g.title}
                  </div>
                )}
                <div
                  style={{
                    display: "grid",
                    gridTemplateColumns: `repeat(${cols}, 1fr)`,
                    gap: 12 * sx,
                    maxWidth: 620 * sx,
                    margin: "0 auto",
                  }}
                >
                  {Array.from({ length: g.total }, (_, k) => {
                    const inT = easings.out(clamp01((ms - (g.startMs + 80 + k * 28)) / 200));
                    const isHi = k >= g.total - g.highlightCount;
                    const hiT = isHi ? easings.out(clamp01((ms - hlStart) / 280)) : 0;
                    const pulse = isHi && hiT >= 1 ? 1 + Math.sin(((ms - hlStart) / 1000) * 6) * 0.05 : 1;
                    return (
                      <div
                        key={k}
                        style={{
                          height: (g.total > 15 ? 48 : 66) * sx,
                          borderRadius: 10 * sx,
                          border: `${4 * sx}px solid ${INK}`,
                          background: isHi && hiT > 0.2 ? hiColor : "#D6CFC2",
                          transform: `scale(${inT * (isHi ? (1 + 0.08 * hiT) * pulse : 1)})`,
                          boxShadow: isHi && hiT > 0.3 ? `0 0 ${14 * sx}px ${hiColor}` : "none",
                        }}
                      />
                    );
                  })}
                </div>
                {g.highlightLabel && ms >= hlStart && (
                  <div
                    style={{
                      marginTop: 16 * sx,
                      display: "inline-block",
                      padding: `${6 * sx}px ${20 * sx}px`,
                      borderRadius: 10 * sx,
                      background: hiColor,
                      border: `${4 * sx}px solid ${INK}`,
                      fontFamily: fonts.mono,
                      fontWeight: 600,
                      fontSize: 34 * sx,
                      color: colors.surface,
                    }}
                  >
                    {g.highlightLabel}
                  </div>
                )}
              </div>,
            );
          }
          case "layer_stack": {
            // Perspective shift (#13): camadas planas se separam em profundidade revelando a "Camada Extra"
            const W = 760 * sx;
            const spreadStart = g.spreadAtMs ?? g.startMs + 260;
            const sp = easings.inOut(clamp01((ms - spreadStart) / 550));
            const breathe = sp >= 1 ? Math.sin(((ms - spreadStart) / 1000) * 2.8) * 6 * sx : 0;
            const n = g.layers.length;
            return wrap(
              <div style={{ width: W, textAlign: "center" }}>
                {g.title && (
                  <div
                    style={{
                      fontFamily: fonts.heading,
                      fontWeight: 700,
                      fontSize: 48 * sx,
                      color: colors.surface,
                      WebkitTextStroke: `${9 * sx}px ${INK}`,
                      paintOrder: "stroke fill",
                      marginBottom: 14 * sx,
                    }}
                  >
                    {g.title}
                  </div>
                )}
                <div style={{ position: "relative", height: (140 + (n - 1) * 95) * sx }}>
                  {g.layers.map((layer, k) => {
                    const lag = easings.out(clamp01((ms - (spreadStart + k * 90)) / 480));
                    const col = layer.color ? tok(layer.color) : k === n - 1 ? colors.primary : k === 0 ? colors.surface : colors.secondary;
                    const dy = k * 88 * sx * lag + (k === n - 1 ? breathe : 0);
                    const dx = (k - (n - 1) / 2) * 26 * sx * lag;
                    const isDarkBg = col === colors.primary || col === colors.background;
                    return (
                      <div
                        key={k}
                        style={{
                          position: "absolute",
                          left: "50%",
                          top: 16 * sx + dy,
                          width: 640 * sx,
                          transform: `translateX(calc(-50% + ${dx}px)) skewX(${-12 * lag}deg) rotate(${-2 * lag}deg)`,
                          ...box({
                            background: col,
                            padding: `${16 * sx}px ${26 * sx}px`,
                            display: "flex",
                            justifyContent: "space-between",
                            alignItems: "center",
                          }),
                        }}
                      >
                        <span style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: 40 * sx, color: isDarkBg ? colors.surface : INK }}>
                          {layer.label}
                        </span>
                        {layer.detail && (
                          <span style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: 30 * sx, color: isDarkBg ? colors.surface : INK, opacity: 0.85 }}>
                            {layer.detail}
                          </span>
                        )}
                      </div>
                    );
                  })}
                </div>
              </div>,
            );
          }
        }
      })}
    </>
  );
};
