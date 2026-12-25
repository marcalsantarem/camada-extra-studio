/**
 * Motion graphics 2D, nona leva: máquinas de cifra e quebra de códigos (feitas para a Enigma).
 * Mesma regra de motion.tsx: `t` = ms desde a entrada, tudo determinístico. A cifra é calculada de verdade
 * (discos I, II e III, refletor B, posição AAA, sem painel de cabos); o desenho é ilustração, fora de escala.
 */
import { mix, outCubic, prog } from "../../lib/globo";
import { colors, fonts } from "../../theme/tokens";
import { outBack } from "./motion";

const ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ", DISCOS = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ", "AJDKSIRUXBLHWTMCQGZNPYFVOE", "BDFHJLCPRTXVZNYEIWGAKMUSQO"], VOLTA = "YRUHQSLDPXNGOKMIEBFZCWVJAT", ENTALHE = "QEV";
const n26 = (v: number) => ((v % 26) + 26) % 26, ix = (l: string) => Math.max(0, ABC.indexOf(l.toUpperCase()));
const passo = (p: number[]) => { const [a, b, c] = p, m = b === ix(ENTALHE[1]); return [m ? n26(a + 1) : a, m || c === ix(ENTALHE[2]) ? n26(b + 1) : b, n26(c + 1)]; };
const ida = (d: number, p: number, x: number) => n26(ix(DISCOS[d][n26(x + p)]) - p), volta = (d: number, p: number, x: number) => n26(DISCOS[d].indexOf(ABC[n26(x + p)]) - p);
/** todas as paradas da corrente: entrada, depois de cada disco, refletor, e a volta */
const caminho = (p: number[], l: string) => { const a = ix(l), b = ida(2, p[2], a), c = ida(1, p[1], b), d = ida(0, p[0], c), e = ix(VOLTA[d]), f = volta(0, p[0], e), g = volta(1, p[1], f); return [a, b, c, d, e, f, g, volta(2, p[2], g)]; };
type Tecla = { letra: string; emMs: number };
const roda = (teclas: Tecla[], t: number, inicio = "AAA") => {
  let p = inicio.split("").map(ix); let vez = -1, via: number[] = [], antes = p;
  teclas.forEach((k, i) => { if (t < k.emMs) return; antes = p; p = passo(p); via = caminho(p, k.letra); vez = i; });
  return { p, antes, via, vez };
};
const FILAS = ["QWERTZUIO", "ASDFGHJK", "PYXCVBNML"], ACO = "#23262D", MADEIRA = "#6B4527", LUZ = "#FFD76A";

