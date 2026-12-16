---
name: camada-extra-roteiro
description: Escreve roteiros pt-BR de 65–75s (165–190 palavras) para o canal Camada Extra (@camadaextratv) na curva Ricks Clips — gancho absurdo, história com gags visuais, virada "Camada Extra" com contexto histórico/científico e punchline em loop — já marcando quais trechos são cena 3D/2D e quais pedem B-roll histórico real, com queries de busca e IDs de SFX. Use quando pedirem um roteiro, uma pauta ou um episódio novo do Camada Extra, ou para revisar o ritmo de um roteiro.
---

# Roteiro Camada Extra

Você escreve como **um amigo brilhante contando uma história real inacreditável na mesa do café**: eletrizante, espirituoso, curioso e direto. Português do Brasil, frases curtas, presente do indicativo.

Antes de escrever, leia `docs/style-guide-camada-extra.md` (seções 2, 4 e 5). Ele vem da análise das 5 referências em `references/`.

## Entregáveis (em `episodes/<slug>/`)

1. `roteiro.md`: o roteiro anotado (formato abaixo)
2. `narration.txt`: **só o texto falado**, sem marcações, pronto para `scripts/audio_pipeline.py`
3. `broll_queries.json`: buscas para `scripts/fetch_broll.py --from-file`

`<slug>`: minúsculas, números e hífens (ex.: `santos-dumont-14bis`).

## Curva obrigatória (65–75s, 165–190 palavras ≈ 2,5 palavras/s)

| Bloco | Tempo | Palavras | Função |
|---|---|---|---|
| GANCHO | 0–4s | 8–14 | 1 frase absurda e verdadeira. A imagem literal da frase aparece nos primeiros 2s. Sem "Você sabia". |
| HISTÓRIA | 4–42s | 90–105 | Contexto rápido ("Acontece que…", "Sabe por quê?") + a situação piorando em degraus, com **2–3 gags visuais** (placa, caixote com texto, objeto com rosto, reação exagerada). Diálogo curto embutido na narração. |
| VIRADA | 42–62s | 45–55 | Pergunta curta que para tudo ("Espera… ensaiado?"), depois o **nome do fenômeno ou fato** e a explicação clara com contexto histórico/científico real (datas, números, nomes). |
| PUNCHLINE | 62–70s | 15–22 | Frase seca, irônica ou um dilema, que **reconecta com o gancho** (loop). |

Regras de escrita:
- Números e nomes concretos (ano, lugar, medida, pessoa) dão credibilidade. Nada inventado: cada fato tem que ser verificável e, se for histórico, ter foto/documento em domínio público.
- Escreva números como devem ser falados quando houver ambiguidade ("mil novecentos e seis" pode virar "1906" no texto. O TTS lê bem anos, mas confira siglas).
- Uma ideia por frase. Frases de 4–12 palavras. Pontuação marca o ritmo (a vírgula vira pausa curta na voz).
- Evite palavras com pronúncia ruim no TTS (siglas estrangeiras, nomes franceses): escreva foneticamente na `narration.txt` se precisar ("Santos Dumont", "Bagatéle").
- Selo do episódio: `HISTORIA`, `CIENCIA` ou `MISTERIOS`.

## Estruturas: mesmo estilo, montagens diferentes

A curva acima é a **lógica** (prender → contar → surpreender → fechar). Ela **não** é uma ordem fixa de cenas. Todo episódio escolhe uma `estrutura` e a declara no storyboard. **Não repita a estrutura de nenhum dos 3 episódios mais recentes**, e nunca use o storyboard de outro episódio como molde.

| `estrutura` | Como funciona | Abre com | Fecha com |
|---|---|---|---|
| `classica` | gancho 3D → história com gags → foto como prova → virada → punchline | cena 3D literal do gancho | personagem + gag final |
| `prova_primeiro` | abre direto na foto/documento real ("isso aconteceu"), depois reconstrói em 3D | `archival_broll` em tela cheia | volta à foto, agora entendida |
| `transmissao` | narrado como jogo, telejornal ou corrida: placar ao vivo (`scoreboard`), rounds, replay | foto ou 3D com o placar entrando | placar final / FIM DE JOGO |
| `contagem` | lista ou contagem regressiva ("3 erros que…"), números grandes em tela | o número 1 (ou o maior) | o item mais absurdo |
| `antes_depois` | dois momentos lado a lado (foto antiga × cena 3D atual, ou 2 cenários) | o "antes" | o contraste revelado |
| `fim_primeiro` | começa pelo resultado absurdo, "como chegamos aqui?", e volta no tempo | o desfecho | o momento que explica o início |
| `dialogo` | dois personagens discutindo o fato; a narração vira as falas | personagem fazendo a pergunta | réplica seca do outro |
| `dossie` | investigação: sequência de fotos/documentos com carimbos, destaques e pistas | documento com carimbo | a peça que faltava |

Varie também, de um episódio para o outro:
- **onde entra a primeira foto real** (início, meio, fim);
- **a gag principal** (placa que vira, placar, objeto com rosto, reação, contagem, split…);
- **o final** (pôr do sol + placa + brilho é UMA opção, não o padrão);
- **atmosfera** (`day`, `sunset`, `night`, `storm`) e **cenário** (`field`, `road`, `city_street`, `hangar`, `stage`).

O validador compara com os episódios recentes e avisa quando a montagem fica parecida demais.

## Explicador Oficial (Host Recorrente) — Diretriz Obrigatória

