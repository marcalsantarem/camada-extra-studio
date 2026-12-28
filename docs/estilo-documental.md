# Estilo documental — o visual do canal (`"formato": "documental"`)

Padrão visual do Camada Extra, nos vídeos longos **e nos Shorts**: **documentário escuro e calmo, contado com foto real, globo e pouco texto; o 3D e os personagens do canal entram como maquetes de museu.** As seções 1 a 8 descrevem o vídeo longo; o que muda na vertical está em "Shorts", no fim.

Exemplo vivo do longo: `episodes/exemplo-documental/storyboard.json` (43 s, abertura do Varig 254). Copie as cenas dele antes de inventar uma do zero.

Os números vêm da medição de um canal documental de referência. Aproveitamos a gramática (ritmo, luz, texto), nunca frases, imagens, mapas ou músicas dele.

## 1. As duas metades

| Do documentário | Do Camada Extra |
|---|---|
| Foto real em tela cheia, sempre em movimento lento | Personagens (os mesmos sprites), agora iluminados pela cena e com sombra |
| Globo com dia/noite, zoom contínuo até a cidade | Modelos 3D da biblioteca em cima de um pedestal com anel vermelho |
| Texto pequeno em caixa alta, uma ideia por vez | Pilha de camadas com o "+" vermelho, selo do canal, paleta e fontes |
| Silêncio, escuro, tempo para olhar | A analogia engraçada (a saída errada da estrada), uma por capítulo |

**Regra de ouro:** a foto prova, o globo situa, a maquete explica. Se a maquete está contando algo que uma foto real mostraria melhor, troque pela foto.

- Personagem **só em maquete** (apresenta, aponta, vive a analogia). Nunca por cima de foto real: tira a credibilidade da prova.
- Referência para o tempo que não é motion: **foto 35–55%, globo 10–30%, maquete 20–40%**. Motion graphics não tem limite.
- Tudo que é refeito leva `"reconstruction": true` (selo ILUSTRAÇÃO). Toda foto tem crédito.

## 2. Cenas

Tempos em ms desde o início do capítulo; cada cena começa onde a anterior termina (o motor cruza as duas em 560 ms). Campos e limites completos: `src/schema/documental.types.ts` (ou `documental.schema.json`).

| `sceneType` | Para quê | Atenção |
|---|---|---|
| `photo` | prova, lugar, época | `from`/`to` = ponto de interesse (0–1) e zoom, 1.06 → 1.18. `look`: `natural`, `escuro`, `noite`, `noite_duotone` (sombras em carvão quente + médios azuis), `sepia`, `contraste` (documento apagado), `vivo` (quando a fala aponta uma cor da foto). Foto vertical: `"layout": "card"` |
| `portrait` | apresentar uma pessoa (longo e Short) | rode antes `python3 scripts/recorte_retrato.py <foto>` (gera e audita `_fg.webp`/`_bg.jpg`); aceita `palavraCamada` (ano/palavra gigante entre o fundo e a pessoa) |
| `flyover` | voar sobre uma paisagem | a foto precisa de **horizonte visível** e chão plano; `horizon` = altura dele (0 = topo). `airplane` põe o avião |
| `page` | documento verdadeiro de perto | página com 3 de altura centrada em 0,0; câmera a ~1,5 de distância, vinda de baixo |
| `globe` | onde, distância, rota, passagem das horas | `alt`: 0.25 estado · 0.5 país · 1.5 continente · 3 Terra. `sun` longe do lugar = noite com cidades acesas |
| `maquette` | explicar, encenar, analogia | §3 |
| `sheet` | documento refeito | cada caractere no tempo da palavra falada; `redAtMs` no detalhe que importa |
| `title_card` | abrir capítulo | `layer` = a camada (pergunta) que o capítulo trabalha |
| `motion` | conta, comparação, linha do tempo, mapa animado, tela de computador, telestração, revelação física | peças de `docs/motion-graphics.md`; sem limite de quantidade, no Short e no longo: use quanto a história pedir. Também entram por cima de foto e globo (`overlays`) e nas trocas (`enter`). Qualquer peça aceita `boil` calibrado por classe |

**Hierarquia visual em 3 planos:** "poluído" não é coisa demais, é **peso igual em tudo**. Mantenha fundo de baixo contraste/desfocado, **um único sujeito nítido** com a cor de acento principal (no máximo 3 cores vivas na cena) e elementos de suporte/telestração subordinados à fala.

