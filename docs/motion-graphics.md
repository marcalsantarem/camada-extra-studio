# Motion graphics 2D reutilizáveis

## No storyboard

A biblioteca faz parte do formato documental (Short e vídeo longo). Este arquivo diz **quando** usar cada peça; os **parâmetros** de todas estão em `motion-catalogo.md` (gerado do código por `npm run schema`). Exemplo completo: `episodes/exemplo-motion/build.py`.

| Recurso | No JSON | No kit (`scripts/doc_kit.py`) |
|---|---|---|
| Cena inteira de motion | `sceneType: "motion"`, `background`, `layers[]` | `c.motion("id", fim, P("Relogio", de=540, ate=600, durMs=1200), fundo="escuro")` |
| Peça por cima de foto, globo ou maquete | `overlays[]` | `c.sobre(inicio, fim, P("Rabisco", x=.5, y=.4, largura=300, altura=200))` |
| Passagem entre cenas | `enter: { type }` na cena que entra | `entra="chicote"` em `c.foto`, `c.globo`, `c.maq` ou `c.motion` |
| Texto falado grande no alto | `captionStyle: "falado"` | `Short(..., legenda="falado")` |
| Efeito gravado (`assets/sfx`) | `sfx[]` | `c.efeito("ding_idea", ms, .25)` |

**Tempos.** Dentro de `props`, tudo conta da **entrada da peça**, não do início do vídeo. No kit, `c.r("palavra")` dá o tempo da palavra contado do começo da cena. Peça que entra depois (`ini=`, `fromMs`): desconte esse valor.

**Conteúdo dentro de uma peça** (tela do `Celular`, foto do `Jornal`, lados da `Balanca`):

| Objeto | Kit |
|---|---|
| `{"$":"foto","src","credit","x","y","zoom"}` | `c.figura("nome_no_inventario")` |
| `{"$":"boneco","variant","pose","altura","flip"}` | `boneco("detetive", "apontando", 500)` |
| `{"$":"texto","texto","corpo","cor"}` | `txt("SORTE", 32)` |
| `{"$":"cor","cor"}` | `fundo("#12303A")` |
| `{"$":"camadas","itens":[peças]}` | `grupo(P(...), P(...))` |
| `{"$":"caminho","chaves":[{"atMs","valor"}]}` onde o catálogo pede **caminho** (`onde`, `cortes`, `vivos`) | `caminho((0, [300, 300]), (1500, [900, 400]))` |
| `{"$":"valor","chaves":[...]}` para um número comum que muda no tempo (`Falha.forca`) | `valor((0, 0), (500, .9))` |

**Passagens:** `chicote`, `zoom`, `giro`, `falha`, `tinta`, `blocos` e `cobre:` + `liquido`, `faixas`, `diagonal`, `quadrados`, `circulos`, `iris`, `leque`, `queima`. O meio cai no começo da cena. Com globo ou maquete, só `chicote` ou `cobre:*` (as outras pesam no render).

**Regras**
- `Jornal`, `Trecho`, `Dossie`, `Visor`, `GraficoPapel` e `GraficoMercado` parecem registro verdadeiro: `reconstruction: true` é obrigatório.
- Foto dentro de peça leva crédito, como qualquer foto. Personagem continua fora de foto real que serve de prova.
- `docs/motion-catalogo.md`, `motion.catalogo.json` e os schemas nunca são editados à mão.
- **Peça nova:** escreva em `motionN.tsx` com um comentário `/** */`, ponha em `TELA_CHEIA` ou `SOLTAS` (`biblioteca.tsx`) e rode `npm run schema`.

## As peças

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

**Ligadas ao storyboard:** veja "No storyboard", abaixo.

## Terceira leva: papel, tempo, mapas, transições e comparações

Arquivos: `motion3.tsx` e `motion4.tsx`. Amostra: `MotionVitrine3` (e `MotionVitrine3V`, em pé).

| Peça | Quando usar | O que faz funcionar |
|---|---|---|
| `Jornal` | notícia de época | câmera chega em 2–3 paradas; marca-texto e círculo entram na palavra falada. É ilustração, nunca "recorte autêntico" |
| `Trecho` | frase de documento | o resto desfoca enquanto a frase é marcada |
| `Rabisco`, `Marcado`, `Carimbo` | apontar um detalhe | um por cena |
| `Investigacao`, `FotoImpressa` | juntar pistas | cada pista cai na fala; os fios só depois de todas |
| `Dossie` | apresentar pessoa ou caso | tarja cobre depois de o valor aparecer; carimbo por último |
| `FotoViva` | dar vida a foto parada | fundo e frente em velocidades diferentes |
| `ContagemFilme` | abrir arquivo antigo | 3 s bastam |
| `LinhaDoTempo` | 2–4 datas distantes | segura no ano e corre só no fim |
| `ArcoDoTempo`, `AnoGigante` | eras; capítulo novo | uma foto em cor por vez |
| `Passos`, `Ampulheta` | sequência; prazo acabando | acende na fala |
| `Mapa` | onde, rota, expansão, ataque | temas `antigo`, `digital`, `satelite`; `inclina` deita o mapa; `territorios`, `rotas`, `pinos`, `ataques`. Fronteiras são as de hoje: avisar ou evitar ao falar do passado |
| `Transicao` | trocar de cena cobrindo a tela | 8 tipos; trocar a cena na metade |
| `CompararTamanho` | alturas reais | a câmera se afasta quando chega o maior |
| `AntesDepois`, `Balanca`, `Gente` | contraste; dois lados; "x em cada y" | conferir o número antes |
| `Lupa`, `VistaExplodida`, `Profundidade` | detalhe; por dentro; descer | em `Profundidade` o número é real, a distância na tela não |
| `Arvore` | antepassados (dobra a cada geração) | uma geração por batida |
| `SistemaSolar` | situar um planeta | fora de escala |
| `TocarPausar`, `Capsulas`, `Busca`, `Fios`, `FundoLosangos` | interface, dados simples, pergunta, fundos | apoio, nunca protagonista |

