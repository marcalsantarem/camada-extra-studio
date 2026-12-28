---
name: camada-extra-publicar
description: Etapa final obrigatória após gerar/renderizar qualquer vídeo do Camada Extra e comando direto de envio para o YouTube. Ao terminar um vídeo, apresenta na conversa o arquivo .mp4 final, o título escolhido (≤ 100 caracteres) e o próximo horário livre (grade semanal de Brasília; especial e notícia só quando pedidos; prévia e vd-longo para Shorts tirados de um vídeo longo), e pergunta explicitamente se já deve publicar ou não. Também permite publicar qualquer vídeo sob demanda quando o usuário pede para enviar/publicar passando o nome ou slug (ex.: "envie <slug>", "publique <nome>.mp4").
---

# Publicação no YouTube — Camada Extra (@camadaextratv)

Usa `scripts/publish_youtube.py`, que consulta a fila real do canal e agenda automaticamente no próximo horário livre do tipo pedido, com margem mínima de 30 min. A grade fica em `GRADE_SEMANAL` no script (horário de Brasília):

| Horário | O que sai | Dias |
|---|---|---|
| 08:00 | **especial**: assunto do dia, Short ligado à data | todos |
| 10:00 | **noticia** (manhã): fato relevante do dia anterior | todos |
| 12:00 | **longo** | terça, quinta e sábado |
| 16:00 | normal | todos |
| 19:00 | **noticia** (noite): fato relevante do próprio dia | todos |
| 21:30 | normal | todos |

Vale a partir de **02/01/2027**; antes disso o script usa a grade anterior.

- **normal**: automático dos Shorts, da fila comum do canal. **longo**: só vídeos longos (`publish_longo.py`).
- **especial** e **noticia**: só quando o usuário pedir (`--slot especial`, `--slot noticia`). Notícia é sob demanda, nunca obrigatória: horário vazio fica vazio e não é ocupado por Short normal.
- **prévia** e **vd-longo**: Shorts com conteúdo de um vídeo longo. Usam os horários normais, de preferência o das 21:30: a prévia na véspera e o vd-longo na noite da estreia (ou no primeiro livre depois). O longo precisa já estar agendado:
  ```bash
  python3 scripts/publish_youtube.py <slug-do-short> --slot previa --longo <slug-do-longo>
  python3 scripts/publish_youtube.py <slug-do-short> --slot vd-longo --longo <slug-do-longo>
  ```
- Ao mudar a data de um longo, mude junto os Shorts dele (ver "Mudar horário ou título").
- **Não há grade de datas especiais:** a tabela acima vale todos os dias, feriados e réveillon inclusive (a fonte é a planilha do usuário).
- Um vídeo já na fila a até 1h de um horário ocupa esse horário.
- **O agendador sempre lê a planilha da grade no Drive antes de escolher:** só usa horário livre no YouTube **e** na planilha. Sem acesso à planilha ele para; `--sem-planilha` só se o usuário concordar. Com `--quando` num horário reservado, ele avisa e segue.

---

## Modo 1 — Obrigatório ao terminar de gerar qualquer vídeo

Sempre que um episódio/Short terminar de ser renderizado (`out/<slug>.mp4`) e aprovado na QA:

1. **Defina o título escolhido** (≤ 100 caracteres):
   - Curto, direto, fiel aos fatos de `roteiro.md`, com gancho de curiosidade sem clickbait mentiroso.
   - Evite prefixos burocráticos ou sufixos como `(piloto)`.
