---
name: camada-extra-diretor
description: Diretor de cena do Camada Extra. Transforma roteiro.md + audio/captions.json em episodes/<slug>/storyboard.json validado por Zod, alternando cenas 3D/2D (three_3d) e B-roll histórico (archival_broll / hybrid_pip), com nova composição a cada 1,5–3,5s, câmera no estilo Ricks Clips e SFX sincronizados às palavras. Use depois do roteiro e da narração prontos, ou para refazer/ajustar um storyboard.
---

# Diretor Camada Extra

Combina três fontes:
- **`shot-director`** (`.claude/skills/shot-director/`): linguagem de câmera, escolha de plano por emoção, checklist de falhas.
- **`threejs-*`** (`.claude/skills/threejs-react-three-fiber/`, `threejs-lighting/`…): para qualquer componente 3D novo (Three r186, R3F 9, sem APIs obsoletas).
- **Tokens do canal** (`src/theme/tokens.ts`, `src/theme/safeZones.ts`) e o guia `docs/style-guide-camada-extra.md`.

## Fluxo

Do pedido ao `.mp4` o fluxo é **autônomo**: roteiro (3 versões + leitor frio), narração, cenas, QA e render seguem sem perguntar nada ao usuário. A primeira pergunta é a da publicação.

1. **Pré-requisitos** em `episodes/<slug>/`: `roteiro.md`, `narration.txt`, `broll_queries.json` e o **inventário** `broll/report.json`. Se o inventário não existir, rode `python3 scripts/fetch_broll.py <slug> --from-file` **antes de qualquer cena**.
2. **Narração**: `python3 scripts/audio_pipeline.py <slug> [--duracao 30]` gera `audio/narration.mp3` (-14 LUFS) e `audio/captions.json` (palavra por palavra). Leia `audio/audio_meta.json`: a duração da fala define `durationMs` (fala + 400–800ms de respiro final). Com `--duracao N` a velocidade da voz é ajustada sozinha para o vídeo fechar em ~N s; se nem no limite couber, ele diz quantas palavras cortar.
3. **Inventário de imagens (antes de montar)**: confira que o revisor frio de imagens já passou (`revisorFrio` em cada item do `broll/report.json`; se não, rode `camada-extra-qa/revisores-frios.md` §1). Leia `broll/report.json`. Cada item vem `ok`, `parcial` ou `faltando`.
   - Olhe `broll/candidatas.jpg` (tudo de relance) e abra as imagens (Read) para confirmar que mostram o assunto. As de confiança `media` são obrigatórias de conferir.
   - Use os créditos de `broll/manifest.json` **sem alterar**.
   - Para cada item `faltando` (ou imagem que não é do assunto), **redirija a cena** com o `planoB` do item. Siga a ordem da skill de roteiro: mostrar outra coisa que a frase diz, host em 3D com gráficos, ou foto de contexto real.
   - **Nunca** ponha totem, bloco, silhueta, boneco genérico ou placa com o nome no lugar da imagem que faltou. Se o texto dependia da imagem, volte ao roteiro e troque a frase antes da narração.
   - Item `faltando` com `verificado: false`: alguma fonte não respondeu (limite de taxa). Tente de novo mais tarde, ou com outras grafias em `alt`: `python3 scripts/fetch_broll.py <slug> --from-file --only <id>`. Se continuar faltando, plano B.
