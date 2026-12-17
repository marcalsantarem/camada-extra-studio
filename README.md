# camada-extra-studio

Pipeline de Shorts/TikToks do **Camada Extra** (@camadaextratv): personagens 2D em cenários 3D estilizados + B-roll histórico real, com Remotion, React Three Fiber, narração gratuita e QA automatizado.

## Instalação

```bash
npm install
pip install edge-tts requests
# Opcional (publicação agendada no YouTube):
pip install google-api-python-client google-auth-oauthlib tzdata
cp .env.example .env.local   # preencha FREESOUND_API_KEY, WIKIMEDIA_CONTACT…
```

Requisitos: Node 18+, Python 3.10+, FFmpeg. O render 3D usa WebGL via ANGLE/SwiftShader (funciona sem GPU).

## Fluxo de um episódio

| Passo | Comando / skill | Saída |
|---|---|---|
| 1. Roteiro | skill `camada-extra-roteiro` | `episodes/<slug>/roteiro.md`, `narration.txt`, `broll_queries.json` |
| 2. Narração | `python3 scripts/audio_pipeline.py <slug>` | `audio/narration.mp3` (-14 LUFS), `audio/captions.json` |
| 3. B-roll | `python3 scripts/fetch_broll.py <slug> --from-file` | `broll/*.jpg`, `broll/manifest.json`, `assets/CREDITS.md` |
| 4. Storyboard | skill `camada-extra-diretor` | `storyboard.json` |
| 5. Validação | `npm run validate -- episodes/<slug>/storyboard.json` | erros/avisos editoriais |
| 6. Prévia | `npm run qa:sheet -- <slug> [--safe]` | `out/qa/<slug>/contact_sheet.jpg` |
| 7. Render | `npx remotion render src/index.ts CamadaExtraShort out/<slug>.mp4 --props='{"storyboardPath":"episodes/<slug>/storyboard.json"}'` | MP4 1080x1920 30fps |
| 8. QA | skill `camada-extra-qa` | `episodes/<slug>/qa/report.md` |
| 9. Publicação | skill `camada-extra-publicar` / `python3 scripts/publish_youtube.py <slug>` | agendamento 7h/18h (Brasília) + `episodes/<slug>/publish.json` |

Estúdio interativo: `npm run studio`.

## Estrutura

```
src/theme/          tokens.ts (paleta, fontes, céus), safeZones.ts
src/schema/         storyboard.types.ts (Zod) + storyboard.schema.json (npm run schema)
src/components/     characters/ (StickBean 3D e 2D, PropWithFace), world/ (céu, câmera, cenários, placas, partículas),
                    broll/ (ArchivalBRollScene, LayerWipeTransition), overlay/ (legendas, selo, safe zones)
src/compositions/   CamadaExtraShort.tsx
scripts/            audio_pipeline.py, fetch_sfx.py, fetch_broll.py, validate_storyboard.ts, qa_contact_sheet.ts
assets/             brand/, sfx/ (20 SFX CC0), bgm/ (2 trilhas CC0), CREDITS.md
episodes/<slug>/    roteiro, narração, legendas, B-roll e storyboard de cada vídeo
docs/               style-guide-camada-extra.md + análise das referências
.claude/skills/     skills externas (threejs-*, rea-video, watch, shot-director) e próprias (camada-extra-*)
```

`public/assets` e `public/episodes` são links para `assets/` e `episodes/` (o Remotion serve arquivos de `public/`).

## Narração: custo zero agora, escala depois

`TTS_PROVIDER` no `.env.local`: `edge_tts` (padrão, grátis), `local_file` (sua gravação em `audio/narration_manual.mp3` + WhisperX), `kokoro` (offline, Apache-2.0), `elevenlabs` e `openai` (pagos, prontos para quando monetizar).

## Episódio de teste

`episodes/smoke-test/` é um teste de 8s que exercita todos os componentes. Serve de exemplo de storyboard e de teste de regressão.

ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIN6kbQWuO4YhRY74o5FM+pX2lr4dJL9RRtZEpLLcptK4 hatch