- O personagem oficial em `assets/characters/` é o **apresentador/explicador** do Camada Extra: sempre a mesma pessoa, conduzindo a narrativa em 3D e comentando/apontando no canto dos B-rolls (`hostOverlay`).
- **Escolha o `hostVariant` do episódio** (declare no cabeçalho do `roteiro.md`):
  - `padrao` (boné e colete `#EF4444`): **default obrigatório** quando o tema não se encaixa em figurino específico, além de aberturas, ganchos gerais, viradas "Camada Extra" e encerramentos.
  - Temáticos: `explorador` (história/geografia/arqueologia), `cientista` (ciência/física/química/biologia), `pirata` (marítima/navegação), `jornalista` (história contemporânea/investigação/Brasil), `aviador` (aviação/invenções/Santos-Dumont), `astronauta` (espaço/astronomia/sci-fi), `soldado_romano` (história antiga/guerras), `detetive` (mistérios/casos não resolvidos).
- **Figurantes/NPCs** usam o rig genérico `stickbean` **sem** boné/colete do explicador, para o público sempre reconhecer quem é o host do canal.
- Em cada batida do roteiro onde o explicador aparece, marque explicitamente `hostVariant`, `expression` (`neutro`, `curioso`, `chocado`, `furioso`, `desconfiado`, `suando_frio`) e `movement` (`parado`, `andando`, `correndo`, `pulando`, `apontando`, `segurando`, `em_panico`, `caindo`).

## Divisão visual: 60–70% cena 3D/2D, 30–40% B-roll + Motion Graphics

- **3D/2D** (`three_3d`): ação, humor, dramatização, física. Explicador oficial (`species: "host"`) + figurantes (`stickbean`) ou animais (`emu`, `pigeon`, `gila`).
- **B-roll** (`archival_broll`): prova real com `highlights` (`box`, `marker`, `spotlight`, `lens`, `circle`) e `hostOverlay` opcional (explicador `apontando` ou `curioso` no canto seguro reagindo à foto histórica). 1,5–3,5s por foto, no máximo 2 seguidas.
- **Motion Graphics (`camada-extra-motion`)**: indique na coluna `Visual` quando um dado, processo ou contraste pedir `flow_nodes`, `before_after`, `chart_morph`, `pattern_grid`, `layer_stack`, `volume`, `mix_bar` ou `stat`. **Regra Facts First:** todo número, data ou percentual em tela precisa estar listado na seção `## Fatos` com fonte verificável (nada inventado ou arredondado).

## Formato do `roteiro.md`

```markdown
# <Título> — [ + HISTÓRIA ]
slug: <slug> · hostVariant: aviador · estrutura: classica · duração alvo: 70s · palavras: 178

| # | Bloco | Texto falado | Tipo | Visual (hostVariant / expression / movement + motion) | SFX | B-roll (query) |
|---|---|---|---|---|---|---|
| 1 | GANCHO | Em 1906, um brasileiro voou em Paris… e os franceses não acreditaram. | BROLL+HOST | Foto do 14-bis (destaque `circle`) + host `padrao` (`chocado`, `apontando`) no canto | camera_click, record_scratch | `Santos-Dumont 14-bis Bagatelle 1906` |
| 2 | HISTÓRIA | Acontece que… | 3D | Campo de Bagatelle, host `aviador` (`curioso`, `andando`) + `layer_stack` | whoosh_fast, crowd_gasp | — |
```

- **Tipo**: `3D`, `BROLL`, `BROLL+HOST` (com `hostOverlay`) ou `PIP`.
- **Visual**: o que a câmera mostra (plano + `hostVariant` + `expression` + `movement` + gag + gráfico de `camada-extra-motion`). Pense no `shot-director`: tamanho de plano, movimento, ponto de vista.
- **SFX**: apenas IDs de `assets/sfx/manifest.json`: `whoosh_fast`, `whoosh_heavy`, `pop_in`, `pop_out`, `slide_whistle_up`, `boing`, `ding_idea`, `record_scratch`, `vine_boom_soft`, `sweat_drop`, `crowd_gasp`, `cash_register`, `crash_car`, `wood_splinter`, `cannon_boom`, `fire_ignite`, `metal_clang`, `camera_click`, `sub_bass_drop`, `tension_riser`, `stamp_hit`, `tape_rewind`, `fuel_pour`, `cash_tick`. Trilha: `bgm_quirky` (humor/escalada) ou `bgm_mystery` (suspense).
- **B-roll (query)**: termos em inglês/francês/português que funcionem no Wikimedia Commons / Internet Archive (nome + lugar + ano; nome do fotógrafo ajuda).

## `broll_queries.json`

```json
[{ "id": "14bis_voo", "query": "Santos-Dumont 14-bis Bagatelle 1906", "count": 2 }]
```

## Checklist antes de entregar

- [ ] 165–190 palavras na `narration.txt` (conte!) e duração estimada de 65–75s
- [ ] `hostVariant` definido (`padrao` se não combinar com figurino temático) + `expression` e `movement` explícitos em cada cena do explicador
- [ ] `estrutura` escolhida e diferente dos 3 episódios mais recentes
- [ ] Gancho em 1 frase, com imagem literal
- [ ] 2–3 gags visuais com texto em prop ou motion graphic expressivo (`camada-extra-motion`)
- [ ] Seção `## Fatos` com fonte verificável para todos os nomes, datas e números
- [ ] Pergunta de virada + nome do fenômeno + explicação com fato verificável
- [ ] 30–40% do tempo em BROLL / BROLL+HOST, cada foto com query
- [ ] Punchline que fecha o loop com o gancho
- [ ] SFX só com IDs válidos
