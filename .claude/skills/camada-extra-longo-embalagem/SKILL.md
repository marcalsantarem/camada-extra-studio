---
name: camada-extra-longo-embalagem
description: Embalagem do VÍDEO LONGO do Camada Extra (7–10 min, paisagem) — feita ANTES do roteiro e fechada depois do render — 3 pacotes capa 16:9 + título escolhidos por leitor frio (embalagem.md), as 3 capas 16:9 de gatilhos diferentes para o Testar e comparar do YouTube (thumbnail.json com storyboard de um capítulo), título ≤ 60 caracteres, descrição com abertura sem spoiler + capítulos com marcação de tempo + fontes + créditos, títulos de capítulo curiosos e os dois Shorts (prévia e Short do longo) que levam para o vídeo longo. Use ao planejar um vídeo longo (antes do roteiro), ao terminar o render de um longo, ou para refazer a capa/título de um longo publicado. NÃO use para Shorts (para Shorts, use camada-extra-capa).
---

# Embalagem do vídeo longo — Camada Extra

No vídeo longo a embalagem decide **quem entra** (taxa de cliques no início, nas sugestões e na busca) e o gancho frio decide **quem fica**. As duas coisas são uma promessa só: a capa + o título prometem, os primeiros 30 s confirmam, o clímax paga.

A linguagem visual (herói 3D recortado com contorno, fundo dramático, prova real, rosto reagindo, ≤ 3 palavras + tarja) é a da skill `camada-extra-capa`, §0–4 — leia lá.

**A regra nº 1 é a do §0: a capa funciona sozinha.** Sem ler o título, a pessoa sabe o **assunto** e a **anomalia**. "NINGUÉM VIU" foi reprovada no El Niño por não dizer o assunto; "CHOVEU NO DESERTO" + tarja "É O EL NIÑO" foi aprovada.

 Esta skill cobre o que é diferente no vídeo longo.

## 1. Antes do roteiro: `episodes/<slug>/embalagem.md`

1. **3 pacotes** capa + título, de **gatilhos/arquétipos diferentes** (não variações de cor). Cada pacote:
   - título (≤ 60 caracteres; ≤ 45 é melhor — corta menos nas sugestões);
   - a capa em 1 frase (a anomalia + o rosto reagindo + até 3 palavras + a tarja; assunto e anomalia escritos, sem depender do título);
   - gatilho e arquétipo;
   - a **pergunta central** que o vídeo vai responder;
   - a **promessa** (o que o vídeo garante mostrar).
2. **Leitor frio** (subagente novo, só os 3 pacotes): "você está na página inicial do YouTube na TV; em qual clicaria e por quê; o que espera ver nos primeiros 30 s". Nota 0–10; meta ≥ 8 (máx. 3 rodadas).
3. Registre em `embalagem.md`: os 3 pacotes, o escolhido, a nota e o que o leitor **espera ver nos primeiros 30 s** — isso vai literalmente para o gancho frio do roteiro.
4. **Os 3 pacotes continuam vivos:** no vídeo longo as 3 capas vão para o teste A/B do YouTube. Por isso os 3 títulos devem caber no mesmo vídeo (mesma promessa central); se um pacote promete outra coisa, troque-o.

Títulos que funcionam no longo: pergunta concreta ("Por que um avião inteiro seguiu um zero?"), afirmação absurda verdadeira, número extremo. Evite: "A história de…", "Tudo sobre…", caixa alta inteira, mais de um ponto de exclamação.

## 2. As capas 16:9 (depois que os capítulos existem)

`episodes/<slug>/thumbnail.json` (schema `src/schema/thumbnail.types.ts`), com `storyboard` apontando para quem tem a cena do herói.

**Vídeo documental** (o padrão), caminho preferido: **foto real do assunto** no fundo (`image`, ou `split` para antes → depois), texto grande, tarja com o assunto e o rosto reagindo com `outline`. Aponte `"storyboard"` para o capítulo 1 (só o selo vem dele). Modelo pronto: `episodes/el-nino/thumbnail.json`. Sem foto real que sirva, entregue o prompt para o dono do canal gerar no Gemini: `docs/imagens-gemini.md`.

**Se a capa precisar de herói 3D:** ela usa cenas 3D do motor dos Shorts, que o capítulo documental não tem. Crie `episodes/<slug>/capa-storyboard.json`: um storyboard comum mínimo (`"format": "horizontal"`, uma ou mais cenas `three_3d` com o herói da capa, `narration`/`captions` do capítulo 1) e aponte `"storyboard"` para ele. Ele nunca é renderizado como vídeo. Para a capa combinar com o vídeo: fundo escuro, luz quente de um lado só, foto real do caso como `inset`.