1b. **Capa:** se ainda não existir `episodes/<slug>/thumbnail.json`, crie a capa com a skill `camada-extra-capa` (renderiza em `out/thumbs/<slug>/`). O script aplica sozinho a variante `chosen` (9:16 em Shorts, 16:9 em vídeo longo); `--thumbnail none` envia sem capa. Ele espera o YouTube terminar de processar antes de aplicar (até 15 min; rode em segundo plano): capa aplicada antes disso é aceita, mas some.
2. **Simule a publicação com `--dry-run`** (somente leitura, não envia nada):
   ```bash
   python3 scripts/publish_youtube.py <slug> --title "<Título Escolhido>" --dry-run
   ```
   *(Se não houver `token.json` nem a variável de ambiente `YOUTUBE_TOKEN_JSON`, informe apenas que as credenciais locais do YouTube não estão configuradas nesta máquina e ainda assim entregue o `.mp4` + título.)*
3. **Entregue na conversa para o usuário:**
   - Link/caminho clicável do vídeo `.mp4` final (`out/<slug>.mp4`),
   - A **capa escolhida** (`out/thumbs/<slug>/<variante>_<formato>.jpg`) junto do título — capa e título são uma unidade,
   - O **título escolhido** (e, em 1 linha, o próximo horário previsto de publicação em Brasília retornado pelo `--dry-run`),
   - E **pergunte explicitamente**: *"Já posso publicar e agendar no YouTube com esse título (ou prefere ajustar o título/não publicar agora)?"*
4. **Nunca publique sem confirmação explícita do usuário.** Só execute o upload real após o usuário responder confirmando.

---

## Modo 2 — Envio direto sob demanda ("envie <nome>" / "publique <slug>")

Quando o usuário pedir explicitamente para enviar ou publicar um vídeo pelo nome ou slug (ex.: *"envie caneta-emagrecedora"*, *"publique projeto-pombo-25s"*, *"envia o vídeo meu_video.mp4"*):

1. Execute diretamente:
   ```bash
   python3 scripts/publish_youtube.py <slug_ou_nome_do_video> [--title "<Título se informado>"]
   ```
   - O script resolve automaticamente `out/<nome>.mp4`, `<nome>.mp4` ou caminho relativo.
   - Se existir `episodes/<slug>/storyboard.json`, preenche título, descrição limpa (**apenas descrição + chamada para acompanhar `@camadaextratv` + hashtags**, **sem** listar fontes ou arquivos históricos), `#Shorts`, tags e categoria (`27` para `HISTORIA`/`MISTERIOS`, `28` para `CIENCIA`) automaticamente.
   - Se `episodes/<slug>/publish.json` já existir, o script bloqueia reenvio acidental (só use `--force` se o usuário confirmar reenvio).
2. Ao concluir, devolva ao usuário:
   - A URL publicada (`https://youtu.be/<videoId>`),
   - O título enviado,
   - A data e hora agendada em Brasília (a que o script imprimir).

---

## Comentário-pergunta do canal (todo vídeo)

Todo vídeo tem um gancho de comentário planejado no roteiro (skill `camada-extra-roteiro` §8), com o texto exato em `episodes/<slug>/comentario.txt`. Ao publicar/agendar:

O `publish_youtube.py` faz isso sozinho logo após o upload e grava o resultado em `publish.json` (`comment`: `status` postado/pendente, `commentId`, `motivo`). Comandos:
- `python3 scripts/publish_youtube.py <slug> --only-comment` — posta (ou tenta de novo) o comentário de um vídeo já enviado.
- `python3 scripts/publish_youtube.py --pending-comments` — posta os pendentes de todos os vídeos que já ficaram públicos (rode depois de cada horário de publicação).
- `--no-comment` ao publicar pula a etapa.
- O token precisa da permissão `youtube.force-ssl`; sem ela, o comentário fica pendente com esse motivo e o usuário reautoriza numa máquina com navegador.

Regras:
1. Poste o comentário do próprio canal com esse texto via YouTube Data API (`commentThreads.insert`, escopo `youtube.force-ssl`), logo após o upload/agendamento.
2. Antes de postar, liste os comentários do vídeo e não duplique se o mesmo texto já estiver lá.
3. Confira que o comentário existe (1 comentário do @camadaextratv) e registre o `commentId` junto do registro de publicação. Fixar não é possível pela API — não prometa fixação.
4. Se a API recusar porque o vídeo ainda está privado/agendado, registre o comentário como **pendente** no registro do episódio e poste assim que o vídeo ficar público; nunca diga que postou sem conferir. Vídeo sem `comentario.txt` (legado): escreva a pergunta na hora, seguindo a mesma regra, e salve o arquivo.

