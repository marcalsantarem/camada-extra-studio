/**
 * Décima segunda parte da biblioteca: telestração sobre foto/vídeo, boil em degraus calibrado por classe
 * e mecânicas físicas de revelação/descarte (AmassarLixeira, JanelaRasgada, Descasca).
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico.
 */
import type { ReactNode } from "react";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { inOut, mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { titulo } from "./motion";

export type BoilPreset = "obj" | "paper" | "type" | "ink" | "print";

/** Intensidades medidas por classe (nunca suave: troca de semente em degraus a 9 qps). */
const BOIL_CFG: Record<BoilPreset, { scale: number; freq: number; fps: number }> = {
  obj: { scale: 2.2, freq: 0.012, fps: 9 },
  paper: { scale: 3.2, freq: 0.015, fps: 9 },
  type: { scale: 1.6, freq: 0.011, fps: 9 },
  ink: { scale: 4.8, freq: 0.022, fps: 9 },
  print: { scale: 2.4, freq: 0.065, fps: 9 },
};

/** Envolve qualquer elemento num filtro SVG de boil (stop-motion de forma) com semente estável por elemento. */
export const ComBoil: React.FC<{
  t: number;
  preset: BoilPreset;
  semente?: number;
  telaCheia?: boolean;
  children: ReactNode;
  style?: React.CSSProperties;
}> = ({ t, preset, semente = 1, telaCheia = false, children, style }) => {
  const cfg = BOIL_CFG[preset];
  const passo = Math.floor((Math.max(0, t) / 1000) * cfg.fps);
  const seed = ((semente * 37 + passo * 19) % 997) + 1;
  const fid = `boil-${preset}-${semente}-${passo % 32}`;
  const box: React.CSSProperties = telaCheia ? { position: "absolute", inset: 0 } : { position: "relative" };
  return (
    <div style={{ ...box, ...style }}>
      <svg width={0} height={0} style={{ position: "absolute", pointerEvents: "none" }} aria-hidden>
        <defs>
          <filter id={fid} x="-12%" y="-12%" width="124%" height="124%">
            <feTurbulence type="fractalNoise" baseFrequency={cfg.freq} numOctaves={2} seed={seed} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={cfg.scale} xChannelSelector="R" yChannelSelector="G" />
          </filter>
        </defs>
      </svg>
      <div style={{ ...(telaCheia ? { position: "absolute", inset: 0 } : {}), filter: `url(#${fid})` }}>{children}</div>
    </div>
  );
};

/* ---------- telestração sobre foto ou filme ---------- */

/** modo explicação: escurece e desfoca de leve o que está por trás para a telestração acender por cima */
export const EscureceFoco: React.FC<{
  t: number;
  fator?: number;
  desfoca?: number;
  durMs?: number;
  saiMs?: number;
  children?: ReactNode;
}> = ({ t, fator = 0.52, desfoca = 4, durMs = 300, saiMs, children }) => {
  const entra = outCubic(prog(t, 0, durMs));
  const sai = saiMs !== undefined ? 1 - prog(t, saiMs, saiMs + 260) : 1;
  const k = entra * sai;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill
        style={{
          background: `rgba(5, 7, 11, ${(fator * k).toFixed(3)})`,
          backdropFilter: desfoca > 0 ? `blur(${(desfoca * k).toFixed(2)}px)` : undefined,
        }}
      />
      {children}
    </AbsoluteFill>
  );
};

