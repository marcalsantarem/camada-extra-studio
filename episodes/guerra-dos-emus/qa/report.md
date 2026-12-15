## QA — guerra-dos-emus (v2, estrutura `transmissao`)
A v1 repetia a montagem do piloto do Santos-Dumont (3D → foto com PiP → placa que vira → pôr do sol com placa e brilhos). Foi refeita do zero com outra estrutura; o validador agora detecta montagens parecidas demais.

| | Santos-Dumont (`classica`) | Emus v2 (`transmissao`) |
|---|---|---|
| Abertura | 3D, avião no céu | foto real em tela cheia |
| Foto real | no meio, com personagem no canto | no início e no fim, sem personagem |
| Gag principal | placa que vira | placar ao vivo com rounds |
| Câmeras | médias/close, whips | estrada em perspectiva, contra-plongée, drone |
| Atmosfera | dia → pôr do sol | dia → tempestade |
| Final | placa + brilhos ao pôr do sol | corte seco para foto + FIM DE JOGO · W.O. |

### Rodada 1 — `contact_sheet_r1.jpg`
| timestamp | cena | problema | ajuste |
|---|---|---|---|
| 04.20 | marcha | quadro vazio (só estrada); 2º soldado escondido | soldados marcham pela estrada em direção à câmera; whip para contra-plongée |
| 11.30–11.90 | round-2 | fumaça cobre a tela e parece pedra | (componente) fumaça/poeira em puffs menores, transparentes e que desbotam; câmera menos próxima |
| 02.40 | nao-e-treino | etiqueta "NOV. 1932" colide com a legenda | spotlight menor |
| 12.40 | resultado | rótulo quebra em 2 linhas | "[ ACAMPAMENTO · 1932 ]" |
| todo | placar | textos pequenos | 28 → 34 px |

### Final — APROVADO. Evidência: `contact_sheet_final_fumaca.jpg`
`out/guerra-dos-emus_final.mp4`: 1080x1920 · 15,40s · -13,9 LUFS · pico -1,4 dBFS · sem silêncios > 0,5s · validador 0 avisos (inclui a checagem de variedade).
