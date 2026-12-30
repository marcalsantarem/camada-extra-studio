---
name: camada-extra-diretor
description: Diretor de cena dos SHORTS do Camada Extra, no estilo DOCUMENTAL VERTICAL (padrão oficial do canal) — foto e filme reais em tela cheia, globo e maquetes 3D de museu com o personagem, texto curto no alto, legenda queimada, trilha baixa. Transforma roteiro.md + audio/captions.json em episodes/<slug>/build.py → storyboard.json (formato documental, vertical), valida, faz prévia com revisor frio e renderiza. Referência em episodes/ano-novo-origem/build_shorts.py. Use depois do roteiro pronto, ou para refazer/ajustar um Short. O estilo antigo (cenas 3D cheias) está aposentado. NÃO use para vídeo longo (use camada-extra-longo-diretor).
---

# Diretor dos Shorts — estilo documental vertical

Todo Short novo usa o **mesmo estilo do vídeo longo**: escuro, calmo, com cara de documentário. A foto prova, o globo situa, a maquete explica. As cenas 3D cheias, com cenário de desenho animado, foram aposentadas (`estilo-antigo.md`, nesta pasta, só para consertar vídeo já existente).

**Referências (assista à folha e leia o código antes de montar):**
- `episodes/ano-novo-origem/build_shorts.py` monta os dois Shorts aprovados pelo dono do canal: `ano-novo-origem-previa` (explicação, 79% maquete) e `ano-novo-origem-ponte` (viagem, foto + globo + maquete).
- `docs/estilo-documental.md`, seção "Shorts": medidas da tela, texto, ritmo, som.
- `episodes/exemplo-motion/build.py`: Short só com motion graphics. Os quatro aprovados pelo dono do canal (`MotionZanzibar`, `MotionFarol`, `MotionEliza`, `MotionInvasores`) estão em `src/compositions/MotionShorts.tsx`.
- `docs/motion-graphics.md`: quando usar cada uma das peças de motion e como montar; `docs/motion-catalogo.md`: parâmetros.
- Campos e limites: `src/schema/documental.types.ts`. Peças prontas: `scripts/doc_kit.py`.

As referências fixam o **estilo** (luz, texto, ritmo, acabamento), não a montagem: cada Short tem maquetes, imagens e ordem próprias, tiradas do assunto.

## Fluxo (autônomo, sem perguntar nada até a publicação)

1. **Pré-requisitos** (skill `camada-extra-roteiro`): `roteiro.md`, `narration.txt`, `broll_queries.json`, `fatos.json` conferido.
2. **Imagens antes de tudo:** `python3 scripts/fetch_broll.py <slug> --from-file` e o revisor frio de imagens (`camada-extra-qa/revisores-frios.md` §1). Abra `broll/candidatas.jpg`. Prefira **altura ≥ 1.400 px** e assunto que aguente o corte vertical (rosto, torre, estátua, objeto). Foto larga demais: `layout="card"`. Item `faltando`: siga o `planoB`, nunca um substituto genérico.
3. **Narração:** `python3 scripts/audio_pipeline.py <slug> --duracao 40` (alterna sozinha entre `brian` e `ava` na fila de `short`; Shorts derivados herdam a voz do longo — se o slug não tiver o prefixo do longo, passe `--longo <slug>`; `--voz brian|ava` força uma voz). Fim do vídeo = fim da fala + 600–900 ms.
4. **Lista de planos** antes do código: `tempo · tipo · o que se vê · texto na tela · som`, uma linha por cena. Confira nela o gancho, a mistura de imagens e o final.
5. **Montagem:** escreva `episodes/<slug>/build.py` com o kit (o cabeçalho de `scripts/doc_kit.py` traz um modelo) e rode. `c.t("palavra")` dá o tempo da palavra falada; cada cena recebe só o instante em que termina.
6. **Validação e portão determinístico:** `npx tsx scripts/validate_documental.ts <slug>` + `npx tsx scripts/qa_contact_sheet.ts <slug> --diff-texto --scale 0.75` + `python3 scripts/qa_autorrejeitar.py <slug>`. Zero bloqueantes antes de chamar revisor frio.
7. **Prévia:** `npx tsx scripts/qa_contact_sheet.ts <slug> --every 1700 --cols 8 --cego` → **revisor frio do vídeo mudo** (`revisores-frios.md` §2). Corrija o que ele apontar e confira de novo com `--safe`. Nota abaixo de 8: corrija e chame outro revisor (máx. 4 rodadas).
8. **Render:** `npm run render <slug>` (sem placa de vídeo, 10–20 min; rode em segundo plano, no máximo 2 ao mesmo tempo). Trilha (`bgm` ou `bgmParts`), ambiente sonoro (`autoSounds`) e −14 LUFS são automáticos.
9. **QA** (`camada-extra-qa`, incluindo `qa_video.py` e `qa_cenas_iguais.py`) → **capa** (`camada-extra-capa`) → **entrega e pergunta** (`camada-extra-publicar`).

