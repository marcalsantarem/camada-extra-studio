---
name: camada-extra-longo-roteiro
description: Escreve roteiros pt-BR de VÍDEO LONGO (7–10 min, 1.050–1.500 palavras, paisagem 16:9) para o canal Camada Extra (@camadaextratv) — abertura de 3 perguntas + 1 promessa em ~16 s que paga a embalagem, ponte de contexto, 6–8 capítulos de 60–90 s com mini-gancho e cliffhanger cada, novo gancho a cada ~2 min, quebra de padrão a cada 45–60 s, virada no meio, clímax que paga o loop principal e fechamento com callback e tela final — dividido em capítulos que viram episódios <slug>-cNN, com fatos checados (fatos.json + check_facts.py), B-roll com queries e um leitor frio que marca onde largaria o vídeo. Use quando pedirem um vídeo longo, um documentário, um vídeo de 7–10 minutos ou "versão longa" de um tema. NÃO use para Shorts (para Shorts, use camada-extra-roteiro).
---

# Roteiro de vídeo longo — Camada Extra

Vídeo longo **não é um Short esticado**. O Short vive de um susto e um loop; o longo vive de **curiosidade renovada**: a pessoa clicou numa promessa e decide a cada minuto se fica. O roteiro é um encadeamento de perguntas, cada uma paga e substituída por outra maior, até a pergunta central ser paga no clímax.

Mesma alma do canal (história real, humor, personagens, "camada extra" de contexto) em **estilo documental**: foto real, globo e pouco texto contam; as maquetes 3D explicam. Leia `docs/estilo-documental.md` para saber o que a tela consegue mostrar.

## Entregáveis

Episódio longo `<slug>` = uma pasta-mãe + uma pasta por capítulo (cada capítulo é um episódio comum, para reaproveitar todo o pipeline):

```
episodes/<slug>/
  embalagem.md        ← capa + título ANTES do roteiro (skill camada-extra-longo-embalagem)
  roteiro.md          ← o roteiro inteiro, por capítulo (formato abaixo), com ## Versões e ## Fatos
  longo.json          ← título, badge, trilha contínua e a lista de capítulos
  descricao.md        ← 2–4 linhas de abertura da descrição (sem spoiler)
  comentario.txt      ← o comentário-pergunta do canal (mesma regra dos Shorts: leitor frio ≥ 8)
  versoes/            ← para-leitor.md e leitor-frio.md
episodes/<slug>-c01/ … <slug>-cNN/
  narration.txt       ← só o texto falado do capítulo
  broll_queries.json  ← buscas do capítulo (fetch_broll.py)
  fatos.json          ← fatos do capítulo com fonte e trecho (check_facts.py)
```

`longo.json`:
```json
{
  "slug": "<slug>",
  "titulo": "<título do YouTube, ≤ 60 caracteres>",
  "badge": "HISTORIA",
  "assunto": "historia",   // historia (terça) · curiosidade, tecnologia, games (quinta) · misterio (sábado)
  "bgm": { "id": "bgm_mystery", "volume": 0.16 },
  "capitulos": [
    { "slug": "<slug>-c01", "titulo": "O avião que sumiu", "papel": "gancho" },
    { "slug": "<slug>-c02", "titulo": "Domingo de jogo", "papel": "contexto" },
    { "slug": "<slug>-c03", "titulo": "…", "papel": "desenvolvimento" }
  ]
}
```
Os títulos de capítulo aparecem na barra do player e na descrição: são **curiosos sem spoiler** (≤ 40 caracteres, nada de "Introdução" / "Conclusão").

## Processo (sem interação: ninguém aprova no caminho)

