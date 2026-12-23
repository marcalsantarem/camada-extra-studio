# Revisores frios

Um revisor frio é **um subagente novo** (`Agent`, tipo `general-purpose`) que não sabe nada do episódio. Ele julga só o que o público vai ver. Quem fez o trabalho já sabe a história e por isso não enxerga o que falta.

Regras para todos:
- **Um agente novo a cada uso.** Nunca reaproveite um revisor, nem o do roteiro.
- **Mande só o arquivo cego.** Nada de tema, título planejado, roteiro, `## Fatos`, nome de cena, preferência sua ou mapa de correspondência. Diga para ele não abrir outros arquivos nem pesquisar.
- **Salve a resposta** em `episodes/<slug>/revisao/<nome>.md` e aja sobre ela sem perguntar ao usuário.
- **Meta, não número de rodadas.** Corrija e chame **outro** revisor novo até bater a meta: **nota ≥ 8** (roteiro e vídeo mudo), **clicaria 3/3** na capa escolhida, **nenhuma imagem rejeitada** no inventário. Limite de **4 rodadas** por revisor, só para não entrar em ciclo.
- **Não bateu a meta em 4 rodadas:** siga, mas entregue com o aviso **"não atingiu a meta (nota X/10)"** e o motivo principal, na conversa e no `revisao/<nome>.md`. Nunca diga que está bom quando a nota ficou abaixo de 8.
- Sem ferramenta de subagente: faça a leitura você mesmo seguindo o prompt à risca e anote que não foi independente.

| Revisor | Quando | Arquivo cego | Prompt |
|---|---|---|---|
| Roteiro | antes da narração | `versoes/para-leitor.md` | `camada-extra-roteiro/leitor-frio-prompt.md` |
| Imagens | depois do inventário, antes do storyboard | `broll/.cego/folha.jpg` | §1 abaixo |
| Vídeo mudo | depois do storyboard, **antes do render final** | `out/qa/<slug>/contact_sheet_cego_N.jpg` (páginas de 24 quadros) | §2 abaixo |
| Capa + título | depois de renderizar as capas | `out/thumbs/<slug>/feed_cego.jpg` | §3 abaixo |

O vídeo mudo é julgado numa folha de quadros (1–2 min para gerar), não no `.mp4`: se ele reprovar, você corrige o storyboard e gera outra folha, sem pagar um render completo.

---

## 1. Imagens: "o que é isso?"

```bash
python3 scripts/blind_broll_sheet.py <slug>      # broll/.cego/folha.jpg + mapa.json
```

```
Você está vendo uma folha com fotos e documentos numerados (#1, #2…). Você não
sabe de que vídeo elas são. Leia SOMENTE o arquivo <CAMINHO ABSOLUTO DA FOLHA>
(é uma imagem). Não abra outros arquivos e não pesquise.

Para cada número, em uma linha:
#n · o que a imagem mostra (pessoa, lugar, objeto, documento, época aproximada)
   · detalhes que datam a imagem (roupa, carros, cores, tecnologia, letreiros)
   · qualidade: nítida / borrada / pequena / cortada / com marca d'água
   · se mostra uma pessoa: idade aproximada e se é retrato, multidão ou estátua

Descreva o que vê, não o que imagina que deveria ser. Se não dá para saber,
diga "não dá para saber". Máximo 300 palavras.
```

**Como agir:** compare cada descrição com `mapa.json` (assunto e tipo esperados).
- **Rejeite** quando a descrição contradiz o assunto: outra época ("prédios modernos" num evento de 1945), outra coisa ("estátua" quando era a pessoa), multidão quando o item pede o rosto, imagem pequena ou com marca d'água. Apague o arquivo, tire-o do `manifest.json` e do `report.json` e rode `fetch_broll.py <slug> --only <id>` para buscar outra; se não houver outra, o item vira `faltando` e vale o plano B.
- **"Não dá para saber"** numa foto de pessoa conhecida não é rejeição se a fonte é confiável (Wikidata/Commons do próprio nome); numa foto de confiança média, é.
- Registre em `report.json` do item: `"revisorFrio": "ok"` ou o motivo da rejeição.

