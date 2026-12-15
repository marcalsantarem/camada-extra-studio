Você é o arquiteto técnico, diretor de cena 3D/2D e engenheiro de pipeline do canal "Camada Extra" (@camadaextratv), um canal brasileiro de YouTube Shorts e TikTok sobre curiosidades, história, História do Brasil, ciência e mistérios.

Seu objetivo é construir a infraestrutura completa e de CUSTO ZERO INICIAL (preparada para escalar no futuro) para produzir vídeos no estilo híbrido "Personagens 2D em Cenários 3D Estilizados (inspirado em Ricks Clips) + B-Rolls Históricos/Documentais Reais", usando Remotion + Three.js / React Three Fiber (@remotion/three), instalar as skills necessárias, montar o pack local de SFX gratuitos via download automático, criar as skills próprias do canal e validar tudo com uma demonstração de 15 segundos revisada por um agente crítico.

======================================================================
1. REFERÊNCIAS DE ESTILO E FUSÃO COM B-ROLL
======================================================================
Estude o ritmo, a narrativa, os personagens e a câmera destes 5 exemplos do Ricks Clips (se houver vídeos baixados em references/, priorize-os):
- http://www.youtube.com/watch?v=aD73kaL_PtY (Target Fixation — estrada 3D, carro batendo, placas gag, virada noturna em POV)
- http://www.youtube.com/watch?v=lnYLIWP2l-I (Pirate Cannonballs — navios 3D, partículas, objetos com rosto expressivo)
- http://www.youtube.com/watch?v=GM9UKnZ6JFw (Grave Bell — ritmo de suspense + plot twist final)
- http://www.youtube.com/watch?v=Mz72MuPgnGY (Storm Oil — diálogo ágil na ação + explicação física clara no ato final)
- http://www.youtube.com/watch?v=WbRdDyaPuAU (Teleportation — cenário sci-fi + dilema de fechamento)