```jsonc
{
  "slug": "<slug>",
  "subject": "<assunto em 1–3 palavras>",   // obrigatório: tem de estar em lines ou tag
  "storyboard": "episodes/<slug>/capa-storyboard.json",
  "videoTitle": "<título escolhido>",
  "promise": "<promessa de embalagem.md>",
  "chosen": "a",
  "variants": [
    { "id": "a", "note": "gatilho: curiosidade; arquétipo: prova real", "background": {...}, "hero": { "from": "<cena 3D do capa-storyboard>", "atMs": 2400 }, "lines": [...], "tag": { "text": "<assunto ou anomalia>" },
      "layouts": { "16x9": { "anchor": "left", "host": { "display": "expression", "expression": "chocado", "at": [0.2, 0.95], "flip": true }, "inset": {...} } } },
    { "id": "b", ... }, { "id": "c", ... }
  ]
}
```
- **Só o layout `16x9`** (o longo não usa capa vertical).
- **3 variantes** = os 3 pacotes de `embalagem.md` (gatilhos diferentes). `chosen` = a do leitor frio; ela sobe primeiro e as outras duas entram no Testar e comparar.
- **No 16:9:** texto à esquerda, herói à direita (ou o inverso), rosto reagindo grande olhando para o herói, canto inferior direito livre (duração). Legível a 168×94 (lista de sugestões) **e** grande na TV (é onde vídeo longo é muito assistido): detalhe real (`inset`) recompensa quem olha de perto.
- Render e checagem:
  ```bash
  REMOTION_BROWSER_EXECUTABLE=/opt/pw-browsers/chromium_headless_shell npx tsx scripts/render_thumbnail.ts <slug> --format 16x9
  python3 scripts/feed_mock.py <slug> --sem-titulo                  # a capa sozinha diz o assunto?
  python3 scripts/feed_mock.py <slug> --titulos "a=…;b=…;c=…"
  ```
  O render avisa sem rosto reagindo / sem gatilho no `note`; o `feed_mock` monta as 3 como no feed para o revisor frio de capa + título (`camada-extra-qa/revisores-frios.md` §3) confirmar a escolhida.

## 3. Descrição e capítulos

- `episodes/<slug>/descricao.md`: **2–4 linhas** que reabrem a pergunta central (as 2 primeiras linhas aparecem antes do "mais"). Sem spoiler do clímax. Sem link nem hashtag aqui.
- **Capítulos:** os títulos vêm do `longo.json` (≤ 40 caracteres, curiosos, sem spoiler); o `render_longo.ts` calcula os tempos e escreve `capitulos.txt` (começa em 00:00; o YouTube pede ≥ 3 capítulos de ≥ 10 s).
- O `publish_longo.py` monta a descrição final: abertura + capítulos + fontes (`fatos.json`) + créditos do B-roll + hashtags (`#CamadaExtra #Historia #Documentario`).

## 4. Os dois Shorts do vídeo longo

Todo vídeo longo ganha **2 Shorts**, produzidos junto com ele, no mesmo estilo e com as mesmas imagens, maquetes e fatos:

| Short | Vai ao ar | O que conta |
|---|---|---|
| **Prévia** (`<slug>-previa`) | noite anterior (`--slot previa`) | um pedaço curioso do assunto, completo em si; termina com a data do vídeo longo |
| **Short do longo** (`<slug>-…`) | noite do mesmo dia (`--slot vd-longo`) | outro pedaço, com gancho e entrega próprios; termina com a pergunta que o longo responde |

- Cada um **funciona sozinho** e nenhum conta a resposta central do longo. Não é recorte: roteiro (skill `camada-extra-roteiro`, 3 versões + leitor frio) e narração próprios.
- Montagem: skill `camada-extra-diretor`, com `longo="<slug>"` no kit. Referência: `episodes/ano-novo-origem/build_shorts.py`. Regras: `docs/estilo-documental.md`, "Short tirado de um vídeo longo".
- Publicação: `python3 scripts/publish_youtube.py <short> --slot previa|vd-longo --longo <slug>` (só com confirmação). Lembre o usuário de escolher o longo em **Vídeo relacionado** no YouTube Studio (a API não faz isso).

## 5. Depois de publicado

- **Testar e comparar:** suba as variantes `b` e `c` no YouTube Studio (Editar vídeo → Miniatura → Testar e comparar). Anote o vencedor e o gatilho em `thumbnail.json` (`note`) quando o teste acabar.
- Se o vídeo não decolar em 48 h (taxa de cliques bem abaixo da média do canal), troque a capa pelo pacote seguinte antes de mexer no título: `python3 scripts/publish_longo.py <slug> --only-thumbnail --variant b` (ação externa: só com confirmação do usuário).

## Checklist

- [ ] `embalagem.md` antes do roteiro: 3 pacotes, escolhido pelo leitor frio (nota ≥ 8), expectativa dos primeiros 30 s registrada
- [ ] `thumbnail.json` com 3 variantes 16:9 de gatilhos diferentes, `storyboard` do capítulo, rosto reagindo, `subject` definido, ≤ 3 palavras + tarja
- [ ] **Capa sozinha:** sem o título, o revisor frio acertou o assunto de todas as variantes
- [ ] Revisor frio de capa + título confirmou a `chosen`
- [ ] Título ≤ 60 caracteres; `descricao.md` sem spoiler; títulos de capítulo curiosos
- [ ] Prévia e Short do longo planejados (§4)
