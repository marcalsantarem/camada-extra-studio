# Short de quiz (`badge="QUIZ"`)

Pergunta com alternativas, timer na tela e resposta. Exemplo: `episodes/exemplo-quiz/build.py`. Peças: `src/components/documental/motion13.tsx`. Amostras das que o exemplo não usa: `npx remotion render src/index.ts MotionVitrineQuiz out/vitrine-quiz.mp4` (resultados, timers) e `MotionVitrineQuizFormatos` (os outros formatos de pergunta).

## Identidade

Cada alternativa é uma **camada do logo**: chapa de canto cortado com aresta colorida. O timer é o hexágono do logo, com régua. As cores têm sentido fixo:

| Cor | Sentido |
|---|---|
| Ciano | tempo correndo, alternativa em jogo |
| Vermelho | 3 segundos finais, fim do tempo, erro |
| Âmbar + ✓ | resposta certa (a "camada paga" do canal) |

Certo e errado nunca dependem só da cor: levam ✓ e ×.

## Roteiro de uma pergunta (30–40 s)

| Parte | Duração | O que acontece |
|---|---|---|
| Vinheta | até 1,5 s | as letras de QUIZ caem. A pergunta precisa estar na tela **antes de 2 s**; na dúvida, corte a vinheta |
| Pergunta + leitura | 6–9 s | cada alternativa entra quando é lida; antes, a vaga aparece tracejada |
| Timer | 5–7 s | sem fala; o personagem entra em pânico nos 3 s finais |
| Suspense | ~1,4 s | o holofote corre pelas alternativas e para na certa, com a música em silêncio |
| Resposta | 4–6 s | letra gigante + **uma** frase que ensina algo |
| Resultado | 3–5 s | uma pergunta: `QuizPerfil`; várias: `QuizPlacar` |
| Chamada | 3–4 s | `QuizChamada` e volta ao começo |

Com várias perguntas: 3 a 5, vinheta só na primeira, timer de 4–5 s, dificuldade subindo (`nivel`, `atual`, `total`).

## Formatos

| Formato | Peça | Quando usar |
|---|---|---|
| Múltipla escolha | `QuizOpcoes` | padrão; o que mais rende comentário ("marquei B") |
| Que ano foi? | `QuizAno` | datas históricas; ninguém acerta em cheio, todo mundo chega perto e comenta |
| Imagem misteriosa | `QuizImagem` | foto real de arquivo: `blocos` para lugar e retrato, `zoom` para objeto, `desfoque` para silhueta forte |
| Quem sou eu? | `QuizPistas` | personagem histórico; 3 pistas, da mais difícil à mais fácil, valendo 3, 2 e 1 ponto |
| Verdadeiro ou falso | `QuizVF` | mito popular; rápido, cabem 4 a 6 por vídeo |
| Eliminação | `QuizOpcoes` com `apagaMs` | cada pista derruba uma alternativa |

Comece por **um** formato e mantenha a série igual por vários vídeos, para o público reconhecer. Verdadeiro ou falso tem atalho próprio, `c.quiz_vf(...)`. Nos outros, monte a cena com `c.motion(...)` e ponha os sons com `c.quiz_sons(tempo, revela, segundos)`.

## Montagem

1. `narration.txt`: escreva `[pausa 6.5]` onde o timer roda e `[pausa 1.6]` antes da resposta. O número é o silêncio total entre as duas palavras: também **encurta** o respiro da voz, que põe ~0,8 s em cada ponto (`[pausa 0.3]` entre as alternativas deixa a leitura ágil).
2. `python3 scripts/audio_pipeline.py <slug>` (no exemplo, `EDGE_TTS_RATE=+18%`; a voz alterna sozinha entre `brian` e `ava` na fila de `quiz`, ou force com `--voz brian|ava`).
3. `build.py`: `Short(..., arco=None, badge="QUIZ", legenda="nenhuma")`, `c.vinheta(...)` e `c.quiz(...)`. O `c.quiz` monta a cena e **todos os sons**, e avisa se a pausa ficou curta para o timer.
4. `npm run validate`, `npm run qa:sheet`, `npm run render`, como em qualquer Short.

## Quiz de várias perguntas

**Atalho da série CAMADA QUIZ:** escreva só o `episodes/<slug>/quiz.json` (modelo: `episodes/camada-quiz-02`) e as fotos em `broll/`; `scripts/quiz_serie.py` faz a narração, a capa, o comentário e o storyboard. O passo a passo está no topo do script.

Modelo: `episodes/quiz-historia-01/build.py` (4 perguntas em 74 s, alternando múltipla escolha e verdadeiro ou falso). O quiz pode passar de 75 s (decisão do dono do canal; o validador só barra acima de 3 min, limite dos Shorts). Para o ritmo não cair:

