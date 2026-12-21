---
name: camada-extra-longo-diretor
description: Diretor de cena do VÍDEO LONGO do Camada Extra (7–10 min, paisagem 16:9 1920×1080). Transforma o roteiro longo (camada-extra-longo-roteiro) em um storyboard por capítulo (episodes/<slug>-cNN/storyboard.json, "format": "horizontal", "formato": "capitulo"), com composição de paisagem (terços, explicador lateral, gráficos ao lado), ritmo de vídeo longo (nova composição a cada 3–6 s, quebra de padrão a cada 45–60 s), variedade de cenários entre capítulos, cartela de capítulo, trilha contínua e tela final; valida o vídeo inteiro (validate_longo.ts), faz prévia por capítulo e renderiza por capítulo com junção (render_longo.ts). Use depois do roteiro longo pronto, ou para refazer/ajustar capítulos de um vídeo longo. NÃO use para Shorts (para Shorts, use camada-extra-diretor).
---

# Diretor — vídeo longo (paisagem)

O motor é o mesmo dos Shorts (mesmo schema, mesmas cenas 3D, B-roll, gráficos e SFX — referência técnica completa na skill `camada-extra-diretor`, que **não muda**). O que muda é o **quadro** (16:9), o **ritmo** (minutos, não segundos) e a **organização** (capítulos).

## Fluxo (autônomo, sem perguntar nada até a publicação)

1. **Pré-requisitos** (skill `camada-extra-longo-roteiro`): `episodes/<slug>/longo.json` + `roteiro.md`; em cada `episodes/<slug>-cNN/`: `narration.txt`, `broll_queries.json`, `fatos.json` conferido.
2. **Inventário de imagens por capítulo:** `python3 scripts/fetch_broll.py <slug>-cNN --from-file` + revisor frio de imagens (como nos Shorts). Plano B para cada item `faltando`.
3. **Narração por capítulo:** `python3 scripts/audio_pipeline.py <slug>-cNN` **sem `--duracao`** (no longo a voz tem velocidade natural e igual em todos os capítulos). `durationMs` = fala + 600–900 ms de respiro (o respiro vira a passagem entre capítulos).
4. **Storyboard por capítulo:** `episodes/<slug>-cNN/storyboard.json` com:
   ```jsonc
   {
     "slug": "<slug>-c03", "title": "<título do capítulo>",
     "format": "horizontal", "formato": "capitulo",
     "badge": "HISTORIA",            // igual ao longo.json
     "badgeVisible": false,          // true só no cap. 1
     "arco": "investigacao",         // o do vídeo inteiro
     "audio": { "narration": "episodes/<slug>-c03/audio/narration.mp3", "captions": "episodes/<slug>-c03/audio/captions.json" },
     // sem "audio.bgm": a trilha contínua vem do longo.json e entra na junção
     // "brandOutro" só no último capítulo
     ...
   }
   ```
5. **Validação do vídeo inteiro:** `npx tsx scripts/validate_longo.ts <slug>` (roda o validador de cada capítulo + as regras do vídeo longo). Zero erros; trate os avisos.
6. **Prévia por capítulo:** `npx tsx scripts/qa_contact_sheet.ts <slug>-cNN --every 4000 --cols 4` e olhe cada folha. Revisor frio do vídeo mudo por capítulo (`camada-extra-qa/revisores-frios.md` §2, folha `--cego`): ele precisa entender o capítulo sem som.
7. **Render:** `npx tsx scripts/render_longo.ts <slug>` — renderiza só os capítulos que mudaram, junta, mixa a trilha com ducking, normaliza (-14 LUFS) e escreve `episodes/<slug>/capitulos.txt`. Um capítulo só: `--only c03`. Recorte de teste: `npm run render <slug>-c03 -- --frames 0-150 --out out/teste.mp4`.
8. **QA do vídeo inteiro** (skill `camada-extra-qa`, por capítulo) → **embalagem final** (`camada-extra-longo-embalagem`) → **publicação** (`camada-extra-longo-publicar`).

## O quadro 16:9