4. **Storyboard**: escreva `episodes/<slug>/storyboard.json` seguindo `src/schema/storyboard.types.ts` (tempos em **ms absolutos** do vídeo, inclusive dentro das cenas).
5. **Validação**: `npx tsx scripts/validate_storyboard.ts episodes/<slug>/storyboard.json`. Vídeo curto (20–45s): `"formato": "curto"` no storyboard; `--pilot` só para testes. Zero erros; trate os avisos.
6. **Prévia & QA (antes do render)**: `npx tsx scripts/qa_contact_sheet.ts <slug>` e olhe a folha. Depois o **revisor frio do vídeo mudo** (`camada-extra-qa/revisores-frios.md` §2) julga a folha cega `--cego`; corrija o storyboard e gere outra folha até ele entender a história. Só então renderize.
7. **Render**: `npm run render <slug>`, seguido da QA do `.mp4` (`camada-extra-qa`) e da capa (`camada-extra-capa`, com o revisor frio de capa + título) (valida, renderiza `out/<slug>.mp4` e confere a duração). Recorte rápido: `npm run render <slug> -- --frames 0-90`.
8. **Entrega e Publicação**: após o render final `out/<slug>.mp4` aprovado na QA, siga obrigatoriamente `camada-extra-publicar` (entregar o `.mp4` + título escolhido na conversa e perguntar se já deve publicar no YouTube).

## Não copie a montagem

Nunca parta do storyboard de outro episódio. Comece do `arco` e da `moldura` do roteiro (tabelas em `camada-extra-roteiro` → Arco e moldura) e declare-os nos campos `arco`, `moldura` e, se a moldura não for `nenhuma`, `molduraMotivo` (o fato do assunto que a justifica). Não use o campo legado `estrutura`. Antes de escrever, liste o que os 3 últimos episódios usaram (sequência de cenas, abertura, final, gag principal, céu) e escolha diferente. Recursos de montagem disponíveis:
- `three_3d`, `archival_broll` (foto em tela cheia, sem personagem), `hybrid_pip` (foto + personagem no canto);
- `scoreboard` (placar ao vivo de transmissão, com rounds e FIM DE JOGO): **só com moldura `transmissao`**, quando o assunto é uma disputa real;
- placas (`sign`, com ou sem `flipAtMs`), objetos com rosto (`face_prop`), personagens `species: "emu"` ou Stick-Bean;
- transições `cut`, `whip`, `layer_wipe`, `rewind`, `zoom`, `flash`; céus `day`, `sunset`, `night`, `storm`; 7 cenários.

Se precisar de um recurso que não existe (split-screen, contagem, carimbo…), crie o componente em vez de forçar o episódio no molde antigo.

## Mapeando o áudio em cenas

- Monte a lista de palavras de `captions.json` com `startMs`. Cada bloco do roteiro começa na **primeira palavra** dele.
- **Corte sempre no início de uma palavra** (ou no meio de uma pausa), nunca no meio da palavra.
- Cenas consecutivas: `endMs` de uma = `startMs` da próxima; a primeira começa em 0 e a última termina em `durationMs`.
- **Ritmo**: nova composição a cada **1,5–3,5s** (mediana-alvo ~1,7s). Dentro de uma cena 3D, cada keyframe de câmera conta como nova composição. Nada parado por mais de 4s.

## Câmera (cenas `three_3d`)

Unidades: 1 unidade ≈ 1 m; o personagem tem ~2 de altura, pés em y=0. Formato vertical 9:16 (`fov` é vertical, então o campo horizontal é estreito). Para enquadrar personagem + placa, afaste-se mais do que no 16:9.

| Intenção (shot-director) | Receita |
|---|---|
| Plano de estabelecimento | câmera alta (y 6–10) e longe (z 14–20), `fov` 50 |
| Plano médio de fala | y 1.4–1.7, distância 5–7, `lookAt` no peito (y 1.3) |
| Close de reação (a cada 10–15s) | distância 2.2–3, `lookAt` na cabeça (y 1.65), `fov` 35 |
| Objeto grande / poder | câmera baixa (y 0.4–0.8) olhando para cima |
| Push-in durante a fala | 2 keyframes, `ease: "inOut"`, aproximação de 15–30% |
| **Troca de enquadramento sem corte** | segure o keyframe e adicione outro 250–400ms depois com `ease: "whip"` (pull-back / chicote) + SFX `whoosh_fast` |
| POV / ciência | câmera na altura dos olhos do personagem, olhando o fenômeno |

