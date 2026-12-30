---
name: camada-extra-longo-diretor
description: Diretor de cena do VÍDEO LONGO do Camada Extra (7–10 min, paisagem 16:9 1920×1080), no estilo DOCUMENTAL do canal — foto real em tela cheia, retrato em camadas, voo sobre paisagem, documento de perto, globo com dia/noite e maquetes 3D de museu com os personagens, texto pequeno em caixa alta e a pilha de camadas como assinatura. Transforma o roteiro longo (camada-extra-longo-roteiro) em um storyboard por capítulo (episodes/<slug>-cNN/storyboard.json, "formato": "documental"), gera o ambiente sonoro, valida o vídeo inteiro (validate_longo.ts), faz prévia por capítulo e renderiza com junção (render_longo.ts). Use depois do roteiro longo pronto, ou para refazer/ajustar capítulos de um vídeo longo. NÃO use para Shorts (para Shorts, use camada-extra-diretor).
---

# Diretor — vídeo longo (estilo documental)

Documentário escuro e calmo, contado com **foto real, globo e pouco texto**; o 3D e os personagens entram como **maquetes de museu**. A foto prova, o globo situa, a maquete explica.

**Leia antes de montar:** `docs/estilo-documental.md` (cenas, receitas de luz, texto, camadas, som) e o exemplo `episodes/exemplo-documental/storyboard.json`. Campos e limites: `src/schema/documental.types.ts`.

Vídeos feitos no formato antigo (`"capitulo"`, ex.: `origem-natal`): `formato-capitulo.md`, nesta pasta.

## Fluxo (autônomo, sem perguntar nada até a publicação)

1. **Pré-requisitos** (skill `camada-extra-longo-roteiro`): `episodes/<slug>/longo.json` + `roteiro.md`; em cada `episodes/<slug>-cNN/`: `narration.txt`, `broll_queries.json`, `fatos.json` conferido.
2. **Imagens:** `python3 scripts/fetch_broll.py <slug>-cNN --from-file` + revisor frio de imagens. A foto conduz este estilo: cada capítulo precisa de **5–8 boas** (paisagem, ≥ 1600 px de largura, uma ideia por foto). Faltou? Globo ou maquete, nunca foto genérica passando por prova. Se só uma ilustração resolver, peça ao dono do canal com o prompt pronto para o Gemini, sem parar o trabalho (`docs/imagens-gemini.md`).
3. **Retratos:** `python3 scripts/recorte_retrato.py episodes/<slug>-cNN/broll/<foto>.jpg` (já gera e audita `_qa_preto.png`/`_qa_branco.png` + `_qa.json`); use `palavraCamada` quando abrir um capítulo com um ano ou nome forte atrás do busto.
4. **Narração:** `python3 scripts/audio_pipeline.py <slug>-cNN` **sem `--duracao`** (alterna entre `brian` e `ava` por vídeo longo; todos os capítulos `-c01..cNN` e Shorts derivados herdam a mesma voz, ou force com `--voz brian|ava`). `durationMs` = fala + 600–900 ms. Para não estourar contexto lendo `captions.json` bruto nos 10–12 capítulos, use `digest_fala()` (`scripts/doc_kit.py`) na etapa de planejamento e consulte timestamps exatos só na montagem.
5. **Lista de planos** antes do JSON: uma linha por cena com `tempo · tipo · o que se vê · texto na tela · som`. Confira nela a mistura de imagens e onde está a respiração.
6. **Storyboard:** `episodes/<slug>-cNN/storyboard.json`, com os tempos tirados de `audio/captions.json` (`"autoSounds": true` liga efeitos automáticos de transição/peças; em `longo.json`, use `bgmParts` para abrir silêncio dramático ou trocar a trilha nas viradas):
   ```jsonc
   {
     "slug": "<slug>-c03", "title": "<título do capítulo>",
     "formato": "documental", "badge": "HISTORIA", "arco": "investigacao",
     "autoSounds": true, "durationMs": 71200,
     "audio": { "narration": "episodes/<slug>-c03/audio/narration.mp3", "captions": "episodes/<slug>-c03/audio/captions.json", "ambience": "episodes/<slug>-c03/audio/ambiente.wav" },
     "layers": { "already": 4, "alreadyPaid": [1], "pay": [{ "layer": 2, "atMs": 58200 }] },
     "scenes": [ /* cada uma começa onde a anterior termina */ ],
     "texts": [], "sounds": []
   }
   ```
