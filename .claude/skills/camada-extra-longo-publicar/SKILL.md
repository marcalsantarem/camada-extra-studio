---
name: camada-extra-longo-publicar
description: Etapa final obrigatória de todo VÍDEO LONGO do Camada Extra (7–10 min, paisagem; episódio com episodes/<slug>/longo.json) e comando de envio de um longo para o YouTube. Ao terminar o render (out/<slug>.mp4), apresenta na conversa o .mp4, a capa 16:9 escolhida + título, as outras capas para o Testar e comparar, os capítulos e o próximo horário livre, e pergunta explicitamente se já deve publicar. Publica com scripts/publish_longo.py (descrição com capítulos, fontes e créditos; capa 16:9; comentário-pergunta). Use para vídeo longo em vez de camada-extra-publicar (que é dos Shorts).
---

# Publicação de vídeo longo — Camada Extra (@camadaextratv)

Usa `scripts/publish_longo.py`, que reaproveita o login, a fila, a capa e o comentário do `publish_youtube.py` dos Shorts, com metadados de vídeo longo (sem `#Shorts`). Agenda sempre no próximo horário **longo** livre da grade: **12:00** (Brasília), no dia do assunto do vídeo:

| Dia | Assunto (`"assunto"` no `longo.json`) | Hashtag na descrição |
|---|---|---|
| Terça | `historia` | #CamadaHistoria |
| Quinta | `curiosidade`, `tecnologia` ou `games` | #CamadaCuriosa, #CamadaTech ou #CamadaGames |
| Sábado | `misterio` | #CamadaMisterio |

Antes de escolher, o script lê também a planilha da grade no Drive e pula o que o usuário reservou (skill `camada-extra-publicar`).

O campo `assunto` é obrigatório: define o dia e entra sozinho na descrição.

## Modo 1 — Obrigatório ao terminar um vídeo longo

Quando `out/<slug>.mp4` (render_longo.ts) estiver pronto e aprovado na QA:

1. **Confira os arquivos:** `episodes/<slug>/longo.json` (título ≤ 60), `descricao.md`, `capitulos.txt` (gerado pelo render), `comentario.txt`, `thumbnail.json` + `out/thumbs/<slug>/*_16x9.jpg` (skill `camada-extra-longo-embalagem`).
2. **Simule** (não envia nada):
   ```bash
   python3 scripts/publish_longo.py <slug> --dry-run
   ```
3. **Entregue na conversa:**
   - o `.mp4` final (`out/<slug>.mp4`, com a duração),
   - a **capa escolhida** (`out/thumbs/<slug>/<chosen>_16x9.jpg`) junto do **título** — são uma unidade,
   - as outras 2 capas (para o Testar e comparar),
   - os **capítulos** (`capitulos.txt`) e, em 1 linha, o próximo horário livre;
   - e **pergunte explicitamente**: *"Já posso publicar e agendar o vídeo longo no YouTube com esse título e essa capa (ou prefere ajustar / não publicar agora)?"*
4. **Nunca publique sem confirmação explícita do usuário.**

## Modo 2 — Envio sob demanda ("publique o longo <slug>")

```bash
python3 scripts/publish_longo.py <slug> [--no-comment]
```
O script bloqueia reenvio se `publish.json` existir (`--force` só com confirmação). Ao concluir, devolva a URL, o título, a data/hora em Brasília e o estado do comentário.

## Depois do upload

- **Testar e comparar** (a API não faz): peça ao usuário para subir as capas `b` e `c` em YouTube Studio → Editar vídeo → Miniatura → Testar e comparar. O script lista os arquivos.
- **Comentário-pergunta:** postado e conferido logo após o upload ou marcado como pendente (vídeo ainda agendado, ou token sem `youtube.force-ssl`). Depois que ficar público: `python3 scripts/publish_longo.py <slug> --only-comment` (ou `python3 scripts/publish_youtube.py --pending-comments`, que cobre Shorts e longos).
- **Trocar a capa** depois: `python3 scripts/publish_longo.py <slug> --only-thumbnail --variant b` (ação externa: só com confirmação).
- **Prévia e Short do longo** (skill `camada-extra-longo-embalagem` §4): `publish_youtube.py <short> --slot previa|vd-longo --longo <slug>`, e lembre o usuário de ligar o **Vídeo relacionado** no Studio.
- **Tela final:** os elementos de tela final (próximo vídeo + inscrever) são configurados no YouTube Studio; o vídeo já deixa os últimos 20 s limpos para eles.

## Mudar horário ou título

`python3 scripts/alterar_video.py <slug> --quando "AAAA-MM-DD HH:MM"` (ou `--titulo`), e depois o mesmo para cada Short do longo. A planilha da grade no Drive se atualiza sozinha: ver skill `camada-extra-publicar`.

## Segurança

Na nuvem, o login vem da variável de ambiente `YOUTUBE_TOKEN_JSON` (configurada pelo dono do canal no ambiente); confira só se ela existe, nunca o valor. Nunca imprima, copie para o chat nem versione `token.json`, `token_analytics.json` ou `client_secret.json`. Filtre a saída com `grep -v -i "token\|secret"` se precisar mostrar logs.
