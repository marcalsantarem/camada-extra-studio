# Formato antigo do vídeo longo (`"formato": "capitulo"`)

Só para refazer vídeos que já nasceram assim (ex.: `origem-natal`) ou quando o usuário pedir o visual dos Shorts em paisagem. Vídeo novo usa o formato documental (`SKILL.md`). Um vídeo não mistura os dois.

O motor é o dos Shorts (mesmo schema, cenas 3D, B-roll, gráficos e SFX; referência em `camada-extra-diretor/estilo-antigo.md`). O fluxo e os comandos são os mesmos do `SKILL.md`; o storyboard do capítulo é:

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

## Checklist

- [ ] Todos com `"format": "horizontal"`, `"formato": "capitulo"`, mesmo `badge` e `arco`; selo só no cap. 1; `brandOutro` só no último; nenhum `audio.bgm`
- [ ] Cenário ≤ 35% e ≤ 90 s seguidos; B-roll 25–45%; sem 8 s parado; vizinhos abrindo diferente
- [ ] Cartela em cada capítulo; quebra de padrão a cada 45–60 s; explicador nos terços, alternando o lado
- [ ] Últimos 20 s limpos para a tela final