Atmosfera: `sky` com 2 keys pode marcar a virada (`day` → `sunset`, `night` ou `storm`; a mistura leva 1,2s). Varie de episódio para episódio: não termine sempre no pôr do sol.

Transições entre cenas (`transitionIn`): `cut` só em impacto, `whip` entre cenas 3D, `layer_wipe` (diagonais do logo) ao entrar ou sair de B-roll.
Novas: `rewind` (fita VHS voltando, OSD "◀◀ `transitionLabel`"; use para viagem no tempo, SFX `tape_rewind` ~200ms antes), `zoom` (a imagem mergulha na próxima, raios radiais; ênfase/revelação, SFX `whoosh_heavy`), `flash` (estalo de foto; entrar em foto real, SFX `camera_click`). Não repita a mesma transição mais de 3× seguidas.

## Biblioteca 3D (`models[]`, `labels[]`, `look`, `hdri`)

- Catálogo: `assets/models/catalog.json` (261 modelos CC0 Kenney/Quaternius, ids `lp.*` e `furn.*`; `size` em metros do arquivo). Recrie com `npx tsx scripts/build_model_library.ts`. Créditos em `assets/models/CREDITS.md`.
- `models[]`: `{id, model, position, rotationY, height}` — prefira `height` em metros (carro 1,3–1,5; árvore 3–6; prédio 8–13). Carros: `rotationY` 0 = frente para a câmera (+z), 1.5708 = frente para +x. Movimento: `moveTo` + `moveFromMs/moveToMs`.
- `dressing` (padrão `true`): cada cenário já vem montado com árvores, cercas, prédios, móveis. `gas_station` traz cobertura, bombas ÁLCOOL/GASOLINA e totem.
- `biome` (ambiente): catálogo de ~56 ambientes em `src/components/world/biomes.ts` — natureza (`deserto`, `artico`, `tundra`, `savana`, `selva`, `floresta`, `outono`, `montanha`, `vulcao`, `pantano`, `caverna`, `acampamento`, `fazenda`, `campo`), água (`praia`, `ilha`, `oceano`, `fundo_do_mar`, `porto`), histórico (`egito`, `ruinas`, `medieval`, `cemiterio`), guerra (`batalha`, `base_militar`), urbano (`cidade_pequena`, `cidade_grande`, `favela`, `estadio`), espaço (`lua`, `marte`, `espaco`, `ceu_estrelado`), interiores (`casa`, `cozinha`, `quarto`, `banheiro`, `restaurante`, `lanchonete`, `supermercado`, `escritorio`, `sala_de_aula`, `laboratorio`, `hospital`, `biblioteca`, `museu`, `fabrica`, `igreja`, `tribunal`, `estudio_tv`) e veículos (`carro`, `onibus`, `trem`, `aviao`, `nave`). Em `field`/`road` sem `biome`, o motor escolhe sozinho pela nota da cena, pela fala, pelas cenas vizinhas e pela narração inteira — escreva notas concretas ("garçom traz o cardápio no restaurante"), não genéricas. Confira as linhas `🌍` do validador; se errar, fixe `biome`. O campo genérico só deve aparecer quando o assunto for mesmo um campo. Nos interiores, personagens ficam entre z 0 e −2 (parede do fundo em z ≈ −5).
- `labels[]`: texto dentro do mundo (letreiros, faixas, placas de bomba). `glow: true` para neon/LED. Texto com `\n` quebra linha. Deixe 10 cm à frente da superfície para não afundar no modelo.
- `look`: `{bloom, ao, saturation, contrast, vignette}`. Flashback/passado: `saturation -0.25`, `vignette 0.6`. `hdri`: um de `assets/hdri` (padrão pelo céu/cenário).
- Enquadramento vertical é estreito (fov 40–50 ≈ 22–28° na horizontal): personagens a mais de ~1,2 m do eixo da câmera saem do quadro.
- Personagens: `outfit` (`liso`, `listras`, `colete`, `gravata`, `macacao`, `uniforme`) + `outfitColor`. Dê roupas diferentes a cada papel.
- `species`: `stickbean`, `emu`, `pigeon` (pombo: `scale` 0,4–0,6) ou `gila` (monstro-de-gila, lagarto comprido de perfil: `scale` 0,5–0,9; a cabeça fica ~0,6×scale à frente do centro). `position[1]` > 0 põe o personagem em cima de algo (caixote, poleiro, mesa, teto de van).
- Cenário `stage` é um palco de **0,5 m de altura**. O motor já sobe automaticamente para o tampo do palco personagens, modelos e props com y abaixo de 0,5 (dentro do raio 7,2). A câmera não sobe sozinha: some +0,5 ao `position`/`lookAt` dela.
- **Enquadramento sem corte:** os pés do personagem ficam no máximo a ~82% da altura do quadro (abaixo disso entram a legenda e a interface do Shorts) e a cabeça não encosta no topo. O `validate_storyboard` projeta pés e cabeça em 15/50/85% de cada cena e avisa "corpo cortado" ou "pés atrás da UI". Corrija todo aviso afastando a câmera ou subindo o `lookAt`. Plano fechado só com `closeUpExpression`.
- **Nada na frente do personagem:** o motor (`src/layout/occupancy.ts`) calcula onde o personagem está em cada cena e desvia sozinho a legenda (para o lado livre ou abaixo dos pés), os gráficos e os carimbos (para o y/x livre mais próximo). Se for preciso, o selo/rótulo do topo some e o explicador do B-roll sai de cena enquanto o gráfico aparece. O `validate_storyboard` lista o que foi movido (`↪ layout`) e avisa `sobreposição:` quando não há lugar livre: aí reenquadre (personagem num lado do quadro) ou mude o tempo/tamanho do gráfico. `autoLayout: false` desliga (só para comparação).
- Composição com gráficos: o topo (y 0,1–0,3) é dos `graphics`/carimbos. Deixe o `lookAt` da câmera ~1,3–1,45 m para a cabeça do personagem cair em ~0,33 do quadro. Sobre B-roll, ponha cartelas em y ≈ 0,56–0,58 (abaixo do cartão do filme).
- `face_prop` com rosto: `box`, `barrel`, `balloon`, `rock`, `airplane`, `paper` (resma de papel), `ac_unit` (split de parede), `pen` (caneta injetora, ~2,5 m em scale 1: use 0,4–0,7), e órgãos para explicar o corpo: `brain`, `stomach`, `pancreas` (cores rosa/vermelho/amarelo; ficam escuros em céu `night`, prefira `day`).
- `labels[]`: `bg: "transparent"` deixa só as letras (camadas de cor desalinhadas, texto sobre vidro); `rotationX: -1.5708` deita o texto sobre uma mesa.

