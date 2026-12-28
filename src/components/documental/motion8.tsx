/**
 * Motion graphics 2D, oitava leva: máquinas de engrenagem e mostradores antigos (feitas para o mecanismo de Anticítera).
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. Ilustração, fora de escala.
 */
import { mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { outBack } from "./motion";

const G = Math.PI / 180;
const BRONZE = "#C98F3C", CLARO = "#F2C777", ESCURO = "#6B4318", FUNDO = "#231B12";
const pt = (r: number, a: number) => `${(r * Math.sin(a * G)).toFixed(2)} ${(-r * Math.cos(a * G)).toFixed(2)}`;
const dentada = (r: number, n: number, h: number) => Array.from({ length: n }, (_, i) => `${i ? "L" : "M"}${pt(r - h, ((i - 0.5) * 360) / n)}L${pt(r + h * 0.5, (i * 360) / n)}`).join("") + "Z";

const Roda: React.FC<{ r: number; n: number; giro: number; cor?: string; h?: number; vazada?: boolean }> = ({ r, n, giro, cor = BRONZE, h = 11, vazada = true }) => (
  <g transform={`rotate(${giro})`}>
    <path d={dentada(r, n, h)} fill={cor} stroke={ESCURO} strokeWidth={2.5} strokeLinejoin="round" />
    <circle r={r - h - 7} fill="none" stroke={CLARO} strokeOpacity={0.55} strokeWidth={3} />
    {vazada && r > 60 && [0, 90, 180, 270].map((a) => <path key={a} d={`M${pt(r * 0.26, a + 16)}L${pt(r * 0.7, a + 9)}A${r * 0.7} ${r * 0.7} 0 0 1 ${pt(r * 0.7, a + 81)}L${pt(r * 0.26, a + 74)}Z`} fill={FUNDO} fillOpacity={0.85} stroke={ESCURO} strokeWidth={2} />)}
    <circle r={Math.max(9, r * 0.13)} fill={CLARO} stroke={ESCURO} strokeWidth={3} />
    <circle cy={-(r - h - 16)} r={5} fill={CLARO} />
  </g>
);

/** trem de engrenagens de dentes triangulares: a primeira roda gira e puxa as outras na proporção certa dos dentes. `puxa` = índice da roda que empurra esta; `eixo` = índice da roda presa no mesmo eixo. `travaMs` = tudo emperra, tremendo */
export const Engrenagens: React.FC<{ t: number; rodas: { x: number; y: number; dentes: number; puxa?: number; eixo?: number; emMs?: number; cor?: string }[]; passo?: number; voltaMs?: number; travaMs?: number; largura?: number; altura?: number }> = ({ t, rodas, passo = 13, voltaMs = 9000, travaMs = Infinity, largura = 1100, altura = 620 }) => {
  const parado = Math.max(0, t - travaMs), tt = Math.min(t, travaMs) + (parado ? Math.sin(t / 14) * 45 * Math.exp(-(parado % 700) / 160) : 0);
  const giros: number[] = [];
  rodas.forEach((r, i) => {
    if (r.eixo !== undefined) { giros[i] = giros[r.eixo]; return; }
    if (r.puxa === undefined) { giros[i] = (tt / voltaMs) * 360; return; }
    const m = rodas[r.puxa], k = m.dentes / r.dentes, ang = Math.atan2(r.x - m.x, -(r.y - m.y)) / G; // encaixa o dente de uma no vão da outra
    giros[i] = -(giros[r.puxa] - ang) * k + ang + 180 + 180 / r.dentes;
  });
  return (
    <svg width={largura} height={altura} style={{ overflow: "visible", filter: "drop-shadow(0 18px 26px rgba(0,0,0,.55))" }}>
      {rodas.map((r, i) => { const e = outBack(prog(t, r.emMs ?? i * 120, (r.emMs ?? i * 120) + 420), 1); return e > 0 && <g key={i} transform={`translate(${r.x} ${r.y}) scale(${e})`}><Roda r={(r.dentes * passo) / (2 * Math.PI)} n={r.dentes} giro={giros[i]} cor={parado ? "#B0503A" : r.cor} h={passo * 0.62} /></g>; })}
    </svg>
  );
};

/** o truque da Lua: duas rodas iguais fora de centro ligadas por um pino que corre num rasgo; o ponteiro acelera e atrasa. `voltaMs` = uma volta */
export const PinoLua: React.FC<{ t: number; voltaMs?: number; tamanho?: number }> = ({ t, voltaMs = 5200, tamanho = 560 }) => {
  const R = tamanho * 0.3, e = R * 0.24, a = (t / voltaMs) * 360, px = R * 0.62 * Math.sin(a * G), py = -R * 0.62 * Math.cos(a * G), b = Math.atan2(px - e, -py) / G;
  const vel = R * 0.62 / Math.hypot(px - e, py), rapido = Math.max(0, Math.min(1, (vel - 0.8) / 0.5));
  return (
    <svg width={tamanho * 1.9} height={tamanho} viewBox={`${-tamanho * 0.5} ${-tamanho / 2} ${tamanho * 1.9} ${tamanho}`} style={{ overflow: "visible", opacity: prog(t, 0, 300) }}>
      <Roda r={R} n={50} giro={a} cor="#8A6A3A" h={8} vazada={false} />
      <g transform={`translate(${e} 0)`} opacity={0.93}><Roda r={R} n={50} giro={b} h={8} vazada={false} /><g transform={`rotate(${b})`}><rect x={-R * 0.075} y={-R * 0.9} width={R * 0.15} height={R * 0.62} rx={R * 0.075} fill={FUNDO} stroke={CLARO} strokeWidth={3} /></g></g>
      <circle cx={px} cy={py} r={R * 0.068} fill={colors.primary} stroke="#fff" strokeWidth={3} />
      <g transform={`translate(${tamanho * 0.95} 0)`}>
        <circle r={R * 1.05} fill="#101826" stroke={BRONZE} strokeWidth={8} />{Array.from({ length: 24 }, (_, i) => <path key={i} d={`M${pt(R * 0.96, i * 15)}L${pt(R * (i % 2 ? 0.9 : 0.84), i * 15)}`} stroke={CLARO} strokeWidth={4} />)}
        {[14, 10, 6, 3].map((g, i) => <circle key={g} cx={R * 0.72 * Math.sin((b - g * vel) * G)} cy={-R * 0.72 * Math.cos((b - g * vel) * G)} r={R * 0.13} fill="#DDE6F2" opacity={0.08 + i * 0.05} />)}
        <path d={`M0 0L${pt(R * 0.6, b)}`} stroke={mix(0, 1, rapido) > 0.5 ? colors.accent : "#8FB8DE"} strokeWidth={9} strokeLinecap="round" /><circle cx={R * 0.72 * Math.sin(b * G)} cy={-R * 0.72 * Math.cos(b * G)} r={R * 0.15} fill="#EEF2F8" stroke="#9FB0C6" strokeWidth={3} /><circle r={R * 0.08} fill={CLARO} />
      </g>
    </svg>
  );
};

const SIGNOS = ["Áries", "Touro", "Gêmeos", "Câncer", "Leão", "Virgem", "Libra", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes"];
/** mostrador da frente: zodíaco, ponteiro do Sol, ponteiro da Lua e a bolinha da fase. `dias` = quantos dias a manivela já andou (use valor/caminho). solMs, luaMs e faseMs = quando cada um aparece */
export const MostradorCeu: React.FC<{ t: number; dias: number; tamanho?: number; solMs?: number; luaMs?: number; faseMs?: number; data?: boolean }> = ({ t, dias, tamanho = 620, solMs = 0, luaMs = 0, faseMs = 0, data = false }) => {
  const R = tamanho / 2, sol = (dias / 365.25) * 360, lua = (dias / 27.32) * 360, fase = ((((lua - sol) % 360) + 360) % 360) * G, r = R * 0.1, lado = Math.cos(fase);
  const e = outCubic(prog(t, 0, 500)), a = (ms: number) => outBack(prog(t, ms, ms + 420), 1.4);
  return (
    <svg width={tamanho} height={tamanho} viewBox={`${-R} ${-R} ${tamanho} ${tamanho}`} style={{ overflow: "visible", opacity: e, filter: "drop-shadow(0 20px 34px rgba(0,0,0,.6))" }}>
      <circle r={R} fill={BRONZE} stroke={ESCURO} strokeWidth={5} /><circle r={R * 0.93} fill="#E9C27A" stroke={ESCURO} strokeWidth={3} /><circle r={R * 0.72} fill="#14213A" stroke={ESCURO} strokeWidth={5} />
      {Array.from({ length: 72 }, (_, i) => <path key={i} d={`M${pt(R * 0.93, i * 5)}L${pt(R * (i % 6 ? 0.89 : 0.72), i * 5)}`} stroke={ESCURO} strokeWidth={i % 6 ? 2 : 4} />)}
      {SIGNOS.map((s, i) => <text key={s} transform={`rotate(${i * 30 + 15}) translate(0 ${-R * 0.79})`} textAnchor="middle" fontFamily={fonts.heading} fontWeight={700} fontSize={R * 0.068} fill="#3A2410">{s}</text>)}
      {Array.from({ length: 26 }, (_, i) => <circle key={i} cx={R * 0.66 * Math.sin(i * 2.4) * Math.sqrt((i + 1) / 27)} cy={R * 0.66 * Math.cos(i * 2.4) * Math.sqrt((i + 1) / 27)} r={i % 3 ? 1.6 : 2.8} fill="#DCE7F7" opacity={0.7} />)}
      {t >= solMs && <g transform={`rotate(${sol}) scale(${a(solMs)})`}><path d={`M-5 0L-3 ${-R * 0.5}L3 ${-R * 0.5}L5 0Z`} fill={colors.accent} />{Array.from({ length: 10 }, (_, i) => <path key={i} d="M-7 0L0 -20L7 0Z" transform={`translate(0 ${-R * 0.55}) rotate(${i * 36}) translate(0 ${-R * 0.068})`} fill={colors.accent} />)}<circle cy={-R * 0.55} r={R * 0.075} fill="#FFD75A" /></g>}
      {t >= luaMs && <g transform={`rotate(${lua}) scale(${a(luaMs)})`}><path d={`M-5 0L-3 ${-R * 0.36}L3 ${-R * 0.36}L5 0Z`} fill="#C9D6E8" /><g transform={`translate(0 ${-R * 0.38}) rotate(${-lua}) scale(${t >= faseMs ? 1 : 0.6})`}><circle r={r} fill="#EEF2F8" stroke="#8FA3BD" strokeWidth={3} />{t >= faseMs && <path d={`M0 ${-r}A${r} ${r} 0 0 ${Math.sin(fase) >= 0 ? 0 : 1} 0 ${r}A${Math.abs(lado) * r} ${r} 0 0 ${(lado > 0) === (Math.sin(fase) >= 0) ? 0 : 1} 0 ${-r}Z`} fill="#0B0F18" />}</g></g>}
      <circle r={R * 0.045} fill={CLARO} stroke={ESCURO} strokeWidth={3} />
      {data && <text y={R * 1.14} textAnchor="middle" fontFamily={fonts.heading} fontWeight={700} fontSize={R * 0.13} fill={colors.surface}>{`dia ${Math.round(dias)}`}</text>}
    </svg>
  );
};

/** espiral de meses de trás da máquina: `casas` quadradinhos em `voltas` voltas; o ponteiro anda até a casa `ate` (use valor) e as `marcas` acendem quando ele passa */
export const EspiralMeses: React.FC<{ t: number; ate: number; casas?: number; voltas?: number; marcas?: number[]; tamanho?: number; todasMs?: number }> = ({ t, ate, casas = 223, voltas = 4, marcas = [], tamanho = 640, todasMs = Infinity }) => {
  const R = tamanho / 2, faixa = (R * 0.66) / (voltas + 0.5), raio = (i: number) => R * 0.32 + ((i / casas) * voltas + 0.5) * faixa, ang = (i: number) => (i / casas) * voltas * 360, n = Math.floor(prog(t, 0, 1200) * casas);
  return (
    <svg width={tamanho} height={tamanho} viewBox={`${-R} ${-R} ${tamanho} ${tamanho}`} style={{ overflow: "visible", filter: "drop-shadow(0 20px 34px rgba(0,0,0,.6))" }}>
      <circle r={R * 1.06} fill={BRONZE} stroke={ESCURO} strokeWidth={6} /><circle r={R * 1.0} fill="#3A2A16" />
      {Array.from({ length: n }, (_, i) => { const a = ang(i), b = ang(i + 0.9), r0 = raio(i) - faixa * 0.42, r1 = raio(i) + faixa * 0.42, m = marcas.includes(i), on = m && (i <= ate || t >= todasMs); return <path key={i} d={`M${pt(r0, a)}L${pt(r1, a)}A${r1} ${r1} 0 0 1 ${pt(r1, b)}L${pt(r0, b)}A${r0} ${r0} 0 0 0 ${pt(r0, a)}Z`} fill={on ? colors.primary : i <= ate ? CLARO : "#B98A48"} opacity={i <= ate || on ? 1 : 0.62} />; })}
      {t > 900 && <g opacity={prog(t, 900, 1200)}><path d={`M0 0L${pt(raio(ate), ang(ate + 0.45))}`} stroke="#F7F2E6" strokeWidth={8} strokeLinecap="round" /><circle cx={raio(ate) * Math.sin(ang(ate + 0.45) * G)} cy={-raio(ate) * Math.cos(ang(ate + 0.45) * G)} r={faixa * 0.36} fill="#fff" stroke={ESCURO} strokeWidth={3} /></g>}
      <circle r={R * 0.07} fill={CLARO} stroke={ESCURO} strokeWidth={4} />
    </svg>
  );
};

/** mostrador dividido em setores (os quatro anos dos jogos): cada nome acende em `emMs`; o ponteiro gira até ele. `apagado` = nome quase ilegível, que se revela */
export const MostradorSetores: React.FC<{ t: number; setores: { texto: string; emMs: number; apagado?: boolean }[]; tamanho?: number }> = ({ t, setores, tamanho = 560 }) => {
  const R = tamanho / 2, n = setores.length, p = 360 / n, ordem = setores.map((_, i) => i).sort((a, b) => setores[a].emMs - setores[b].emMs), pos = ordem.filter((i) => t >= setores[i].emMs).length - 1, vez = pos < 0 ? -1 : ordem[pos], alvo = (i: number) => (i + 0.5) * p, u = vez < 0 ? 0 : mix(pos ? alvo(ordem[pos - 1]) : 0, alvo(vez), outCubic(prog(t, setores[vez].emMs, setores[vez].emMs + 520)));
  return (
    <svg width={tamanho} height={tamanho} viewBox={`${-R} ${-R} ${tamanho} ${tamanho}`} style={{ overflow: "visible", opacity: prog(t, 0, 300), filter: "drop-shadow(0 20px 34px rgba(0,0,0,.6))" }}>
      <circle r={R * 1.07} fill={BRONZE} stroke={ESCURO} strokeWidth={6} />
      {setores.map((s, i) => { const k = prog(t, s.emMs, s.emMs + (s.apagado ? 900 : 300)); return <g key={i}><path d={`M0 0L${pt(R, i * p)}A${R} ${R} 0 0 1 ${pt(R, (i + 1) * p)}Z`} fill={i === vez ? "#F2C777" : "#D9A95A"} stroke={ESCURO} strokeWidth={5} /><text x={R * 0.56 * Math.sin(alvo(i) * G)} y={-R * 0.56 * Math.cos(alvo(i) * G) + R * 0.05} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={Math.min(R * 0.17, (R * 0.95) / s.texto.length)} fill="#3A2410" opacity={mix(0.08, 1, k)} style={{ filter: k < 1 ? `blur(${(1 - k) * 5}px)` : undefined }}>{s.texto}</text></g>; })}
      <g transform={`rotate(${u})`}><path d={`M-9 0L0 ${-R * 0.34}L9 0Z`} fill={colors.primary} /></g><circle r={R * 0.06} fill={CLARO} stroke={ESCURO} strokeWidth={4} />
    </svg>
  );
};
