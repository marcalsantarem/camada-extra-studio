# Motion graphics 2D reutilizáveis

Peças em `src/components/documental/motion.tsx`. O movimento foi estudado em 15 referências do Pinterest; desenho, cores e fontes são do canal. Não copiar logotipos, marcas nem arte das referências.

Amostra em vídeo de todas:

```bash
npx remotion render src/index.ts MotionVitrine out/motion-vitrine.mp4 --scale 1.5
```

Todas recebem `t` = ms desde a entrada (`ms - s.startMs`) e são determinísticas. Quadro de trabalho 1280×720.

| Peça | Usar quando a fala diz | O que faz o movimento funcionar |
|---|---|---|
| `Relogio` | passagem de horas | ponteiros aceleram e freiam; a luz passeia e a sombra acompanha |
| `Calendario` | dias ou anos passando (`folhas` aceita qualquer texto) | primeira e última folha legíveis, miolo disparado; folha nova nasce na sombra |
| `CartaoData` | "na segunda, 15 de dezembro…" + o que aconteceu | palavras caem com desfoque, o cartão as recolhe e vira agenda |
| `Contador` | número grande, audiência, dinheiro | painel gira devagar em perspectiva; barra e números juntos |
| `GraficoPapel` | crescimento em % | a ponta fica parada e o mundo corre; linhas-fantasma em outras velocidades |
| `GraficoMercado` | bolsa, crise, inflação | três profundidades: grade, barras, cotações; só a linha brilha |
| `Seta` | apontar um detalhe na foto | a ponta segue a curva enquanto o traço nasce |
| `AnelConfirma` | processo concluído | o traço engrossa para dentro e o ✓ passa do tamanho e volta |
| `Chave` | algo ligado, desligado, proibido, liberado | o botão encolhe ao toque, desliza e solta |
| `Estouro` | salvar, marcar, descobrir | bolha → anel → ícone com salto → faíscas (`forma` troca o ícone) |
| `Carrossel` | comparar opções ou suspeitos | na troca os vizinhos se recolhem, depois abrem |
| `Celular` | mensagem, notícia, vídeo | qualquer conteúdo de 360×780 na tela |
| `Espera` | suspense, demora | 16 barras com cauda |

**Limites:** números dos gráficos `GraficoPapel` e `GraficoMercado` são cenário: a linha não representa dados. Para dado real, use valores e fonte verdadeiros. Marque a cena como `"reconstruction": true`.

**Ainda não ligadas ao storyboard:** hoje só se usam em código React. O `sceneType` correspondente não existe em `documental.types.ts`.
