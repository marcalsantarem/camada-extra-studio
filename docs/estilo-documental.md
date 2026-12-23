# Estilo documental — vídeo longo (`"formato": "documental"`)

Padrão visual dos vídeos longos do Camada Extra: **documentário escuro e calmo, contado com foto real, globo e pouco texto; o 3D e os personagens do canal entram como maquetes de museu.** Não vale para Shorts.

Exemplo vivo: `episodes/exemplo-documental/storyboard.json` (43 s, abertura do Varig 254). Copie as cenas dele antes de inventar uma do zero.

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
- Meta no vídeo inteiro: **foto 35–55%, globo 10–30%, maquete 20–40%**.
- Tudo que é refeito leva `"reconstruction": true` (selo ILUSTRAÇÃO). Toda foto tem crédito.

## 2. Cenas

Tempos em ms desde o início do capítulo; cada cena começa onde a anterior termina (o motor cruza as duas em 560 ms). Campos e limites completos: `src/schema/documental.types.ts` (ou `documental.schema.json`).

| `sceneType` | Para quê | Atenção |
|---|---|---|
| `photo` | prova, lugar, época | `from`/`to` = ponto de interesse (0–1) e zoom, 1.06 → 1.18. `look`: `natural`, `escuro`, `noite`, `sepia`, `contraste` (documento apagado), `vivo` (quando a fala aponta uma cor da foto). Foto vertical: `"layout": "card"` |
| `portrait` | apresentar uma pessoa | rode antes `python3 scripts/recorte_retrato.py <foto>`; texto fica do lado oposto a `side` |
| `flyover` | voar sobre uma paisagem | a foto precisa de **horizonte visível** e chão plano; `horizon` = altura dele (0 = topo). `airplane` põe o avião |
| `page` | documento verdadeiro de perto | página com 3 de altura centrada em 0,0; câmera a ~1,5 de distância, vinda de baixo |
| `globe` | onde, distância, rota, passagem das horas | `alt`: 0.25 estado · 0.5 país · 1.5 continente · 3 Terra. `sun` longe do lugar = noite com cidades acesas |
| `maquette` | explicar, encenar, analogia | §3 |
| `sheet` | documento refeito | cada caractere no tempo da palavra falada; `redAtMs` no detalhe que importa |
| `title_card` | abrir capítulo | `layer` = a camada (pergunta) que o capítulo trabalha |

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

`python3 scripts/som_documental.py <slug>-cNN` gera `audio/ambiente.wav`: um grave contínuo + `sounds[]`, já abaixados sob a voz (o `render.ts` refaz sozinho quando o storyboard muda).

`toque` em cada camada que acende · `impacto` na revelação (2–4 por minuto) · `subida` antes dela · `passagem` nas trocas grandes · `vento`/`motor` com `durationMs` · `clique`/`carimbo` em objetos. A música é uma só, baixa, do `longo.json`. Os efeitos cômicos dos Shorts não entram.

## 8. Custo

Sem placa de vídeo sai ~2 quadros/s: **~2 h para 8 minutos** (cenas de foto são mais rápidas). O `render_longo.ts` só refaz o capítulo que mudou. `--nitidez 1.5` deixa o 3D em 1080p nativo, bem mais lento; use só com placa de vídeo.

## Short derivado (vertical)

Short tirado de um vídeo longo, com as mesmas imagens, maquetes e fatos, mas roteiro e narração próprios: gancho e entrega dele, sem contar a resposta central do longo. Modelo: `episodes/ano-novo-origem/build_shorts.py` (prévia e ponte).

- `"formato": "documental"`, `"format": "vertical"`, `"longo": "<slug do longo>"` (põe o link do longo na descrição), `"burnedCaptions": true`, `emphasis` (palavras coloridas) e `bgm` (trilha própria, mixada no render).
- Quadro de trabalho 720×1280, sai em 1080×1920. Cenas: `photo`, `page`, `globe` e `maquette`. Sem entrada e saída em preto; trocas mais secas.
- A legenda fica a 70% da altura: nada importante entre 850 e 940 px. Texto `top` entra a 140 px; à direita e no rodapé ficam os botões do app.
- Maquete larga não cabe: empilhe (meses em 3×4, placas uma sobre a outra), câmera mais longe, `fov` ~38–40. Personagem a pelo menos 1 unidade da borda.
- O texto final chama o longo. Na prévia, que sai antes dele, diga a data ("Vídeo completo · 1º de janeiro"), nunca "no canal".
- Agenda: `publish_youtube.py <slug> --slot previa|vd-longo --longo <slug do longo>`. O "Vídeo relacionado" é ligado à mão no YouTube Studio.
