import { AbsoluteFill, staticFile, useCurrentFrame } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import type { DocTextSpec, DocumentalSpec, SceneOf } from "../../schema/documental.types";
import { badges, colors, fonts } from "../../theme/tokens";
import { Img } from "remotion";
import { useHideText, useMs, useVertical } from "./palco";

const SOMBRA = "0 0 22px rgba(0,0,0,.75), 0 2px 6px rgba(0,0,0,.65)";

/** texto discreto: linha fina em cima, frase curta em caixa alta; entra com foco e espaçamento que assenta */
const Bloco: React.FC<{ ms: number; a: number; b: number; eyebrow?: string; text: string; size: number; color: string; eyebrowColor: string; center?: boolean }> = ({ ms, a, b, eyebrow, text, size, color, eyebrowColor, center }) => {
  const e = outCubic((ms - a) / 900);
  const align = center ? "center" : "left";
  const vertical = useVertical();
  return (
    <div style={{ opacity: prog(ms, a, a + 320) * (1 - prog(ms, b - 220, b)), filter: e < 1 ? `blur(${(1 - e) * 5}px)` : undefined }}>
      {eyebrow && <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: vertical ? 30 : 20, letterSpacing: mix(6, vertical ? 1.5 : 3, e), color: eyebrowColor, opacity: vertical ? 1 : 0.92, marginBottom: 9, textTransform: "uppercase", textShadow: SOMBRA, textAlign: align }}>{eyebrow}</div>}
      <div style={{ fontFamily: fonts.heading, fontWeight: 700, fontSize: size, lineHeight: 1.1, letterSpacing: mix(2.4, 0.4, e), color, textTransform: "uppercase", textShadow: SOMBRA, fontVariantNumeric: "tabular-nums", textAlign: align }}>{text}</div>
    </div>
  );
};

const valor = (t: DocTextSpec, ms: number) => {
  const c = t.counter;
  if (!c) return t.text;
  const v = mix(c.from, c.to, inOut(prog(ms, c.startMs, c.endMs)));
  const n =
    c.format === "horas" ? `${Math.floor(Math.round(v) / 60)} h ${String(Math.round(v) % 60).padStart(2, "0")} min`
    : c.format === "ano" ? String(Math.round(v))
    : v.toLocaleString("pt-BR", { minimumFractionDigits: c.decimals, maximumFractionDigits: c.decimals });
  return t.text.replace("{n}", n);
};

export const Textos: React.FC<{ texts: DocTextSpec[] }> = ({ texts }) => {
  const ms = useMs();
  const vertical = useVertical();
  const hideText = useHideText();
  return (
    <>
      {/* vertical: sombra só atrás do título, para ele se ler sobre céu, parede clara ou foto cheia */}
      {vertical && (
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 380, background: "linear-gradient(rgba(6,9,14,.78), rgba(6,9,14,.6) 58%, rgba(6,9,14,0))", opacity: Math.max(0, ...texts.filter((t) => t.position === "top" && !t.stamp && t.size < 90).map((t) => prog(ms, t.startMs, t.startMs + 320) * (1 - prog(ms, t.endMs - 60, t.endMs + 260)))) }} />
      )}
      {!hideText && texts.filter((t) => ms >= t.startMs && ms < t.endMs).map((t, i) => {
        if (t.stamp)
          return <div key={i} style={{ position: "absolute", left: t.x, top: t.y, opacity: prog(ms, t.startMs, t.startMs + 120) * (1 - prog(ms, t.endMs - 200, t.endMs)), transform: `scale(${mix(1.22, 1, outCubic((ms - t.startMs) / 240))}) rotate(-2deg)`, transformOrigin: "left center", fontFamily: fonts.heading, fontWeight: 700, fontSize: t.size, letterSpacing: 1, textTransform: "uppercase", color: colors.primary, border: `3px solid ${colors.primary}`, padding: "5px 14px" }}>{t.text}</div>;
        // vertical: dentro das safe zones do Shorts; o rodapé fica logo acima da legenda (70% da altura)
        const pos: React.CSSProperties = vertical
          ? t.position === "top" ? { left: 40, right: 40, top: 140 } : t.position === "bottom" ? { left: 40, bottom: 470, width: 570 } : { left: t.x, top: t.y, width: 680 - t.x }
          : t.position === "top" ? { left: 0, right: 0, top: 56 } : t.position === "bottom" ? { left: 64, bottom: 58, width: 900 } : { left: t.x, top: t.y, width: Math.min(620, 1240 - t.x) };
        return (
          <div key={i} style={{ position: "absolute", ...pos }}>
            <Bloco ms={ms} a={t.startMs} b={t.endMs} eyebrow={t.eyebrow} text={valor(t, ms)} size={t.size} color={t.color === "primary" ? "#FF6A60" : colors[t.color]} eyebrowColor={colors[t.eyebrowColor]} center={t.position === "top"} />
          </div>
        );
      })}
    </>
  );
};

