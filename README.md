# camada-extra-studio

Pipeline de Shorts e vídeos longos do **Camada Extra** (@camadaextratv) em estilo **documental**: foto e filme reais, globo e maquetes 3D com o personagem do canal, com Remotion, React Three Fiber, narração gratuita e QA automatizado.

## Instalação

```bash
npm install
pip install edge-tts requests
# Opcional (publicação agendada no YouTube):
pip install google-api-python-client google-auth-oauthlib tzdata openpyxl
cp .env.example .env.local   # preencha FREESOUND_API_KEY, WIKIMEDIA_CONTACT…
```

Requisitos: Node 18+, Python 3.10+, FFmpeg. O render 3D usa WebGL via ANGLE/SwiftShader (funciona sem GPU).

## Fluxo de um Short

Todo Short usa o estilo documental vertical (`docs/estilo-documental.md`, "Shorts"). Referência: `episodes/ano-novo-origem/build_shorts.py`. O estilo antigo (cenas 3D) está aposentado: o validador recusa Short novo nele.

| Passo | Comando / skill | Saída |
|---|---|---|
| 0. Embalagem | skill `camada-extra-capa` §5 passo 0 (antes do roteiro) | `episodes/<slug>/embalagem.md` (capa + título + promessa) |
| 1. Roteiro | skill `camada-extra-roteiro` + `python3 scripts/check_facts.py <slug>` | `episodes/<slug>/roteiro.md`, `narration.txt`, `broll_queries.json`, `fatos.json` |
| 2. Inventário de imagens | `python3 scripts/fetch_broll.py <slug> --from-file` (antes da narração) | `broll/*.jpg`/`*.mp4`, `broll/report.json`, `broll/candidatas.jpg`, `broll/manifest.json`, `assets/CREDITS.md` |
| 3. Narração | `python3 scripts/audio_pipeline.py <slug> --duracao 40` (`--refinar-ilhas` ajusta início de fala no áudio) | `audio/narration.mp3` (-14 LUFS), `audio/captions.json` |
| 4. Storyboard | skill `camada-extra-diretor`: `episodes/<slug>/build.py` com `scripts/doc_kit.py` (aceita `auto_sons=True` e `c.trilha_partes(...)`) | `storyboard.json` |
| 5. Validação | `npm run validate -- episodes/<slug>/storyboard.json` | erros/avisos editoriais (inclui respiro mínimo de 350 ms) |
| 6. Prévia e legibilidade | `npm run qa:sheet -- <slug> [--safe] [--diff-texto]` | `out/qa/<slug>/contact_sheet.jpg`, `legibilidade.json` |
| 7. Render | `npm run render <slug>` (valida antes, gera `som_documental.py`, mixa `bgmParts` e confere duração) | MP4 1080x1920 30fps em `out/<slug>.mp4` |
| 8. QA | `python3 scripts/qa_autorrejeitar.py <slug>` + skill `camada-extra-qa` | `episodes/<slug>/qa/autorrejeitar.json`, `episodes/<slug>/qa/report.md` |
| 9. Publicação | skill `camada-extra-publicar` / `python3 scripts/publish_youtube.py <slug>` | agendamento pela grade semanal (`GRADE_SEMANAL` no script; especial e notícia com `--slot`; prévia e vd-longo com `--slot` + `--longo <slug>`; longos ter/qui/sáb 12h, no dia do assunto) + `episodes/<slug>/publish.json` + planilha da grade no Drive (`grade_planilha.py`, automática); mudar horário ou título: `alterar_video.py` |
| 10. Aprendizados | `python3 scripts/yt_analytics.py` (semanal) | `docs/aprendizados.md`, `episodes/<slug>/metricas.json` |

Imagem que não existe em banco nenhum: o projeto entrega o prompt e o dono do canal gera no Gemini (`docs/imagens-gemini.md`).

Estúdio interativo: `npm run studio`.

## Vídeo longo (7–10 min, paisagem 16:9)

Skills próprias: `camada-extra-longo-embalagem` → `camada-extra-longo-roteiro` → `camada-extra-longo-diretor` → `camada-extra-longo-publicar`.

Um longo `<slug>` = `episodes/<slug>/longo.json` (título, badge, trilha contínua, lista de capítulos) + um episódio comum por capítulo, `episodes/<slug>-c01/ … -cNN/` (`"formato": "documental"`), para reaproveitar narração, B-roll, validação, prévia e render.

Estilo documental (foto real, globo e maquetes 3D com os personagens): `docs/estilo-documental.md`; exemplo em `episodes/exemplo-documental/`. O formato antigo (`"capitulo"`, visual dos Shorts em paisagem) continua funcionando.