0. **Aprendizados + embalagem.** Leia `docs/aprendizados.md` (se existir). Faça a embalagem com a skill `camada-extra-longo-embalagem`: o roteiro existe para pagar a promessa do pacote escolhido.
1. **Pesquisa profunda.** Um longo pede 3–5× mais fatos que um Short. Monte `## Fatos` com fonte para tudo: linha do tempo, pessoas (nome completo, idade, cargo), números, desfecho de cada evento, o que é consenso e o que é disputa. Procure os **detalhes humanos** (o que alguém disse, comeu, temia) — são eles que seguram 8 minutos. Rode o inventário de imagens do assunto (`broll_queries.json` → `fetch_broll.py`) antes de escrever: os capítulos se apoiam no que existe.
2. **Espinha em 3 versões.** Antes do texto, escreva **3 espinhas** diferentes (arco, ordem dos capítulos, onde fica a virada, qual é o loop principal). Cada espinha: pergunta central, 6–8 capítulos com 1 linha cada (pergunta que abre → descoberta → gancho para o próximo) e a frase final.
3. **Leitor frio da espinha** (`leitor-frio-longo-prompt.md`, modo ESPINHA): ele escolhe a espinha que o faria assistir até o fim e aponta onde largaria. A escolha dele vale (só troque se quebrar fato).
4. **Escreva o roteiro inteiro** da espinha escolhida, capítulo por capítulo, no formato abaixo.
5. **Leitor frio do roteiro** (modo ROTEIRO): ele lê o texto falado + "Na tela" e marca a **curva de retenção** — em que ponto de cada capítulo largaria e por quê — e dá nota 0–10. Corrija cada ponto de saída (corte, reordene, adiante o gancho, troque a frase). **Meta ≥ 8**, máx. 4 leituras (um subagente novo por leitura); sem a meta, siga com o aviso "não atingiu a meta (nota X/10)" em `## Versões`.
6. **Fatos:** `fatos.json` por capítulo; `python3 scripts/check_facts.py <slug>-cNN` sem ✖ nem ⚠; depois o **revisor frio de fatos** (o mesmo da skill de Shorts, seção "Checagem de fatos") sobre o roteiro inteiro.
7. **Divida em capítulos:** `narration.txt` e `broll_queries.json` em cada `<slug>-cNN/`, `longo.json`, `descricao.md`, `comentario.txt`.

## A curva longa (7–10 min ≈ 1.050–1.500 palavras a ~2,5 palavras/s)

| Trecho | Tempo | Função |
|---|---|---|
| **Gancho frio** (cap. 1) | 0:00–0:30 | **3 perguntas + 1 promessa em ~16 s** (abaixo), com a imagem mais forte do vídeo nos 3 primeiros segundos; depois a prova de que a promessa da capa é real. Sem saudação, sem "neste vídeo", sem "antes de começar". |
| **Ponte de contexto** | 0:30–1:15 | Quem, onde, quando, em 3–4 frases. Termina abrindo o **loop principal** ("e o detalhe que ninguém percebeu estava no papel que ele tinha na mão"). |
| **Desenvolvimento** (3–5 capítulos) | 1:15–~6:00 | Cada capítulo: **abre com uma pergunta**, entrega **uma descoberta**, fecha com um **gancho** para o próximo. Um capítulo = uma ideia. |
| **Virada** | ~50–60% | A camada extra: o fato que muda o sentido de tudo o que veio antes. |
| **Clímax** | ~80% | Paga o loop principal, com a melhor imagem/prova guardada para aqui. |
| **Fechamento** | últimos 40–60 s | **Callback** ao gancho (a frase/imagem do começo ganha sentido novo) + 1 frase de significado + o comentário-pergunta falado (opcional) + ponte para o próximo vídeo. Os **últimos 20 s** têm fala curta e tela limpa: é onde entra a tela final do YouTube. |

Capítulos de **60–90 s** (mín. 30, máx. 180). Total **7–10 min**: o `validate_longo.ts` cobra.

## A abertura: 3 perguntas + 1 promessa (as camadas)

É a assinatura do vídeo longo: cada pergunta acende uma camada na tela; a promessa acende a última, vermelha.