/** a Enigma vista de cima: janelas dos três discos, lâmpadas e teclado. Cada tecla de `teclas` afunda, o disco gira e a lâmpada certa acende (cifra calculada de verdade). `fita` mostra embaixo o que entrou e o que saiu */
export const Enigma: React.FC<{ t: number; teclas: { letra: string; emMs: number }[]; seguraMs?: number; tamanho?: number; fita?: boolean }> = ({ t, teclas, seguraMs = 1100, tamanho = 900, fita = true }) => {
  const { p, antes, via, vez } = roda(teclas, t), k = vez >= 0 ? teclas[vez] : undefined, on = k ? t < k.emMs + seguraMs : false, sai = via.length ? ABC[via[7]] : "", g = k ? outCubic(prog(t, k.emMs, k.emMs + 240)) : 1;
  const W = 900, x = (f: number, i: number) => W / 2 + (i - (FILAS[f].length - 1) / 2) * 88 + (f === 1 ? 0 : 0);
  return (
    <svg width={tamanho} height={(tamanho * (fita ? 760 : 650)) / W} viewBox={`0 0 ${W} ${fita ? 760 : 650}`} style={{ overflow: "visible", opacity: prog(t, 0, 260), filter: "drop-shadow(0 26px 40px rgba(0,0,0,.6))" }}>
      <rect x={0} y={0} width={W} height={650} rx={22} fill={MADEIRA} /><rect x={22} y={20} width={W - 44} height={610} rx={12} fill={ACO} stroke="#3C414B" strokeWidth={3} />
      {p.map((v, i) => { const u = v === antes[i] ? 1 : g; return <g key={i} transform={`translate(${W / 2 + (i - 1) * 130} 74)`}><rect x={-36} y={-40} width={72} height={80} rx={9} fill="#0E1014" stroke="#8C7A55" strokeWidth={5} /><svg x={-32} y={-36} width={64} height={72}>{[-1, 0, 1].map((d) => <text key={d} x={32} y={52 - d * 66 - (1 - u) * 66} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={46} fill="#F3EEDF">{ABC[n26(v - d)]}</text>)}</svg><rect x={42} y={-32} width={16} height={64} rx={6} fill="#A9AFB8" /></g>; })}
      <rect x={40} y={136} width={W - 80} height={226} rx={14} fill="#15171C" />
      {FILAS.map((f, r) => f.split("").map((l, i) => { const a = on && l === sai; return <g key={l} transform={`translate(${x(r, i)} ${176 + r * 73})`}>{a && <circle r={62} fill={LUZ} opacity={0.35} style={{ filter: "blur(12px)" }} />}<circle r={29} fill={a ? LUZ : "#2B2D33"} stroke={a ? "#FFF3C2" : "#4A4D55"} strokeWidth={3} /><text y={13} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={36} fill={a ? "#3A2500" : "#8A8D94"}>{l}</text></g>; }))}
      {FILAS.map((f, r) => f.split("").map((l, i) => { const a = on && l === k!.letra.toUpperCase(), z = a ? 0.9 : 1; return <g key={l} transform={`translate(${x(r, i)} ${428 + r * 78 + (a ? 5 : 0)}) scale(${z})`}><circle cy={6} r={34} fill="#0A0B0E" /><circle r={33} fill={a ? colors.primary : "#33363E"} stroke="#D5D2C8" strokeWidth={4} /><text y={13} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={36} fill="#F7F4EA">{l}</text></g>; }))}
      {fita && teclas.map((q, i) => { const e = outBack(prog(t, q.emMs, q.emMs + 260), 1), s = ABC[roda(teclas, q.emMs).via[7]]; return e > 0 && <g key={i} transform={`translate(${W / 2 + (i - (teclas.length - 1) / 2) * 190} 706) scale(${e})`} fontFamily={fonts.heading} fontWeight={800} fontSize={56} textAnchor="middle"><text x={-46} y={20} fill="#F7F4EA">{q.letra.toUpperCase()}</text><path d="M-18 0H14M4 -10L16 0L4 10" stroke="#8A8D94" strokeWidth={5} fill="none" /><text x={48} y={20} fill={LUZ}>{s}</text></g>; })}
    </svg>
  );
};

