# Guia de Estilo — Camada Extra (@camadaextratv)

Ritmo Ricks Clips + B-roll histórico real. Fonte: análise dos 5 vídeos em `references/` (Fase 2), com `rea-video`, contact sheets a 1 fps, tiras a 8 fps nas transições, OCR das legendas e medições de áudio. Evidências em `docs/reference-analysis/`.

---

> **Visual aposentado.** Shorts e vídeos longos seguem `docs/estilo-documental.md`. Daqui continuam valendo a **estrutura narrativa** (seção 2: gancho, escalada, virada, punchline em loop) e a voz em −14 LUFS. As seções 3 a 6 (cenas 3D, gags, B-roll intercalado, efeitos cômicos) descrevem o estilo antigo, só para episódios que já existiam.

## 1. O que os números mostram

| Vídeo | Duração | Mudanças de enquadramento | Intervalo médio / mediana | Cortes secos | Loudness | Música |
|---|---|---|---|---|---|---|
| Target Fixation | 59,4s | 24 | 2,38s / 1,70s | 8 | -14,2 LUFS | não detectada |
| Pirate Cannonballs | 63,5s | 25 | 2,44s / 1,70s | 1 | -14,2 LUFS | não detectada |
| Grave Bell | 59,5s | 25 | 2,29s / 1,80s | 0 | -14,1 LUFS | sim, em ~31% (só nas pausas) |
| Storm Oil | 64,6s | 26 | 2,39s / 1,60s | 0 | -14,2 LUFS | não detectada |
| Teleportation | 54,1s | 22 | 2,35s / 2,00s | 0 | -14,2 LUFS | sim, discreta |

**Conclusões que viram regra:**

1. **Nova composição a cada ~1,7s (mediana) e nunca mais de ~4s parada.** O olho sempre recebe informação nova.
2. **Quase não há corte seco.** A troca de cena é feita por **movimento de câmera contínuo** (afastamento rápido de 0,25–0,4s, chicote, travelling que revela outro lugar, mergulho através de um objeto). Corte seco fica reservado para o impacto (batida, virada).
3. **Voz domina** (~74% do tempo com fala) e está sempre em **-14 LUFS**. Música é rara, baixa e entra nos respiros da narração.
4. **SFX acompanham o movimento da câmera, não a palavra:** a maioria é `whoosh` em cada movimento rápido + `ding`/`pop` em entrada de objeto/placa. Densidade de 5 a 27 SFX por vídeo, ou seja, uma marca sonora a cada ~2–3s nos vídeos mais dinâmicos.
5. **Velocidade de fala:** ~165–175 palavras/minuto em inglês. Em pt-BR, 165–190 palavras para 65–75s (≈2,5 palavras/s) mantém o mesmo ritmo percebido.

---

## 2. Estrutura narrativa (curva Ricks Clips)

Mapeada nos 5 roteiros (reconstruídos das legendas):

| Fase | Tempo (ref. ~60s) | Tempo Camada Extra (65–75s) | O que acontece | Exemplos |
|---|---|---|---|---|
| **Gancho absurdo** | 0–3s | 0–4s | Uma frase só, afirmação contraintuitiva, já com a imagem dela | "If you plant a tree beside an empty road, cars steer right into it." / "They buried a man alive with a bell tied to his finger." / "When humans invent teleportation, billions will die and nobody will notice." |
| **Contexto rápido** | 3–12s | 4–14s | "You see," + o mundo da história em 2–3 frases | "You see, the road runs dead straight for miles…" |
| **Escalada com gags** | 12–35s | 14–42s | A situação piora em degraus; cada degrau tem uma gag visual | Placa "DAYS SINCE LAST CRASH 7 → 0", seta piscante gigante, guincho que lucra ("never made more money in his life") |
| **Pergunta de virada** | ~35–43s | ~40–44s | Uma pergunta curta que para tudo | "So how does this keep happening?" / "Wait. Practiced?" |
| **Explicação "Camada Extra"** | 43–55s | 44–62s | Nome do fenômeno + explicação física/histórica clara, com mudança de linguagem visual (POV, corte de seção, diagrama/blueprint) | "Well, it's called target fixation…" / sopa como modelo da física do óleo / blueprint "DATA ONLY" do teletransporte |
| **Punchline / loop** | 55–60s | 62–70s | Frase final seca, irônica ou dilema, que remete ao gancho | "…and the bell stops at sunrise. Every debt buried with him. And the house was all hers." / "The app says: perfect." |

