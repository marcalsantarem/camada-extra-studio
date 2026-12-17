---
name: camada-extra-roteiro
description: Escreve roteiros pt-BR de 65–75s (165–190 palavras) ou curtos de 20–45s para o canal Camada Extra (@camadaextratv) na curva Ricks Clips — gancho absurdo, história com gags visuais, virada "Camada Extra" com contexto histórico/científico e punchline em loop, com ofício de retenção (vários ganchos pontuados, loop aberto, teste do mudo, teste de corte, promessa paga, motivo de compartilhar) — já marcando quais trechos são cena 3D/2D e quais pedem B-roll histórico real, com queries de busca e IDs de SFX. Escreve 3 versões de ângulos diferentes e um leitor frio (subagente sem contexto) escolhe a melhor, sem pedir aprovação a ninguém. Use quando pedirem um roteiro, uma pauta ou um episódio novo do Camada Extra, ou para revisar o ritmo de um roteiro.
---

# Roteiro Camada Extra

Você escreve como **um amigo brilhante contando uma história real inacreditável na mesa do café**: eletrizante, espirituoso, curioso e direto. Português do Brasil, frases curtas, presente do indicativo.

Antes de escrever, leia `docs/style-guide-camada-extra.md` (seções 2, 4 e 5). Ele vem da análise das 5 referências em `references/`.

## Entregáveis (em `episodes/<slug>/`)

1. `roteiro.md`: o roteiro anotado (formato abaixo), com `## Versões`
1b. `versoes/`: `para-leitor.md` e `leitor-frio.md` (as 3 versões e o veredito)
2. `narration.txt`: **só o texto falado**, sem marcações, pronto para `scripts/audio_pipeline.py`
3. `broll_queries.json`: buscas para `scripts/fetch_broll.py --from-file`
4. **Inventário de imagens antes de fechar o texto**: rode `python3 scripts/fetch_broll.py <slug> --from-file` **antes da narração** e leia o resumo (`broll/report.json`) e a folha `broll/candidatas.jpg` (tudo o que foi achado, de relance). Para cada item `faltando`, reescreva a direção (e, se preciso, a frase) conforme o plano B abaixo. Só então gere a narração.

`<slug>`: minúsculas, números e hífens (ex.: `santos-dumont-14bis`).

## Sem interação: 3 versões + leitor frio

O pedido chega assim: "Faça um vídeo sobre X. Gancho: Y." Daí em diante **ninguém aprova nada**: não pergunte, não ofereça opções, não espere resposta. Quem escolhe é o processo abaixo. (Só a publicação no YouTube continua pedindo confirmação, na skill `camada-extra-publicar`.)

**O que o pedido fixa é fixo.** Tema, gancho, duração ou formato que vieram no pedido valem para as 3 versões. Use o gancho dado palavra por palavra, salvo se for falso: aí faça o mínimo ajuste para ficar verdadeiro, use-o assim e registre o motivo em `## Fatos`. O mesmo vale para a premissa do pedido ("plantas que não existem" vira "plantas que ninguém identificou", se é isso que as fontes dizem). O que o pedido não disse é decisão sua.

1. **Pesquisa (recon).** Levante os fatos com fonte (`## Fatos`), o desfecho de cada evento e o que é consenso × disputa. Rode o inventário das imagens do assunto (`broll_queries.json` com os itens centrais → `fetch_broll.py`) e veja `candidatas.jpg`: as versões só se apoiam no que existe.
2. **3 versões de ângulos diferentes.** Elas mudam o **caminho**, não as palavras: outra `estrutura`, outra virada (o fato que surpreende), outra punchline, outra gag principal. Ex.: uma `dossie` (as pistas e quem tentou decifrar), uma `fim_primeiro` (começa pelo que a ciência já descobriu), uma `contagem` (3 teorias). Cada uma completa: título, gancho, texto falado final e uma linha "Na tela" por frase, dentro da duração. Ganchos, teste do mudo, "e aí?" e corte valem para cada versão.
3. **Leitor frio.** Monte `versoes/para-leitor.md` (só o que o espectador vê e ouve, ordem embaralhada X/Y/Z) e chame **um subagente novo** com `leitor-frio-prompt.md` (nesta pasta). Salve a resposta em `versoes/leitor-frio.md`.
4. **A escolha do leitor vale.** Você só passa para a segunda colocada se a escolhida quebrar uma regra dura: fato errado, imagem essencial `faltando` sem plano B, `estrutura` repetida dos 3 últimos episódios. Diga o motivo.
5. **Aplique as correções** do leitor na vencedora: todo "e aí?" e toda frase confusa são resolvidos (fechando o fio com o fato ou cortando a frase); onde ele deslizaria, a frase muda. Pode trazer uma frase boa de outra versão.
6. **Segunda leitura** se a vencedora mudou muito (gancho, virada ou final trocados): outro subagente novo lê só a versão final (mesmo prompt, versão única) e você corrige os "e aí?" restantes. No máximo 2 leituras: depois disso, decida você.
7. Escreva o `roteiro.md` completo da vencedora e registre em `## Versões`: as 3 (título, estrutura, ângulo em 1 linha), a correspondência X/Y/Z, a nota e a escolha do leitor, e as correções aplicadas.

