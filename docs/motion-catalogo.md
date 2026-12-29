# Catálogo da biblioteca de motion graphics

> Gerado por `npm run schema` a partir do código. Não edite à mão. Quando usar cada peça e como montar no storyboard: `motion-graphics.md`.

Tempos em ms desde a **entrada da peça**. **conteúdo** e **caminho** são objetos com `"$"`.

## Tela cheia

| Peça | O que é | Parâmetros (`?` = opcional) |
|---|---|---|
| `GraficoPapel` | gráfico em papel: linha principal, linhas-fantasma em outras velocidades e porcentagem correndo | `ate`: número<br>`durMs`: número<br>`prefixo?`: texto<br>`sufixo?`: texto<br>`cor?`: texto |
| `GraficoMercado` | painel de bolsa: barras que sobem, linha brilhante com seta e cotações flutuando em profundidades diferentes | `cor?`: texto<br>`ruidoTexto?`: número |
| `Seta` | seta de luz desenhada de `de` até `ate`; `curva` = quanto ela arqueia (px, sinal escolhe o lado). Serve sobre foto. | `de`: [número, número]<br>`ate`: [número, número]<br>`curva?`: número<br>`desenhaMs?`: número<br>`saiEmMs?`: número<br>`cor?`: texto<br>`espessura?`: número |
| `Cometa` | bola de luz com rastro; `onde(t)` dá a posição em px a cada instante | `onde`: **caminho** de [número, número]<br>`cor?`: texto<br>`raio?`: número<br>`rastroMs?`: número |
| `Velocidade` | qualquer coisa em alta velocidade: riscos passam para trás e o objeto vibra | `children`: **conteúdo**<br>`cor?`: texto |
| `Ondas` | fundo de círculos: ondas saindo do centro e dois discos nos cantos | `children?`: **conteúdo**<br>`cor?`: texto |
| `Planetas` | planetas em fila: a câmera anda e os mais próximos passam maiores. Cenário, sem escala real. | `durMs`: número<br>`children?`: **conteúdo** |
| `Equacoes` | quadro de fórmulas vindo ao encontro da câmera; `children` = a conta que importa, nítida no meio | `children?`: **conteúdo** |
| `Jornal` | página de jornal com câmera: `camera` em px da página (900×1240), zoom 1 = página quase inteira. É ilustração: não apresentar como recorte autêntico. | `manchete`: texto<br>`nome?`: texto<br>`data?`: texto<br>`linhaFina?`: texto<br>`marcaMs?`: número<br>`circulaMs?`: número<br>`foto?`: **conteúdo**<br>`camera?`: lista de { atMs: número; x: número; y: número; zoom: número; giro?: número } |
| `Trecho` | trecho de documento: a frase fica nítida e marcada, o resto desfoca | `antes`: texto<br>`frase`: texto<br>`depois`: texto<br>`marcaMs?`: número<br>`corpo?`: número<br>`largura?`: número<br>`cor?`: texto |
| `Investigacao` | quadro de investigação: as pistas são jogadas na mesa e um fio vermelho as liga (x, y = alfinete, em px do quadro) | `pistas`: lista de { x: número; y: número; giro?: número; emMs: número; conteudo: **conteúdo** }<br>`fios?`: lista de { de: número; ate: número; emMs: número }<br>`children?`: **conteúdo** |
| `Dossie` | ficha secreta datilografada; `tarja` cobre o valor com caneta preta | `codigo`: texto<br>`linhas`: lista de { rotulo: texto; valor: texto; tarja?: true/false }<br>`foto?`: **conteúdo**<br>`carimbo?`: texto<br>`carimboMs?`: número |
| `FotoViva` | foto antiga com profundidade: fundo e frente em velocidades diferentes, poeira e vinheta | `fundo`: **conteúdo**<br>`frente?`: **conteúdo**<br>`durMs?`: número<br>`antiga?`: true/false |
| `ContagemFilme` | contagem de rolo de filme, com perfurações, ponteiro varrendo e queimado | `de?`: número<br>`passoMs?`: número |
| `LinhaDoTempo` | régua de anos: `paradas` diz em que instante cada ano chega ao centro; o cartão abre na parada | `paradas`: lista de { ano: número; emMs: número; titulo: texto; texto?: texto }<br>`pxPorAno?`: número<br>`passo?`: número<br>`cor?`: texto |
| `ArcoDoTempo` | épocas num arco que gira; a foto do centro ganha cor | `epocas`: lista de { valor: texto; unidade?: texto; titulo: texto; foto: **conteúdo**; emMs: número } |
| `AnoGigante` | ano gigante ao fundo, foto e frase: capítulo novo | `ano`: texto<br>`frase`: texto<br>`foto`: **conteúdo** |
| `Mapa` | mapa plano com câmera (`graus` = largura visível em graus de longitude). `territorios` crescem a partir de `origem`; nomes de país em inglês, como em geo.json. Fronteiras são as de hoje. `ataques` são as setas largas de movimento de tropa. `inclina` deita o mapa (graus) e os pinos ficam em pé. | `tema?`: antigo · digital · satelite<br>`camera`: lista de { atMs: número; lon: número; lat: número; graus: número }<br>`inclina?`: número<br>`territorios?`: lista de { paises: lista de texto; emMs: número; durMs?: número; somemMs?: número; cor?: texto; origem: [número, número] }<br>`rotas?`: lista de { de: [número, número]; ate: [número, número]; curva?: número; emMs: número; durMs?: número; icone?: navio · aviao }<br>`pinos?`: lista de { em: [número, número]; texto: texto; sub?: texto; emMs: número; somemMs?: número; lado?: texto }<br>`ano?`: lista de { atMs: número; ano: número }<br>`ataques?`: lista de { de: [número, número]; ate: [número, número]; emMs: número; cor?: texto; curva?: número }<br>`nuvens?`: true/false |
| `AntesDepois` | antes e depois (ou várias camadas): `cortes[i]` diz onde, de 0 a 1, a camada i dá lugar à i+1 | `camadas`: lista de { conteudo: **conteúdo**; rotulo?: texto }<br>`cortes`: lista de **caminho** de número |
| `CompararTamanho` | alturas reais lado a lado: a câmera se afasta quando chega algo maior | `itens`: lista de { nome: texto; metros: número; forma: pessoa · cristo · torre · eiffel · arranhaceu · bloco; emMs: número; cor?: texto } |
| `Lupa` | lente passeando sobre a cena; `onde(t)` = centro em px | `children`: **conteúdo**<br>`onde`: **caminho** de [número, número]<br>`zoom?`: número<br>`raio?`: número<br>`apaga?`: true/false |
| `Profundidade` | descida com medidor. O número é real; a distância na tela não está em escala. | `paradas`: lista de { metros: número; rotulo: texto; emMs: número; conteudo?: **conteúdo** }<br>`meio?`: agua · terra |
| `SistemaSolar` | sistema solar visto de lado, com câmera se aproximando. Cenário: tamanhos e distâncias não estão em escala. | `durMs?`: número<br>`destaque?`: número |
| `FundoLosangos` | fundo de losangos flutuando em camadas | `children?`: **conteúdo**<br>`claro?`: true/false |
| `Brasas` | brasas subindo: pôr por cima de qualquer cena | `qtd?`: número<br>`cor?`: texto |
| `Nevoa` | névoa escura que respira, para fundo de título | `cor?`: texto<br>`children?`: **conteúdo** |
| `TituloTrailer` | título de trailer: letras saem do escuro, o espaço abre devagar e um fio de luz atravessa | `texto`: texto<br>`sub?`: texto<br>`corpo?`: número<br>`saiMs?`: número |
| `TituloAreia` | palavra que se forma de grãos soprados (e se desfaz a partir de `saiMs`) | `texto`: texto<br>`corpo?`: número<br>`durMs?`: número<br>`saiMs?`: número<br>`cor?`: texto |
| `Lanterna` | facho de lanterna revelando a cena; `onde(t)` em px | `children`: **conteúdo**<br>`onde`: **caminho** de [número, número]<br>`raio?`: número |
| `Suspeitos` | silhuetas que entram de trás da luz vermelha; `alvo` acende uma delas | `qtd?`: número<br>`alvo?`: número<br>`alvoMs?`: número<br>`texto?`: texto |
| `MapaTesouro` | mapa do tesouro inventado: tracejado percorre os pontos e o X é riscado no fim | `durMs?`: número<br>`pontos?`: lista de [número, número] |
| `Vertigem` | "vertigem": o fundo corre para longe enquanto a pessoa fica do mesmo tamanho | `durMs?`: número<br>`fundo`: **conteúdo**<br>`frente`: **conteúdo** |
| `VazaLuz` | vazamento de luz de filme, por cima da cena | `forca?`: número |
| `Tarjas` | tarjas de cinema que fecham o quadro | `altura?`: número<br>`saiMs?`: número |
| `MuroTexto` | parede de texto correndo em faixas, com uma linha acesa | `texto`: texto<br>`linhas?`: número<br>`cor?`: texto |
| `TituloRetro` | abertura anos 80: grade correndo, sol listrado e título cromado | `texto`: texto<br>`sub?`: texto<br>`corpo?`: número |
| `Falha` | imagem quebrando: cópias deslocadas em fatias e canais separados. `forca` 0–1 | `forca`: número<br>`children`: **conteúdo** |
| `Fita` | fita antiga por cima da cena: linhas, faixa de rastreio e letreiro do aparelho | `estado?`: texto<br>`canto?`: texto<br>`children?`: **conteúdo** |
| `Tubo` | televisor de tubo: liga num risco, desliga num ponto (`desligaMs`) | `children`: **conteúdo**<br>`desligaMs?`: número |
| `Visor` | visor de câmera ou vigilância; `caixas` (frações da tela) marcam o que foi "detectado" | `children?`: **conteúdo**<br>`modo?`: filmadora · vigilancia<br>`nome?`: texto<br>`hora?`: texto<br>`caixas?`: lista de { x: número; y: número; w: número; h: número; rotulo: texto; emMs: número; cor?: texto } |
| `FaseCorrida` | fase de rolagem lateral: o herói corre, pula os obstáculos sozinho e pega moedas; placar em cima | `vidas?`: número<br>`mundo?`: texto |
| `MenuJogo` | menu de jogo: a seta desce até a escolha e a linha pisca | `opcoes`: lista de texto<br>`escolha`: número<br>`passoMs?`: número<br>`corpo?`: número |
| `Duelo` | duelo: os lados entram batendo e a barra de vida cai nos golpes | `a`: { nome: texto; arte: **conteúdo**; cor?: texto }<br>`b`: { nome: texto; arte: **conteúdo**; cor?: texto }<br>`golpes?`: lista de { emMs: número; em: a · b; dano: número } |
| `ChuvaCodigo` | chuva de caracteres em fuga, com o centro livre para um texto | `cor?`: texto<br>`children?`: **conteúdo** |
| `CascataErros` | avisos de erro se multiplicando em cascata | `texto?`: texto<br>`titulo?`: texto<br>`qtd?`: número |
| `Placa` | placa de circuito vista de cima: trilhas crescem do chip e pulsos correm nelas | `texto?`: texto<br>`cor?`: texto<br>`children?`: **conteúdo** |
| `Servidores` | corredor de servidores; `falha` apaga e avermelha uma torre | `falha?`: { torre: número; emMs: número } |
| `RelevoPontos` | relevo de pontos em perspectiva: ondas, dados, som ou "paisagem digital" | `cor?`: [número, número, número]<br>`altura?`: número |
| `BuracoNegro` | buraco negro com disco de gás; a parte de trás aparece dobrada por cima. Ilustração. | `giro?`: número<br>`children?`: **conteúdo** |
| `Tunel` | túnel de luz (viagem no tempo, velocidade, dentro da rede) | `matiz?`: número<br>`vel?`: número<br>`children?`: **conteúdo** |
| `Neuronios` | neurônios ligados por ramos; um impulso percorre a rede e acende cada um | `cor?`: texto<br>`children?`: **conteúdo** |
| `Navios` | cinco navios em fila; `fogo` = instantes dos disparos (ms da cena) | `fogo?`: lista de número |
| `Chuva` | chuva inclinada, transparente: ponha por cima de outra peça | `qtd?`: número |
| `Farol` | farol na rocha; `luz` 0–1; `gente` = opacidade dos três faroleiros | `luz`: número<br>`gente?`: lista de número<br>`children?`: **conteúdo** |
| `Fosforo` | tela de computador antigo, letras verdes sendo digitadas; cada linha é [quem fala, texto, emMs] | `linhas`: lista de [texto, texto, número]<br>`corpo?`: número |
| `Porta` | sala com um computador aceso; a porta fecha e aparece um aviso | `aviso?`: texto<br>`tela?`: texto |
| `Invasao` | invasão em pixels: `vivos(t)` = quantos restam; quanto menos, mais rápido o bando anda | `vivos`: **caminho** de número<br>`base?`: número<br>`mostra?`: true/false |
| `Plantao` | selo de notícia no alto, com ponto piscando e a hora da apuração: ponha com c.sobre no vídeo inteiro | `selo?`: texto<br>`texto`: texto<br>`alto?`: número |
| `Manchete` | cartela de capítulo da notícia: barra vermelha varre e a frase entra linha por linha | `linhas`: lista de texto<br>`corpo?`: número<br>`sub?`: texto |
| `Alvo` | imagem na mira: quatro cantos fecham no ponto (fx, fy da imagem, 0–1) enquanto ela se aproxima; `rotulo` e `fonte` dizem o que é e de quem | `children`: **conteúdo**<br>`rotulo?`: texto<br>`fonte?`: texto<br>`fx?`: número<br>`fy?`: número<br>`zoom?`: [número, número]<br>`durMs?`: número<br>`altura?`: número<br>`mira?`: número<br>`topo?`: número<br>`cinza?`: true/false |
| `Citacao` | retrato e frase de alguém: `palavras` entram nos instantes `em` (ou em sequência); use só frase verdadeira, com data e lugar em `onde` | `foto`: **conteúdo**<br>`frase`: texto<br>`nome`: texto<br>`cargo`: texto<br>`onde?`: texto<br>`emMs?`: número<br>`passoMs?`: número<br>`corpo?`: número<br>`aspas?`: true/false |
| `Versoes` | o que cada lado diz, um sobre o outro: o lado que fala agora acende, o outro escurece | `lados`: lista de { foto: **conteúdo**; quem: texto; diz: texto; emMs: número; cor?: texto } |
| `Gaveta` | gaveta de escrivaninha vista de cima, com cheques dentro: abre de `de` a `ate` (0–1) e um cheque cai em cada instante de `caem` | `de?`: número<br>`ate?`: número<br>`abreMs?`: número<br>`cheques?`: número<br>`caem?`: lista de número<br>`valor?`: texto<br>`etiqueta?`: texto |
| `EscureceFoco` | modo explicação: escurece e desfoca de leve o que está por trás para a telestração acender por cima | `fator?`: número<br>`desfoca?`: número<br>`durMs?`: número<br>`saiMs?`: número<br>`children?`: **conteúdo** |
| `FluxoTraco` | telestração de fluxo: tracejado à mão com boil correndo ao longo de `pts` (vento, rota, dinheiro, avanço militar), com ponta de seta | `pts`: lista de [número, número]<br>`cor?`: texto<br>`espessura?`: número<br>`traco?`: número<br>`vao?`: número<br>`vel?`: número<br>`durMs?`: número<br>`ponta?`: true/false<br>`sombra?`: true/false |
| `AmassarLixeira` | documento ou ideia recusada: a folha amassa em polígono e cai dentro da lixeira (use reconstruction=true) | `titulo`: texto<br>`sub?`: texto<br>`amassaMs?`: número<br>`cor?`: texto<br>`rotuloLixeira?`: texto |
| `JanelaRasgada` | revelação física em camadas: rasgo de papel com borda branca e sombra abre em (fx, fy) revelando `dentro` sobre `fora` | `fora`: **conteúdo**<br>`dentro`: **conteúdo**<br>`fx?`: número<br>`fy?`: número<br>`abreMs?`: número<br>`durMs?`: número<br>`fechaMs?`: número<br>`raio?`: número |
| `Descasca` | revelação física: borda rasgada atravessa o quadro descascando `cima` para revelar `baixo`, com volta opcional | `cima`: **conteúdo**<br>`baixo`: **conteúdo**<br>`direcao?`: esq · dir · cima · baixo<br>`abreMs?`: número<br>`durMs?`: número<br>`voltaMs?`: número |
| `FundoQuiz` | fundo do quiz: palco escuro com feixes girando e "?" à deriva. `tensao` = [início, fim] do timer (avermelha e pulsa nos 3 s finais); `acertoMs` = clarão âmbar da resposta | `tensao?`: [número, número]<br>`acertoMs?`: número<br>`ambar?`: true/false |
| `QuizConfete` | confete em losangos do logo, estourando de um ponto (x, y de 0 a 1) | `x?`: número<br>`y?`: número<br>`quantos?`: número<br>`forca?`: número |
| `QuizAbertura` | vinheta de ~1,5 s: as letras caem como camadas do logo, uma chapa por vez. Já nasce legível no primeiro quadro | `texto?`: texto<br>`chamada?`: texto<br>`sub?`: texto<br>`passoMs?`: número |
| `QuizResposta` | tela da resposta: letra gigante (ou "✓"/"×") na chapa âmbar, o texto e uma linha de explicação (`nota`, em `notaMs`). Com `foto` (imagem real), a foto ocupa o alto e a letra vira selo no canto dela | `letra`: texto<br>`texto`: texto<br>`nota?`: texto<br>`notaMs?`: número<br>`rotulo?`: texto<br>`figura?`: **conteúdo**<br>`foto?`: **conteúdo** |