/* ---------- assinatura: a pilha de camadas ---------- */
const NUNCA = 1e9;
export const Pilha: React.FC<{ lit: number[]; paid: number[]; ms: number; size: number }> = ({ lit, paid, ms, size }) => (
  <svg width={size} height={size * 1.12} viewBox="0 0 100 112" style={{ overflow: "visible", display: "block" }}>
    {[0, 1, 2, 3].map((i) => {
      const at = lit[i] ?? NUNCA;
      const on = ms >= at;
      const k = outCubic((ms - at) / 420);
      const y = 86 - i * 18 - (on ? (1 - k) * 26 : 0);
      const promessa = i === 3;
      const fill = promessa ? colors.primary : ms >= (paid[i] ?? NUNCA) ? colors.accent : colors.surface;
      return (
        <g key={i}>
          <path d={`M50 ${y - 22} L96 ${y} L50 ${y + 22} L4 ${y} Z`} fill={on ? fill : "none"} fillOpacity={0.94 * k} stroke={on ? colors.ink : colors.surface} strokeOpacity={on ? 1 : 0.35} strokeWidth={on ? 3 : 2} />
          {promessa && on && <path d={`M50 ${y - 9} V${y + 9} M32 ${y} H68`} stroke={colors.surface} strokeWidth={6} opacity={k} />}
        </g>
      );
    })}
  </svg>
);
/** estado das camadas neste capítulo: quando cada uma acende e quando é paga */
export const estadoCamadas = (l: DocumentalSpec["layers"]) => {
  const lit = [...Array(l.already).fill(-1e6), ...l.lightAt] as number[];
  const paid = [NUNCA, NUNCA, NUNCA];
  l.alreadyPaid.forEach((n) => { paid[n - 1] = -1e6; });
  l.pay.forEach((p) => { paid[p.layer - 1] = p.atMs; });
  return { lit, paid };
};
/** canto inferior direito, só enquanto uma camada acende ou é paga; depois o quadro volta a ficar limpo */
export const Camadas: React.FC<{ layers: DocumentalSpec["layers"]; scenes: DocumentalSpec["scenes"] }> = ({ layers, scenes }) => {
  const ms = useMs();
  // a cartela já mostra a pilha grande no centro
  const cartela = Math.max(0, ...scenes.filter((s) => s.sceneType === "title_card").map((s) => prog(ms, s.startMs - 280, s.startMs) * (1 - prog(ms, s.endMs, s.endMs + 280))));
  const { lit, paid } = estadoCamadas(layers);
  const o = Math.max(0, ...[...lit.map((a, i) => ({ a, d: i === 3 ? 2300 : 1500 })), ...paid.map((a) => ({ a, d: 1900 }))].map(({ a, d }) => prog(ms, a - 260, a) * (1 - prog(ms, a + d, a + d + 500))));
  if (o <= 0) return null;
  return <div style={{ position: "absolute", right: 44, bottom: 44, opacity: o * 0.95 * (1 - cartela), filter: "drop-shadow(0 4px 12px rgba(0,0,0,.7))" }}><Pilha lit={lit} paid={paid} ms={ms} size={58} /></div>;
};