/** telestração de fluxo: tracejado à mão com boil correndo ao longo de `pts` (vento, rota, dinheiro, avanço militar), com ponta de seta */
export const FluxoTraco: React.FC<{
  t: number;
  pts: [number, number][];
  cor?: string;
  espessura?: number;
  traco?: number;
  vao?: number;
  vel?: number;
  durMs?: number;
  ponta?: boolean;
  sombra?: boolean;
}> = ({
  t,
  pts,
  cor = colors.accent,
  espessura = 8,
  traco = 28,
  vao = 20,
  vel = 150,
  durMs = 700,
  ponta = true,
  sombra = true,
}) => {
  const { width: W, height: H } = useVideoConfig();
  if (pts.length < 2) return null;
  const d = pts.map(([x, y], i) => `${i === 0 ? "M" : "L"}${x} ${y}`).join(" ");
  let comp = 0;
  for (let i = 1; i < pts.length; i++) comp += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
  const rev = outCubic(prog(t, 0, durMs));
  const offset = -((t / 1000) * vel);
  const passo = Math.floor((Math.max(0, t) / 1000) * 9);
  const fid = `fluxo-boil-${passo % 24}-${Math.round(pts[0][0])}`;
  const maskId = `fluxo-mask-${Math.round(pts[0][0])}-${Math.round(pts[0][1])}`;
  const ult = pts[pts.length - 1];
  const pen = pts[pts.length - 2];
  const ang = (Math.atan2(ult[1] - pen[1], ult[0] - pen[0]) * 180) / Math.PI;
  const opPonta = prog(rev, 0.84, 1);

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
      <defs>
        <filter id={fid} x="-15%" y="-15%" width="130%" height="130%">
          <feTurbulence type="fractalNoise" baseFrequency={0.02} numOctaves={2} seed={(passo * 13) % 97 + 1} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale={4.2} xChannelSelector="R" yChannelSelector="G" />
        </filter>
        <mask id={maskId}>
          <path
            d={d}
            fill="none"
            stroke="#fff"
            strokeWidth={espessura + 24}
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeDasharray={comp}
            strokeDashoffset={comp * (1 - rev)}
          />
        </mask>
      </defs>
      <g style={{ filter: sombra ? `url(#${fid}) drop-shadow(0 3px 8px rgba(0,0,0,.85))` : `url(#${fid})` }}>
        <g mask={`url(#${maskId})`}>
          {sombra && (
            <path
              d={d}
              fill="none"
              stroke="rgba(5,7,11,0.7)"
              strokeWidth={espessura + 6}
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeDasharray={`${traco} ${vao}`}
              strokeDashoffset={offset}
            />
          )}
          <path
            d={d}
            fill="none"
            stroke={cor}
            strokeWidth={espessura}
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeDasharray={`${traco} ${vao}`}
            strokeDashoffset={offset}
          />
        </g>
        {ponta && opPonta > 0 && (
          <path
            d="M -22 -13 L 3 0 L -22 13"
            fill="none"
            stroke={cor}
            strokeWidth={espessura}
            strokeLinecap="round"
            strokeLinejoin="round"
            opacity={opPonta}
            transform={`translate(${ult[0]} ${ult[1]}) rotate(${ang})`}
          />
        )}
      </g>
    </svg>
  );
};

/** etiqueta com suporte de papel e fio apontador em boil; `dx`/`dy` (px) levam a ponta do fio até o detalhe */
export const RotuloFio: React.FC<{
  t: number;
  texto: string;
  sub?: string;
  dx?: number;
  dy?: number;
  cor?: string;
  fundo?: string;
  corpo?: number;
}> = ({ t, texto, sub, dx = 0, dy = 110, cor = colors.ink, fundo = colors.accent, corpo = 34 }) => {
  const e = outCubic(prog(t, 0, 320));
  const fio = outCubic(prog(t, 0, 260));
  const comp = Math.hypot(dx, dy);
  return (
    <ComBoil t={t} preset="paper" semente={texto.length * 7 + Math.abs(Math.round(dx + dy))}>
      <div style={{ position: "relative", opacity: e, transform: `scale(${mix(0.86, 1, e)})` }}>
        {(dx !== 0 || dy !== 0) && (
          <svg
            width={1}
            height={1}
            style={{ position: "absolute", left: "50%", top: "50%", overflow: "visible", pointerEvents: "none" }}
          >
            <line
              x1={0}
              y1={0}
              x2={dx * fio}
              y2={dy * fio}
              stroke={fundo}
              strokeWidth={4}
              strokeLinecap="round"
              strokeDasharray={comp}
              strokeDashoffset={comp * (1 - fio)}
              style={{ filter: "drop-shadow(0 2px 5px rgba(0,0,0,.85))" }}
            />
            {fio > 0.85 && <circle cx={dx} cy={dy} r={7} fill={fundo} stroke={colors.ink} strokeWidth={2.5} />}
          </svg>
        )}
        <div
          style={{
            position: "relative",
            background: fundo,
            color: cor,
            padding: "8px 18px",
            borderRadius: 4,
            border: `2.5px solid ${colors.ink}`,
            boxShadow: "0 10px 24px rgba(0,0,0,.55)",
            textAlign: "center",
            whiteSpace: "nowrap",
          }}
        >
          <div style={{ ...titulo, fontSize: corpo, lineHeight: 1.05, textTransform: "uppercase", letterSpacing: 0.8 }}>{texto}</div>
          {sub && (
            <div style={{ fontFamily: fonts.mono, fontWeight: 600, fontSize: Math.max(18, Math.round(corpo * 0.56)), marginTop: 2, opacity: 0.82 }}>
              {sub}
            </div>
          )}
        </div>
      </div>
    </ComBoil>
  );
};

