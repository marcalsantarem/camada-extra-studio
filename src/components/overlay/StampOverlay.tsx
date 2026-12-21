import { useCurrentFrame, useVideoConfig } from "remotion";
import type { StampSpec } from "../../schema/storyboard.types";
import { colors, fonts } from "../../theme/tokens";
import { clamp01, easings } from "../../lib/time";
import { uiScale } from "../../theme/uiScale";

/**
 * Carimbos que batem na tela: entram grandes e "esmagam" até o tamanho final em ~160ms,
 * com tremida curta e textura de tinta falhada (SVG turbulence, determinística).
 */
export const StampOverlay: React.FC<{ stamps: StampSpec[]; sceneEnds: number[] }> = ({ stamps, sceneEnds }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const sx = uiScale(width, height);
  return (
    <>
      <svg width={0} height={0} style={{ position: "absolute" }}>
        <filter id="stamp-ink">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={7} result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.85 1.45" result="mask" />
          <feComposite in="SourceGraphic" in2="mask" operator="in" result="ink" />
          <feTurbulence type="turbulence" baseFrequency="0.035" numOctaves={1} seed={3} result="w" />
          <feDisplacementMap in="ink" in2="w" scale={5} />
        </filter>
      </svg>
      {stamps.map((s, i) => {
        const end = s.toMs ?? sceneEnds.find((e) => e > s.atMs) ?? Infinity;
        if (ms < s.atMs || ms > end) return null;
        const t = clamp01((ms - s.atMs) / 160);
        const scale = 2.3 - 1.3 * easings.out(t);
        const shake = t >= 1 && ms - s.atMs < 260 ? Math.sin((ms - s.atMs) / 18) * 4 * sx : 0;
        const c = colors[s.color];
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: s.x * width,
              top: s.y * height,
              transform: `translate(-50%, -50%) translate(${shake}px, 0) rotate(${s.rotation}deg) scale(${scale})`,
              opacity: Math.min(1, t * 2.5),
              filter: `drop-shadow(0 ${6 * sx}px ${10 * sx}px rgba(13,17,23,0.55))`,
            }}
          >
            <div style={{ filter: "url(#stamp-ink)" }}>
            <div
              style={{
                fontFamily: fonts.heading,
                fontWeight: 700,
                fontSize: s.size * sx,
                lineHeight: 1.05,
                letterSpacing: 4 * sx,
                color: c,
                border: `${10 * sx}px solid ${c}`,
                outline: `${4 * sx}px solid ${c}`,
                outlineOffset: `${6 * sx}px`,
                padding: `${10 * sx}px ${26 * sx}px`,
                whiteSpace: "pre",
                textAlign: "center",
                textTransform: "uppercase",
                background: "rgba(244,239,230,0.82)",
              }}
            >
              {s.text}
            </div>
            </div>
          </div>
        );
      })}
    </>
  );
};
