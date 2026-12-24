---
name: camada-extra-motion
description: (ESTILO ANTIGO dos Shorts; para motion graphics no padrão atual use docs/motion-graphics.md e as skills de diretor) Guia de direção e engenharia de motion graphics 2D para o Camada Extra (Remotion + React/SVG/Canvas). Define quando usar os 12 primitives do schema (incluindo flow_nodes, before_after, chart_morph, pattern_grid, layer_stack e destaques lens/circle no B-roll) e como construir novos gráficos determinísticos respeitando docs/motion-spec-camada-extra.md. Use só para corrigir gráficos de um episódio antigo em MotionGraphics.tsx.
---

# Motion Graphics — Camada Extra

> **Estilo antigo.** Os Shorts agora são documentais (`camada-extra-diretor`): conta, contraste e processo viram **maquete** ou peça da biblioteca nova (`docs/motion-graphics.md`). Este guia vale só para episódios já existentes no estilo antigo.

Adaptação curada das técnicas de `charlie947/motion-graphics-skills` (`vox-explainer`, `motion-effects`, `animated-chart`) para o motor **Remotion** (`useCurrentFrame`, `ms` absolutos, cortes de 1,5–3,5s).

**Antes de começar:** leia `docs/motion-spec-camada-extra.md` e `src/theme/tokens.ts`.

---

## 1. Catálogo de Primitives (`graphics[]` em `storyboard.json`)

Escolha o gráfico que **mostra o mecanismo ou contraste** — nunca use `title_card` para o que um diagrama ou morph explica melhor:

| `kind` | Origem / inspiração | Quando usar | Efeito visual |
|---|---|---|---|
| `flow_nodes` | *Flowing paths (#15)* | Mecanismo científico, cadeia de causa → efeito, rota | 2–4 nós ligados por curvas; pulsos luminosos desenham as conexões e acendem cada nó na chegada (`atMs`), com 2ª onda no *hold* |
| `before_after` | *Vox Before/After* | Arco `comparacao`, evolução histórica, contraste | Mesmo card alternando ou dividindo estado antigo × atual com flip de chip de data/rótulo |
| `chart_morph` | *Chart morph (#05)* | Dados com tendência (crescimento, queda, curva) | Barras verticais com valores exatos se afinam em cascata e se transformam numa linha contínua pelos mesmos pontos, destacando o valor final |
| `pattern_grid` | *Vox Grid* | Proporções impactantes ("19 recusaram, 1 aceitou", "1 em 20") | Grade simétrica de tiles iguais entrando em stagger; os itens de exceção destacam-se em `#EF4444`/`#F59E0B` |
| `layer_stack` | *Perspective shift (#13)* | Virada **"Camada Extra"**, anatomia de sistema, segredo oculto | 2–3 camadas planas empilhadas se separam em perspectiva com linhas-guia convergentes e respiração suave no *hold* |
| `year_counter` | Existente (refinado) | Viagem no tempo (junto de `rewind`) | Dígitos rolando com micro-tremor e destaque final |
| `title_card` | Existente | Data/local ou capítulo curto ("MARÇO\n2003") | Cartela inclinada com contorno grosso |
| `mix_bar` | Existente (refinado) | Misturas, divisões percentuais, votos | Barra dividida animada com marcador fantasma do valor inicial |
| `stat` | Existente (refinado) | 1 número-chave verificável | Contagem rápida com micro-pulso no *hold* |
| `bars` | Existente (refinado) | Ranking de 2–5 itens | Barras com stagger e valores exatos |
| `volume` | Existente | Sensação subindo/descendo (fome, ruído, tensão) | OSD estilo TV (`0–10` / `MUDO`) |
| `callout` | Existente | Apontar um ponto exato da cena 3D ou B-roll | Seta desenhada + etiqueta |

### Destaques em B-roll (`highlights[].style` em `ArchivalBRollScene`)
- `box`: retângulo desenhado por `strokeDashoffset` ("olha isto").
- `marker`: marca-texto translúcido em texto de documento.
- `spotlight`: escurece o resto da foto isolando o detalhe.
- `lens` (*Glass focus #14*): desliza uma lente nítida com ampliação `1.12×`, borda dupla e leve desfoque ao redor — ideal para linhas de jornal, patente ou documento histórico.
- `circle` (*Vox Label call-out*): traço circular orgânico desenhado em torno de um rosto, objeto ou assinatura na foto histórica.

### `line_draw` (desenho traço a traço)
Paths SVG desenhados em sequência (`atMs`, `drawMs`), com `fill` opcional depois do traço e `labels` que aparecem no tempo certo. Use para esquemas ("como funciona"), mapas simples, silhuetas de monumentos, trajetos e setas desenhadas à mão. Coordenadas no `viewBox` (padrão 100×100); `width` é a fração da tela (0,3–0,95). Mantenha 1–6 paths, traço 1,5–3, e no máximo 3 rótulos curtos. Exemplo em `docs/shape-kit.md`.

---

## 2. Mapeamento por `arco` e `moldura` do Episódio

Arco (ordem da história):
- `comparacao` → `before_after` + `mix_bar` ou `chart_morph`
- `investigacao` → `highlights[].style = "lens"` / `"circle"` + `pattern_grid` + `callout`
- `contagem` / ciência → `flow_nodes` + `chart_morph` + `volume`
- `fim_primeiro` → `year_counter` (com `rewind`) + `layer_stack` na virada
- `prova_primeiro` → `highlights[].style = "circle"` / `"lens"` na abertura + `layer_stack` na explicação
- `cronologico` → `year_counter` + `title_card` nas viradas de tempo

Moldura (só quando o assunto tem isso de verdade):
- `transmissao` → `scoreboard` (placar só aqui)
- `dossie` → `stamps[]` + destaques `lens`/`circle` nos documentos reais
- `dialogo` → `callout` como balão de fala

---

## 3. Regras para Criar Novos Componentes de Motion

Quando um episódio pedir um efeito 2D que ainda não existe em `MotionGraphics.tsx`:
1. **Função pura do tempo:** derive tudo de `ms = (frame / fps) * 1000` (sem `setTimeout`, sem `Math.random()`, sem CSS `@keyframes`).
2. **Um objeto mudando de forma:** prefira morph, `strokeDashoffset`, escala com *ghost* do estado inicial e stagger de `50–100ms` entre itens.
3. **Hold vivo:** em cortes de 2–4s, complete o movimento principal em `600–1100ms` e mantenha micro-vida no restante (onda secundária, respiração, pulso).
4. **Fatos travados:** nunca arredonde, altere ou invente números; se for dado ilustrativo em teste, rotule explicitamente.
5. **Adicione ao Zod schema** (`src/schema/storyboard.types.ts`), rode `npm run schema` e valide com `npm run typecheck`.
6. **Auditoria de 3 frames:** ao testar com `qa_contact_sheet.ts --at`, verifique `startMs + 120`, o meio do movimento (`startMs + 600`) e o estado *hold* (`endMs - 300`), conferindo que:
   - os 3 frames são distintos na fase de movimento;
   - nenhum texto vaza da caixa ou invade safe zones / legendas;
   - números e datas batem caractere por caractere com o roteiro.
