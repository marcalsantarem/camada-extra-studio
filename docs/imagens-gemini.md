# Imagens feitas no Gemini (pedido por prompt)

Quando faltar uma imagem que não existe nos bancos nem dá para montar em 3D, **escreva o prompt e entregue na conversa**: o dono do canal gera no Gemini (Nano Banana Pro) e envia o arquivo de volta. Não há chave de API neste projeto, por escolha dele: não peça uma nem tente chamar a API.

## Quando pedir

**Primeiro as opções de sempre:** foto real (`fetch_broll.py`, acervo), globo, maquete, gráfico. A foto real continua sendo a prova do canal.

| Pode pedir | Não peça |
|---|---|
| Fundo ou objeto de capa sem foto boa | "Foto de época", documento ou manchete que pareça prova verdadeira |
| Cena que ninguém fotografou (pré-história, espaço, interior de algo), mostrada como ilustração | Rosto de pessoa real, viva ou morta, em situação que não aconteceu |
| Textura, cenário ou peça isolada para recortar | Violência gráfica; marca, logotipo ou personagem de terceiros |

## Como pedir

1. **Junte tudo num pedido só**, assim que o inventário de imagens mostrar o que falta. No máximo 5 imagens por vídeo, em ordem de importância.
2. **Não pare o trabalho esperando.** Diga o plano B de cada imagem e siga com o resto. Se a imagem não vier até o render, use o plano B.
3. Use este modelo para cada imagem, com o prompt num bloco de código próprio, para copiar de uma vez:

   > **Imagem 1 — `ia_<nome>`** · proporção 9:16 · para: capa (ou cena, com o tempo) · plano B: <o que entra se não vier>

   ```text
   <prompt completo>
   ```

## Como escrever o prompt

Em português, em frases completas, nesta ordem:

1. **Tipo e assunto:** "Ilustração realista de…", o que se vê e o que está acontecendo.
2. **Detalhes que precisam estar certos:** época, lugar, roupa, objeto, quantidade. Tire de `fatos.json`; não invente.
3. **Enquadramento:** distância, ângulo e **onde fica o espaço vazio** para o texto e o personagem.
4. **Luz e cor**, combinando com o vídeo. Longo documental: fundo escuro, luz quente de um lado só. Capa: contraste alto e assunto claro contra o fundo.
5. **Proporção:** 9:16 para Short, 16:9 para longo e capa de longo, na maior resolução disponível.
6. **O que não pode aparecer:** "Sem texto, letras, números, logotipos, molduras ou marca d'água". O texto da capa é sempre colocado pelo projeto.

Peça para recortar: "objeto inteiro, isolado, sobre fundo liso de uma cor só". Para manter um estilo ou objeto entre imagens, diga qual arquivo anexar junto do prompt.

## Quando a imagem chegar

1. **Olhe a imagem** antes de usar: fatos e época corretos, mãos e rostos, letras inventadas, proporção e espaço para o texto. Se algo falhar, devolva o prompt corrigido e diga o que mudou.
2. **Salve** em `episodes/<slug>/broll/ia_<nome>.jpg`. Não use `acervo_add.py`: o acervo é de imagem real e sai na tela como "arquivo do canal".
3. **Crédito**, que aparece na tela como "Fonte: imagem gerada por IA". Vale no storyboard e em `broll/manifest.json` (chave = nome do arquivo):

   ```json
   { "title": "<o que mostra>", "author": "Camada Extra", "source": "Gemini", "site": "imagem gerada por IA", "license": "Gerada para o canal", "url": "https://gemini.google.com" }
   ```

   Em capa, anote em `creditos.md`: arquivo, "gerada por IA (Gemini)" e o prompt usado.
4. **No vídeo longo**, a cena leva também `"reconstruction": true` (selo ILUSTRAÇÃO). **No Short**, o `label` diz `[ ILUSTRAÇÃO ]`, nunca lugar e ano como se fosse registro.
5. **Na publicação**, se o vídeo ou a capa tiver imagem de IA realista, lembre o dono de conferir a declaração de conteúdo alterado ou sintético no YouTube Studio.
