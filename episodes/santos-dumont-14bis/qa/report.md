## QA — santos-dumont-14bis — rodada 1
Veredito: REPROVADO (enquadramento). Evidências: `contact_sheet_r1.jpg`, `out/santos-dumont-14bis_r1.mp4`.
Áudio: -13,7 LUFS integrados (alvo -14 ±1) ✔ · nenhum silêncio > 0,5s ✔ · validador: 0 erros, 1 aviso (crédito da foto pendente).

| timestamp | cena | problema | ajuste exato |
|---|---|---|---|
| 11.45–13.15 | three_3d:punchline | close corta metade da cabeça na borda esquerda (câmera em x=0, personagem em x=-0.7) | camera[0..1]: position x 0 → -0.7, lookAt x 0 → -0.7 |
| 02.35 | three_3d:gancho-ceu | depois do whip, só aparece um pedaço do Santos no canto inferior e o avião sai do quadro | camera[2]: [-3.5,2.2,6.5]→[-0.8,1.3,9.6], lookAt [1,4.8,-8]→[1.5,3.8,-5], fov 52 |
| 00.20–01.65 | three_3d:gancho-ceu | 14-bis pequeno e claro demais contra as nuvens; rosto invisível | aviao: scale 1.4→2.1, rota z -10→-6, cor #D8C59A |
| 00.95–01.65 | three_3d:gancho-ceu | Santos cortado na borda esquerda | santos.position x -1.4 → -0.7 |
| 03.05–04.45 | three_3d:multidao | personagens das pontas cortados nas bordas | posições x ±1.35 → ±1.15; camera z 8→9.2 e 6.4→7.6 |
| 05.85–07.25 | hybrid_pip:foto-14bis | rótulos "14-BIS" e "220 METROS" escondidos atrás do personagem do canto | highlight 1 rect x 0.24→0.32; highlight 2 rect [0,0.72,1,0.1]→[0.32,0.72,0.62,0.1] |
| 08.16–09.35 | three_3d:sem-catapulta | placa "CATAPULTA?" cortada na borda direita; Santos cortado à esquerda | placa x 1.5→1.1, rotationY -0.2→-0.35; santos x -1.6→-1.2; camera x 0.4→0 |
| 10.05–10.75 | three_3d:sem-catapulta | decolagem escondida atrás da placa; poeira parece uma pedra; avião sai do quadro | avião decola para a esquerda: [0.2,0,-3.5]→[-4,6.5,-12]; camera[2] [1.8,1.0,8]→lookAt [-1.5,3.4,-6]; dust count 40→24, scale 1.4→0.8 |
| 13.55 | three_3d:punchline | partículas "sparkle" viram bolas marrons ao pôr do sol (material com luz) | (componente) ParticleBurst: sparkle/impact com material sem iluminação |
| 13.55–14.95 | three_3d:punchline | 14-bis do fundo quase invisível | rota [-10,6.5,-14]→[10,8,-12] vira [-7,5.2,-7]→[7,6.2,-7] |
| 04.90–07.95 | hybrid_pip:foto-14bis | foto histórica ainda é placeholder | baixar foto real (bloqueado por rede: thumb.wikimedia.org) — pendente |

## QA — rodada 2
Evidência: `contact_sheet_r2.jpg`. Todos os itens da rodada 1 resolvidos, exceto:

| timestamp | cena | problema | ajuste exato |
|---|---|---|---|
| 09.35 | three_3d:sem-catapulta | placa ainda encostava na borda direita; no push-in o Santos passou a cortar à esquerda | camera[0] [0.4,1.8,8]→[0,1.8,9.8]; camera[1] →[0,1.85,9.1], lookAt x 0, fov 50 |
| final | áudio | true peak +0,2 dBFS (risco de distorção) | limitador `alimiter` em -1,5 dBFS no pós (vídeo copiado, sem re-encode) |

## Final — APROVADO
Evidência: `contact_sheet_final_catapulta.jpg`, `out/santos-dumont-14bis_final.mp4`.
1080x1920 · h264 + aac · 15,02s · -13,8 LUFS · pico -1,3 dBFS · nenhum silêncio > 0,5s.

### Antes → depois (r1 → final)
- Enquadramento: 6 cenas com personagem/placa cortados → 0 (o único toque de borda é durante um movimento rápido de câmera).
- 14-bis: pequeno e invisível no céu → maior, com rosto legível, e decola para a esquerda sem ficar atrás da placa.
- Poeira "pedra" e brilhos marrons → partículas menores e brilhos sem iluminação (cor fiel ao pôr do sol).
- B-roll: rótulos "14-BIS" e "220 METROS" escondidos pelo PiP → visíveis.
- Áudio: -13,7 LUFS e pico +0,2 dBFS → -13,8 LUFS e pico -1,3 dBFS.

### Pendente
- Avião é geometria simples; trocar por um modelo .glb CC0 numa próxima rodada.

## B-roll real (rodada 3)
Placeholder trocado pela foto do 14-bis em voo em Bagatelle (23/10/1906), domínio público, acervo Museu Paulista da USP via Wikimedia Commons (`broll/voo14bis_1.jpg`, crédito em `broll/manifest.json` e `assets/CREDITS.md`). Evidência: `contact_sheet_final_broll.jpg`.
- Rótulos dos destaques agora alinham à direita do destaque (componente), para nunca ficarem atrás do PiP.
- Ken Burns reduzido (1.35 → 1.12) e centrado no avião.
- Validador: 0 avisos. Áudio final: -13,8 LUFS, pico -1,3 dBFS.
- Obs.: a foto é do voo de 23/10 (60 m); o de 220 m foi em 12/11/1906. O destaque "220 METROS" acompanha a narração, não a foto específica.
