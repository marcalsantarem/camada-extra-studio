---
name: camada-extra-capa
description: Cria capas e thumbnails do Camada Extra com foco em gatilhos de clique — conceito antes do design (gatilho emocional, pergunta visual, anomalia), arquétipos de capa para história/ciência/mistério, herói 3D recortado com contorno de adesivo, fundos dramáticos (raios, B-roll em duotom), "prova real" de arquivo, efeitos e texto com volume — em 9:16 (capa de Short) e 16:9 (thumbnail de vídeo longo), com teste do relance em 168×94, P&B e até 3 conceitos para A/B. Use ao planejar a embalagem de um vídeo (SEMPRE antes do roteiro: embalagem.md), ao terminar um episódio, quando pedirem capa/thumbnail/miniatura, ou para refazer a capa de um vídeo publicado.
---

# Capas e thumbnails — Camada Extra

Pipeline: `episodes/<slug>/thumbnail.json` (schema `src/schema/thumbnail.types.ts`) → composição `Thumbnail` → `scripts/render_thumbnail.ts` (render + folha de QA) → `scripts/publish_youtube.py` (aplica a capa).

---

## 1. A ciência do clique (o que a pesquisa diz)

- **A capa é 80–90% psicologia e 10–20% design.** Paddy Galloway, consultor de MrBeast e outros, define o pacote assim. Design bonito com conceito fraco não recebe clique. **Sempre decida o gatilho antes de abrir a câmera.**
- **A embalagem vem antes do vídeo.** O guia interno de produção do MrBeast (vazado em 2024) começa cada vídeo pelo título e pela capa. No Camada Extra:
  - **vídeo longo:** a capa e o título são definidos **antes do roteiro** (skill `camada-extra-roteiro`).
  - **Short:** antes do storyboard.
  - Se a ideia não rende uma capa forte, a ideia é fraca.
- **Lacuna de informação (Loewenstein, 1994).** A curiosidade nasce de perceber uma falha específica no que se sabe. A capa precisa abrir **uma pergunta concreta** sem respondê-la.
  - ❌ Nomear o assunto: globo + "HISTÓRIA DO COMÉRCIO".
  - ✅ Mostrar a **anomalia**: um pombo pilotando um míssil.
- **Interrupção de padrão.** Um cenário familiar com **um elemento que não deveria estar ali** é o formato mais clicável. O cérebro para de rolar para resolver a contradição.
- **Teste do relance (~1 s).** O clique é decidido em 1–3 segundos, numa imagem de ~168×94 no celular. Se precisa ler para entender, falhou.
- **O que os dados de capas "breakout" mostram.** Estudo da vidIQ (2026, 500 capas de 30 nichos):
  - Rostos aparecem em 69% (80% no top 50). **Só 5% usam careta exagerada.**
  - Formatos de texto mais comuns: **sem texto** (28%) e **1–3 palavras** (24%).
  - Alto contraste **não** cresce com o sucesso. Contraste é requisito mínimo, não diferencial.
  - Para nós: **um personagem com emoção genuína** (pombo desconfiado, apresentador olhando a anomalia) vale mais que um texto grande.
- **Promessa cumprida.** O teste A/B do YouTube (Test & Compare) escolhe por **tempo assistido**. Capa enganosa até gera clique, mas perde e derruba o canal.
  - Público de história checa fatos nos comentários: nada de sensacionalismo inventado.
  - Nada de violência gráfica. A política de miniaturas vale mesmo para conteúdo educativo.
- **Números de blogs sem fonte** (por exemplo, "rosto dá +38%") **não** guiam decisões aqui. Os dados reais vêm dos nossos próprios testes (`episodes/*/publish.json` + Analytics).

## 2. Os 4 gatilhos (escolha UM dominante)

| Gatilho | Pergunta que a capa planta | Exemplo Camada Extra |
|---|---|---|
| **Curiosidade / anomalia** | "Como assim?!" | pombo no comando de um míssil |
| **Perigo / tensão** | "O que vai acontecer?" | o instante **antes** do desastre, congelado |
| **Desejo / recompensa** | "Quero saber/ter isso" | o segredo, o tesouro, o truque que funcionou |
| **Contradição / revelação** | "Mas não era o contrário?" | "o herói era o vilão", número que desmente o senso comum |

## 3. Arquétipos de capa (escolha um por conceito)

1. **Objeto absurdo:** a combinação impossível em close (pombo + míssil, emu + metralhadora).
2. **Prova real:** herói 3D estilizado + recorte da **filmagem/foto de arquivo verdadeira** (`inset`). Dá credibilidade e diz "isso aconteceu mesmo". É o arquétipo-assinatura do canal.
3. **Antes → depois / isto × aquilo:** duas metades contrastantes, seta ou divisor.
4. **Escala:** algo minúsculo diante de algo gigante (ou o inverso), com referência humana.
5. **Momento antes:** congelar o instante de tensão (o pavio, a queda, o impacto iminente). Nunca mostre o resultado.
6. **Detalhe escondido:** círculo vermelho ou seta num detalhe da foto real ("repare nisso"). O texto não explica o detalhe.
7. **Reação:** o apresentador (expressão genuína) **olhando para** a anomalia. O olhar dirige o olho do público.
8. **Número extremo:** um único número absurdo e grande ("200.000.000", "3 POMBOS") + o objeto.