| Etapa | Comando | Saída |
|---|---|---|
| Embalagem (antes do roteiro) | skill `camada-extra-longo-embalagem` | `episodes/<slug>/embalagem.md` |
| Roteiro + capítulos | skill `camada-extra-longo-roteiro` + `check_facts.py <slug>-cNN` | `roteiro.md`, `longo.json`, `descricao.md`, `comentario.txt`; por capítulo `narration.txt`, `broll_queries.json`, `fatos.json` |
| B-roll e narração | `fetch_broll.py <slug>-cNN --from-file` · `audio_pipeline.py <slug>-cNN` | por capítulo |
| Storyboards | skill `camada-extra-longo-diretor` | `episodes/<slug>-cNN/storyboard.json` |
| Retratos, trilha e som | `recorte_retrato.py <foto>` (`--auditar`) · `ouvir_trilha.py <mp3>` · `som_documental.py <slug>-cNN` (o render chama sozinho) | `<foto>_fg.webp`/`_bg.jpg` + `_qa.json` · `audio/ambiente.wav`, `audio/sfx_map.json` |
| Validação | `npx tsx scripts/validate_longo.ts <slug>` (um capítulo: `validate_documental.ts <slug>-cNN`) | 7–10 min, mistura de imagens, ritmo, camadas, regras por capítulo |
| Render | `npx tsx scripts/render_longo.ts <slug> [--only c03]` | `out/<slug>.mp4` (trilha/partes com ducking, -14 LUFS) + `episodes/<slug>/capitulos.txt` |
| QA pós-render | `python3 scripts/qa_autorrejeitar.py <slug>` (`qa_legibilidade.py`, `qa_cenas_iguais.py`, `qa_video.py`) | `episodes/<slug>/qa/autorrejeitar.json` |
| Capas 16:9 | `render_thumbnail.ts <slug> --format 16x9` | 3 variantes para o Testar e comparar |
| Publicação | `python3 scripts/publish_longo.py <slug> [--dry-run]` | descrição com capítulos, fontes e créditos; capa; comentário |

## Estrutura

```
src/theme/          tokens.ts (paleta, fontes, céus), safeZones.ts
src/schema/         storyboard.types.ts e documental.types.ts (Zod) + .schema.json (npm run schema)
src/components/     characters/ (StickBean 3D e 2D, PropWithFace), world/ (céu, câmera, cenários, placas, partículas),
                    broll/ (ArchivalBRollScene, LayerWipeTransition), overlay/ (legendas, selo, safe zones)
src/compositions/   CamadaExtraDocumental.tsx (Shorts e longos; componentes em src/components/documental/, biblioteca de motion em biblioteca.tsx), CamadaExtraShort.tsx (estilo antigo)
scripts/            audio_pipeline.py, ilhas_fala.py, ouvir_trilha.py, som_documental.py, recorte_retrato.py,
                    fetch_sfx.py, fetch_broll.py, acervo_add.py, openverse_register.py, validate_storyboard.ts,
                    validate_documental.ts, qa_contact_sheet.ts, qa_legibilidade.py, qa_cenas_iguais.py,
                    qa_video.py, qa_autorrejeitar.py, render.ts, render_longo.ts
assets/             brand/, sfx/ (20 SFX CC0), bgm/ (trilhas CC0), acervo/ (fotos/filmes do canal, ver acervo_add.py), CREDITS.md
episodes/<slug>/    roteiro, narração, legendas, B-roll e storyboard de cada vídeo
docs/               estilo-documental.md (visual do canal), style-guide-camada-extra.md (narrativa; visual antigo) + análise das referências;
                    motion-graphics.md (biblioteca de motion: quando usar) e motion-catalogo.md (parâmetros, gerado)
.claude/skills/     skills externas (threejs-*, rea-video, watch, shot-director) e próprias (camada-extra-*)
```

`public/assets` e `public/episodes` são links para `assets/` e `episodes/` (o Remotion serve arquivos de `public/`).

## Narração: custo zero agora, escala depois

`TTS_PROVIDER` no `.env.local`: `edge_tts` (padrão, grátis), `local_file` (sua gravação em `audio/narration_manual.mp3` + WhisperX), `kokoro` (offline, Apache-2.0), `elevenlabs` e `openai` (pagos, prontos para quando monetizar).

Vozes oficiais gratuitas (`edge_tts`): **Brian** (`brian` = `en-US-BrianMultilingualNeural`) e **Ava** (`ava` = `en-US-AvaMultilingualNeural`). Com `EDGE_TTS_VOICE=auto` (padrão), cada formato (`longo`, `short`, `quiz`) alterna 1 a 1 automaticamente via `scripts/vozes_estado.json`; todos os capítulos (`-cNN`) e Shorts derivados (`previa`/`vd-longo`) herdam a voz do vídeo longo. Use `--voz brian|ava`, `--longo <slug>` (quando o derivado não tiver o prefixo do longo) ou `--status-vozes` para conferir o próximo da fila.

## Episódio de teste

`episodes/smoke-test/` é um teste de 8s que exercita todos os componentes. É do estilo antigo: serve de teste de regressão, não de modelo.