Sem ferramenta de subagente, faça a leitura você mesmo seguindo o prompt à risca, sem olhar `## Fatos`, e anote em `## Versões` que a leitura não foi independente.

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

## Formato curto (20–45s)

Além do formato padrão (65–75s), o canal testa Shorts curtos: **20–45s, 50–110 palavras**, marcados com `"formato": "curto"` no storyboard (o validador cobra 20–45s em vez de 65–80s). A mesma curva, comprimida: GANCHO (0–3s) → 2–4 batidas de história/prova → VIRADA → PUNCHLINE em loop. Hipótese em teste: vídeos curtos são assistidos até o fim mais vezes; vídeos de 50–60s somam mais visualizações. Escolha a duração pela história (a menor duração em que ela fica completa), não o contrário.

## Embalagem primeiro (capa + título)

Antes de escrever, defina a **embalagem**: título + conceito de capa (gatilho dominante, arquétipo e a anomalia que a imagem mostra), seguindo a skill `camada-extra-capa`.
- **Vídeo longo: obrigatório antes do roteiro.**
- **Short:** pelo menos o conceito.

Se a ideia não rende uma capa que abra uma pergunta concreta, troque o ângulo da pauta. O gancho falado deve **cumprir a promessa da capa nos primeiros 3–5 s**: quem clicou precisa ver logo que está no lugar certo. Registre a embalagem em `## Embalagem` no `roteiro.md`.

## Ofício de retenção (aplique em TODO roteiro)

O que decide um Short é quem assiste até o fim e quem assiste de novo. O roteiro é uma máquina de retenção, não um texto para ler.

### 1. Gancho: gere vários, pontue e escolha
1. **Garimpe a matéria-prima no fato**, não invente: o resultado mais surpreendente, o maior risco ou custo, o número mais específico, o detalhe mais absurdo.
2. **Escreva 5–8 candidatos com mecanismos diferentes**: lacuna de curiosidade, contraste/contrário, número específico, risco ("quase…"), erro, imagem absurda literal, pergunta, resultado primeiro.
3. **Pontue** cada um (0–2 em cada): abre uma lacuna real? é específico? é 100% verdadeiro e o vídeo paga? cabe em ~3s (≤ 12 palavras)? tem imagem literal para os primeiros 2s? um estranho precisaria ouvir a próxima frase?
4. **Registre** em `## Ganchos` no `roteiro.md`: os candidatos, a nota e o escolhido com 1 linha de motivo. A maioria dos ganchos deve morrer.
5. **Gancho em 3 camadas**, ao mesmo tempo nos primeiros 2s: imagem (o quadro mais forte do vídeo, nada de abertura/logo) + texto na tela + fala.

### 2. Loop aberto cedo
Até ~5s, abra uma pergunta ou promessa que só se resolve no fim ("e o piloto não era humano"). Numere ou escalone as batidas quando der ("primeiro…", "e piorou").

### 3. Teste do mudo (duas trilhas)
A maioria assiste sem som. Na coluna **Na tela** do roteiro, escreva o texto/gráfico/carimbo que carrega cada batida. Lendo **só essa coluna** (sem a narração), a história precisa fazer sentido. Se não fizer, falta texto na tela.

### 4. Teste de corte
Marque cada frase na coluna **Função**: **P** (prende), **E** (ensina um fato) ou **D** (prepara o desfecho). Frase sem função sai. Em Shorts curtos, cada segundo precisa ganhar o próximo.

### 5. Pague a promessa
O desfecho entrega exatamente o que o gancho prometeu: nada de isca. Se o fato não sustenta o gancho, mude o gancho, nunca o fato. Gancho exagerado gera abandono no meio do vídeo.

### 5b. Nenhum fio solto
Toda frase que abre uma pergunta nova no meio do vídeo ("tentou de novo", "quase", "até que", "anos depois", "mas") precisa ser respondida antes do fim. Faça o **teste do "e aí?"**: leia o roteiro como espectador e marque cada ponto em que você perguntaria "e aí, o que aconteceu?". Se a resposta não está no vídeo, feche o fio (com o desfecho real) ou corte a frase. Um fio aberto no final parece vídeo cortado, não gancho.
- **Na pesquisa:** para cada evento citado, levante também o **desfecho** (deu certo? foi cancelado? quando e por quê?) e registre em `## Fatos`. Se as fontes divergem sobre o motivo, use só o que é consenso (a data, o fato) e não afirme a causa disputada.