- **Terços:** o explicador fica no terço esquerdo ou direito, nunca no centro morto; o que ele explica (objeto, placa, gráfico) fica no terço oposto. Alterne o lado entre capítulos.
- **Câmera 3D:** o `fov` é vertical; no 16:9 o campo horizontal é largo. Planos de fala podem ser mais fechados que nos Shorts (distância 4–6) e planos de estabelecimento mostram o cenário inteiro — aproveite para **profundidade** (algo em primeiro plano, explicador no meio, cenário ao fundo).
- **Gráficos e carimbos** (`graphics[]`, `stamps[]`): use `cx` para pôr o gráfico ao lado do explicador (0.65–0.72 com explicador à esquerda; 0.28–0.35 com ele à direita). Na paisagem eles saem a ~70% do tamanho do vertical (`src/theme/uiScale.ts`), então cabem dois elementos lado a lado.
- **Legendas:** no rodapé (~86% da altura), uma linha, fonte menor que nos Shorts — nada essencial no rodapé.
- **B-roll:** foto grande (70% da altura), Ken Burns lento (escala 1.0 → 1.08 ao longo da cena). Fotos verticais: use `hybrid_pip` com o explicador ao lado em vez de tarjas pretas.
- **Zonas seguras:** 120 px nas laterais, 80 no topo, 140 embaixo (barra do player). O canto inferior direito fica livre.

## Ritmo de vídeo longo

| | Shorts | Longo |
|---|---|---|
| Nova composição | 1,5–3,5 s | **3–6 s** (corte, keyframe de câmera, gráfico, destaque) |
| Nada parado por mais de | 4 s | **8 s** (o validador do capítulo avisa) |
| Quebra de padrão (muda o TIPO de imagem) | — | **a cada 45–60 s**: 3D → foto → gráfico → mapa → explicador para a câmera |
| Close de reação | a cada 10–15 s | a cada 30–45 s |
| SFX | denso | **econômico**: só em impactos, revelações e transições de capítulo |

Com `"formato": "capitulo"` o validador usa as regras do longo: avisa composição parada por mais de 8 s e mede o B-roll no vídeo inteiro (25–45%), não por capítulo. Mediana entre composições de 3–5 s é o alvo.

## Variedade entre capítulos (o que mais cansa em 10 min)

- **Cenário 3D:** nenhum `setting` em mais de 35% do vídeo nem por mais de 90 s seguidos (o validador cobra). Mude de lugar a cada 1–2 capítulos; quando a história fica no mesmo lugar, mude céu (`day` → `sunset` → `night`), ângulo e props.
- **Abertura de capítulo:** cada capítulo abre com uma **cartela** (`graphics[]` `title_card` de 1,5–2 s com o título do capítulo) sobre um plano diferente do capítulo anterior (outro tipo de cena ou outro cenário — o validador avisa se dois vizinhos abrem igual).
- **Transições entre capítulos:** o primeiro quadro de cada capítulo entra com `transitionIn` forte (`zoom`, `flash`, `layer_wipe`, `rewind` para voltar no tempo); dentro do capítulo, prefira `cut` e `whip`.
- **Explicador para a câmera** (`closeUpExpression` ou plano médio frontal) em 1–2 momentos por capítulo: é a "conversa" que o vídeo longo permite.
- **Gags visuais:** 1 por capítulo, não 3 por minuto.

## Trilha e tela final

- **Trilha contínua:** `longo.json` → `"bgm"` (volume 0.12–0.18). Nenhum capítulo tem `audio.bgm`. O `render_longo.ts` mixa com ducking sob a voz e fade de 2 s/4 s.
- **Tela final:** nos últimos 20 s do último capítulo, uma cena calma (plano aberto, céu, explicador no terço esquerdo acenando) **sem texto no centro e à direita** — é onde entram os elementos de tela final do YouTube (vídeo seguinte + inscrever). `brandOutro` curto (≤ 1,5 s) antes disso, ou nenhum.

## Antes de entregar

- [ ] Todos os capítulos com `"format": "horizontal"`, `"formato": "capitulo"`, mesmo `badge` e `arco`; selo só no cap. 1; `brandOutro` só no último; nenhum `audio.bgm`
- [ ] `validate_longo.ts` sem erros; avisos tratados (cenário ≤ 35% e ≤ 90 s seguidos; B-roll 25–45%; sem 25 s parado; vizinhos abrindo diferente)
- [ ] Cartela de capítulo em cada capítulo; quebra de padrão a cada 45–60 s
- [ ] Explicador nos terços, alternando o lado; gráficos no terço oposto
- [ ] Folha de contato de cada capítulo revisada; revisor frio do vídeo mudo entendeu cada capítulo
- [ ] Últimos 20 s limpos para a tela final
- [ ] `render_longo.ts` concluído: `out/<slug>.mp4` de 7–10 min e `episodes/<slug>/capitulos.txt`