/** sinal de proibido desenhado à mão com boil (círculo + barra diagonal em sequência) */
export const Proibido: React.FC<{
  t: number;
  tamanho?: number;
  cor?: string;
  durMs?: number;
  espessura?: number;
}> = ({ t, tamanho = 240, cor = colors.primary, durMs = 520, espessura = 18 }) => {
  const c1 = outCubic(prog(t, 0, durMs * 0.65));
  const c2 = outCubic(prog(t, durMs * 0.55, durMs));
  const r = 84;
  const per = 2 * Math.PI * r;
  return (
    <ComBoil t={t} preset="ink" semente={tamanho}>
      <svg
        width={tamanho}
        height={tamanho}
        viewBox="-110 -110 220 220"
        style={{ overflow: "visible", filter: "drop-shadow(0 6px 16px rgba(0,0,0,.75))" }}
      >
        <circle
          r={r}
          fill="none"
          stroke={cor}
          strokeWidth={espessura}
          strokeLinecap="round"
          strokeDasharray={per}
          strokeDashoffset={per * (1 - c1)}
          transform="rotate(-90)"
        />
        {c2 > 0 && (
          <line
            x1={-58}
            y1={-58}
            x2={mix(-58, 58, c2)}
            y2={mix(-58, 58, c2)}
            stroke={cor}
            strokeWidth={espessura}
            strokeLinecap="round"
          />
        )}
      </svg>
    </ComBoil>
  );
};

/* ---------- revelações físicas e descarte ---------- */

