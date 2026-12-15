## QA — guerra-dos-emus
Novo no projeto: personagem **emu** (`species: "emu"`, `src/components/characters/emuDraw.ts`), no mesmo estilo e com as mesmas expressões/ações do Stick-Bean.

### Rodada 1 — REPROVADO (enquadramento). Evidência: `contact_sheet_r1.jpg`
| timestamp | cena | problema | ajuste |
|---|---|---|---|
| 00.00–02.75 | declaracao | gancho parado: só o soldado no quadro até "guerra" | placa "1932" entra em 0,3s e vira "GUERRA!" em 2,78s; soldado aponta no whip de 1,65s |
| 03.25 | declaracao | placa "GUERRA!" cortada à direita | câmera centralizada (x 0) e mais afastada |
| 03.50–04.25 | contra-emus | corpo do emu cortado à esquerda | câmera x 0.3→0, z 4.4→5.0 |
| 05.25 / 06.75 / 11.25 | invasao, debandada | poeira parece pedra | poeira removida |
| 06.25 | invasao | placa "20.000" cortada à esquerda | placa x -1.9→-1.1; câmera menos deslocada |
| 11.75–12.47 | recuo | soldado e placa "RECUAR!" cortados | câmera acompanha os soldados (1.8→-0.6); placa em x -0.6 |
| 14.15–14.75 | placar | emu e placa cortados nas bordas | câmera afastada (z 10) |

### Rodada 2. Evidência: `contact_sheet_r2.jpg`
- Partículas de impacto em 3,2s pareciam laranjas → menos e menores.
- Dois emus sobrepostos no placar → só o emu campeão, maior. Evidência: `contact_sheet_final_placar.jpg`.

### Final — APROVADO
`out/guerra-dos-emus_final.mp4`: 1080x1920 · 15,02s · -13,7 LUFS · pico -1,5 dBFS · sem silêncios > 0,5s · validador 0 avisos.
Observação: a foto original tem só 480x360 px (melhor versão disponível no Commons); fica um pouco suave no cartão, compensado pelo grão.
