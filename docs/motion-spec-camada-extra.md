# Especificação de Motion 2D — Camada Extra (@camadaextratv)

Documento equivalente ao `MOTION.md` (adaptado de `charlie947/motion-graphics-skills` para o motor **Remotion + React/SVG/Canvas** do Camada Extra). Todo componente em `src/components/overlay/MotionGraphics.tsx`, `src/components/broll/ArchivalBRollScene.tsx` e qualquer gráfico novo deve obedecer a este guia.

---

## 1. Paleta Oficial (nunca inventar cores fora destes papéis)

| Papel | Token (`src/theme/tokens.ts`) | Hex | Uso em motion graphics |
|---|---|---|---|
| Destaque / Protagonista | `primary` | `#EF4444` | Ponto que quebra o padrão, alerta, pico, marca Camada Extra |
| Fundo / Contorno (tinta) | `background` / `ink` | `#0D1117` | Contorno grosso (`7px`), sombra dura (`10px 12px`), fundo de OSD/B-roll |
| Papel / Superfície | `surface` / `textPrimary` | `#F4EFE6` | Caixas de card, cartelas, textos principais |
| Ciência / Fluxo / Dados | `secondary` | `#06B6D4` | Pulsos em diagramas, linhas técnicas, estado "antes" ou ciência |
| Alerta / Evidência | `accent` | `#F59E0B` | Placas, setas `callout`, marca-texto histórico, números em destaque |

*(Cores semânticas auxiliares como verde `#22C55E` são permitidas apenas em medidores tipo `volume` ou `mix_bar` quando contrastadas com `#0D1117`.)*

---

## 2. Tipografia e Legibilidade Mobile (1080×1920)

- **Heading (`Space Grotesk 700`):** títulos de cartela, números grandes (`stat`), rótulos de `callout`. Tamanho mínimo em 1080p: `42px`.
- **Body (`Plus Jakarta Sans 500`):** subtítulos curtos, descrições de 2–4 palavras. Mínimo: `34px`.
- **Mono (`JetBrains Mono 600`):** anos (`year_counter`), selos `[ + HISTÓRIA ]`, rótulos de B-roll, dados de tabela/eixo. Mínimo: `32px`.
- **Carregamento obrigatório:** qualquer desenho em `<canvas>` ou textura 3D deve aguardar `fontsReady()` antes do frame 0 para nunca renderizar em fonte fallback.

---

## 3. Safe Zones e Composição Vertical

- **Faixa vertical dos `graphics[]`:** `y` entre `0.08` e `0.66` (sempre acima das legendas em `~70%` da altura e abaixo do topo `180px`).
- **Margens obrigatórias (`src/theme/safeZones.ts`):** topo `180px`, direita `160px`, rodapé `340px`, esquerda `60px`.
- **Sem colisão:** nunca dois `graphics[]` simultâneos com `|y1 - y2| < 0.12`. Sobre B-roll com rótulo técnico no topo, posicionar cartelas em `y ≈ 0.56–0.58` ou abaixo do cartão.

---

## 4. Ritmo, Curvas e Mecânica de Movimento (Shorts 30 fps)

Diferente de loops de 8–12s para LinkedIn, o Camada Extra corta a cada **1,5s–3,5s**. Por isso todo gráfico opera em **Hold Mode sincronizado à narração**:

1. **Entrada (`popIn`):** `220ms` com leve overshoot cartoon (`+12%` em `sin(t*π)`), exceto em modos editoriais/dossiê onde pode usar **stepped ("on twos")** (`Math.floor(frame / 2) * 2`).
2. **Movimento principal (a transformação):** `600ms–1100ms` — um único objeto muda de forma (*morph*, desenho de linha por `strokeDashoffset`, separação em perspectiva, barras → linha), nunca um simples fade trocando uma imagem por outra.
3. **Stagger em cascata:** itens de lista, barras, nós ou células entram com atraso escalonado de `50ms–110ms` (ou no `atMs` exato da palavra que os cita em `captions.json`).
4. **Ghost do estado inicial:** quando um elemento muda de posição/escala ou proporção, deixar uma pista visual sutil (linha tracejada ou marcação fantasma) para o olho acompanhar a transformação.
5. **Hold vivo:** após a transformação terminar, manter um micro-movimento sutil (respiração de perspectiva, segunda onda de pulso no `flow_nodes`, brilho discreto no ponto final) para o quadro nunca parecer congelado sob a narração.
6. **Saída:** encolhida rápida de `160ms` antes do corte.

---

## 5. Acabamento e Identidade Visual

- **Caixas editoriais:** fundo `#F4EFE6`, borda sólida `7px solid #0D1117`, cantos `18px`, sombra dura `10px 12px 0 #0D1117` (mesmo peso de traço do explicador 2D).
- **Determinismo total:** zero `Math.random()` em render (usar sempre `random(seed)` do Remotion), zero `setTimeout`, zero CSS `@keyframes` soltos — todo estado é função pura de `ms` / `frame`.

---

## 6. Cinco Coisas Proibidas

1. **Nunca inventar ou arredondar números sem fonte.** Todo número, ano ou percentual em tela precisa estar listado na seção `## Fatos` do `roteiro.md`.
2. **Nunca usar efeito máquina de escrever (*typewriter*)** ou degradê em texto de título.
3. **Nunca sobrepor gráfico às legendas ou ao explicador (`hostOverlay`).**
4. **Nunca usar transição "fade seco" quando um morph ou stagger resolve melhor.**
5. **Nunca entregar gráfico sem inspecionar 3 momentos** (início, meio da transformação e estado final *hold*) na contact sheet de QA.
