---
name: camada-extra-publicar
description: Etapa final obrigatória após gerar/renderizar qualquer vídeo do Camada Extra e comando direto de envio para o YouTube. Ao terminar um vídeo, apresenta na conversa o arquivo .mp4 final, o título escolhido (≤ 100 caracteres) e o próximo horário livre (12h, 17h ou 20h30, Brasília; 9h especial e 15h curinga só quando pedido), e pergunta explicitamente se já deve publicar ou não. Também permite publicar qualquer vídeo sob demanda quando o usuário pede para enviar/publicar passando o nome ou slug (ex.: "envie <slug>", "publique <nome>.mp4").
---

# Publicação no YouTube — Camada Extra (@camadaextratv)

Usa `scripts/publish_youtube.py`, que consulta a fila real do canal e agenda automaticamente no próximo slot livre (normais: **12:00**, **17:00** ou **20:30**, horário de Brasília, com margem mínima de 30 min). Há também o **especial diário (09:00)** e o **curinga diário (15:00)**, que só são usados quando o usuário pedir explicitamente: `--slot especial` ou `--slot curinga`.

---

## Modo 1 — Obrigatório ao terminar de gerar qualquer vídeo

Sempre que um episódio/Short terminar de ser renderizado (`out/<slug>.mp4`) e aprovado na QA:

1. **Defina o título escolhido** (≤ 100 caracteres):
   - Curto, direto, fiel aos fatos de `roteiro.md`, com gancho de curiosidade sem clickbait mentiroso.
   - Evite prefixos burocráticos ou sufixos como `(piloto)`.
1b. **Capa:** se ainda não existir `episodes/<slug>/thumbnail.json`, crie a capa com a skill `camada-extra-capa` (renderiza em `out/thumbs/<slug>/`). O script aplica sozinho a variante `chosen` (9:16 em Shorts, 16:9 em vídeo longo); `--thumbnail none` envia sem capa.
2. **Simule a publicação com `--dry-run`** (somente leitura, não envia nada):
   ```bash
   python3 scripts/publish_youtube.py <slug> --title "<Título Escolhido>" --dry-run
   ```
   *(Se `token.json` não existir no ambiente atual, informe apenas que as credenciais locais do YouTube não estão configuradas nesta máquina e ainda assim entregue o `.mp4` + título.)*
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
   - A data e hora agendada em Brasília (`12:00`, `17:00` ou `20:30`; `09:00`/`15:00` só com `--slot`).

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

## Regras de segurança

- `client_secret.json` e `token.json` ficam **somente locais** (ignorados no `.gitignore`). Nunca imprima, copie para o chat nem versione tokens ou segredos.
- Se `token.json` expirar/revogar em ambiente sem navegador, avise o usuário para renovar o `token.json` localmente.