## As cenas

| No kit | Para quê | Na vertical |
|---|---|---|
| `c.foto` | prova, lugar, pessoa, objeto; toca o filme se o item do inventário for filme | tela cheia, movimento lento (escala 1,05 → 1,3); aponte `x,y` para o assunto; `look`: `natural`, `escuro`, `noite_duotone`, `sepia`, `contraste`, `vivo` |
| `c.retrato` | apresentar pessoa em 2,5D com **palavra-camada** gigante entre fundo e sujeito | rode antes `recorte_retrato.py` (já gera prévia preto/branco de halo); `palavra="1959"` fica atrás do busto |
| `c.pag` | documento verdadeiro de perto | câmera a ~1,5 da página |
| `c.globo` | onde, rota, distância | `alt` ~1,5× maior que no longo; rótulo 26–34 px; `side="left"` se faltar espaço à direita |
| `c.maq` | explicar, encenar, fazer a conta | ver abaixo |
| `c.motion` | tempo, dinheiro, comparação, mapa animado, documento, telestração, revelação física | ver "Motion graphics" |
| `c.sobre` | telestração (`EscureceFoco`, `FluxoTraco`, `RotuloFio`, `Proibido`), rabisco, seta ou carimbo sobre foto/globo | 1–2 por cena, sem poluir |

`flyover`, `sheet`, `title_card` e a pilha de camadas são só do vídeo longo (o validador barra).

**Motion graphics e hierarquia visual**
- **Escolha o caminho antes de montar.** *Documental:* foto, retrato 2,5D, globo e maquete conduzem, com motion sempre que a história pedir, sem limite. *Motion:* 60% ou mais em peças, com `legenda="falado"`; bom para tecnologia, IA, games, curiosidades com número e histórias sem imagem boa.
- **Três planos, um sujeito:** fundo de baixo contraste/desfocado + **um único sujeito nítido** com a cor de acento (máx. 3 cores vivas) + telestração subordinada à fala.
- **A peça vem da fala.** Procure na tabela de `docs/motion-graphics.md` o que a frase diz (horas passando → `Relogio`; ideia descartada → `AmassarLixeira`; fluxo sobre foto → `EscureceFoco` + `FluxoTraco`; revelar camada de baixo → `JanelaRasgada`/`Descasca`).
- **Boil calibrado:** passe `boil="paper"` em peças de papel (`Jornal`, `Dossie`, `Cheque`, `FotoImpressa`) e `boil="ink"` em traços/carimbos — nunca no fundo inteiro.
- **Sincronize na palavra com folga de hold:** `c.r("palavra")` dentro das peças, deixando ≥ 350 ms de hold após cada evento principal antes do corte.
- **Varie:** nenhuma peça principal duas vezes no mesmo Short nem nos 3 últimos. Passagens especiais (`entra=`) de 3 a 6 tipos, sempre com som.
- **Área livre:** conteúdo entre 330 e 1.000 px de altura (y de 0,3 a 0,78). Texto dentro da peça com 30 px ou mais: nas de largura fixa, passe `largura` menor e `corpo` maior.
- `Jornal`, `Trecho`, `Dossie`, `Cheque`, `Gaveta`, `AmassarLixeira` e `Visor` levam `reconstruction=True`. Jogo, marca e personagem de terceiros nunca são redesenhados.