## 3. Maquete

Pedestal no escuro, um foco de luz, poeira no ar. Objetos: `host`, `model` (`assets/models/catalog.json`), `airplane`, `panel` (placa), `image` (foto real emoldurada), `book`, `radar`, `fan` (ventilador, com `power` no tempo), `crowd` (até 600 iguais, aparecendo com `count`), `block`, `light`. Qualquer objeto aceita `moves` (trajetória) e `tilt` (gangorra).

- **Personagem:** `variant` = pasta de `assets/characters/sprites/` (`piloto` só tem `parado`, `apontando`, `segurando`). Escala 1 ≈ 2 unidades de altura. `lit`: 0.18 normal; 0.07 em cena escura.
- **Câmera:** no mínimo 2 chaves, de `startMs − 300` a `endMs + 300`, para não parar na passagem. Distância 6–9, `fov` 29–34, altura 1,2–3. Um travelling lento vale mais que três cortes.
- **Composição:** personagem num terço, texto (`position: "free"`) no espaço vazio do outro. Mire a câmera ao lado dele para abrir esse espaço.

| Luz | `mood` | Quando |
|---|---|---|
| Museu | padrão | explicar um objeto |
| Interrogatório | `level` 0.02 → 1, `ambient` 0.22, `beam` 0.22 | revelar alguém: começa no escuro e acende na palavra |
| Apagão | `level` 1 → 0.012 | algo se perde ou some |
| Entardecer | `key` #FFB077, `rim` #9FB4F0, `background` #2A2036, `level` 0.4, `ambient` 1.2 | lugar e época |
| Noite | `key` #A8BEE8, `rim` #6E8AC4, `background` #0A0F1A, `level` 0.6, `ambient` 1.5 + um `light` quente | estrada, espera, medo |

## 4. Texto

- `bottom` sobre foto e globo; `top` para as perguntas; `free` ao lado do personagem.
- Até **~5 palavras**, 36–56 px, caixa alta automática. `eyebrow` = linha fina de cima (quem, quando, unidade).
- Entra **100–250 ms antes** da palavra falada; **150–250 ms** de vazio entre um texto e outro.
- O texto **não repete a fala**: fixa o nome, a data ou o número. Trechos sem nenhum texto são bons.
- Vermelho só no erro ou na descoberta; âmbar só em camada paga. `stamp` só para veredito, no máximo 1 por capítulo. Número que cresce: `counter` com `{n}`.
- Sem legenda queimada (`burnedCaptions: false`): a legenda é a do YouTube.

## 5. Ritmo

- Cena média 4–7 s; até **13 s** na mesma imagem se o texto mudar no meio. A câmera nunca para.
- Alterne: depois de 2–3 maquetes, uma foto real ou o globo.
- Uma respiração por capítulo: 1–2 s escuros ou sem texto antes da frase mais importante.

## 6. Camadas (a assinatura)

1. A abertura faz **3 perguntas + 1 promessa em ~16 s**. Cada pergunta acende uma camada; a promessa acende a 4ª, vermelha, com "+" (`layers.lightAt`, 4 tempos no capítulo 1).
2. Cada pergunta é **paga uma vez** em algum capítulo: `layers.pay` no instante da resposta (fica âmbar).
3. Os capítulos seguintes trazem `already: 4` e `alreadyPaid` com as que já foram pagas. O `validate_longo.ts` confere.
4. O clímax paga a promessa: volte à camada vermelha com uma `title_card` de `layer: 4`.

## 7. Som

`python3 scripts/som_documental.py <slug>-cNN` gera `audio/ambiente.wav` e `audio/sfx_map.json`: um grave contínuo + `sounds[]` + (com `"autoSounds": true`) SFX derivados automaticamente das transições e peças, com prioridade, espaçamento mínimo, micro-variação de tom e limitador 4× (`−1,5 dBTP`). O `render.ts` refaz sozinho quando o storyboard muda.

`toque` em cada camada/contador · `impacto` na revelação (2–4 por minuto) · `subida` antes dela · `passagem`/`corte_ar` nas trocas · `giz` em rabiscos/setas/fluxos · `papel` em jornais/cheques/rasgos · `obturador` em fotos · `vento`/`motor` com `durationMs` · `clique`/`carimbo`. Para variar o clima ou abrir um silêncio na virada, use `bgmParts` (`trilha_partes` no kit). Antes de adicionar uma música nova em `assets/bgm/`, passe-a em `python3 scripts/ouvir_trilha.py`.