**Sem metáfora inventada.** Placar, "×", "VS", "FIM DE JOGO" ou carimbo de dossiê só entram na capa se o próprio assunto tem aquilo de verdade (a mesma regra da `moldura` em `camada-extra-roteiro`). "5 × 0 / HUMANIDADE PERDE" num livro que ninguém leu é forçado: o número extremo verdadeiro ("600 ANOS") ou o detalhe escondido funcionam melhor.

## 4. Linguagem visual da série (o "molde" Camada Extra)

- **Herói recortado** (`hero`): render 3D só dos personagens/props escolhidos (`ids`), com **contorno de adesivo** (`outline` surface), **brilho** (`glow` accent) e **contraluz** (`rim`).
  - Inclinação de ação com `tilt` (−15° a 15°).
  - Herói em 40–60% do quadro, **inteiro** (silhueta legível).
- **Fundo dramático** atrás do herói:
  - `burst`: raios em azul-noite com brilho âmbar. É o padrão.
  - B-roll de arquivo em `duotone` + `backdropFx` (blur/escurecer). Bom para dar contexto histórico.
  - A cena 3D desfocada.
  - **Nunca** o cenário cru e poluído.
- **Efeitos** (`fx`): `speed_lines` (sempre **atrás** do objeto, no sentido contrário ao movimento), `impact` (estouro atrás do herói), `circle` (destaque), `sparkles`. No máximo 2 por capa.
- **Texto:** 0–3 palavras (o validador barra 4+), fonte bem grossa, Space Grotesk 700 com **volume** (`textStyle: "extrude"`), leve inclinação (`rotate` ±4°).
  - 1ª linha `surface`, 2ª `accent`.
  - Data ou número numa caixa `primary`.
  - **Texto não repete o título** (o validador barra) e adiciona **tensão ou contexto** que a imagem não dá.
- **Rosto que reage** (padrão em toda capa; o render avisa quando falta):
  - Um rosto com expressão **exagerada** — `chocado`, `furioso`, `suando_frio`, `desconfiado` (host, `display: "expression"`) ou `gritando`/`chocado`/`olhar_fixo` no personagem 3D do herói (`hero.patch.characters[].expressions`). `neutro` e `curioso` não contam.
  - O rosto **olha para o objeto** (use `flip` no host): o olhar do espectador segue o olhar do personagem até a anomalia.
  - Rosto grande (cabeça ≥ 15% da altura no 9:16), nunca coberto pelo texto. Uma reação só: a emoção do rosto é o gatilho dominante, não compete com ele.
  - Exceção: quando o objeto sozinho já é a anomalia mais forte e o rosto o esconderia. Diga isso no `note`.
- **Cores:**
  - Base escura (azul-noite) + herói claro + **âmbar** como destaque, numa proporção 60-30-10.
  - Vermelho da marca só em detalhes (caixa, anel, selo), nunca dominante: some na interface do YouTube.
- **Posições fixas:**
  - Selo `[ + TEMA ]` no canto superior esquerdo.
  - Texto à esquerda no 16:9, no terço superior no 9:16.
  - **Canto inferior direito sempre livre** (duração).
  - No 9:16, nada essencial abaixo de ~75% da altura (UI do Shorts).

## 5. Processo

**0. A capa nasce ANTES do roteiro** (`episodes/<slug>/embalagem.md`). Com a pauta em mãos e antes de escrever o roteiro:
   - Escreva **3 pacotes capa + título** de gatilhos/arquétipos diferentes. Cada um: título (≤ 60 caracteres), descrição da imagem em 1 frase (a anomalia + o rosto reagindo), texto da capa (≤ 3 palavras), gatilho, arquétipo, e a promessa que o vídeo terá de pagar.
   - Um **leitor frio** (subagente novo, só os 3 pacotes, sem o tema explicado) escolhe em qual clicaria e por quê, com nota 0–10. Meta ≥ 8; abaixo, reescreva a partir da crítica (máx. 3 rodadas).
   - Registre em `embalagem.md`: os 3 pacotes, o escolhido, a nota e a **promessa**. O roteiro é escrito para **pagar essa promessa** (skill `camada-extra-roteiro`, passo 0); o `thumbnail.json` nasce do pacote escolhido (o `note` cita gatilho e arquétipo).
   - Se, ao escrever o roteiro, os fatos não sustentarem a promessa, volte aqui e troque o pacote — nunca entregue uma capa que o vídeo não paga.

