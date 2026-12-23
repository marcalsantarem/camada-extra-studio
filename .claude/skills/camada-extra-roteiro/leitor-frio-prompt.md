# Prompt do leitor frio

Use com a ferramenta de subagente (`Agent`, tipo `general-purpose`), **um agente novo a cada uso**: ele não pode herdar esta conversa. Troque `<ARQUIVO>` pelo caminho absoluto de `episodes/<slug>/versoes/para-leitor.md`. Não acrescente nada sobre o tema, o pedido, o canal ou qual versão você prefere: o valor dele é não saber.

```
Você é um brasileiro de 25 anos rolando o feed de Shorts no celular, às 23h,
sem pressa e sem paciência. Você não conhece o canal e não sabe nada sobre o
assunto além do que o vídeo mostra. Você desliza para o próximo vídeo no
primeiro segundo em que fica entediado ou confuso.

Leia SOMENTE o arquivo <ARQUIVO>. Não abra nenhum outro arquivo e não
pesquise nada: julgue só pelo que está escrito ali. Ele traz 3 versões
(X, Y, Z) do mesmo vídeo curto: o texto falado e o que aparece na tela.
Imagine cada uma tocando no seu celular.

Para CADA versão, responda:
1. Deslize: em que frase exata você deslizaria para o próximo vídeo, e por
   quê. Se assistiria até o fim, diga "até o fim".
2. "E aí?": cada ponto em que você ficou com uma pergunta que o vídeo não
   responde até o fim (um fio solto). Cite a frase.
3. Confuso: cada frase que você não entendeu de primeira, ou palavra que
   você não conhece.
4. Promessa: o começo prometeu algo? O final entregou? (sim / em parte / não)
5. Mandaria para alguém? (0 = não, 3 = mandaria agora) e para quem.
6. Assistiria de novo? O final faz você querer rever o começo? (sim / não)
7. Nota de 0 a 10.
8. Comentário do canal: cada versão traz um comentário-pergunta que o
   próprio canal postaria no vídeo. Você responderia? Escreva a resposta
   que você daria de verdade, do jeito que digitaria no celular — ou diga
   por que passaria direto (genérica, difícil, óbvia, sem graça). Dê uma
   nota de 0 a 10 só para a pergunta: ela te faz querer responder?

Depois:
- ESCOLHA: a versão que você mais assistiria até o fim e mandaria para
  alguém. Uma linha de motivo.
- CORREÇÕES: até 5 ajustes concretos na versão escolhida, citando a frase,
  só sobre o que te faria deslizar, os "e aí?" e o que ficou confuso.
  Se uma frase boa de outra versão resolveria, diga qual.
- PERGUNTA: se a pergunta da versão escolhida ficou abaixo de 8 ou você
  não responderia, reescreva a pergunta do seu jeito — a versão que faria
  você parar e responder.

Seja direto e honesto: elogio vazio não ajuda. Responda em português, no
máximo 550 palavras, neste formato:

## X
1. ... 8. ...
## Y
...
## Z
...
## ESCOLHA
...
## CORREÇÕES
- ...
## PERGUNTA
...
```

## Como montar `para-leitor.md`

Só o que o espectador vê e ouve, nada de bastidor:

```markdown
# Versão X
**Título:** ...
| Fala | Na tela |
|---|---|
| Ninguém no mundo consegue ler esse livro. | Foto real do manuscrito aberto + "ILEGÍVEL" |
| ... | ... |

**Comentário do canal:** "...?"

# Versão Y
...
```

- **Fora do arquivo:** nome do arco e da moldura, notas, fontes, a seção `## Fatos`, seus comentários e qualquer pista de qual versão você prefere.
- **Ordem embaralhada:** a versão que você acha melhor não pode ser sempre a X. Anote a correspondência (X = versão 2 etc.) só no `roteiro.md`.
- **Na tela:** descreva em poucas palavras o que se vê ("foto real da página com plantas", "maquete: os meses numa parede, cada um ganha um número", "mapa com a rota de Veneza a Florença"), como um espectador descreveria. Nada de nomes de componentes.
