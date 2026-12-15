import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { colors } from "../../theme/tokens";
import { clamp01, easings } from "../../lib/time";

/**
 * Transição assinatura: faixas diagonais vermelho (#EF4444) e off-white (#F4EFE6),
 * inspiradas no logo de @camadaextratv. Cobre a tela inteira no frame do meio,
 * onde acontece a troca de cena. Usar dentro de <Sequence durationInFrames={durationInFrames}>.
 */
export const LayerWipeTransition: React.FC<{ durationInFrames: number }> = ({ durationInFrames }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const diag = Math.hypot(width, height);
  const bands = [
    { color: colors.primary, w: 0.55, delay: 0 },
    { color: colors.surface, w: 0.35, delay: 0.08 },
    { color: colors.primary, w: 0.22, delay: 0.16 },
  ];
  return (
    <AbsoluteFill style={{ overflow: "hidden", pointerEvents: "none" }}>
      {bands.map((b, i) => {
        const t = clamp01(frame / durationInFrames - b.delay) / (1 - b.delay);
        const e = easings.whip(clamp01(t));
        // atravessa de -1.6 diag a +1.6 diag
        const x = (e * 3.2 - 1.6) * diag;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: width / 2 - (diag * (1 + b.w)) / 2,
              top: height / 2 - diag,
              width: diag * (1 + b.w),
              height: diag * 2,
              background: b.color,
              transform: `rotate(-28deg) translateX(${x}px)`,
              boxShadow: i === 1 ? "0 0 0 6px #0D1117" : undefined,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

/** "Whip": linhas de velocidade + leve flash, para cortes dentro do 3D (substitui o pull-back rápido). */
export const WhipTransition: React.FC<{ durationInFrames: number }> = ({ durationInFrames }) => {
  const frame = useCurrentFrame();
  const t = clamp01(frame / durationInFrames);
  const peak = Math.sin(t * Math.PI);
  return (
    <AbsoluteFill style={{ pointerEvents: "none", opacity: peak }}>
      <AbsoluteFill
        style={{
          background: `repeating-linear-gradient(90deg, rgba(244,239,230,0.0) 0px, rgba(244,239,230,0.0) 40px, rgba(244,239,230,0.55) 44px, rgba(244,239,230,0.0) 120px)`,
          transform: `translateX(${(t - 0.5) * 600}px) scaleY(1.2)`,
          filter: "blur(6px)",
        }}
      />
      <AbsoluteFill style={{ background: colors.surface, opacity: 0.25 * peak }} />
    </AbsoluteFill>
  );
};