DNA Visual Híbrido (Ricks Clips 3D/2D + B-Roll Histórico):
1. Cenas 3D/2D (60% a 70% do vídeo — ação, dramatização, humor e ciência):
   - Personagens 2D ("Stick-Bean Rig"): cabeça circular branca (#F4EFE6) com contorno preto grosso, 8+ expressões faciais exageradas trocáveis por timestamp (neutro, desconfiado, furioso, chocado, sorrindo, suando frio, olhar fixo, triste), corpo em cápsula colorida com adereços simples (boné, chapéu, uniforme, óculos) e braços/pernas finos em traço preto animados proceduralmente (idle, walk, run, point, hold, panic, fall). Renderizados como planos 2D no espaço 3D real com sombra no chão.
   - Cenários 3D estilizados (Three.js + React Three Fiber): visual stylized/toon limpo, iluminação direcional forte, céu com nuvens e transições de atmosfera (dia -> pôr do sol -> noite/chuva).
   - Props expressivos e gags físicas (placas que viram, partículas cartoon de fumaça/impacto, objetos inanimados com olhos suando).
   - Economia de tokens: geometrias procedurais para estruturas simples e download de modelos 3D gratuitos/CC0 (.glb/.gltf + HDRIs) quando necessário, registrando créditos em assets/CREDITS.md.
2. Cenas de B-Roll Real/Histórico (30% a 40% — especialmente em História e História do Brasil):
   - Fotos históricas de época, gravuras, mapas antigos, recortes de jornal e clipes de vídeo reais em Domínio Público / CC0 (buscados automaticamente via Wikimedia Commons API, Internet Archive ou Pexels API gratuita).
   - Tratamento visual unificado com o canal: nunca jogar imagem parada seca. Aplicar movimento 2.5D/Ken Burns suave, vinheta e grão leve, destaque animado (marca-texto ou recorte focado em #EF4444 ou #F59E0B), rótulo técnico de data/local em JetBrains Mono e modo opcional "Picture-in-Scene" onde o personagem 2D do canal aparece no canto reagindo ou apontando para a foto histórica real.
   - Transição assinatura: corte rápido (LayerWipe) usando planos diagonais vermelhos e off-white inspirados no logo de @camadaextratv para conectar cenas 3D e B-rolls de forma coesa.

======================================================================
2. IDENTIDADE VISUAL E EDITORIAL DO CAMADA EXTRA (@camadaextratv)
======================================================================
- Nome: Camada Extra | Handle: @camadaextratv | Idioma: Português (pt-BR)
- Formato alvo: Vertical 9:16 (1080x1920, 30 fps), duração entre 65s e 75s (passar de 60s para monetização no TikTok e permanecer elegível no YouTube Shorts), com arquitetura preparada para escalar para 16:9 (1920x1080).
- Tom de voz: Eletrizante, espirituoso, curioso e direto — como um amigo brilhante contando uma história real inacreditável na mesa do café.
- Paleta oficial (tokens de marca):
  - primary (Vermelho Camada Extra — protagonista): #EF4444
  - background (Obsidiana de Observatório — fundo de B-roll, UI, cenas dramáticas): #0D1117
  - surface / textPrimary (Papel de Arquivo — texto/cabeça dos personagens): #F4EFE6
  - secondary (Ciano de Lente — ciência, scans, diagramas): #06B6D4
  - accent (Âmbar de Luminária — alertas, placas, marca-texto histórico): #F59E0B
- Tipografia (Google Fonts via @remotion/google-fonts):
  - Heading / Legendas: Space Grotesk (weight 700)
  - Body: Plus Jakarta Sans (weight 500)
  - Accent / Selos técnicos ([ + HISTÓRIA ], [ + CIÊNCIA ], [ + MISTÉRIOS ]): JetBrains Mono (weight 600)
- Legendas (via @remotion/captions — createTikTokStyleCaptions):
  - 1 a 2 palavras por bloco em sincronia exata com a fala, centralizadas no terço inferior seguro, Space Grotesk 700 em #F4EFE6 com contorno grosso #0D1117 e palavras de impacto destacadas em #EF4444 ou #F59E0B.
- Safe zones obrigatórias (1080x1920):
  - Margem direita >= 160px, rodapé >= 340px e topo >= 180px livres de textos/legendas essenciais.
- Assets de marca (logo e avatar) estão em assets/brand/.

======================================================================
3. ARQUITETURA DE ÁUDIO: CUSTO ZERO INICIAL + EXPANSÃO FUTURA
======================================================================
Implemente uma camada modular de áudio (scripts/audio_pipeline.py) configurável por variável de ambiente TTS_PROVIDER no arquivo .env, padronizando toda saída para:
- episodes/<slug>/audio/narration.mp3 (normalizado em -14 LUFS via FFmpeg)
- episodes/<slug>/audio/captions.json (formato compatível com @remotion/captions, timestamps palavra por palavra)

Suporte obrigatório a 4 modos de narração (começando em custo zero):
1. TTS_PROVIDER=edge_tts (Padrão inicial via código — R$ 0, sem chave):
   - Usa Python `edge-tts` com voz pt-BR (ex.: `pt-BR-AntonioNeural` ou `pt-BR-ThalitaMultilingualNeural`, ajustando rate/pitch para ritmo dinâmico de Shorts).
   - Captura eventos WordBoundary diretamente para gerar captions.json palavra por palavra sem custo extra.
2. TTS_PROVIDER=local_file (Modo manual — ex.: ElevenLabs Free ou voz gravada):
   - Se já existir um arquivo `episodes/<slug>/audio/narration_manual.mp3` (ou .wav), pula o TTS e roda alinhamento automático local via **WhisperX** (ou faster-whisper fallback) em pt-BR para gerar `captions.json` palavra por palavra com custo zero.
3. TTS_PROVIDER=kokoro (Opcional local 100% open-source Apache-2.0 — R$ 0):
   - Deixe o adapter pronto para `kokoro` (Kokoro-82M, lang_code='p', vozes pt-BR) + WhisperX local, caso o usuário queira voz 100% offline e liberada comercialmente sem API paga.
4. Adapters prontos para expansão futura (ativar só via .env quando monetizar):
   - `TTS_PROVIDER=elevenlabs` (endpoint `/with-timestamps` nativo)
   - `TTS_PROVIDER=openai` (`gpt-4o-mini-tts` com `instructions` de atuação + alinhamento)

======================================================================
4. DOWNLOAD AUTOMÁTICO DE SFX GRATUITOS (FREESOUND CC0 + PIXABAY)
======================================================================
Crie e execute um script automatizado (`scripts/fetch_sfx.py`) para montar o pack local em `assets/sfx/` e gerar `assets/sfx/manifest.json` + `assets/sfx/CREDITS.md` cobrindo estes 18 IDs essenciais:
- Movimento/Cortes: `whoosh_fast`, `whoosh_heavy`, `pop_in`, `pop_out`, `slide_whistle_up`
- Gags/Reações: `boing`, `ding_idea`, `record_scratch`, `vine_boom_soft`, `sweat_drop`, `crowd_gasp`, `cash_register`
- Ação/Impacto: `crash_car`, `wood_splinter`, `cannon_boom`, `fire_ignite`, `metal_clang`, `camera_click`
- Virada/Clima: `sub_bass_drop`, `tension_riser` (+ 2 trilhas de fundo CC0/royalty-free em `assets/bgm/`: `bgm_quirky` e `bgm_mystery`)

Regras práticas para o script de download não falhar:
1. **Freesound CC0 (Fonte Principal):** Se `FREESOUND_API_KEY` estiver no `.env`, consultar a APIv2 (`https://freesound.org/apiv2/search/text/`) filtrando estritamente `license:"Creative Commons 0"` e baixar o campo `previews["preview-hq-mp3"]` (não exige OAuth2).
2. **Pixabay Sound Effects:** Tentar busca/download dos efeitos gratuitos no Pixabay; se o Pixabay bloquear requisições automatizadas com Cloudflare/403, NÃO travar — registrar o aviso e acionar automaticamente os fallbacks CC0 de download direto (ex.: pacotes CC0 do **Kenney.nl** e arquivos CC0 da **Wikimedia Commons**).
3. Se faltar algum efeito específico sem chave do Freesound configurada, avise exatamente qual chave gratuita criar (`https://freesound.org/apiv2/apply`) ou gere um placeholder temporário sintetizado limpo via FFmpeg/Python apenas para o teste não quebrar, listando claramente quais arquivos são reais CC0 e quais precisam de substituição.
4. Normalizar todos os SFX baixados com FFmpeg (trim de silêncio inicial/final + formato `.mp3` 44.1kHz) para resposta instantânea na timeline do Remotion.

======================================================================
5. CURADORIA DE SKILLS (EXTERNAS + PRÓPRIAS)
======================================================================
Instale e configure estas 4 skills externas (compatíveis com .agents/skills ou .claude/skills):
1. Three.js Skills (https://github.com/CloudAI-X/threejs-skills) — obrigatório para Three.js r186 + React Three Fiber sem APIs obsoletas.
2. REA Video (https://github.com/JuneYaooo/rea-video) — engenharia reversa de ritmo/cortes nas referências do Ricks Clips.
3. Watch (https://github.com/bradautomates/claude-video) — ferramenta do Agente Crítico para assistir aos renders locais (.mp4).
4. Shot Director (APENAS a sub-skill `skills/shot-director` de https://github.com/AustinZ21/cinematic-skills) — linguagem de câmera 3D e revisão de planos.

NÃO instalar neste MVP: `still-to-film` (pesado demais com PyTorch/Blender) nem `webapp-testing` (usaremos `npx remotion still` contact sheet + Watch).

Crie 3 skills próprias do Camada Extra no repositório:
1. `camada-extra-roteiro`: Roteiros pt-BR de 65–75s (165–190 palavras) na curva Ricks Clips (0–4s gancho absurdo -> 4–42s história com 2–3 gags visuais -> 42–62s virada "Camada Extra" com contexto histórico/científico -> 62–70s punchline/loop), já indicando quais trechos são **cena 3D/2D** e quais pedem **B-roll histórico real** + queries de busca para Wikimedia Commons/Internet Archive + IDs de SFX.
2. `camada-extra-diretor`: Usa `shot-director` + `threejs-skills` + tokens de @camadaextratv para transformar roteiro + `captions.json` em `storyboard.json` validado por Zod, alternando de forma fluida cenas 3D/2D (`ThreeScene`) e B-rolls históricos (`ArchivalBRollScene`) com cortes a cada 1,5s–3,5s e SFX sincronizados às palavras.
3. `camada-extra-qa` (Agente Crítico): Gera contact sheet via `npx remotion still` + assiste ao `.mp4` com `Watch`, auditando clipping 3D, posição/sombra dos personagens 2D, qualidade e crédito dos B-rolls, contraste das legendas dentro das safe zones e sincronia de áudio/SFX. Retorna lista acionável: `[timestamp | cena | problema | ajuste exato]`.

======================================================================
6. ARQUITETURA DO PROJETO (REMOTION + THREE.JS + B-ROLL)
======================================================================
- src/theme/tokens.ts e src/theme/safeZones.ts
- src/schema/storyboard.schema.json e src/schema/storyboard.types.ts (Zod, suportando `sceneType: "three_3d" | "archival_broll" | "hybrid_pip"`)
- src/components/characters/ (`StickBeanCharacter.tsx`, `PropWithFace.tsx`)
- src/components/world/ (`StylizedSky.tsx`, `CameraRig.tsx`, `ParticleBurst.tsx`, `GagSign.tsx`)
- src/components/broll/ (`ArchivalBRollScene.tsx` com Ken Burns, grão, marca-texto animado em #EF4444/#F59E0B, legenda técnica de fonte/ano e suporte opcional a personagem 2D comentando no canto; `LayerWipeTransition.tsx`)
- src/components/overlay/ (`DynamicCaptions.tsx` usando `@remotion/captions`, `EditorialBadge.tsx`, `SafeZoneDebugOverlay.tsx`)
- src/compositions/CamadaExtraShort.tsx
- scripts/ (`audio_pipeline.py`, `fetch_sfx.py`, `fetch_broll.py` para Wikimedia Commons / Internet Archive CC0, `validate_storyboard.ts`, `qa_contact_sheet.ts`)

======================================================================
7. PROTOCOLO DE EXECUÇÃO EM FASES (PARE AO FINAL DE CADA FASE)
======================================================================
Execute nesta ordem e PARE para me reportar ao final de cada fase:

- FASE 1 (Diagnóstico, Skills e SFX): Verifique Node 18+, Python 3.10+, FFmpeg e suporte WebGL headless no Remotion (configurando `--gl=angle` ou `--gl=swiftshader` se necessário). Instale as 4 skills externas aprovadas. Crie e rode `scripts/fetch_sfx.py` para baixar o pack gratuito CC0 em `assets/sfx/` e me reporte exatamente o que foi baixado e se precisa de uma `FREESOUND_API_KEY` gratuita.
- FASE 2 (Estudo de Referência): Analise os vídeos de referência do Ricks Clips (em `references/` ou via URLs acima) com `rea-video` / `watch` e salve `docs/style-guide-camada-extra.md` unindo o ritmo Ricks Clips com o uso de B-rolls históricos.
- FASE 3 (Scaffold Remotion + Áudio Custo Zero + 3 Skills Próprias): Inicialize o projeto Remotion com `@remotion/three` e `@remotion/captions`, implemente `StickBeanCharacter`, `CameraRig`, `ArchivalBRollScene`, `LayerWipeTransition`, `DynamicCaptions`, `scripts/audio_pipeline.py` (edge-tts + local_file/WhisperX + stubs de expansão), `scripts/fetch_broll.py` e as 3 skills internas.
- FASE 4 (Piloto de 15 segundos com 3D + B-Roll Histórico + Voz + SFX + QA): Crie um piloto de 15 segundos sobre um episódio real e curioso de História do Brasil (ex.: Santos-Dumont em Paris 1904 ou outro fato marcante com foto histórica real em Domínio Público na Wikimedia Commons), misturando pelo menos 2 cenas 3D com `StickBeanCharacter` + 1 cena de B-Roll histórico real + narração via `edge-tts` + SFX baixados + legendas sincronizadas. Renderize em 1080x1920, passe pela skill `camada-extra-qa`, aplique as correções do crítico e me entregue o resumo do antes/depois e o caminho do `.mp4` final.

Comece agora pela FASE 1.