## Quarta leva: cinema, mistério, jogos, tecnologia, IA e programação

Arquivos: `motion5.tsx` e `motion6.tsx`. Amostra: `MotionVitrine4` (e `MotionVitrine4V`, em pé).

| Tema | Peças |
|---|---|
| Cinema | `TituloTrailer`, `TituloAreia`, `Nevoa`, `Brasas`, `Tarjas`, `VazaLuz`, `Vertigem`, `Tambor`, `MuroTexto` |
| Passagens entre duas cenas | `Passagem`: chicote, zoom, giro, falha, tinta, blocos |
| Mistério | `Lanterna`, `Suspeitos`, `MapaTesouro`, `Visor` (filmadora ou vigilância) |
| Época e tela | `Fita`, `Tubo`, `Falha`, `TituloRetro` |
| Jogos | `FaseCorrida`, `Heroi`, `Pixel`, `Conquista`, `FaseConcluida`, `MenuJogo`, `FalaRPG`, `Duelo`, `Recordes`, `Carregando` |
| Programação | `Editor`, `Terminal`, `ChuvaCodigo`, `Decifra`, `Fluxo`, `RamosGit`, `CascataErros` |
| IA | `RedeNeural`, `ConversaIA`, `ProximaPalavra`, `Robozinho` |
| Tecnologia | `Placa`, `Servidores`, `RelevoPontos`, `AnelHud`, `Barras3D` |
| Ciência | `BuracoNegro`, `Tunel`, `DNA`, `Neuronios` |

Cuidados:
- Arte de jogos é própria. Nunca redesenhar personagem, fase ou marca de um jogo real.
- `Falha`, `Fita` e `Tubo` cansam: no máximo 2 s de efeito forte.
- Números de `ProximaPalavra` e `RedeNeural` são ilustrativos.
- Peças de largura fixa encolhem sozinhas em tela estreita (`cabendo`, em `motion.tsx`). No Short, prefira passar `largura` menor e `corpo` maior.

Cenas desenhadas para os Shorts aprovados (`motion7.tsx`): `Navios`, `Palacio`, `Coroa`, `Xicara`, `Farol`, `Chuva`, `CapaChuva`, `Fosforo`, `Porta`, `Provavel`, `Invasao`.

Exemplos em Short (41 s): `MotionZanzibar`, `MotionFarol`, `MotionEliza` e `MotionInvasores`, em `src/compositions/MotionShorts.tsx`. A voz sai de `python3 scripts/audio_pipeline.py motion-<nome> --duracao 41`.

## Quinta leva: jornalismo

Para o Short de notícia (`badge="NOTICIA"`). Modelo pronto: `episodes/ataque-cuba/build.py`.

| Peça | Quando usar |
|---|---|
| `Plantao` | selo "NOTÍCIA" com data e hora da apuração; fica por cima do vídeo inteiro (`c.sobre`) |
| `Manchete` | cartela que vira a página da história ("O que se sabe até agora", "E agora?") |
| `Alvo` | imagem com mira e rótulo: onde foi, o que é; `fx`/`fy` apontam o lugar na imagem |
| `Citacao` | rosto + frase dita + tarja com nome e cargo; `onde` diz de onde veio a frase |
| `Versoes` | o que diz cada lado, um cartão por vez |
| `FichaFatos` | fatos curtos que se somam (feridos, danos, mortes), cada um na palavra falada |
| `NumeroNoticia` | um número grande que sobe até o valor |

## Sexta leva: papelada

Modelo: `episodes/guantanamo-aluguel/build.py`. As duas parecem registro verdadeiro: `reconstruction=True`.

| Peça | Quando usar |
|---|---|
| `Cheque` | pagamento, dívida, aluguel; `datas` troca o ano com o valor parado; `carimbo` bate por cima |
| `Gaveta` | o que ficou guardado ou esquecido; abre de `de` a `ate` e um cheque cai em cada instante de `caem` |

## Sétima leva: telestração, boil calibrado e revelações físicas

Arquivo: `motion12.tsx`. Qualquer peça ou camada também aceita `boil` (`"obj"` · `"paper"` · `"type"` · `"ink"` · `"print"`), que aplica tremor em degraus a 9 qps com semente estável por elemento.

| Peça | Quando usar |
|---|---|
| `EscureceFoco` | modo explicação por cima de foto/filme (`c.sobre`): escurece e desfoca de leve o fundo para a telestração acender |
| `FluxoTraco` | tracejado animado à mão com boil e ponta de seta ao longo de `pts` (rota, avanço militar, fluxo de dinheiro) |
| `RotuloFio` | etiqueta em papel com boil e fio apontador (`dx`, `dy`) até um detalhe da foto |
| `Proibido` | círculo + barra diagonal desenhados à mão com boil sobre o que foi vetado ou derrubado |
| `AmassarLixeira` | folha oficial que amassa em polígono e cai na lixeira (`reconstruction=True`, `amassaMs` com ≥ 350 ms de leitura) |
| `JanelaRasgada` | rasgo de papel com borda branca abrindo sobre `fora` para revelar `dentro` em `(fx, fy)` |
| `Descasca` | borda rasgada atravessando o quadro em stop-motion (10 qps) para revelar `baixo` sob `cima` |


## Oitava leva: quiz

Arquivo: `motion13.tsx`. Pergunta com alternativas, timer, resposta e resultado. Guia completo, com roteiro e regras: `docs/quiz.md`. Modelo: `episodes/exemplo-quiz/build.py`.