/** cartela: feixe de luz, pilha com a camada do capítulo acesa, título */
export const TitleCardScene: React.FC<{ s: SceneOf<"title_card">; badge: DocumentalSpec["badge"] }> = ({ s, badge }) => {
  const ms = useMs();
  const k = prog(ms, s.startMs, Math.max(s.endMs, s.startMs + 3000));
  const at = s.startMs + 250;
  const lit = [0, 1, 2, 3].map((i) => (i < s.layer - 1 ? -1e6 : i === s.layer - 1 ? at : NUNCA));
  const paid = [0, 1, 2].map((i) => (i < s.layer - 1 ? -1e6 : i === s.layer - 1 ? at : NUNCA));
  return (
    <AbsoluteFill style={{ background: "#070A10", overflow: "hidden" }}>
      <AbsoluteFill style={{ background: `conic-gradient(from ${mix(171, 169, k)}deg at 50% -18%, rgba(255,226,184,0) 0deg, rgba(255,226,184,.17) 9deg, rgba(255,226,184,0) 19deg)`, filter: "blur(16px)" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 34% 9% at 50% 78%, rgba(255,226,184,.16), rgba(0,0,0,0))" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 176, display: "flex", justifyContent: "center", transform: `scale(${mix(0.94, 1.03, k)})` }}><Pilha lit={lit} paid={paid} ms={ms} size={196} /></div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 452 }}><Bloco ms={ms} a={at} b={s.endMs + 600} eyebrow={s.eyebrow ?? badges[badge]} text={s.title} size={s.title.length > 24 ? 40 : 50} color={colors.surface} eyebrowColor={colors.primary} center /></div>
    </AbsoluteFill>
  );
};

/** documento refeito sobre foto escura e desfocada */
export const SheetScene: React.FC<{ s: SceneOf<"sheet"> }> = ({ s }) => {
  const ms = useMs();
  const q = prog(ms, s.startMs - 300, s.endMs + 300);
  return (
    <AbsoluteFill style={{ background: "#05070B", overflow: "hidden" }}>
      {s.background && <Img src={staticFile(s.background)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", filter: "blur(7px) brightness(.36) saturate(.7) contrast(1.15)", transform: `scale(${mix(1.15, 1.25, q)}) translateY(${mix(0, -2, q)}%)` }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 60% 70% at 58% 48%, rgba(255,200,130,.14), rgba(5,7,11,.72) 85%)" }} />
      <div style={{ position: "absolute", left: 360, top: 158, width: 700, height: 384, perspective: 1500 }}>
        <div style={{ width: "100%", height: "100%", transform: `rotateX(${mix(15, 7, q)}deg) rotateY(${mix(-13, 5, q)}deg) rotateZ(-1.4deg) scale(${mix(0.96, 1.05, q)})`, background: "linear-gradient(105deg, #EFE5D0 0%, #E3D7BE 60%, #BDB096 100%)", boxShadow: "0 60px 120px rgba(0,0,0,.8)", color: colors.ink, padding: "26px 40px", boxSizing: "border-box", position: "relative", fontFamily: fonts.mono, fontWeight: 600 }}>
          <div style={{ position: "absolute", inset: 0, backgroundImage: "linear-gradient(rgba(13,17,23,.08) 1px, transparent 1px)", backgroundSize: "100% 38px" }} />
          <div style={{ fontSize: 17, letterSpacing: 2, display: "flex", justifyContent: "space-between", textTransform: "uppercase" }}><span>{s.header[0]}</span><span>{s.header[1]}</span></div>
          <div style={{ fontSize: 15, marginTop: 30, opacity: 0.6, textTransform: "uppercase" }}>{s.label}</div>
          <div style={{ display: "flex", fontSize: s.size, lineHeight: 1, marginTop: 4, whiteSpace: "pre" }}>
            {s.characters.map((c, i) => {
              const k = prog(ms, c.atMs, c.atMs + 120);
              const abre = inOut(prog(ms, c.atMs - 150, c.atMs + 350)); // o sinal inserido depois empurra os vizinhos
              const tarde = s.characters.slice(i + 1).some((d) => d.atMs < c.atMs);
              return <span key={i} style={{ opacity: k * (ms >= (c.dimAtMs ?? NUNCA) ? mix(1, 0.28, prog(ms, c.dimAtMs!, c.dimAtMs! + 300)) : 1), color: ms >= (c.redAtMs ?? NUNCA) ? colors.primary : colors.ink, display: "inline-block", overflow: "visible", maxWidth: tarde ? `${abre * 0.62}em` : undefined }}>{c.text}</span>;
            })}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Ilustracao: React.FC = () => <div style={{ position: "absolute", ...(useVertical() ? { left: 40, top: 108 } : { right: 28, bottom: 20 }), fontFamily: fonts.mono, fontWeight: 600, fontSize: 11, letterSpacing: 2, color: colors.surface, opacity: 0.45 }}>ILUSTRAÇÃO</div>;

/** grão de filme: junta foto, globo e maquete na mesma imagem */
export const Grao: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ backgroundImage: `url(${staticFile("assets/globo/grao.webp")})`, backgroundSize: "960px 540px", backgroundPosition: `${(f * 137) % 960}px ${(f * 211) % 540}px`, mixBlendMode: "overlay", opacity: 0.13, pointerEvents: "none" }} />;
};