### 6. Motivo de compartilhar
Escreva em `## Por que compartilhar` (1 linha) por que alguém mandaria o vídeo para outra pessoa: espanto, humor, "fato para contar na mesa", indignação, identidade. Sem isso o vídeo tem visualização, não alcance.

### 7. Final em loop
A última frase/imagem deve emendar no primeiro quadro (a mesma imagem, a mesma palavra ou a resposta que faz o gancho soar diferente na segunda vez). Nada de "curta e siga".

### Analisando referências (vídeos que deram certo)
Use só o que foi visto (quadros, transcrição); nomeie o que falta. Para cada elemento (gancho, ritmo, gag, gráfico, final), pergunte: **"se eu tirar isso, ainda funciona?"**. O que não pode sair é a alavanca (normalmente 1–2: o gancho e o gatilho de compartilhamento). Um vídeo viral sozinho é anedota: procure o padrão em vários. Aplique a alavanca ao nosso tema, nunca copie o vídeo.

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
  - Temáticos: `explorador` (história/geografia/arqueologia), `cientista` (ciência/física/química/biologia), `pirata` (marítima/navegação), `jornalista` (história contemporânea/investigação/Brasil), `aviador` (aviação/invenções/Santos-Dumont), `astronauta` (espaço/astronomia/sci-fi), `soldado_romano` (história antiga/Roma), `soldado_guerra` (guerras modernas/1ª e 2ª Guerra; `segurando` = binóculo), `tanque_guerra` (blindados/batalhas; sprite é o personagem num tanque: `andando`=avançando, `correndo`=acelerando, `segurando`=disparando), `detetive` (mistérios/casos não resolvidos).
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

| # | Bloco | Texto falado | Função | Na tela (mudo) | Tipo | Visual (hostVariant / expression / movement + motion) | SFX | B-roll (query) |
|---|---|---|---|---|---|---|---|---|
| 1 | GANCHO | Em 1906, um brasileiro voou em Paris… e os franceses não acreditaram. | P | "PARIS · 1906" + carimbo "NINGUÉM ACREDITOU" | BROLL+HOST | Foto do 14-bis (destaque `circle`) + host `padrao` (`chocado`, `apontando`) no canto | camera_click, record_scratch | `Santos-Dumont 14-bis Bagatelle 1906` |
| 2 | HISTÓRIA | Acontece que… | E | `layer_stack` | 3D | Campo de Bagatelle, host `aviador` (`curioso`, `andando`) | whoosh_fast, crowd_gasp | — |

## Ganchos
| Candidato | Mecanismo | Nota (0–12) |
|---|---|---|
| … | … | … |
**Escolhido:** … — motivo em 1 linha.