/** documento ou ideia recusada: a folha amassa em polígono e cai dentro da lixeira (use reconstruction=true) */
export const AmassarLixeira: React.FC<{
  t: number;
  titulo: string;
  sub?: string;
  amassaMs?: number;
  cor?: string;
  rotuloLixeira?: string;
}> = ({ t, titulo: tit, sub, amassaMs = 1100, cor = colors.primary, rotuloLixeira = "ENGAVETADO" }) => {
  const { width: W, height: H } = useVideoConfig();
  const entra = outCubic(prog(t, 0, 320));
  const amassa = inOut(prog(t, amassaMs, amassaMs + 420));
  const cai = prog(t, amassaMs + 360, amassaMs + 820);
  const caiCurva = cai * cai;
  const lixeiraEntra = outCubic(prog(t, amassaMs + 140, amassaMs + 520));
  const treme = cai > 0.85 ? Math.sin((t - (amassaMs + 750)) * 0.08) * Math.exp(-(t - (amassaMs + 750)) / 140) * 8 : 0;

  // Interpolação de folha retangular para bola poligonal amassada
  const scaleX = mix(1, 0.34, amassa);
  const scaleY = mix(1, 0.28, amassa);
  const rot = mix(-1.5, 58, amassa) + caiCurva * 125;
  const yFolha = mix(-180, H * 0.34, entra) + caiCurva * (H * 0.20);
  const clip =
    amassa < 0.05
      ? undefined
      : `polygon(${mix(0, 14, amassa)}% ${mix(0, 8, amassa)}%, ${mix(100, 86, amassa)}% ${mix(0, 16, amassa)}%, ${mix(100, 96, amassa)}% ${mix(50, 56, amassa)}%, ${mix(100, 78, amassa)}% ${mix(100, 92, amassa)}%, ${mix(50, 44, amassa)}% ${mix(100, 97, amassa)}%, ${mix(0, 12, amassa)}% ${mix(100, 84, amassa)}%, ${mix(0, 4, amassa)}% ${mix(50, 42, amassa)}%)`;

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Folha de documento */}
      <div
        style={{
          position: "absolute",
          top: yFolha,
          left: W / 2,
          width: Math.min(540, W - 120),
          minHeight: 280,
          marginLeft: -Math.min(540, W - 120) / 2,
          marginTop: -140,
          background: "linear-gradient(135deg, #F4ECDC 0%, #E3D6BC 60%, #CFC0A1 100%)",
          color: colors.ink,
          padding: "30px 34px",
          boxSizing: "border-box",
          boxShadow: "0 24px 50px rgba(0,0,0,.65)",
          transform: `scale(${scaleX}, ${scaleY}) rotate(${rot}deg)`,
          clipPath: clip,
          opacity: 1 - prog(cai, 0.88, 1),
          zIndex: 2,
        }}
      >
        <div style={{ fontFamily: fonts.mono, fontWeight: 700, fontSize: 18, letterSpacing: 2, opacity: 0.86, marginBottom: 14 }}>
          DOCUMENTO OFICIAL
        </div>
        <div style={{ ...titulo, fontSize: 42, lineHeight: 1.08, textTransform: "uppercase" }}>{tit}</div>
        {sub && <div style={{ fontFamily: fonts.body, fontSize: 24, marginTop: 14, opacity: 0.9 }}>{sub}</div>}
        {/* Vincos de papel aparecendo no amasso */}
        {amassa > 0.1 && (
          <svg
            width="100%"
            height="100%"
            viewBox="0 0 100 100"
            preserveAspectRatio="none"
            style={{ position: "absolute", inset: 0, opacity: amassa * 0.75, pointerEvents: "none" }}
          >
            <path d="M0 30 L45 55 L100 20 M20 0 L50 55 L85 100 M0 80 L50 55 L100 72" stroke="#6E5F47" strokeWidth={2.5} fill="none" />
          </svg>
        )}
      </div>

      {/* Lixeira de descarte subindo acima da faixa de legendas */}
      <div
        style={{
          position: "absolute",
          bottom: mix(-240, H * 0.34, lixeiraEntra),
          left: W / 2 + treme,
          transform: "translateX(-50%)",
          zIndex: 3,
          opacity: lixeiraEntra,
        }}
      >
        <svg width={240} height={210} viewBox="0 0 240 210" style={{ overflow: "visible", filter: "drop-shadow(0 20px 35px rgba(0,0,0,.75))" }}>
          <path d="M22 24 L218 24 L194 196 L46 196 Z" fill="#1C2430" stroke="#475569" strokeWidth={5} />
          <rect x={12} y={10} width={216} height={22} rx={6} fill="#334155" stroke="#64748B" strokeWidth={3} />
          {[76, 120, 164].map((x) => (
            <line key={x} x1={x} y1={52} x2={x + (x - 120) * -0.12} y2={176} stroke="#0F172A" strokeWidth={8} strokeLinecap="round" />
          ))}
          <rect x={44} y={92} width={152} height={42} rx={4} fill={cor} />
          <text x={120} y={120} textAnchor="middle" fill={colors.surface} style={{ ...titulo, fontSize: 22, letterSpacing: 1.5 }}>
            {rotuloLixeira}
          </text>
        </svg>
      </div>
    </AbsoluteFill>
  );
};

/** gera polígono irregular com aparência de papel rasgado ao redor de um círculo */
function poligonoRasgado(cx: number, cy: number, rx: number, ry: number, pontos = 32, sem = 11): string {
  const pts: string[] = [];
  for (let i = 0; i < pontos; i++) {
    const a = (i / pontos) * Math.PI * 2;
    const j = Math.sin(i * 19.3 + sem) * 0.08 + Math.cos(i * 7.7 + sem * 2) * 0.05;
    const x = cx + Math.cos(a) * rx * (1 + j);
    const y = cy + Math.sin(a) * ry * (1 + j);
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }
  return pts.join(" ");
}