1. **Promessa** (`promise`): uma frase que o vídeo cumpre (a de `embalagem.md`).
2. **Gatilho dominante + arquétipo.** Escreva-os no `note` de cada variante.
3. **3 conceitos diferentes.** Para vídeo longo, as variantes mudam **o gatilho ou o arquétipo**, não a cor: são ideias diferentes. Para Short (sem A/B), gere 2–3; o revisor frio do passo 7b escolhe (`chosen`) e o motivo vai no `note`.
4. **Título como par:** a capa **mostra**, o título **conta**. Teste a frase "capa + título" em voz alta: juntos devem formar uma pergunta irresistível.
5. **Monte o `thumbnail.json`:**
   ```jsonc
   {
     "background": { "kind": "burst", "colors": ["#0B1020", "#16264A"], "center": [0.66, 0.5], "glow": "#F59E0B" },
     "hero": { "from": "<cena 3D>", "atMs": 2400, "ids": ["<prop>", "<personagem>"], "patch": { "characters": [...] }, "glow": "accent", "tilt": -10 },
     "lines": [{ "text": "ARMA", "rotate": -4 }, { "text": "SECRETA", "color": "accent", "rotate": -4 }, { "text": "1943", "color": "ink", "box": "primary", "scale": 0.62 }],
     "layouts": {
       "16x9": { "camera": {...}, "anchor": "left", "textOffset": [0, -0.1], "fx": [...], "inset": { "src": "episodes/<slug>/broll/x.jpg", "at": [0.17, 0.77] } },
       "9x16": { "camera": {...}, "anchor": "top" }
     }
   }
   ```
6. **Renderize:**
   ```bash
   REMOTION_BROWSER_EXECUTABLE=/opt/pw-browsers/chromium_headless_shell npx tsx scripts/render_thumbnail.ts <slug> [--variant a] [--format 16x9]
   ```
7. **Revise a `qa_sheet.jpg`:**
   - [ ] **Relance:** no 168×94, em 1 segundo dá para dizer *qual é a anomalia*.
   - [ ] **Pergunta:** a capa abre uma pergunta específica (e não só nomeia o assunto).
   - [ ] **Um gatilho dominante**, sem competir com outro.
   - [ ] **Herói inteiro**, 40–60%, separado do fundo. O P&B continua legível.
   - [ ] **Rosto reagindo:** um rosto com expressão forte olha para o objeto.
   - [ ] **Texto:** ≤ 3 palavras, não repete o título, legível no 168×94.
   - [ ] **Canto inferior direito livre.**
   - [ ] **Promessa:** tudo o que aparece está no vídeo; não há afirmação falsa.
7b. **Revisor frio de capa + título** (`camada-extra-qa/revisores-frios.md` §3): `python3 scripts/feed_mock.py <slug> --titulo "…"` monta as variantes como no feed, em ordem embaralhada; um subagente novo escolhe em qual clicaria. A escolha dele vira `chosen` (salvo se a capa promete o que o vídeo não mostra). Sem perguntar ao usuário.
8. **Apresente** capa + título juntos (skill `camada-extra-publicar`). Aplicar a capa num vídeo já publicado é uma ação externa e só ocorre com confirmação:
   ```bash
   python3 scripts/publish_youtube.py <slug> --only-thumbnail
   ```

## 6. Aprender com os dados

- **Vídeo longo:** rode Test & Compare com os 3 conceitos e anote o vencedor e o gatilho em `episodes/<slug>/thumbnail.json` (`note`).
- **Shorts:** `python3 scripts/yt_analytics.py` gera `docs/aprendizados.md` com views, % assistido e retenção por gatilho, arquétipo e "capa com rosto reagindo". Leia antes de montar a embalagem. Para isso funcionar, o `note` da variante escolhida traz `gatilho: <x>; arquétipo: <y>`.
- Compare entre episódios por arquétipo. A cada ~10 vídeos, promova o arquétipo vencedor a padrão e rebaixe o perdedor.

## Erros comuns

- **Decorar em vez de perguntar:** objeto bonito sem anomalia.
- **Dois gatilhos brigando** (texto de perigo + imagem de humor).
- **Câmera fechada demais:** o objeto perde a silhueta. **Aberta demais:** o herói fica minúsculo no feed.
- **Linhas de velocidade na frente do objeto** (devem ficar atrás, no rastro).
- **Recorte de arquivo ilegível:** recorte para que o detalhe real (o pombo, o rosto, a assinatura) apareça.

## Fontes

- Loewenstein, G. (1994), "The Psychology of Curiosity".
- vidIQ Research, julho de 2026, estudo de capas "breakout".
- Relatos sobre o guia de produção do MrBeast (Tubefilter, Simon Willison, 2024).
- Paddy Galloway (Colin & Samir, Creator Science).
- YouTube Help: dicas de miniatura e Test & Compare.
- Skills da comunidade: thumbnail-design (Social Media Skills), Orshot, Canva.