1. **Fato absurdo** em 1–2 frases curtas ("Um voo de quarenta e oito minutos. Três horas depois, o avião ainda está no ar.").
2. **Três perguntas**, ≤ 9 palavras cada, da mais óbvia à mais estranha. A terceira parece não ter nada a ver com o assunto ("E o que um jogo do Brasil tem a ver com isso?").
3. **Uma promessa** que contradiz o que todos acham ("Guarde essa: o culpado que todo mundo apontou nunca foi provado.").

- Cada pergunta é **respondida uma vez**, num capítulo de desenvolvimento, com prova na tela. Registre em `## Camadas` qual capítulo paga qual. A promessa é paga no clímax.
- Cada pergunta precisa de uma **imagem própria** e possível de achar ou montar.
- As respostas ficam em ordem (1, 2, 3); a terceira perto da virada.

## Voz do documental

- Frases curtas, presente, tom baixo. ~165 palavras por minuto, **com pausas**: escreva reticências ou uma frase de 2–3 palavras onde a imagem precisa respirar.
- Fato antes de adjetivo: data, nome, número, objeto. Nada de "incrível", "chocante", "você não vai acreditar".
- O humor vem da **analogia**, uma por capítulo, seca e curta ("É como errar a saída da estrada, e só descobrir quando acaba a gasolina."). Nunca em cima de morte ou sofrimento.
- Frases, metáforas e perguntas são nossas: nenhuma sequência de 5+ palavras de vídeo de outro canal.

## Ofício de retenção do vídeo longo

1. **Gancho frio pago pela embalagem.** Quem clicou viu a capa e o título: os primeiros 10 s confirmam que a promessa existe ("sim, é isso, e é pior do que parece"). Escreva 5–8 ganchos, pontue (surpresa, clareza, imagem, ligação com a capa) e escolha — registre em `## Ganchos`.
2. **Loops em camadas.** Um loop principal (aberto até 1:15, pago no clímax) + um loop curto por capítulo (aberto no fim de um capítulo, pago no começo/meio do seguinte). Nunca abra um loop que não vai pagar.
3. **Novo gancho a cada ~2 min** (re-hook): uma frase que renova a pergunta ("e isso ainda não é o mais estranho"). Proibido repetir a mesma fórmula duas vezes no vídeo.
4. **Quebra de padrão a cada 45–60 s:** marque na coluna "Na tela" quando o formato muda — foto real → globo → documento de perto → maquete → retrato → voo sobre paisagem. Duas quebras seguidas do mesmo tipo não contam.
5. **Detalhe humano por capítulo:** um nome, uma fala, um medo, um objeto. É o que transforma dado em história.
6. **Teste do mudo e do "e aí?"** valem como nos Shorts: "Na tela" conta a história sozinha; nenhum fio solto.
7. **Teste de corte (mais duro que no Short):** toda frase marcada P (paga algo), E (explica o necessário) ou D (diverte). Frase sem marca sai. Em vídeo longo a gordura mata no minuto 3.
8. **Sem enrolação de YouTube:** nada de "deixa o like", "se inscreve" no começo, recapitulação longa ou "como eu disse". O único CTA é no fechamento, ligado ao próximo vídeo.
9. **Comentário-pergunta:** igual aos Shorts (2–3 candidatos, leitor frio ≥ 8, `comentario.txt`).

## Arco e moldura

Use os mesmos `arco` da skill de Shorts (cronologico, fim_primeiro, prova_primeiro, investigacao, contagem, comparacao). Em vídeo longo os melhores costumam ser **investigacao** (cada capítulo é uma pista) e **fim_primeiro** (abre no desfecho e volta). `moldura` só com motivo real no assunto. O arco vale para o vídeo inteiro (fica no storyboard de cada capítulo).

## Formato do `roteiro.md`