## Soltas (posicione com x, y, scale)

| Peça | O que é | Parâmetros (`?` = opcional) |
|---|---|---|
| `Espera` | espera: barras acesas em rodízio, com cauda | `tamanho?`: número<br>`cor?`: texto<br>`barras?`: número<br>`voltaMs?`: número |
| `Relogio` | relógio de parede com as horas correndo; de/ate em minutos do dia. A luz passeia e a sombra dos ponteiros acompanha. | `de`: número<br>`ate`: número<br>`durMs`: número<br>`tamanho?`: número |
| `Calendario` | calendário de parede: as folhas caem, disparam no meio e freiam no último valor | `folhas`: lista de texto ou número<br>`durMs`: número<br>`faixa?`: texto<br>`tamanho?`: número |
| `CartaoData` | data que se monta: palavras → cartão → dia; com `eventos`, o cartão escurece e vira agenda | `semana`: texto<br>`dia`: texto<br>`mes`: texto<br>`eventos?`: lista de { titulo: texto; hora: texto; cor?: texto }<br>`abreMs?`: número |
| `Contador` | número que sobe com barra de progresso, num painel que gira devagar diante da câmera | `valor`: número<br>`rotulo?`: texto<br>`durMs`: número<br>`secundarios?`: lista de { icone: pessoa · curtir · comentar; valor: número }<br>`largura?`: número |
| `AnelConfirma` | anel que completa, enche de cor e solta o ✓ | `durMs`: número<br>`tamanho?`: número<br>`cor?`: texto |
| `Chave` | chave liga/desliga: o botão encolhe ao toque, desliza e solta. `trocas` = instantes em que muda de estado | `trocas`: lista de número<br>`ligada?`: true/false<br>`icones?`: true/false<br>`largura?`: número<br>`cor?`: texto |
| `Estouro` | ícone de contorno que estoura: bolha → anel → ícone cheio com salto → faíscas. `forma` = path em volta de 0,0 (~44 de altura) | `tocaMs?`: número<br>`forma?`: texto<br>`tamanho?`: número<br>`cor?`: texto<br>`faisca?`: texto |
| `Celular` | aparelho genérico com qualquer conteúdo na tela (360×780); entra subindo e gira devagar | `altura?`: número<br>`children?`: **conteúdo**<br>`giro?`: [número, número]<br>`durMs?`: número |
| `Carrossel` | cartões em fila: o do centro cresce e acende, os vizinhos ficam atrás e apagados. Volta ao começo no fim. | `itens`: lista de { rotulo: texto; conteudo: **conteúdo** }<br>`pausaMs?`: número<br>`trocaMs?`: número |
| `GloboDigital` | Terra de pontos girando. `orbitas` = anéis em volta; `rede` = constelação ligando cidades; `rotas` = arcos com pulso; `marcas` = pontos que acendem | `tamanho?`: número<br>`cor?`: texto<br>`lon?`: número<br>`lat?`: número<br>`giro?`: número<br>`orbitas?`: número<br>`rede?`: true/false<br>`rotas?`: lista de { de: [número, número]; ate: [número, número]; emMs: número; durMs?: número }<br>`marcas?`: lista de { em: [número, número]; emMs: número; somemMs?: número }<br>`corMarca?`: texto |
| `Radar` | radar: o feixe gira e cada alvo acende quando ele passa. ang em graus (0 = norte), dist 0–1 | `alvos?`: lista de { ang: número; dist: número; rotulo?: texto; aPartirMs?: número }<br>`tamanho?`: número<br>`cor?`: texto<br>`voltaMs?`: número |
| `Batimento` | batimento cardíaco; `forca` = altura da batida ao longo do tempo (0 = linha reta) | `largura?`: número<br>`altura?`: número<br>`cor?`: texto<br>`bpm?`: número<br>`forca?`: **caminho** de número |
| `Olho` | olho que pisca nos instantes de `pisca` | `pisca`: lista de número<br>`tamanho?`: número<br>`cor?`: texto |
| `Contagem` | contagem de cinema: número enorme, círculo varrendo e fio de luz. `em` = instante de cada número | `numeros`: lista de texto<br>`em`: lista de número<br>`tamanho?`: número |
| `Rolagem` | ficha que rola de um valor para o outro, com o corpo amassando no tranco | `valores`: lista de texto ou número<br>`em`: lista de número<br>`rotulo?`: texto<br>`tamanho?`: número<br>`cor?`: texto |
| `CartoesNumero` | três cartões de vidro que viram, um por vez | `itens`: lista de texto<br>`em`: lista de número<br>`largura?`: número<br>`rotulo?`: texto |
| `AnelBrilho` | porcentagem com aura colorida que acompanha o arco | `ate`: número<br>`durMs`: número<br>`sufixo?`: texto<br>`rotulo?`: texto<br>`tamanho?`: número |
| `BordaViva` | moldura com um ponto de luz correndo pela borda | `largura`: número<br>`altura`: número<br>`children?`: **conteúdo**<br>`cor?`: texto<br>`voltaMs?`: número |
| `CaboDeLuz` | cabo cortado: camadas em volta de fios de vidro, com pulsos de luz correndo por dentro | `largura?`: número<br>`altura?`: número<br>`abreMs?`: número |
| `Etapas` | título ligado a passos que acendem um a um (na vertical, um embaixo do outro) | `titulo`: texto<br>`passos`: lista de { rotulo: texto; conteudo: **conteúdo**; emMs: número }<br>`cor?`: texto |
| `ListaRiscada` | itens que entram e são riscados; `riscaMs` vazio = fica valendo (✓) | `itens`: lista de { texto: texto; emMs: número; riscaMs?: número }<br>`largura?`: número |
| `Baloes` | balões de conversa que estufam a partir do rabicho | `itens`: lista de { texto: texto; lado: e · d; emMs: número }<br>`largura?`: número<br>`corpo?`: número |
| `BotaoEnvio` | botão → bolinha → barra com etiqueta de % → ✓, com o cursor clicando | `clicaMs`: número<br>`fimMs`: número<br>`rotulo?`: texto |
| `Pilula` | ícone cai, a pílula se abre inclinada, assenta e revela o texto | `icone`: **conteúdo**<br>`texto`: texto<br>`corpo?`: número |
| `Faixa` | tarja com bolhas comendo a ponta; entra e sai pela esquerda | `titulo`: texto<br>`sub?`: texto<br>`saiMs?`: número<br>`largura?`: número |
| `Espectro` | barras de voz ou de telégrafo | `barras?`: número<br>`largura?`: número<br>`altura?`: número<br>`cor?`: texto<br>`morse?`: true/false |
| `Rabisco` | círculo ou seta feitos à caneta | `tipo?`: circulo · sublinhado · seta<br>`largura`: número<br>`altura`: número<br>`cor?`: texto<br>`durMs?`: número |
| `Carimbo` | carimbo que desce, bate e treme | `texto`: texto<br>`cor?`: texto<br>`corpo?`: número<br>`giro?`: número |
| `FotoImpressa` | foto impressa, com fita ou alfinete | `children`: **conteúdo**<br>`largura`: número<br>`altura`: número<br>`legenda?`: texto<br>`presa?`: fita · alfinete · nada |
| `Passos` | passos na vertical: a linha enche e cada ponto acende | `itens`: lista de { texto: texto; emMs: número }<br>`cor?`: texto<br>`corpo?`: número |
| `Ampulheta` | ampulheta: a areia desce em `durMs` e depois ela vira | `durMs`: número<br>`tamanho?`: número<br>`cor?`: texto |
| `Balanca` | balança de dois pratos; `peso` > 0 desce o lado direito | `esquerda`: **conteúdo**<br>`direita`: **conteúdo**<br>`pesos`: lista de { atMs: número; peso: número }<br>`largura?`: número<br>`cor?`: texto |
| `Gente` | "x em cada y": bonecos que acendem um a um | `total`: número<br>`acesos`: número<br>`colunas`: número<br>`acendeMs?`: número<br>`durMs?`: número<br>`corpo?`: número<br>`cor?`: texto |
| `VistaExplodida` | objeto que se desmonta em camadas; a de índice 0 é a de baixo | `camadas`: lista de { rotulo: texto; cor: texto; conteudo?: **conteúdo** }<br>`abreMs?`: número<br>`tamanho?`: número<br>`vao?`: número |
| `Arvore` | árvore de antepassados que dobra a cada geração | `geracoes?`: número<br>`passoMs?`: número<br>`largura?`: número<br>`altura?`: número<br>`cor?`: texto |
| `TocarPausar` | play que gira e vira pause; `trocas` = instantes | `trocas`: lista de número<br>`tamanho?`: número<br>`cor?`: texto |
| `Capsulas` | cápsulas que pulsam e assentam como barras; valores de 0 a 1 | `valores`: lista de { v: número; rotulo?: texto; cor?: texto }<br>`assentaMs?`: número<br>`altura?`: número |
| `Busca` | campo de busca com borda colorida girando e o texto sendo digitado | `texto`: texto<br>`digitaMs?`: número<br>`largura?`: número |
| `Fios` | figura de fios que se tece girando; `pontas` muda o desenho | `pontas?`: número<br>`salto?`: número<br>`tamanho?`: número<br>`cor?`: texto<br>`durMs?`: número |
| `Tambor` | palavras num tambor: a do centro acende | `palavras`: lista de texto<br>`passoMs?`: número<br>`corpo?`: número<br>`cor?`: texto |
| `Pixel` | desenho em pixels a partir de linhas de texto; letras = cores (G verde, Y amarelo, C ciano, R vermelho, W branco, K preto, B creme, P roxo; ponto = vazio) | `mapa`: lista de texto<br>`px`: número<br>`style?`: CSS |
| `Heroi` | herói de pixels andando (ou no ar) | `px?`: número<br>`pulando?`: true/false |
| `Conquista` | aviso de conquista: medalha rola, a faixa abre e brilha | `titulo`: texto<br>`texto`: texto<br>`pontos?`: texto<br>`saiMs?`: número |
| `FaseConcluida` | resultado: estrelas batem, pontos correm | `titulo?`: texto<br>`pontos`: número<br>`estrelas?`: número<br>`rotulo?`: texto |
| `FalaRPG` | caixa de fala de RPG com letra a letra | `nome`: texto<br>`texto`: texto<br>`retrato?`: **conteúdo**<br>`largura?`: número |
| `Recordes` | placar de recordes: linhas entram e a nova sobe para o lugar dela | `linhas`: lista de { nome: texto; pontos: número }<br>`novo`: { nome: texto; pontos: número }<br>`sobeMs?`: número |
| `Carregando` | barra "carregando" em blocos, que engasga antes do fim | `durMs?`: número<br>`texto?`: texto<br>`largura?`: número |
| `Janela` | janela de aplicativo vazia, para pôr qualquer conteúdo dentro | `titulo`: texto<br>`largura`: número<br>`altura`: número<br>`children`: **conteúdo** |
| `Editor` | editor digitando código colorido; `erro` sublinha a linha e mostra o balão | `codigo`: texto<br>`arquivo?`: texto<br>`msLetra?`: número<br>`largura?`: número<br>`altura?`: número<br>`corpo?`: número<br>`erro?`: { linha: número; emMs: número; texto: texto }<br>`destaca?`: { linha: número; emMs: número } |
| `Terminal` | terminal: comandos ("$ …") são digitados, respostas aparecem de uma vez; ✓ sai verde e ✕ vermelho | `linhas`: lista de { texto: texto; emMs: número }<br>`titulo?`: texto<br>`largura?`: número<br>`altura?`: número<br>`corpo?`: número |
| `Decifra` | texto que se decifra da esquerda para a direita | `texto`: texto<br>`durMs?`: número<br>`corpo?`: número<br>`cor?`: texto |
| `Fluxo` | fluxo de blocos ligados (automação, algoritmo, causa e efeito); um pulso corre em cada ligação. x, y em px do centro do bloco | `nos`: lista de { id: texto; x: número; y: número; texto: texto; emMs: número; cor?: texto; icone?: texto }<br>`ligacoes`: lista de [texto, texto]<br>`largura?`: número<br>`altura?`: número |
| `RamosGit` | ramos do Git: a linha avança, um ramo sai e volta | `durMs?`: número<br>`commits?`: lista de texto<br>`ramo?`: texto |
| `RedeNeural` | rede neural: camadas acendem em onda, da entrada para a saída; `saida` rotula os nós finais (o de maior valor vence) | `camadas?`: lista de número<br>`entrada?`: texto<br>`saida?`: lista de { rotulo: texto; v: número }<br>`largura?`: número<br>`altura?`: número<br>`passoMs?`: número |
| `ConversaIA` | conversa com IA: pergunta sobe, três pontos pensam, resposta sai em pedaços | `pergunta`: texto<br>`resposta`: texto<br>`largura?`: número<br>`nome?`: texto |
| `ProximaPalavra` | como um modelo de texto escreve: a próxima palavra sai da lista de chances. Os números são ilustrativos. | `frase`: texto<br>`opcoes`: lista de { palavra: texto; v: número }<br>`escolheMs?`: número |
| `Robozinho` | robô do canal: rosto simples com estados | `estado?`: normal · pensando · falando · feliz · erro<br>`tamanho?`: número<br>`cor?`: texto |
| `AnelHud` | mira circular de interface futurista, com valor no centro | `valor?`: texto<br>`rotulo?`: texto<br>`tamanho?`: número<br>`cor?`: texto |
| `Barras3D` | colunas em volume, vistas em diagonal | `dados`: lista de { v: número; rotulo: texto; texto?: texto; cor?: texto }<br>`altura?`: número |
| `DNA` | dupla hélice girando; `troca` acende um degrau | `comprimento?`: número<br>`troca?`: { degrau: número; emMs: número } |
| `Xicara` | xícara de café fumegando | `tamanho?`: número |
| `Palacio` | palácio inventado; `cai` 0–1 desmorona, `bandeira` 0–1 derruba o mastro | `cai?`: número<br>`bandeira?`: número<br>`largura?`: número |
| `Coroa` | coroa dourada simples | `largura`: número |
| `CapaChuva` | capa de chuva amarela num cabide | `largura`: número |
| `Provavel` | próxima palavra mais provável, em tamanho de Short (porcentagens ilustrativas) | `frase`: texto<br>`opcoes`: lista de { palavra: texto; v: número }<br>`escolheMs?`: número |
| `Engrenagens` | trem de engrenagens de dentes triangulares: a primeira roda gira e puxa as outras na proporção certa dos dentes. `puxa` = índice da roda que empurra esta; `eixo` = índice da roda presa no mesmo eixo. `travaMs` = tudo emperra, tremendo | `rodas`: lista de { x: número; y: número; dentes: número; puxa?: número; eixo?: número; emMs?: número; cor?: texto }<br>`passo?`: número<br>`voltaMs?`: número<br>`travaMs?`: número<br>`largura?`: número<br>`altura?`: número |
| `PinoLua` | o truque da Lua: duas rodas iguais fora de centro ligadas por um pino que corre num rasgo; o ponteiro acelera e atrasa. `voltaMs` = uma volta | `voltaMs?`: número<br>`tamanho?`: número |
| `MostradorCeu` | mostrador da frente: zodíaco, ponteiro do Sol, ponteiro da Lua e a bolinha da fase. `dias` = quantos dias a manivela já andou (use valor/caminho). solMs, luaMs e faseMs = quando cada um aparece | `dias`: número<br>`tamanho?`: número<br>`solMs?`: número<br>`luaMs?`: número<br>`faseMs?`: número<br>`data?`: true/false |
| `EspiralMeses` | espiral de meses de trás da máquina: `casas` quadradinhos em `voltas` voltas; o ponteiro anda até a casa `ate` (use valor) e as `marcas` acendem quando ele passa | `ate`: número<br>`casas?`: número<br>`voltas?`: número<br>`marcas?`: lista de número<br>`tamanho?`: número<br>`todasMs?`: número |
| `MostradorSetores` | mostrador dividido em setores (os quatro anos dos jogos): cada nome acende em `emMs`; o ponteiro gira até ele. `apagado` = nome quase ilegível, que se revela | `setores`: lista de { texto: texto; emMs: número; apagado?: true/false }<br>`tamanho?`: número |
| `Enigma` | a Enigma vista de cima: janelas dos três discos, lâmpadas e teclado. Cada tecla de `teclas` afunda, o disco gira e a lâmpada certa acende (cifra calculada de verdade). `fita` mostra embaixo o que entrou e o que saiu | `teclas`: lista de { letra: texto; emMs: número }<br>`seguraMs?`: número<br>`tamanho?`: número<br>`fita?`: true/false |
| `CaminhoEnigma` | o caminho da corrente por dentro da Enigma: entrada → três discos → refletor → três discos de volta. Os fios são os verdadeiros e mudam a cada tecla. `idaMs`/`voltaMs` = quanto dura cada trecho | `teclas`: lista de { letra: texto; emMs: número }<br>`idaMs?`: número<br>`voltaMs?`: número<br>`largura?`: número<br>`rotulos?`: true/false |
| `ArrastaPalavra` | caça à palavra: a palavra provável corre embaixo da mensagem cifrada. Letra embaixo dela mesma = impossível (vermelho); nenhuma = pode ser ali (verde). `paradas` = em que casa ela está e quando | `cifra`: texto<br>`palavra`: texto<br>`paradas`: lista de { casa: número; emMs: número }<br>`largura?`: número |
| `Eliminacao` | eliminação por contradição: quadro cheio de ajustes possíveis; eles caem em rajadas até sobrar um. `dados` = letras mostradas em cada casa | `colunas?`: número<br>`linhas?`: número<br>`comecaMs?`: número<br>`fimMs`: número<br>`sobra?`: número<br>`largura?`: número |
| `FichaFatos` | ficha de apuração: número (ou palavra) grande e o que ele é, um por linha | `itens`: lista de { valor: texto; texto: texto; emMs: número }<br>`largura?`: número |
| `NumeroNoticia` | número que dispara e trava, com o nome embaixo | `ate`: número<br>`texto`: texto<br>`durMs?`: número<br>`corpo?`: número |
| `Cheque` | cheque refeito que cai na mesa; `datas` troca o ano a cada `passoMs` enquanto o valor fica igual; `carimbo` bate em `carimboMs` | `pagador`: texto<br>`favorecido`: texto<br>`valor`: texto<br>`datas?`: lista de texto<br>`passoMs?`: número<br>`carimbo?`: texto<br>`carimboMs?`: número<br>`cor?`: texto<br>`corpo?`: número |
| `RotuloFio` | etiqueta com suporte de papel e fio apontador em boil; `dx`/`dy` (px) levam a ponta do fio até o detalhe | `texto`: texto<br>`sub?`: texto<br>`dx?`: número<br>`dy?`: número<br>`cor?`: texto<br>`fundo?`: texto<br>`corpo?`: número |
| `Proibido` | sinal de proibido desenhado à mão com boil (círculo + barra diagonal em sequência) | `tamanho?`: número<br>`cor?`: texto<br>`durMs?`: número<br>`espessura?`: número |
| `QuizTorcida` | personagem que assiste ao quiz: troca de pose nos instantes de `poses`, com um pulinho em cada troca | `poses`: lista de { atMs: número; pose: texto }<br>`variant?`: texto<br>`altura?`: número<br>`flip?`: true/false |
| `QuizTopo` | linha do topo: selo [ + QUIZ ], em que pergunta estamos (uma camada por pergunta) e a dificuldade | `atual?`: número<br>`total?`: número<br>`nivel?`: FÁCIL · MÉDIO · DIFÍCIL · IMPOSSÍVEL<br>`largura?`: número<br>`selo?`: texto |
| `QuizPergunta` | cartão da pergunta: a chapa abre e cada palavra entra em sequência; `em` = instantes das palavras (senão, `passoMs`); `destaque` fica em vermelho | `texto`: texto<br>`destaque?`: lista de texto<br>`em?`: lista de número<br>`passoMs?`: número<br>`largura?`: número<br>`altura?`: número<br>`corpo?`: número<br>`figura?`: **conteúdo** |
| `QuizOpcoes` | alternativas A–F. Entram nos instantes de `em`; `apagaMs` tira erradas uma a uma antes da hora (dica); de `suspenseMs` a `revelaMs` o holofote corre e para na certa; em `revelaMs` a certa fica âmbar com ✓ e as erradas apagam com ×. `escolha` marca (vermelho) uma resposta errada dada antes. `figura` + formato "grade" para opções com imagem. | `opcoes`: lista de { texto: texto; figura?: **conteúdo** }<br>`certa`: número<br>`em?`: lista de número<br>`passoMs?`: número<br>`suspenseMs?`: número<br>`revelaMs?`: número<br>`apagaMs?`: lista de { opcao: número; emMs: número }<br>`escolha?`: número<br>`formato?`: lista · grade<br>`largura?`: número<br>`altura?`: número<br>`vao?`: número<br>`corpo?`: número |
| `QuizTimer` | contagem regressiva de `segundos` a partir de `iniMs`. "hexagono" (com régua, a forma do logo), "barra" (faixa estreita) ou "camadas" (uma chapa some por segundo). Nos 3 s finais fica vermelha e pulsa; em zero, estoura em "TEMPO!" | `segundos`: número<br>`iniMs?`: número<br>`formato?`: hexagono · barra · camadas<br>`tamanho?`: número<br>`fimTexto?`: texto |
| `QuizPerfil` | resultado por letra marcada ("se você marcou A…"): cada linha acende em `em`; a `certa` fica âmbar. Bom para uma pergunta só | `perfis`: lista de { titulo: texto; texto?: texto }<br>`certa?`: número<br>`em?`: lista de número<br>`passoMs?`: número<br>`largura?`: número<br>`altura?`: número |
| `QuizPlacar` | placar final de quiz com várias perguntas: "quantas você acertou?" e a escada de títulos, da faixa mais baixa à mais alta (a última, âmbar) | `total`: número<br>`faixas`: lista de { de: número; ate: número; titulo: texto }<br>`em?`: lista de número<br>`passoMs?`: número<br>`largura?`: número<br>`pergunta?`: texto |
| `QuizVotos` | como o público respondeu, em % por alternativa. Só com número de verdade (enquete do canal), com a origem em `fonte` | `votos`: lista de { texto: texto; pct: número }<br>`certa?`: número<br>`fonte`: texto<br>`durMs?`: número<br>`largura?`: número |
| `QuizGabarito` | gabarito de quiz com várias perguntas: uma linha por pergunta, com a resposta certa | `linhas`: lista de { pergunta: texto; resposta: texto }<br>`em?`: lista de número<br>`passoMs?`: número<br>`largura?`: número |
| `QuizChamada` | convite para comentar: um balão de comentário em que as letras vão sendo digitadas e apagadas, e param em "?" | `texto?`: texto<br>`letras?`: texto<br>`passoMs?`: número<br>`largura?`: número |
| `QuizImagem` | imagem misteriosa: a foto aparece aos poucos entre `iniMs` e `iniMs + durMs` e se completa em `revelaMs`. "blocos" (as chapas saem uma a uma), "zoom" (começa num detalhe em `foco` e abre) ou "desfoque". `sobra` = quanto continua escondido no fim do timer (0 a 1) | `figura`: **conteúdo**<br>`iniMs?`: número<br>`durMs?`: número<br>`revelaMs?`: número<br>`modo?`: blocos · zoom · desfoque · inteira<br>`foco?`: [número, número]<br>`largura?`: número<br>`altura?`: número<br>`colunas?`: número<br>`sobra?`: número |
| `QuizAno` | "que ano foi?": quatro chapas com "?" sobre uma régua de anos (`de` a `ate`) que passeia no timer; de `suspenseMs` a `revelaMs` ela corre, freia e crava no `ano` | `ano`: número<br>`de`: número<br>`ate`: número<br>`suspenseMs?`: número<br>`revelaMs?`: número<br>`largura?`: número |
| `QuizPistas` | "quem sou eu?" em pistas: cada pista entra em `em` valendo menos pontos que a anterior; em `revelaMs` a chapa do "?" vira a `resposta` | `pistas`: lista de texto<br>`resposta`: texto<br>`em?`: lista de número<br>`passoMs?`: número<br>`revelaMs?`: número<br>`largura?`: número<br>`altura?`: número<br>`pergunta?`: texto<br>`valePontos?`: true/false |
| `QuizVF` | verdadeiro ou falso: duas chapas grandes; de `suspenseMs` a `revelaMs` a luz alterna entre elas e para na certa | `verdade`: true/false<br>`suspenseMs?`: número<br>`revelaMs?`: número<br>`largura?`: número<br>`altura?`: número<br>`rotulos?`: [texto, texto] |