## 8. Custo

Sem placa de vídeo sai ~2 quadros/s: **~2 h para 8 minutos** (cenas de foto são mais rápidas). O `render_longo.ts` só refaz o capítulo que mudou. `--nitidez 1.5` deixa o 3D em 1080p nativo, bem mais lento; use só com placa de vídeo.

## Shorts (vertical)

**Padrão oficial de todos os Shorts do canal.** Mesma gramática do longo, em pé e mais rápida. Referências aprovadas: `ano-novo-origem-previa` e `ano-novo-origem-ponte` (`episodes/ano-novo-origem/build_shorts.py`). Passo a passo: skill `camada-extra-diretor`. Peças: `scripts/doc_kit.py`.

| | Vídeo longo | Short |
|---|---|---|
| Quadro de trabalho → saída | 1280×720 → 1920×1080 | 720×1280 → 1080×1920 |
| Cenas | todas | `photo` (foto ou filme), `portrait` (2,5D com `palavraCamada`), `page`, `globe`, `maquette`, `motion` |
| Cena média | 4–7 s | 3–3,5 s; troca mais seca (240 ms) |
| Começo e fim | do preto e para o preto | direto na imagem, final emenda no começo |
| Legenda | a do YouTube | queimada (`burnedCaptions`), com `emphasis` |
| Texto | rodapé esquerdo, 36–56 px | no alto, 44–62 px; número sozinho 80–110 |
| Mistura | motion sem limite; no resto do tempo, foto 35–55%, globo 10–30%, maquete 20–40% | livre conforme o assunto: ao menos 1 prova real, maquete até ~70%; ou Short de motion (60% ou mais), que pode ficar sem foto |
| Trilha | `longo.json` (`bgm` ou `bgmParts`) | `bgm` ou `bgmParts` do storyboard, mixada no render |
| Camadas | sim | não |

**Mapa da tela (720×1280):** crédito da foto em 108 px · texto do alto a partir de 140 px · área da imagem de 260 a 850 · legenda de 850 a 940 · abaixo de 1.050 e nos ~107 px da direita ficam os botões do app. Antes de revisar no olho, rode `python3 scripts/qa_autorrejeitar.py <slug>`.

**Maquete:** largura útil ~3 unidades. Empilhe (meses em 3×4, placas uma sobre a outra), câmera a 9–14, `fov` 38–40. Personagem com escala 0,5–0,8.

### Short tirado de um vídeo longo

Roteiro e narração próprios, com gancho e entrega dele, usando as imagens, maquetes e fatos do longo (`"longo": "<slug>"`, que põe o link na descrição). Não conta a resposta central do longo.

- **Dois por longo:** a **prévia** (noite anterior) e o **Short do longo** (noite do mesmo dia). Produza junto com o longo.
- O texto final chama o longo. Na prévia, que sai antes dele, diga a data ("Vídeo completo · 1º de janeiro"), nunca "no canal" nem "amanhã".
- Agenda: `publish_youtube.py <slug> --slot previa|vd-longo --longo <slug do longo>`. O "Vídeo relacionado" é ligado à mão no YouTube Studio.

### Short jornalístico (notícia do dia)

Mesmo estilo, com cara de documentário de notícia. Selo `NOTICIA`, 70–90 s, motion em 60% ou mais. Modelo: `episodes/ataque-cuba/`.

- **Ordem:** o fato e a imagem mais forte → o tamanho dele na história → "o que se sabe" → o que diz cada lado → como chegou aqui → e agora.
- **Toda versão tem dono:** "segundo os americanos", "Trump diz", "segundo ele". Só o que várias fontes independentes confirmam é dito como fato.
- **O que não foi confirmado é dito na fala e carimbado na tela** ("SEM CONFIRMAÇÃO").
- **Hora da apuração na tela** (`Plantao`) e na descrição. Antes do render, uma última busca: se o caso andou, o texto muda.
- **Frase entre aspas só se foi dita**; o que é resumo nosso vai sem aspas (`Citacao` com `aspas=False`).
- **Sem humor, sem personagem** e sem imagem de vítima identificável em sofrimento. Imagem de arquivo não passa por imagem do dia.
- Fotos de agência levam crédito e só entram quando o dono do canal autoriza.
