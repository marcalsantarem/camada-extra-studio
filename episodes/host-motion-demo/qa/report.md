## QA — host-motion-demo — rodada 1
Veredito: APROVADO COM AJUSTES

Evidências: `contact_sheet_r1.jpg` (10 quadros) + folha `--safe` (5 quadros).

| timestamp | cena | problema | ajuste exato |
|---|---|---|---|
| 00:03.20 | three_3d:abertura_padrao | título `"AS CAMADAS"` do `layer_stack` encostando no selo `[ + HISTÓRIA ]` | `graphics[0].y`: `0.22` → `0.27` |
| 00:13.10 | archival_broll:broll_14bis_host | `flow_nodes` (`y: 0.57`) sobrepondo a metade inferior do `hostOverlay` | mover `flow_nodes` para `16350–18350ms` em `y: 0.23` (cena `virada_detetive`), deixando o B-roll + `hostOverlay` limpos |
| 00:05.36 | three_3d:bagatelle_aviador | aviso do validador: palavra `"1906"` em `emphasis` não existe literal na narração (`"mil novecentos e seis"`) | `emphasis[2].word`: `"1906"` → `"novecentos"` |

---

## QA — host-motion-demo — rodada 2
Veredito: APROVADO

Evidências: `contact_sheet_r2.jpg` (4 quadros pós-ajuste).

- **Sprites do Explicador (`padrao`, `aviador`, `detetive`):** recortes limpos sem halo escuro, sem linhas de grade e com contorno preto `#0D1117` íntegro; pés assentados no chão com sombra de contato; separação clara em relação ao figurante NPC (`stickbean` genérico em `bagatelle_aviador`).
- **B-roll + `hostOverlay` + novos destaques (`circle`, `lens`):** `lens` amplia e destaca o 14-bis enquanto desfoca o entorno; `hostOverlay` posicionado no canto inferior esquerdo seguro sem colidir com legendas ou gráficos.
- **Novos Motion Graphics (`layer_stack`, `before_after`, `chart_morph`, `pattern_grid`, `flow_nodes`):** todos legíveis, dentro das safe zones e sem sobreposição com selos ou legendas.
- **Assinatura de Marca:** `avatar-perfil-1x1.jpg` discreto no canto superior direito seguro e `logo-principal.jpg` no encerramento (`19.00s`) limpos.
- **Áudio:** narração via `edge-tts` em `-14.3 LUFS` (alvo `-14 ±1 LUFS`), `validate_storyboard.ts --pilot` com 0 erros.