---

## Cópia no Google Drive (todo Short; vídeo longo não)

Depois de agendar, o `publish_youtube.py` copia sozinho o vídeo, a capa e um `.json` com título e descrição para a pasta `camada-extra/videos` do Drive do usuário (`scripts/drive_envio.py`). O nome é a data e a hora do agendamento em Brasília: `20261229-2200.mp4`, `20261229-2200.jpg` e `20261229-2200.json` (`titulo`, `descricao`, `perguntaGancho`, `tags`, `agendadoPara`, `youtube`; sai do `publish.json` e do `comentario.txt`). O resultado fica em `publish.json` (`drive`). Diga na entrega se a cópia foi feita ou ficou pendente.
- `python3 scripts/drive_envio.py <slug>` — envia, ou acerta o nome e a capa. **Rode sempre que mudar o horário** de um Short já agendado (atualize antes o `publishAt` em `publish.json`). Se mudar o título ou a descrição no YouTube, atualize `title`/`description` em `publish.json` e rode também; o mesmo se mudar a pergunta em `comentario.txt`. A troca de capa com `--only-thumbnail` já atualiza o Drive.
- `python3 scripts/drive_envio.py --pendentes` — tenta de novo os que falharam. Falha no Drive nunca desfaz o agendamento.
- `--no-drive` ao publicar pula a etapa.
- Nunca substitui um arquivo da pasta que não tenha sido enviado por nós: avisa e deixa pendente.
- **Sem acesso ao Drive na sessão:** rode `--autorizar`, mande o link ao usuário (a conta dona da pasta), e passe o endereço `http://localhost/?...` que ele colar para `--codigo "<endereço>"`. Para valer em toda sessão, a credencial pode ficar na variável de ambiente `DRIVE_TOKEN_JSON`, que só o usuário cadastra. O conector do Drive não serve: recusa arquivos acima de uns 7 MB.

---

## Mudar horário ou título de um vídeo já enviado

Sempre por este comando, nunca por chamada avulsa à API (só com pedido do usuário):
```bash
python3 scripts/alterar_video.py <slug ou id do vídeo> --quando "2027-01-10 16:00" --titulo "Título novo" [--dry-run]
```
Acerta tudo junto: YouTube, `publish.json`, arquivos do Short no Drive, data do longo na descrição dos Shorts dele e a planilha. Recusa horário ocupado. O horário dos Shorts de um longo não muda sozinho: rode o comando para cada um.

## Planilha da grade (Google Drive)

`grade-camada-extra.xlsx` mostra a fila real, com os buracos em vermelho. É refeita sozinha, no mesmo arquivo, ao publicar um Short ou um longo e ao usar `alterar_video.py`. Depois de qualquer outra mudança (feita no YouTube Studio, vídeo apagado), rode `python3 scripts/grade_planilha.py`.
- O que o usuário escreve num horário vazio é mantido em roxo e **reserva o horário** (o agendador pula). Não é ordem de agendamento: mostre e pergunte. Para liberar, o usuário apaga o texto da célula; `--limpar-anotacoes` apaga todas (só a pedido).
- Precisa de `pip install openpyxl` e do acesso ao Drive (seção acima). Falha na planilha nunca desfaz o agendamento: avise e rode de novo.

---

## Regras de segurança

- `client_secret.json`, `token.json` e `token_drive.json` ficam **somente locais** (ignorados no `.gitignore`). Nunca imprima, copie para o chat nem versione tokens ou segredos.
- Se `token.json` expirar/revogar em ambiente sem navegador, avise o usuário para renovar o `token.json` localmente.