**Padrões de escrita:**
- Narração no **presente** ("he goes", "the sheriff drives"), como quem conta ao vivo.
- Conectivos de virada recorrentes: **"You see,"** → *"Sabe por quê?"* / *"Acontece que…"*; **"Well,"** → *"Bom…"*; **"Then one day,"** → *"Até que um dia…"*.
- **Diálogo embutido na ação**, curto e entre aspas na fala do narrador ("You go check." "No, YOU go check.").
- **Números e nomes concretos** dão credibilidade (1700s, 1000 lbs, S. Holt 1849–1894, 15 mph).
- **Twist moral no fim:** o herói não é quem parecia (o xerife bate no toco; a esposa sabia do sinal; o cozinheiro estava certo).

---


> **Curva ≠ molde.** A curva acima é a lógica de atenção, não uma ordem fixa de cenas. Cada episódio declara uma `estrutura` (clássica, prova primeiro, transmissão, contagem, antes/depois, fim primeiro, diálogo, dossiê; ver skill `camada-extra-roteiro`) e não repete a dos 3 episódios anteriores. O que se mantém é o **estilo**: personagens Stick-Bean em 3D estilizado, foto real como prova, legendas 1–2 palavras, paleta, SFX e ritmo.

## 3. Linguagem visual

### Personagens (Stick-Bean)
- Cabeça **circular branca grande** (≈1/3 da altura do corpo) com **contorno preto grosso**; olhos de ponto, sobrancelhas fortes, bigode/boca como traço. A emoção vive nas **sobrancelhas e na boca**.
- Corpo em **cápsula/torso colorido** com 1 adereço que identifica o papel (chapéu de xerife, bandana pirata, touca de chef, touca listrada de dormir).
- Braços e pernas **finos em traço preto**.
- **Close de reação** (cabeça ocupando 60–80% do quadro) a cada 10–15s: raiva com olhos vermelhos, suor frio (gota), olhar fixo iluminado por baixo.
- Personagens sempre **no chão, com sombra de contato**. Nunca flutuando.

### Cenários
- 3D **estilizado/toon**: formas simples, cores saturadas, sombras suaves, contorno nos personagens mas não no cenário.
- **Luz direcional forte** (sol baixo), céu com nuvens volumosas.
- **Atmosfera muda dentro do plano** para marcar virada: dia → pôr do sol roxo (Pirate 33–36s), dia → noite/chuva (Target 43–50s), noite azul de neve (Grave Bell).
- **Props com texto** carregam a piada: placas, caixotes ("LANGRAGE", "GARBAGE", "CARCASS — KEEP FROM FLAME"), certificados, painéis ("ERR 0x7F").
- **Objetos com rosto** em momento de tensão (o saco de pólvora suando em Pirate 29s).

### Câmera
- **Plano contínuo com movimentos motivados**: push-in lento enquanto fala, depois **pull-back rápido (0,25–0,4s)** para revelar o próximo cenário.
- **Câmera baixa** para objetos grandes (árvore, navio, seta) e **câmera alta/aérea** para estabelecer geografia.
- **POV** na explicação científica (Target: dentro do carro olhando a árvore iluminada).
- **Corte de seção / raio-X** para mostrar o invisível (Grave Bell: terra cortada mostrando o caixão).
- **Diagrama/blueprint ciano** para explicar mecanismo (Teleportation 37–44s): encaixa direto no nosso **Ciano de Lente #06B6D4**.
- Corte seco só em **impacto** (batida, explosão, revelação).

### Legendas (medido nas referências)
- **1 a 2 palavras por bloco**, troca a cada ~0,3s acompanhando a fala.
- Fonte **sans pesada**, branca com **contorno preto grosso**, pequena (≈ 5–6% da largura por letra), **centralizada a ~70% da altura** (y ≈ 1340px em 1920).
- Nas referências não há cor de destaque. **No Camada Extra** destacamos as palavras de impacto em **#EF4444** ou **#F59E0B** (diferencial de marca).
- Sem títulos, sem barra de progresso e sem stickers externos: toda a "embalagem" está dentro da cena 3D (placas, rótulos).

---

## 4. Fusão com B-roll histórico (o diferencial Camada Extra)

Os Ricks Clips são 100% animação. O Camada Extra coloca **prova real** dentro do mesmo ritmo, sem quebrar o fluxo.

**Proporção:** 60–70% cenas 3D/2D, 30–40% B-roll (mais B-roll em História do Brasil).