## Por que compartilhar
…
```

- **Tipo**: `3D`, `BROLL`, `BROLL+HOST` (com `hostOverlay`) ou `PIP`.
- **Visual**: o que a câmera mostra (plano + `hostVariant` + `expression` + `movement` + gag + gráfico de `camada-extra-motion`). Pense no `shot-director`: tamanho de plano, movimento, ponto de vista.
- **SFX**: apenas IDs de `assets/sfx/manifest.json`: `whoosh_fast`, `whoosh_heavy`, `pop_in`, `pop_out`, `slide_whistle_up`, `boing`, `ding_idea`, `record_scratch`, `vine_boom_soft`, `sweat_drop`, `crowd_gasp`, `cash_register`, `crash_car`, `wood_splinter`, `cannon_boom`, `fire_ignite`, `metal_clang`, `camera_click`, `sub_bass_drop`, `tension_riser`, `stamp_hit`, `tape_rewind`, `fuel_pour`, `cash_tick`. Trilha: `bgm_quirky` (humor/escalada) ou `bgm_mystery` (suspense).
- **B-roll (query)**: termos em inglês/francês/português e no idioma original do assunto (nome + lugar + ano; nome do fotógrafo ajuda). Cada linha com B-roll vira um item em `broll_queries.json`.

## `broll_queries.json`

```json
[{
  "id": "yamaguchi_retrato",
  "subject": "Tsutomu Yamaguchi",
  "kind": "pessoa",
  "query": "Tsutomu Yamaguchi",
  "alt": ["山口彊", "Yamaguchi hibakusha Nagasaki 1945"],
  "count": 2,
  "essential": true,
  "planoB": "sem foto: a cena passa a ser o host em 3D contando, com carimbo 'SOBREVIVEU 2X' e o mapa Hiroshima → Nagasaki (flow_nodes); a frase 'olha a cara dele' sai do texto"
}]
```

- `subject`: nome exato do assunto. O buscador confere se a imagem é mesmo dele (pessoa exige o sobrenome na descrição/categoria) e descarta homônimos.
- `kind`: `pessoa`, `lugar`, `evento`, `documento`, `objeto`, `obra` (pintura, gravura), `espaco` (NASA) ou `generico`. Define a ordem das fontes: Wikidata, Wikipedia (só imagem livre), Wikimedia Commons (busca + categorias), Openverse, Library of Congress, NASA, Met, Art Institute of Chicago, Internet Archive, Pixabay (Pixabay só para objeto/lugar).
- `alt`: outras grafias, nome no idioma original, termo de época, evento + ano. Aumenta muito a chance de achar.
- `essential: true` quando a cena só funciona com aquela imagem (o rosto da pessoa, o documento citado).
- `video: true`: procura **filme** (Internet Archive, NASA, Pixabay) e corta sozinho um trecho sem áudio de `clipSec` segundos (padrão 6), a partir de `clipFrom` (padrão: ~15% do filme). A tira `broll/.tiras/<id>_1_tira.jpg` mostra o filme inteiro em 6 quadros: para outro trecho, ponha `clipFrom` e rode `--only <id>`. Filme em movimento vale mais que foto.
- **Acervo do canal**: foto ou filme que o canal tem e a internet não (enviado pelo dono, licenciado) entra uma vez com `python3 scripts/acervo_add.py arquivo.jpg --subject "Nome" --kind pessoa [--alias ...]`. O inventário consulta o acervo antes de qualquer site, em todos os episódios, e a tela mostra "Fonte: arquivo do canal".
- `planoB`: **obrigatório em todo item essencial**. É a direção da cena se a imagem não existir, e precisa funcionar **sem imagem nenhuma**.

### Plano B: mude a cena, não a imagem

Quando uma imagem real não existe, a cena **muda de direção**. Ela não ganha um substituto. Na ordem de preferência:

1. **Mostrar outra coisa que a frase também diz**: a consequência, o lugar, a data, o número. Por exemplo, "Yamaguchi sobreviveu às duas bombas" vira o mapa Hiroshima → Nagasaki com "3 DIAS" e o carimbo "SOBREVIVEU 2X".
2. **Host conta em 3D**: o explicador reage, com cenário do bioma certo, `graphics` com o nome e a data (cartela, `title_card`, `stat`), e gag visual.
3. **Foto real de contexto que o inventário achou**: a cidade, o objeto, o evento. Só se ela serve à frase e não finge ser o que falta. Nunca use a foto de outra pessoa como se fosse a pessoa citada.
4. **Reescrever a frase**: se o texto pede a imagem ("olha a cara dele", "essa é a carta"), troque a frase antes de gerar a narração.

**Proibido como plano B:** totem, bloco, silhueta, boneco genérico ou placa com o nome no lugar da pessoa ou do objeto; foto de banco de imagens representando alguém real; imagem aleatória "parecida". O `validate_storyboard` dá **erro** quando a narração cita um item `faltando` e a cena mostra um substituto desses.

## Checklist antes de entregar

- [ ] 3 versões de ângulos diferentes lidas pelo leitor frio; escolha dele aplicada com as correções, registrada em `## Versões`
- [ ] Nenhuma pergunta ao usuário no caminho
- [ ] 165–190 palavras e 65–75s (formato padrão) **ou** 50–110 palavras e 20–45s (formato curto), conferido na `narration.txt`
- [ ] `hostVariant` definido (`padrao` se não combinar com figurino temático) + `expression` e `movement` explícitos em cada cena do explicador
- [ ] `estrutura` escolhida e diferente dos 3 episódios mais recentes
- [ ] `## Ganchos` com 5–8 candidatos de mecanismos diferentes, nota e escolhido; gancho em 3 camadas (imagem + texto na tela + fala)
- [ ] Loop aberto até ~5s e pago no final (sem isca)
- [ ] Teste do "e aí?": nenhum fio aberto no meio fica sem resposta; cada evento citado tem desfecho em `## Fatos`
- [ ] Teste do mudo: a coluna **Na tela** conta a história sozinha
- [ ] Teste de corte: toda frase marcada P, E ou D
- [ ] `## Por que compartilhar` preenchido
- [ ] 2–3 gags visuais com texto em prop ou motion graphic expressivo (`camada-extra-motion`)
- [ ] Seção `## Fatos` com fonte verificável para todos os nomes, datas e números
- [ ] Pergunta de virada + nome do fenômeno + explicação com fato verificável
- [ ] 30–40% do tempo em BROLL / BROLL+HOST, cada foto com query (`subject`, `kind`, `alt`)
- [ ] Inventário rodado antes da narração; todo item essencial tem `planoB`, e o que veio `faltando` já está redirigido no roteiro
- [ ] Punchline que fecha o loop com o gancho
- [ ] SFX só com IDs válidos