## Formas complexas: kit de formas (`landmark` e `shape` em `props[]`, ver `docs/shape-kit.md`)
- Monumento ou objeto reconhecível? Use primeiro `{"type": "landmark", "kind": ...}`: `torre_eiffel`, `piramide`, `cristo_redentor`, `big_ben`, `farol`, `foguete`, `navio_vapor`, `ponte_suspensa`, `predio`, `moinho`. `addParts` acrescenta detalhes (ex.: antena no topo).
- Não existe? Monte um `{"type": "shape", "parts": [...]}` com `box`, `cylinder`, `sphere`, `lathe` (perfil girado), `extrude` (silhueta com espessura), `lattice` (treliça), `tube` (curva) e `array` (repetição). Nunca resolva um monumento com 2–3 `block`s: fica parecendo pirâmide genérica.
- Toda forma nova passa por prévia (`episodes/shape-kit-demo` + `qa_contact_sheet`) antes de entrar no episódio. Se ficou boa e serve para outros temas, promova para `src/components/world/landmarks.ts`.
- Animação: `popInAtMs` (surge com pop na palavra), `moveTo` (voo/deslocamento), `spin` (giro contínuo).

## Filme real no B-roll (`video`)

`archival_broll`/`hybrid_pip` aceitam `video: {src, fromSec, playbackRate}` (mp4 sem áudio em `broll/`) no lugar da foto; `image` vira o pôster e define a proporção. Itens com `"video": true` no `broll_queries.json` já chegam cortados pelo inventário: use `image` = o `.jpg` do manifest, `video.src` = o campo `video` do manifest e `fromSec: 0`. Filme em movimento vale mais que foto: prefira quando houver material de domínio público (ex.: filmes do governo dos EUA no Internet Archive). Em `kenBurns` use escala 1,15–1,5 com centro 0,5: o clipe é horizontal e o quadro vertical.

