# Motion graphics 2D reutilizáveis

Peças em `src/components/documental/motion.tsx` e `motion2.tsx`. O movimento foi estudado em 40 referências do Pinterest (parte da segunda leva só como imagem parada); desenho, cores e fontes são do canal. Não copiar logotipos, marcas nem arte das referências.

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

Segunda leva (`motion2.tsx`):

| Peça | Usar quando a fala diz | O que faz o movimento funcionar |
|---|---|---|
| `GloboDigital` | tecnologia, internet, mundo inteiro | Terra de pontos; `orbitas`, `rede`, `rotas` e `marcas` ligam camadas |
| `Radar` | busca, vigilância, ameaça por perto | o alvo só acende quando o feixe passa |
| `Batimento` | coração, vida, algo morrendo (`forca` → 0) | a ponta chega à direita e o traço passa a correr |
| `Olho` | ver, piscar, vigiar | pisca nos instantes de `pisca` |
| `Contagem` | 3, 2, 1 | número cai desfocado, círculo varre, fio de luz corta |
| `Rolagem` | placar que troca de valor | corpo amassa enquanto o número rola |
| `CartoesNumero` | "três motivos", "três semanas" | cartões viram um por vez, em leque |
| `AnelBrilho` | porcentagem | a aura colorida cresce com o arco |
| `BordaViva` | destacar uma frase | ponto de luz corre pela moldura |
| `Cometa` | luz, energia, viagem | qualquer trajetória `onde(t)`; o rastro sai dela |
| `CaboDeLuz` | internet, fibra, "por dentro" | camadas recuam e a luz aparece correndo |
| `Velocidade` | rapidez | riscos passam para trás, o objeto quase não sai do lugar |
| `Planetas` | espaço, Sol, órbita | a câmera passa pelos planetas (cenário, sem escala) |
| `Etapas` | "funciona assim: primeiro…" | a linha chega antes do cartão |
| `Equacoes` | "faça a conta" | fórmulas vêm ao encontro da câmera, a conta fica nítida |
| `ListaRiscada` | descartar hipóteses | risco, depois ×; a que sobra ganha ✓ |
| `Baloes` | conversa | estufa a partir do rabicho |
| `BotaoEnvio` | enviar, baixar, concluir | botão → bolinha → barra com % → ✓ |
| `Pilula` | nome, assunto, selo | cai como ícone e abre inclinada |
| `Faixa` | nome de lugar ou pessoa | bolhas comem a ponta |
| `Espectro` | voz, som, telégrafo (`morse`) | duas ondas multiplicadas |
| `Ondas` | abertura e fechamento | círculos saindo do centro |
| `TextoFalado` | texto principal da tela | cada palavra entra no instante da fala, lida de `captions.json` |

Exemplos completos: `MotionMinuto` (retrato, 60 s) e `MotionCabo` (paisagem, 120 s), em `src/compositions/MotionVideos.tsx`. A voz é gerada antes com `scripts/audio_pipeline.py` (comando no topo do arquivo).

**Limites:** números dos gráficos `GraficoPapel` e `GraficoMercado` são cenário: a linha não representa dados. Para dado real, use valores e fonte verdadeiros. Marque a cena como `"reconstruction": true`.

**Ainda não ligadas ao storyboard:** hoje só se usam em código React. O `sceneType` correspondente não existe em `documental.types.ts`.