**Maquete na vertical**
- **Empilhe, não enfileire:** meses em 3×4, placas uma sobre a outra, balança alta. Largura útil ~3 unidades a 9–10 de distância, com `fov` 38–40.
- **A ideia vira objeto:** o número que aparece no bloco quando é falado, os meses que somem, a estrada com a placa. É isso que substitui a gag antiga.
- **Personagem:** escala 0,5–0,8, num canto, reagindo (`em_panico`, `apontando`, `segurando`, `andando`…). Só em maquete, **nunca sobre foto real**. Figurino pelo assunto; `padrao` se nenhum combinar.
- **Câmera:** sempre um travelling lento de `p` a `q`; volte à mesma maquete com outro ângulo em vez de criar cinco.
- **Refeito** (cidade, avião, documento) leva `reconstruction=True`.

## Ritmo, texto e som

- **30–50 s** (limite 20–75; `NOTICIA` até 90), **10–16 cenas**, média 3–3,5 s por cena. A câmera nunca para.
- **Primeiro quadro = a capa em movimento:** a contradição inteira já visível ("= 10" ao lado de "MÊS 12", personagem em pânico). Nada de abertura, logo ou texto entrando devagar.
- **Texto no alto** (`topo`): até ~5 palavras, 44–62 px (ano ou número sozinho: 80–110), com `eyebrow` para quem/onde/quando. Fixa o nome, a data ou o número; não repete a legenda.
- **Teste do mudo:** quem lê só o alto da tela entende a história, inclusive a ligação entre as partes ("Uma guerra mudou isso" → "Por causa de um muro").
- **Legenda** automática a 70% da altura; `emphasis` com 3–6 palavras coloridas. Nada importante entre 850 e 940 px.
- **Final em loop:** volta à maquete ou à imagem da abertura, agora entendida.
- **Som:** use `auto_sons=True` no `Short(...)` para derivar automaticamente `corte_ar`, `obturador`, `papel`, `giz`, `carimbo` e `clique` sem repetição mecânica, somando `c.sons(...)` nos `impacto`/`subida` dramáticos. Use `c.trilha_partes(...)` para abrir silêncio na virada ("Só que...") ou trocar a trilha (`bgm_mystery` → `silencio` → `bgm_quirky`). Sem efeito cômico.

## Short tirado de um vídeo longo

`Short("<longo>-previa", …, longo="<longo>")` usa as imagens e os créditos do longo e põe o link dele na descrição. Regras do roteiro e da agenda: `docs/estilo-documental.md`, "Short tirado de um vídeo longo".

## Short jornalístico (notícia do dia)

`badge="NOTICIA"`, 70–90 s, com as peças de jornalismo de `docs/motion-graphics.md`. Regras em `docs/estilo-documental.md`, "Short jornalístico"; modelo em `episodes/ataque-cuba/build.py`.

## Short de quiz

`badge="QUIZ"`, 30–40 s, só motion: `c.vinheta(...)` + `c.quiz(...)`. Roteiro, peças e regras em `docs/quiz.md`; modelo em `episodes/exemplo-quiz/build.py`.

## Antes de entregar

**Evidência antes de dizer "pronto":** render sem erro, duração e volume conferidos, folha do `.mp4` olhada nesta rodada. O que não foi verificado é dito.

- [ ] `"formato": "documental"`, `"format": "vertical"`; validador sem erros
- [ ] Pelo menos uma foto ou filme real como prova, com crédito (dispensado no Short de motion, com fatos conferidos); maquete até ~70%
- [ ] Cada peça de motion mostra o que a frase diz, cabe no quadro e entra na palavra certa
- [ ] Personagem só em maquete, inteiro no quadro, sem placa nem legenda por cima
- [ ] Primeiro quadro entrega o gancho sozinho; final volta à abertura
- [ ] Revisor frio do vídeo mudo entendeu a história (nota ≥ 8 ou aviso na entrega)
- [ ] Montagem própria: outra maquete principal e outro arco em relação aos 3 últimos Shorts