**Onde o B-roll entra na curva:**
| Fase | Uso de B-roll |
|---|---|
| Gancho (0–4s) | Opcional: 1 foto real surpreendente em 1–1,5s, com o personagem reagindo (`hybrid_pip`) |
| Contexto (4–14s) | **Sim**: foto de época/mapa/gravura para ancorar data e lugar (rótulo técnico `[ PARIS · 1906 ]`) |
| Escalada (14–42s) | Pouco: ação é 3D. No máximo 1 recorte de jornal como "prova" de uma gag |
| Explicação (44–62s) | **Sim**: documento real, foto do objeto real, diagrama histórico, com marca-texto animado |
| Punchline (62–70s) | Volta ao 3D (personagem e loop com o gancho) |

**Regras do B-roll para manter o ritmo das referências:**
1. **Nunca imagem parada:** Ken Burns/2.5D sempre em movimento, e mudança de enquadramento dentro da foto a cada ~1,7s (zoom para outro detalhe), igual à cadência das cenas 3D.
2. **Duração por foto: 1,5–3,5s.** Duas fotos seguidas no máximo; depois volta ao 3D.
3. **Entrada e saída por movimento**, não por corte seco: o `LayerWipe` (diagonais vermelho #EF4444 + off-white #F4EFE6 do logo) substitui o pull-back rápido das referências e recebe o mesmo `whoosh_fast`.
4. **Tratamento unificado:** vinheta, grão leve, leve tom quente. Marca-texto ou recorte em #EF4444/#F59E0B **no detalhe que a narração cita** (sincronizado à palavra). Rótulo técnico em JetBrains Mono com fonte/ano/licença.
5. **Picture-in-Scene (`hybrid_pip`):** o Stick-Bean aparece no canto inferior esquerdo (fora da margem direita de 160px) apontando/reagindo à foto. É o equivalente às reações em close das referências.
6. **SFX do B-roll:** `camera_click` ao surgir a foto, `whoosh_fast` no wipe, `pop_in` no marca-texto/rótulo.
7. **Crédito sempre visível** por ≥1s no rótulo técnico e registrado em `assets/CREDITS.md`.

---

## 5. Áudio

- **Voz:** -14 LUFS integrados (igual às 5 referências), presente em ~75% do tempo. Ritmo rápido sem atropelar; pausas curtas (0,3–0,5s) antes da pergunta de virada e da punchline.
- **Música (BGM):** baixa (−24 LUFS no arquivo, sob a voz com ducking), entrando com mais presença **só nos respiros** da narração. `bgm_quirky` para escalada/humor, `bgm_mystery` para suspense/virada.
- **Mapa de SFX (IDs do `assets/sfx/manifest.json`):**
  | Evento visual | SFX |
  |---|---|
  | Movimento rápido de câmera / pull-back / wipe | `whoosh_fast` (leve) ou `whoosh_heavy` (troca de ato) |
  | Placa, rótulo, objeto entrando | `pop_in` / `pop_out` |
  | Ideia, revelação do nome do fenômeno | `ding_idea` |
  | Pergunta de virada ("Espera…") | `record_scratch` ou `vine_boom_soft` |
  | Personagem nervoso / objeto suando | `sweat_drop` |
  | Impacto | `crash_car`, `wood_splinter`, `metal_clang`, `cannon_boom` |
  | Dinheiro / lucro como gag | `cash_register` |
  | Foto histórica aparecendo | `camera_click` |
  | Entrada na explicação / tensão | `tension_riser` → `sub_bass_drop` no nome do fenômeno |
  | Plateia reagindo à punchline | `crowd_gasp` (com moderação) |
- **Densidade:** 1 marca sonora a cada 2–3s em média; nunca dois SFX fortes em menos de 0,5s.

---

## 6. Checklist rápido de roteiro/storyboard

- [ ] Gancho em **1 frase** com imagem literal da frase nos primeiros 2s
- [ ] Nova composição a cada **1,5–3,5s** (alvo: mediana ~1,7s)
- [ ] Pelo menos **2–3 gags visuais** com texto em prop (placa/caixote/painel)
- [ ] **Pergunta de virada** curta antes da explicação
- [ ] Explicação com **mudança de linguagem visual** (POV, corte de seção, blueprint ciano ou B-roll real)
- [ ] **B-roll real** com data/local e crédito em 30–40% do tempo
- [ ] **Punchline** que fecha o loop com o gancho
- [ ] Legendas 1–2 palavras, ~70% da altura, fora das safe zones (topo 180px, direita 160px, rodapé 340px)
- [ ] Voz em -14 LUFS, BGM só nos respiros, SFX no movimento