/** o caminho da corrente por dentro da Enigma: entrada → três discos → refletor → três discos de volta. Os fios são os verdadeiros e mudam a cada tecla. `idaMs`/`voltaMs` = quanto dura cada trecho */
export const CaminhoEnigma: React.FC<{ t: number; teclas: { letra: string; emMs: number }[]; idaMs?: number; voltaMs?: number; largura?: number; rotulos?: boolean }> = ({ t, teclas, idaMs = 1500, voltaMs = 1500, largura = 1050, rotulos = true }) => {
  const { p, antes, via, vez } = roda(teclas, t), k = vez >= 0 ? teclas[vez] : undefined, W = 1050, y = (v: number) => 34 + v * 21, X = [960, 740, 520, 300, 130], g = k ? outCubic(prog(t, k.emMs, k.emMs + 260)) : 1;
  const pts: [number, number][] = via.length ? [[W, y(via[0])], [X[0], y(via[0])], [X[1] + 70, y(via[0])], [X[1] - 70, y(via[1])], [X[2] + 70, y(via[1])], [X[2] - 70, y(via[2])], [X[3] + 70, y(via[2])], [X[3] - 70, y(via[3])], [X[4], y(via[3])], [X[4] - 55, (y(via[3]) + y(via[4])) / 2]] : [];
  const vol: [number, number][] = via.length ? [[X[4] - 55, (y(via[3]) + y(via[4])) / 2], [X[4], y(via[4])], [X[3] - 70, y(via[4])], [X[3] + 70, y(via[5])], [X[2] - 70, y(via[5])], [X[2] + 70, y(via[6])], [X[1] - 70, y(via[6])], [X[1] + 70, y(via[7])], [X[0], y(via[7])], [W, y(via[7])]] : [];
  const linha = (q: [number, number][], u: number, cor: string) => { const d = q.map((v, i) => `${i ? "L" : "M"}${v[0]} ${v[1]}`).join(""); return u > 0 && <><path d={d} pathLength={1} strokeDasharray={`${u} 2`} stroke={cor} strokeWidth={17} opacity={0.28} fill="none" strokeLinejoin="round" /><path d={d} pathLength={1} strokeDasharray={`${u} 2`} stroke={cor} strokeWidth={7} fill="none" strokeLinejoin="round" strokeLinecap="round" /></>; };
  const a = k ? prog(t, k.emMs + 200, k.emMs + 200 + idaMs) : 0, b = k ? prog(t, k.emMs + 200 + idaMs, k.emMs + 200 + idaMs + voltaMs) : 0;
  return (
    <svg width={largura} height={(largura * 640) / W} viewBox={`0 0 ${W} 640`} style={{ overflow: "visible", opacity: prog(t, 0, 260) }}>
      {[2, 1, 0].map((d, i) => { const cx = X[1 + i], giro = p[d] === antes[d] ? 0 : (1 - g) * 21; return <g key={d}><rect x={cx - 74} y={14} width={148} height={570} rx={16} fill="#1C2029" stroke="#8C7A55" strokeWidth={4} />
        <g transform={`translate(0 ${giro})`}>{Array.from({ length: 26 }, (_, v) => <path key={v} d={`M${cx + 48} ${y(v)}L${cx - 48} ${y(ida(d, p[d], v))}`} stroke="#6C7486" strokeWidth={1.6} opacity={0.42} />)}
        {Array.from({ length: 26 }, (_, v) => <g key={v} fontFamily={fonts.mono} fontSize={17} fontWeight={700} fill="#B9BECB" textAnchor="middle"><text x={cx + 60} y={y(v) + 6}>{ABC[n26(v + p[d])]}</text><text x={cx - 60} y={y(v) + 6}>{ABC[n26(v + p[d])]}</text></g>)}</g>
        {rotulos && <text x={cx} y={622} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={28} fill="#E9E4D4">{`disco ${i + 1}`}</text>}</g>; })}
      <path d={`M${X[4] + 12} 14H${X[4] - 40}Q${X[4] - 88} 299 ${X[4] - 40} 584H${X[4] + 12}Z`} fill="#33405A" stroke="#8FB8DE" strokeWidth={4} />{rotulos && <text x={X[4] - 30} y={622} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={28} fill="#9FC6EA">refletor</text>}
      {linha(pts, a, "#FFD76A")}{linha(vol, b, "#FF7A5C")}
      {k && <g fontFamily={fonts.heading} fontWeight={800} fontSize={54} textAnchor="middle"><circle cx={W + 40} cy={y(via[0])} r={40} fill="#33363E" stroke="#FFD76A" strokeWidth={5} /><text x={W + 40} y={y(via[0]) + 19} fill="#F7F4EA">{k.letra.toUpperCase()}</text>{b >= 0.98 && <><circle cx={W + 40} cy={y(via[7]) + (Math.abs(via[7] - via[0]) < 4 ? (via[7] >= via[0] ? 90 : -90) : 0)} r={40} fill="#FFD76A" /><text x={W + 40} y={y(via[7]) + (Math.abs(via[7] - via[0]) < 4 ? (via[7] >= via[0] ? 90 : -90) : 0) + 19} fill="#3A2500">{ABC[via[7]]}</text></>}</g>}
    </svg>
  );
};