```
# <título> — vídeo longo (~8:30)
Pergunta central: …
Loop principal: aberto em 1:05 ("…"), pago em 7:10 ("…")
Arco: investigacao · Moldura: nenhuma

## Cap. 1 — <título do capítulo> (gancho · 0:00–0:55)
| Tempo | Texto falado | Na tela | Tipo | Marca |
|---|---|---|---|---|
| 0:00 | "…" | globo desce até Marabá · texto: 48 MINUTOS | GLOBO | P |
| 0:04 | "…" | o rio de cima, entardecer; o avião segue | VOO | P |
Fecha com: "…" (gancho para o cap. 2)

## Cap. 2 — …

## Camadas (pergunta 1 → cap. N · pergunta 2 → cap. N · pergunta 3 → cap. N · promessa → cap. N)
## Ganchos
## Fatos
## Versões
## Gancho de comentário
```
`Tipo` (as cenas do motor): FOTO, RETRATO, VOO (sobre foto de paisagem com horizonte), PÁGINA (documento verdadeiro de perto), GLOBO, MAQUETE (3D, com ou sem personagem), MOTION (peça de `docs/motion-graphics.md`, com o nome dela), FICHA (documento refeito), TÍTULO (cartela do capítulo).
Em "Na tela", escreva depois de `texto:` o que aparece escrito: ≤ 5 palavras, um nome, data ou número que a fala menciona, sem repetir a frase.

## Divisão visual (o diretor detalha)

- Motion graphics sem limite, quando fizer sentido para a história. No resto do tempo: foto real 35–55%, globo 10–30%, maquete 20–40%. A foto prova, o globo situa, a maquete explica.
- Personagem só em maquete: apresentar, apontar ou viver a analogia. Nunca sobre a foto que prova algo.
- Em `broll_queries.json`, peça **paisagens, lugares, objetos, retratos e documentos** em alta resolução (≥ 1600 px, horizontais): 5–8 por capítulo.
- Cada capítulo (menos o 1º) abre com uma **cartela** curta (2–2,5 s) com o título do capítulo — vira o marco visual do capítulo.

## Leitor frio

Prompt em `leitor-frio-longo-prompt.md` (nesta pasta). Sempre um subagente novo, sem contexto, só com o arquivo `versoes/para-leitor.md`. Sem ferramenta de subagente, faça a leitura você mesmo seguindo o prompt à risca e registre em `## Versões` que não foi independente.

## Checklist antes de entregar

- [ ] `embalagem.md` feito antes; o gancho frio confirma a promessa da capa + título nos primeiros 10 s
- [ ] 3 espinhas lidas pelo leitor frio; escolhida a dele; roteiro com nota ≥ 8 (ou aviso registrado)
- [ ] 7–10 min (1.050–1.500 palavras); 6–8 capítulos de 60–90 s; títulos de capítulo curiosos e sem spoiler
- [ ] Abertura com 3 perguntas + 1 promessa em ~16 s; `## Camadas` diz que capítulo paga cada uma; nenhuma fica sem resposta
- [ ] Loop principal aberto até 1:15 e pago no clímax; cada capítulo abre com pergunta e fecha com gancho
- [ ] Novo gancho a cada ~2 min (sem repetir fórmula); quebra de padrão a cada 45–60 s marcada em "Na tela"
- [ ] Virada em ~50–60%; callback ao gancho no fechamento; últimos 20 s limpos para a tela final
- [ ] Toda frase com marca P/E/D; sem CTA no começo
- [ ] `fatos.json` por capítulo, `check_facts.py` limpo, revisor frio de fatos sem pendências
- [ ] `longo.json`, `descricao.md`, `comentario.txt` (nota ≥ 8) e, em cada capítulo, `narration.txt` + `broll_queries.json`

## Fontes

- Ideias adaptadas de "Long-Form Script System" (calebvbi/creator-skills-samples, CC BY 4.0): gancho dos primeiros 60 s, ponte de contexto, loops abertos, quebras de padrão, novos ganchos e checagens de retenção, final que retoma o começo.
- YouTube Help: capítulos de vídeo (começar em 00:00, ≥ 3 capítulos de ≥ 10 s) e telas finais (últimos 5–20 s).