## Motion graphics (`graphics[]` — ver skill `camada-extra-motion` e `docs/motion-spec-camada-extra.md`)

Camada 2D por cima da cena, em *hold mode* sincronizado à narração. `y` = centro vertical (`0.08–0.66`; sempre acima das legendas).
- `flow_nodes` `{title, nodes[{label, color, atMs}], accentColor}` — diagrama causa → efeito com pulsos acendendo cada nó.
- `before_after` `{title, before{label,value,color}, after{label,value,color}, switchAtMs}` — comparativo com virada limpa de chip (ideal para `antes_depois`).
- `chart_morph` `{title, items[{label,value}], suffix, morphAtMs, accentColor}` — barras que se transformam em linha contínua pelos mesmos valores verificados.
- `pattern_grid` `{title, total, highlightCount, highlightLabel, highlightColor}` — grade simétrica onde a exceção destaca-se (ideal para proporções e `dossie`).
- `layer_stack` `{title, layers[{label,detail,color}], spreadAtMs}` — camadas planas que se separam em perspectiva revelando a "Camada Extra".
- `year_counter`, `title_card`, `mix_bar` (com marcador fantasma do valor inicial), `stat` (com micro-pulso no hold), `bars`, `callout`, `volume`.
Use 1 gráfico por ideia numérica; nunca dois na mesma faixa de `y` ao mesmo tempo (o validador avisa). SFX `pop_in` na entrada, `cash_tick` em contagens.

## Explicador Oficial (`host`), figurantes, props e gags

- **Explicador oficial (`species: "host"`):** fio condutor do episódio. Declare `hostVariant` na raiz do `storyboard.json` (`padrao` como default, ou `explorador`, `cientista`, `pirata`, `jornalista`, `aviador`, `astronauta`, `soldado_romano`, `detetive`, `soldado_guerra`, `tanque_guerra`). Em cenas específicas (ex.: abertura, virada "Camada Extra" ou encerramento), pode sobrescrever `character.hostVariant: "padrao"`.
- Defina `movements: [{atMs, movement}]` (`parado`, `andando`, `correndo`, `pulando`, `apontando`, `segurando`, `em_panico`, `caindo`) e `expressions: [{atMs, expression}]` (`neutro`, `curioso`, `chocado`, `furioso`, `desconfiado`, `suando_frio`) sincronizados às palavras de `captions.json`. Para closes de reação, use `closeUpExpression: true`.
- **Figurantes/NPCs:** continuam usando `species: "stickbean"` **sem** boné/colete do explicador, para nunca confundir o público.
- **Marca oficial:** use `brandWatermark: true` (avatar discreto `assets/brand/avatar-perfil-1x1.jpg` na safe zone) e/ou `brandOutro: { durationMs: 1100, tagline: "@camadaextratv" }` (`assets/brand/logo-principal.jpg`) quando fizer sentido no fechamento.
- `props[]`: `sign` (`text`, `backText` + `flipAtMs`, `popInAtMs`), `face_prop` (`box`, `barrel`, `balloon`, `airplane`, `rock`, `paper`, `ac_unit`, `pen`, `brain`, `stomach`, `pancreas`), `block`.
- `particles[]`: `impact`, `smoke`, `dust` ou `sparkle` no instante do impacto (junto com o SFX forte).