/** revelação física em camadas: rasgo de papel com borda branca e sombra abre em (fx, fy) revelando `dentro` sobre `fora` */
export const JanelaRasgada: React.FC<{
  t: number;
  fora: ReactNode;
  dentro: ReactNode;
  fx?: number;
  fy?: number;
  abreMs?: number;
  durMs?: number;
  fechaMs?: number;
  raio?: number;
}> = ({ t, fora, dentro, fx = 0.5, fy = 0.5, abreMs = 200, durMs = 650, fechaMs, raio = 0.38 }) => {
  const { width: W, height: H } = useVideoConfig();
  // Cadência em degraus (10 qps) para a borda rasgada parecer stop-motion
  const tDegrau = Math.floor(Math.max(0, t) / 100) * 100;
  const abre = outCubic(prog(tDegrau, abreMs, abreMs + durMs));
  const fecha = fechaMs !== undefined ? 1 - outCubic(prog(tDegrau, fechaMs, fechaMs + 500)) : 1;
  const k = abre * fecha;
  const cx = fx * W;
  const cy = fy * H;
  const rBase = Math.min(W, H) * raio * k;
  const polyBorda = poligonoRasgado(cx, cy, rBase + 14, rBase * 1.12 + 14, 34, 7);
  const polyDentro = poligonoRasgado(cx, cy, rBase, rBase * 1.12, 34, 7);
  const clipId = `janela-rasgo-${Math.round(cx)}-${Math.round(cy)}`;

  return (
    <AbsoluteFill>
      <AbsoluteFill>{fora}</AbsoluteFill>
      {k > 0.01 && (
        <>
          <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
            <defs>
              <clipPath id={clipId}>
                <polygon points={polyDentro} />
              </clipPath>
            </defs>
            <polygon points={polyBorda} fill="#EFE6D5" style={{ filter: "drop-shadow(0 12px 26px rgba(0,0,0,.78))" }} />
          </svg>
          <AbsoluteFill style={{ clipPath: `url(#${clipId})` }}>{dentro}</AbsoluteFill>
        </>
      )}
    </AbsoluteFill>
  );
};

/** revelação física: borda rasgada atravessa o quadro descascando `cima` para revelar `baixo`, com volta opcional */
export const Descasca: React.FC<{
  t: number;
  cima: ReactNode;
  baixo: ReactNode;
  direcao?: "esq" | "dir" | "cima" | "baixo";
  abreMs?: number;
  durMs?: number;
  voltaMs?: number;
}> = ({ t, cima, baixo, direcao = "dir", abreMs = 250, durMs = 700, voltaMs }) => {
  const { width: W, height: H } = useVideoConfig();
  const tDegrau = Math.floor(Math.max(0, t) / 100) * 100;
  const abre = inOut(prog(tDegrau, abreMs, abreMs + durMs));
  const volta = voltaMs !== undefined ? 1 - inOut(prog(tDegrau, voltaMs, voltaMs + durMs)) : 1;
  const k = abre * volta;
  const horiz = direcao === "dir" || direcao === "esq";
  const corte = horiz ? mix(0, W + 40, k) : mix(0, H + 40, k);
  const dentes = 22;

  // Constrói polígono da camada `cima` que ainda permanece visível + borda branca de papel rasgado
  const linha: [number, number][] = [];
  for (let i = 0; i <= dentes; i++) {
    const f = i / dentes;
    const jag = Math.sin(i * 11.7) * 14 + Math.cos(i * 5.3) * 8;
    if (direcao === "dir") linha.push([corte + jag, f * H]);
    else if (direcao === "esq") linha.push([W - corte + jag, f * H]);
    else if (direcao === "baixo") linha.push([f * W, corte + jag]);
    else linha.push([f * W, H - corte + jag]);
  }
  const polyCima =
    direcao === "dir"
      ? [...linha, [W + 20, H], [W + 20, 0]]
      : direcao === "esq"
        ? [[0, 0], [0, H], ...[...linha].reverse()]
        : direcao === "baixo"
          ? [...linha, [W, H + 20], [0, H + 20]]
          : [[0, 0], [W, 0], ...[...linha].reverse()];
  const ptsStr = polyCima.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
  const bordaPath = linha.map(([x, y], i) => `${i === 0 ? "M" : "L"}${x.toFixed(1)} ${y.toFixed(1)}`).join(" ");
  const clipId = `descasca-${direcao}-${Math.round(abreMs)}`;

  return (
    <AbsoluteFill>
      <AbsoluteFill>{baixo}</AbsoluteFill>
      <svg width={0} height={0} style={{ position: "absolute" }} aria-hidden>
        <defs>
          <clipPath id={clipId}>
            <polygon points={ptsStr} />
          </clipPath>
        </defs>
      </svg>
      <AbsoluteFill style={{ clipPath: `url(#${clipId})` }}>{cima}</AbsoluteFill>
      {k > 0.01 && k < 0.99 && (
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
          <path d={bordaPath} fill="none" stroke="#EFE6D5" strokeWidth={16} strokeLinejoin="round" style={{ filter: "drop-shadow(0 8px 18px rgba(0,0,0,.78))" }} />
        </svg>
      )}
    </AbsoluteFill>
  );
};