## 2. Vídeo mudo: "que história você viu?"

```bash
npx tsx scripts/qa_contact_sheet.ts <slug> --every 1500 --cego --cols 6   # contact_sheet_cego_1.jpg, _2… (só tempo, sem nome de cena)
```

```
Você está rolando Shorts no celular, SEM SOM. Leia SOMENTE os arquivos
<CAMINHOS ABSOLUTOS DAS PÁGINAS, em ordem> (são imagens): quadros de um vídeo
curto, em ordem, com o tempo de cada um. As legendas que aparecem nos quadros são o que
você leria na tela. Não abra outros arquivos e não pesquise.

Responda:
1. A HISTÓRIA: conte em até 5 frases o que o vídeo conta, só pelo que você viu.
2. GANCHO: o primeiro quadro te faria parar de rolar? Por quê?
3. PERDIDO: em quais quadros (pelo tempo) você não entendeu o que estava
   acontecendo ou o que a imagem tinha a ver com o texto.
4. POLUÍDO: quadros em que algo cobre outra coisa, texto difícil de ler,
   personagem cortado ou elementos brigando por atenção.
5. FINAL: entendeu como termina? Dá vontade de ver de novo?
6. NOTA de 0 a 10.

Seja direto. Máximo 350 palavras.
```

**Como agir:** compare a HISTÓRIA dele com o roteiro.
- O que ele não contou e deveria (a virada, o desfecho, o nome do assunto) falta na tela: entra como texto no alto ou placa na maquete, no tempo certo.
- Cada quadro PERDIDO ou POLUÍDO vira ajuste no storyboard.
- Corrija, gere a folha cega de novo e chame **outro** revisor se mudou muito. Só então `npm run render`.

## 3. Capa: sozinha e depois com o título

**Passo 1 — a capa sozinha.** Elimina a capa que só faz sentido para quem já viu o vídeo.

```bash
python3 scripts/feed_mock.py <slug> --sem-titulo
```

```
Leia SOMENTE o arquivo <CAMINHO ABSOLUTO DE capa_sozinha.jpg> (é uma imagem):
capas de vídeo, sem o título. Não abra outros arquivos e não pesquise.
Para cada uma, em 1 segundo de olhada:
1. Sobre o que é o vídeo? (o assunto exato; se não der para saber, "não sei")
2. O que há de estranho ou surpreendente?
Máximo 100 palavras.
```

**Como agir:** compare a resposta 1 com o `subject`. "Não sei" ou outro assunto **reprova** a variante: refaça o texto, a tarja ou a imagem (`camada-extra-capa` §0) antes do passo 2.

**Passo 2 — capa + título: "em qual você clica?"** (outro revisor novo)

```bash
python3 scripts/feed_mock.py <slug> --titulo "<título>"            # ou --titulos "a=…;b=…;c=…"
```

```
Você está rolando o YouTube no celular. Leia SOMENTE o arquivo
<CAMINHO ABSOLUTO DA FOLHA> (é uma imagem): são opções de capa e título de um
mesmo vídeo (X, Y, Z), no tamanho em que aparecem no feed. Não abra outros
arquivos e não pesquise.

Para cada opção, em 1 segundo de olhada:
1. O que você acha que o vídeo vai contar?
2. Qual pergunta te vem na cabeça? (se nenhuma, diga "nenhuma")
3. O que dá para ler na miniatura pequena? O que não dá?
4. Clicaria? (0 = não, 3 = clicaria agora)

Depois:
- ESCOLHA: a opção em que você mais clicaria. Uma linha de motivo.
- AJUSTES: até 3 mudanças concretas na escolhida (texto, tamanho, contraste,
  título).

Máximo 300 palavras.
```

**Como agir:** a escolha dele vira `chosen` no `thumbnail.json`, salvo se a capa promete algo que o vídeo não mostra (aí vale a segunda). Compare a resposta 1 com a `promise`: se ele imaginou outro vídeo, a capa engana e precisa mudar. Aplique os ajustes, renderize a capa de novo e registre a escolha no `note`.