- timer de 5 s na múltipla escolha e 4 s no verdadeiro ou falso, dificuldade subindo;
- sem falar "Tempo!" nem as letras das alternativas: o relógio e as chapas já mostram (`tempo = revela - suspense`);
- cada resposta ganha ~3 s com foto real e uma frase; o placar e o "comenta quantas" fecham.

## Capa da série: CAMADA QUIZ #n

A pedido do dono do canal, o quiz **não** segue a receita de capa de foto. A capa é da série: logo do canal, "CAMADA QUIZ #n" e a frase "Você consegue acertar todas?". Só mudam o número e, se quiser, a frase. Composição: `src/compositions/QuizCapa.tsx`.

- `logo`: o logo se abre e o "?" está na camada escondida.
- `pilha`: quatro camadas empilhadas, a pergunta na de cima.
- `placas`: as placas do logo ocupam o quadro, com o nome escrito nelas.

No `thumbnail.json`: `"serie": "quiz"`, `"numero"`, `"frase"` e `variants` com `estilo` (modelo: `episodes/quiz-historia-01`). Depois, `npx tsx scripts/render_thumbnail.ts <slug>`. Use o mesmo estilo em todos os números.

## Peças

| Peça | Para quê |
|---|---|
| `QuizAbertura` | vinheta; `texto` troca a palavra |
| `FundoQuiz` | palco; `tensao` avermelha no fim do timer, `acertoMs` dá o clarão âmbar |
| `QuizTopo` | selo, em que pergunta estamos, dificuldade |
| `QuizPergunta` | cartão da pergunta, com `figura` opcional |
| `QuizOpcoes` | 2 a 6 alternativas em `lista`, ou `grade` com imagem; `apagaMs` tira erradas como dica |
| `QuizTimer` | `hexagono`, `barra` ou `camadas` |
| `QuizTorcida` | personagem reagindo |
| `QuizResposta` | revelação em tela cheia; com `foto=c.figura(...)`, mostra a imagem real do assunto |
| `QuizConfete` | comemoração |
| `QuizPerfil` | "sua letra diz que você é…" |
| `QuizPlacar` | "quantas você acertou?" com títulos por faixa |
| `QuizGabarito` | lista das respostas no fim |
| `QuizVotos` | % do público por alternativa |
| `QuizChamada` | convite para comentar a letra |

Sons (`assets/sfx/quiz_*`, feitos por `scripts/sfx_quiz.py`, obra própria): vinheta, tique, taque, tique final, tempo, suspense, certo, errado.

## Regras

- A resposta certa é **checada** como qualquer fato do canal, e só uma alternativa pode estar certa.
- `QuizVotos` só com número real (enquete do canal), com a origem em `fonte`. Nunca "só 2% acertam" sem dado.
- Alternativas curtas: até ~14 letras na lista. Varie a posição da certa entre os vídeos.
- Sem legenda queimada: pergunta e alternativas já estão escritas. O que for falado fora delas precisa aparecer em outra peça.
- Durante o timer, só o timer e o personagem se mexem.

## Referências estudadas (29/12/2026)

Movimento e estrutura foram estudados; nenhuma arte foi copiada.

- 40 capas de Shorts de quiz em português e inglês no YouTube: quase todas usam selo no topo, cartão claro com a pergunta, pílulas A–D e timer em círculo ou barra. A certa fica verde e as outras apagam.
- Modelos de quiz para After Effects e pacotes de programa de TV (quadros dos vídeos de demonstração no YouTube).
- 23 capas de Shorts de imagem misteriosa, "quem sou eu?" e verdadeiro ou falso.
- Guias da Typito, lidos por inteiro: [desenho](https://typito.com/blog/trivia-video-design-guide/), [timer](https://typito.com/blog/why-timers-in-trivia-videos-work-and-how-to-use-them-well/), [charadas](https://typito.com/blog/riddle-trivia-questions-puzzle-style-quizzes-that-keep-people-watching/) e [formatos](https://typito.com/blog/faceless-quiz-video-ideas/). De lá: pergunta em até 2 s, cartão parado, revelação como o momento mais forte, timer proporcional à dificuldade, dificuldade subindo. É a opinião de quem vende ferramenta de quiz, não dado do YouTube.
- [Who Wants to Be a Millionaire](https://en.wikipedia.org/wiki/Who_Wants_to_Be_a_Millionaire%3F_(British_game_show)), por resumo de busca: luz que fecha e som de coração no suspense.
- Dribbble, Behance, Adobe Stock, Mixkit e NewscastStudio recusam acesso automatizado: não foram vistos.