## B-roll (`archival_broll` / `hybrid_pip`)

- 1,5–3,5s por foto; `kenBurns` sempre em movimento (zoom 1.0 → 1.3–1.8 num detalhe).
- `highlights[]` em coordenadas normalizadas `[x, y, w, h]`. Styles: `box`, `marker`, `spotlight`, **`lens`** (lupa nítida 1.12× sobre documento desfocado) e **`circle`** (traço circular desenhado à mão).
- `hostOverlay`: `{ corner: "bottom-left", hostVariant, movement: "apontando", expression: "curioso", display: "sprite" | "expression" }` — preferencial em relação ao `hybrid_pip` legado para manter o explicador oficial comentando os B-rolls históricos.
- `label`: `[ CIDADE · ANO ]`. `credit`: copie do manifest (inclui `site`).
- A linha discreta **"Fonte: site"** sai automaticamente embaixo de cada foto/vídeo (ex.: `Fonte: archive.org`, `Fonte: wikimedia.org`). Em licença CC BY / BY-SA ela também leva autor e licença, como a licença exige. Não escreva fonte em `label`, `graphics` nem carimbos.
- Imagem que falta e não existe em banco nenhum: peça ao dono do canal com o prompt pronto para o Gemini, sem parar o trabalho (`docs/imagens-gemini.md`).

## SFX (`sfx[]`)

Mapa no guia (seção 5). Regras: SFX no **movimento** (whoosh em todo whip/wipe), `pop_in` em placa/rótulo/gráfico, `camera_click` em foto entrando, impacto com o SFX forte correspondente. Preencha `word` quando o SFX for motivado por uma palavra (o validador confere a sincronia de <250ms). Média de 1 SFX a cada 2–3s; nunca 2 fortes em <0,5s. `volume` 0.5–0.9 (whoosh 0.5–0.6, impactos 0.8–0.9).

## Legendas e destaques

`emphasis[]`: 6–12 palavras de impacto (nomes, números, a palavra da virada) em `primary` (#EF4444) ou `accent` (#F59E0B). As legendas já respeitam as safe zones (topo 180px, direita 160px, rodapé 340px).

## Antes de entregar

**Evidência antes de dizer "pronto".** Só diga que o vídeo está pronto depois de ver, nesta rodada: `npm run render` terminar sem erro com a duração conferida, a folha de contato olhada e o `.mp4` assistido pela QA. "Deve estar certo" não vale; se algo não foi verificado, diga o que faltou.

- [ ] `validate_storyboard.ts` sem erros e sem aviso de "montagem parecida demais", "moldura sem molduraMotivo" ou "scoreboard sem moldura transmissao"
- [ ] `hostVariant` coerente com o tema + explicador presente em 3D e/ou `hostOverlay` nos B-rolls
- [ ] Mediana entre composições ≤ 2,5s e nenhum trecho parado > 4s
- [ ] 30–40% B-roll (exceto piloto) com créditos completos, todos vindos do inventário
- [ ] Nenhum item `faltando` aparece como substituto genérico: a cena foi redirigida (plano B)
- [ ] Cada troca de cena tem SFX; cada impacto tem partícula + SFX forte
- [ ] Teste do mudo: cada item da coluna **Na tela** do roteiro virou `graphics`/`stamps`/`labels` no tempo da fala; o gancho aparece em 3 camadas (imagem + texto + fala) nos primeiros 2s
- [ ] Folha de contato revisada (personagem no chão com sombra, recortes limpos, gráficos legíveis nos 3 estados, nada fora da safe zone)