7. **Validação e portão determinístico:** `npx tsx scripts/validate_documental.ts <slug>-cNN`, `python3 scripts/qa_autorrejeitar.py <slug>-cNN` e `npx tsx scripts/validate_longo.ts <slug>` no vídeo inteiro. Zero erros antes dos revisores frios.
8. **Prévia:** `npx tsx scripts/qa_contact_sheet.ts <slug>-cNN --every 3000 --cols 4` (e `--diff-texto` nas cenas com texto complexo). Olhe também o **meio das passagens** (`--at <startMs>`: as duas cenas somadas não podem virar bagunça) e a leitura em tela pequena. Revisor frio do vídeo mudo por capítulo (`camada-extra-qa/revisores-frios.md` §2).
9. **Render:** `npx tsx scripts/render_longo.ts <slug>` (só os capítulos que mudaram; ambiente sonoro, trilha única ou `bgmParts` com ducking e −14 LUFS automáticos). Um capítulo: `--only c03`. Trecho de teste: `npm run render <slug>-c03 -- --frames 0-150 --out out/teste.mp4`. Sem placa de vídeo, ~2 h para 8 min: rode em segundo plano, um capítulo por vez, e avise o usuário do tempo.
10. **QA** (skill `camada-extra-qa`) → **embalagem final** (`camada-extra-longo-embalagem`) → **publicação** (`camada-extra-longo-publicar`).

## Capítulo a capítulo

- **Capítulo 1:** abre direto na imagem mais forte (globo, voo ou foto), sem cartela. As 3 perguntas em `top`, cada uma com **uma imagem própria** e acendendo sua camada; a promessa com um personagem na luz de interrogatório. Tudo em ~16 s.
- **Demais:** abrem com `title_card` de 2–2,5 s. Depois: situar (globo/foto) → provar (foto/documento) → explicar (maquete) → fechar no gancho, em imagem que combine com o começo do próximo.
- **Uma maquete principal por capítulo**, voltando com outro ângulo e outra luz; não repita a mesma maquete em capítulos diferentes.
- **Motion graphics** (`docs/motion-graphics.md`, parâmetros em `docs/motion-catalogo.md`): sem limite de quantidade: use sempre que fizer sentido para a história, cada peça ligada ao que a fala diz. Bom para o que foto não mostra: linha do tempo, comparação, conta, mapa com rota ou território, documento refeito, telestração (`EscureceFoco`, `FluxoTraco`, `RotuloFio`, `Proibido`) e revelações físicas (`AmassarLixeira`, `JanelaRasgada`, `Descasca`). Use `boil="paper"`/`"ink"` para vida orgânica sem exagerar. Passagem especial (`enter`) só nas viradas, 1 ou 2 por capítulo; o resto continua no cruzamento calmo.
- **Uma analogia com humor por capítulo**, sempre em maquete e curta (3–5 s).
- **Pagamento:** a camada paga (`layers.pay`) cai na palavra da resposta, sobre a prova real, com `impacto`.
- **Último capítulo:** `title_card` com `layer: 4` antes da revelação da promessa. Nos últimos 20 s, imagem calma e sem texto no centro e à direita (tela final do YouTube).

## Antes de entregar

- [ ] Todos os capítulos em `"formato": "documental"`, mesmo `badge` e `arco`, sem música própria
- [ ] Motion sem limite, cada peça ligada à fala; no resto do tempo, foto 35–55%, globo 10–30%, maquete 20–40%
- [ ] Personagem só em maquete; `reconstruction` em tudo que é refeito; crédito em toda foto
- [ ] Textos ≤ ~5 palavras, entrando antes da voz, com 150–250 ms de vazio entre eles e sem repetir a fala
- [ ] 4 camadas acesas na abertura; cada pergunta paga uma vez; a promessa paga no clímax
- [ ] Câmera nunca parada; nenhuma imagem por mais de 13 s; uma respiração por capítulo
- [ ] Folhas de contato e passagens revisadas; revisor frio do vídeo mudo entendeu cada capítulo
- [ ] Nenhuma frase, imagem ou música copiada do canal de referência
- [ ] `render_longo.ts` concluído: `out/<slug>.mp4` de 7–10 min e `episodes/<slug>/capitulos.txt`