/** caça à palavra: a palavra provável corre embaixo da mensagem cifrada. Letra embaixo dela mesma = impossível (vermelho); nenhuma = pode ser ali (verde). `paradas` = em que casa ela está e quando */
export const ArrastaPalavra: React.FC<{ t: number; cifra: string; palavra: string; paradas: { casa: number; emMs: number }[]; largura?: number }> = ({ t, cifra, palavra, paradas, largura = 1080 }) => {
  const c = largura / cifra.length, q = Math.min(c * 0.9, 92), at = paradas.filter((v) => t >= v.emMs).length - 1, cur = paradas[Math.max(0, at)], ant = paradas[Math.max(0, at - 1)], u = at < 0 ? 0 : outCubic(prog(t, cur.emMs, cur.emMs + 380)), pos = at < 0 ? cur.casa : mix(ant.casa, cur.casa, u), julga = at >= 0 && t > cur.emMs + 480;
  const bate = (i: number) => cifra[cur.casa + i] === palavra[i], ruim = palavra.split("").some((_, i) => bate(i)), F = { fontFamily: fonts.heading, fontWeight: 800, textAnchor: "middle" as const, fontSize: q * 0.62 };
  return (
    <svg width={largura} height={q * 3.2} style={{ overflow: "visible", opacity: prog(t, 0, 260) }}>
      {cifra.split("").map((l, i) => { const m = julga && i >= cur.casa && i < cur.casa + palavra.length && bate(i - cur.casa); return <g key={i} transform={`translate(${(i + 0.5) * c} ${q * 0.6})`} opacity={prog(t, i * 25, i * 25 + 200)}><rect x={-q / 2} y={-q / 2} width={q} height={q} rx={9} fill={m ? "#C22A24" : "#1C2029"} stroke={m ? "#FF8A7A" : "#4A5264"} strokeWidth={3} /><text {...F} y={q * 0.22} fill="#E9E4D4">{l}</text></g>; })}
      {at >= 0 && palavra.split("").map((l, i) => { const m = julga && bate(i), ok = julga && !ruim; return <g key={i} transform={`translate(${(pos + i + 0.5) * c} ${q * 1.75 + (ok ? -Math.abs(Math.sin(prog(t, cur.emMs + 480 + i * 45, cur.emMs + 800 + i * 45) * Math.PI)) * 12 : 0)})`}><rect x={-q / 2} y={-q / 2} width={q} height={q} rx={9} fill={m ? "#C22A24" : ok ? "#2E8E57" : "#F2C230"} /><text {...F} y={q * 0.22} fill={m || ok ? "#fff" : "#2A1E05"}>{l}</text></g>; })}
      {julga && <text x={(cur.casa + palavra.length / 2) * c} y={q * 2.95} textAnchor="middle" fontFamily={fonts.heading} fontWeight={800} fontSize={q * 0.5} fill={ruim ? "#FF7A6A" : "#6FE3A0"} opacity={prog(t, cur.emMs + 480, cur.emMs + 640)}>{ruim ? "impossível" : "pode ser aqui"}</text>}
    </svg>
  );
};

/** eliminação por contradição: quadro cheio de ajustes possíveis; eles caem em rajadas até sobrar um. `dados` = letras mostradas em cada casa */
export const Eliminacao: React.FC<{ t: number; colunas?: number; linhas?: number; comecaMs?: number; fimMs: number; sobra?: number; largura?: number }> = ({ t, colunas = 14, linhas = 7, comecaMs = 600, fimMs, sobra = 60, largura = 1060 }) => {
  const n = colunas * linhas, c = largura / colunas, ordem = (i: number) => ((i * 61 + 17) % n) / n, fim = t >= fimMs;
  return (
    <svg width={largura} height={c * linhas * 0.72} style={{ overflow: "visible" }}>
      {Array.from({ length: n }, (_, i) => { const x = (i % colunas) * c + c / 2, y = Math.floor(i / colunas) * c * 0.72 + c * 0.36, e = prog(t, (i % colunas) * 22, (i % colunas) * 22 + 220), q = comecaMs + ordem(i) * (fimMs - comecaMs) * 0.96, morto = i !== sobra && t >= q, f = prog(t, q, q + 200), s = i === sobra && fim, l = `${ABC[(i * 7) % 26]}${ABC[(i * 11 + 3) % 26]}${ABC[(i * 5 + 8) % 26]}`;
        return <g key={i} transform={`translate(${x} ${y}) scale(${s ? 1 + 0.45 * outBack(prog(t, fimMs, fimMs + 350), 1) : 1})`} opacity={e * (morto ? mix(1, 0.32, f) : 1)}><rect x={-c * 0.45} y={-c * 0.3} width={c * 0.9} height={c * 0.6} rx={9} fill={s ? "#2E8E57" : morto ? "#2A1517" : "#1F2A3A"} stroke={s ? "#9FF0C2" : morto ? "#7A2E2A" : "#5C7FA8"} strokeWidth={3} /><text y={c * 0.12} textAnchor="middle" fontFamily={fonts.mono} fontWeight={700} fontSize={c * 0.32} fill="#F1EDE0">{l}</text>{morto && <path d={`M${-c * 0.34} ${c * 0.18}L${mix(-c * 0.34, c * 0.34, f)} ${mix(c * 0.18, -c * 0.18, f)}`} stroke="#FF5A50" strokeWidth={6} strokeLinecap="round" />}</g>; })}
    </svg>
  );
};
