import { useCurrentFrame, useVideoConfig } from "remotion";
import { badges, colors, fonts, type BadgeId } from "../../theme/tokens";
import { getSafeZone } from "../../theme/safeZones";
import { clamp01, easings } from "../../lib/time";

/** Selo editorial [ + HISTÓRIA ] / [ + CIÊNCIA ] / [ + MISTÉRIOS ] no canto superior esquerdo da safe zone. */
export const EditorialBadge: React.FC<{ badge: BadgeId; showUntilMs?: number; hide?: { startMs: number; endMs: number }[] }> = ({
  badge,
  showUntilMs = Infinity,
  hide = [],
}) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const ms = (frame / fps) * 1000;
  const safe = getSafeZone(width, height);
  const inT = easings.out(clamp01((ms - 150) / 350));
  const outT = clamp01((ms - showUntilMs) / 300);
  // some enquanto um gráfico precisa do canto (resolveLayout)
  const hideK = hide.reduce((k, h) => Math.max(k, clamp01((ms - (h.startMs - 200)) / 200) * (1 - clamp01((ms - h.endMs) / 250))), 0);
  const o = inT * (1 - outT) * (1 - hideK);
  if (o <= 0) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: safe.left,
        top: safe.top,
        transform: `translateX(${(1 - inT) * -40}px)`,
        opacity: o,
        fontFamily: fonts.mono,
        fontWeight: 600,
        fontSize: 40,
        letterSpacing: 2,
        color: colors.surface,
        background: "rgba(13,17,23,0.82)",
        border: `3px solid ${colors.primary}`,
        padding: "8px 18px",
      }}
    >
      <span style={{ color: colors.primary }}>{badges[badge].slice(0, 3)}</span>
      {badges[badge].slice(3)}
    </div>
  );
};
