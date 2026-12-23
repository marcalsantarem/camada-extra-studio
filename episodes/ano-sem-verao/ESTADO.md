# Estado: PAUSADO em 23/12/2026

O dono do canal parou a renderização para fazer antes uma atualização grande.
**Não renderizar nem publicar sem autorização dele.**

## Guardado aqui
- Roteiro aprovado (`roteiro.md`), narrações (`../ano-sem-verao-*/audio/narration.mp3`) e legendas
- Imagens tratadas (`imagens/`) com créditos (`creditos.json`); recortes feitos por `ferramentas/recortes.py` (registro; usa originais que não foram guardados)
- Montagem: `build_storyboards.py`, `build_shorts.py`, `build_capas.py` (copiam as imagens para cada `broll/`)
- Notas dos revisores: `versoes/revisor-mudo.md`

Imagens e narrações estão no git por exceção à regra do `.gitignore`: o Wikimedia recusava downloads.

## Ao retomar
1. Rodar os três `build_*.py`, `scripts/som_documental.py <slug>` por parte e os validadores.
2. Renderizar tudo de novo (`scripts/render_longo.ts ano-sem-verao` e os 2 Shorts), depois QA e confirmação para publicar.

Pendências: duração ~11:40 (meta 7–10 min); maquetes em 49% (meta 20–40%); caps. 1, 5 e prévia com nota 7;
votivo de 1819, Dom João VI e Humphreys viraram maquete por falta da imagem do Wikimedia.
