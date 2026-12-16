# Kit de formas (3D) e line_draw (2D)

Para objetos que não existem prontos (monumentos, máquinas, veículos, órgãos), o storyboard monta a forma com peças paramétricas, sempre no estilo toon do canal. Nada disso muda os props que já existem (`block`, `face_prop`, `sign`).

## Prop `landmark`: biblioteca pronta
```json
{"type": "landmark", "id": "torre", "kind": "torre_eiffel", "position": [0, 0, -3], "scale": 0.8, "rotationY": -0.35,
 "addParts": [{"kind": "cylinder", "radiusTop": 0.02, "radiusBottom": 0.035, "height": 0.9, "offset": [0, 6.6, 0], "color": "#D1D5DB"}]}
```
| kind | altura (scale 1) | observação |
|---|---|---|
| `torre_eiffel` | 6,3 m | treliça com pernas côncavas, arcos, 2 plataformas |
| `piramide` | 2,9 m | seção quadrada, ponta clara |
| `cristo_redentor` | 4,1 m | braços abertos (2,7 m) |
| `big_ben` | 5,4 m | relógios nos 4 lados |
| `farol` | 4,3 m | listras vermelhas, lanterna amarela |
| `foguete` | 3,6 m | 3 aletas, janela |
| `navio_vapor` | 2,4 m | 4,7 m de comprimento, 2 chaminés |
| `ponte_suspensa` | 3,2 m | 8 m de comprimento |
| `predio` | 4,0 m | janelas acesas |
| `moinho` | 3,9 m | 4 pás |

Distância de câmera para enquadrar inteiro em 9:16 (fov 45): ≈ 2,1 × altura × scale.

## Prop `shape`: montado à mão
```json
{"type": "shape", "id": "radio", "position": [0, 0, 0], "color": "#8A5A30", "popInAtMs": 1200, "parts": [
  {"kind": "box", "size": [1.4, 0.9, 0.6], "offset": [0, 0.45, 0]},
  {"kind": "array", "count": 3, "step": [0.18, 0, 0], "offset": [0.2, 0.3, 0.32], "of": {"kind": "sphere", "radius": 0.06, "color": "#1F2937"}}
]}
```
Peças (todas aceitam `offset`, `rotation` em radianos e `color`):
- `box {size}` · `cylinder {radiusTop, radiusBottom, height, sides}` (radiusTop 0 = cone) · `sphere {radius, scaleY}`
- `lathe {profile: [[raio, altura]...], sides}`: perfil girado (vasos, torres, foguetes, cúpulas). `sides: 4` = seção quadrada.
- `extrude {outline: [[x, y]...], holes, depth, bevel}`: silhueta 2D com espessura (cascos, aletas, arcos, placas, mapas).
- `lattice {bottom: [l, p], top: [l, p], height, levels, bar, curve, braces}`: treliça (torres, guindastes, pontes, antenas). `curve` > 0 deixa as pernas côncavas.
- `tube {points: [[x, y, z]...], radius, closed}`: curva suave (cabos, canos, trilhos, intestino).
- `array {of: peça, count, step | radial}`: repete em linha ou em círculo (janelas, colunas, aletas, pás).

Animação do objeto inteiro: `popInAtMs`, `moveTo/moveFromMs/moveToMs`, `spin` (voltas/s), `scale`, `rotationY`.

## Gráfico `line_draw` (2D)
Desenha paths SVG traço a traço, com preenchimento opcional e rótulos. Serve para diagramas, mapas, silhuetas e esquemas.
```json
{"kind": "line_draw", "startMs": 1000, "endMs": 3500, "y": 0.24, "title": "COMO FUNCIONA", "viewBox": [100, 60], "width": 0.62,
 "paths": [{"d": "M10 55 Q30 50 40 30 L50 5 L60 30 Q70 50 90 55", "color": "accent", "atMs": 1100, "drawMs": 600}],
 "labels": [{"text": "1889", "x": 82, "y": 14, "color": "primary", "atMs": 1600}]}
```

## Fluxo para uma forma nova
1. Tente um `landmark` da tabela. Se não houver, monte um `shape` com as peças acima. Pense em silhueta: o que reconhece o objeto de longe?
2. Prévia: coloque a forma em `episodes/shape-kit-demo/build_storyboard.py` e rode
   `REMOTION_BROWSER_EXECUTABLE=/opt/pw-browsers/chromium_headless_shell npx tsx scripts/qa_contact_sheet.ts shape-kit-demo --at ...`.
3. Ajuste até ficar reconhecível. Se for útil em outros episódios, mova para `src/components/world/landmarks.ts` e adicione o nome em `LANDMARKS` (schema).
