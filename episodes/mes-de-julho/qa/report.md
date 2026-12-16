## QA — mes-de-julho — rodada 1
Veredito: APROVADO COM AJUSTES

Evidências: `contact_sheet_r1.jpg` (8 quadros) + folha `--safe` (4 quadros).

| timestamp | cena | problema | ajuste exato |
|---|---|---|---|
| 00:14.10–00:15.60 | three_3d:assassinato_44ac | cenário `city_street` exibe carros modernos ao fundo em cena de 44 a.C. (anacronismo) | trocar `setting: "city_street"` por `setting: "field"`, `dressing: false` e templo romano `shape` sob céu `storm` |

---

## QA — mes-de-julho — rodada 2 (MP4 final)
Veredito: APROVADO

Evidências: `final_frames.jpg` (extraído de `out/mes-de-julho.mp4`), `ebur128` e `ffprobe`.

- **Explicador Oficial (`padrao` na abertura, `soldado_romano` em Roma e nos B-rolls):** recortes limpos sem halo, sombra de contato no chão, coerência total com o tema romano.
- **B-rolls reais (`Fasti Antiates Maiores` CC0 + busto de Júlio César em domínio público):** destaque `lens` exatamente sobre `K·QVI·N` (`QVI = QUINTÍLIS`) e `circle` no busto, com `hostOverlay` no canto seguro sem colisão.
- **Motion Graphics (`before_after`, `flow_nodes`, `year_counter`, `layer_stack`, carimbo `ASSASSINADO`):** todos legíveis e fora das safe zones.
- **Áudio & Export:** `out/mes-de-julho.mp4` (`12 MB`, `22.2s`), `-13.9 LUFS` (alvo `-14 ±1 LUFS`), `h264`, `1080×1920`, `yuv420p`, `color_range=tv`, `+faststart`, `aac`.
