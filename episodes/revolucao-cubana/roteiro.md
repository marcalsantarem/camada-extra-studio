# 82 homens num barco para 12: a história da Revolução Cubana — [ + HISTÓRIA ]
slug: revolucao-cubana · variant: padrao · arco: cronologico · moldura: nenhuma · duração: 74.3s · palavras: 176

| # | Bloco | Texto falado | Função | Na tela (mudo) | Tipo | Visual | Som | Imagem (query) |
|---|---|---|---|---|---|---|---|---|
| 1 | GANCHO | Oitenta e dois homens num barco para doze... | P | "82 EM 12" / rótulo "LOTAÇÃO: 12" | FOTO + OVERLAY | Iate *Granma* em zoom firme + `EscureceFoco` + `RotuloFio` ("82 HOMENS", sub "LOTAÇÃO: 12") | impacto + corte_ar | `Granma yacht Havana Museum of the Revolution` |
| 2 | GANCHO | para derrubar um exército inteiro. | P | "REVOLUÇÃO CUBANA" / ilha de Cuba | FOTO + OVERLAY | Foto de satélite `ilha` (NASA) + `FluxoTraco` em boil vermelho apontando para a ilha | passagem + giz | `Cuba Nasa satellite image` |
| 3 | HISTÓRIA | A Revolução Cubana começa em dez de março de 1952. | E | "1952" / "10 DE MARÇO" | MOTION (`AnoGigante`) | `AnoGigante` ("1952", "10 de março — golpe em Cuba") com `boil="paper"` e foto de Batista | impacto + papel | `Fulgencio Batista 1938 Library of Congress` |
| 4 | HISTÓRIA | Fulgencio Batista dá um golpe, cancela as eleições e vira ditador. | E | "ELEIÇÕES CANCELADAS" / sinal `Proibido` | FOTO + OVERLAY | Coletiva do golpe de 10/03/1952 (`batista_golpe`) + `EscureceFoco` + `Proibido` vermelho + `RotuloFio` ("BATISTA") | carimbo + giz | `Fulgencio Batista Coup d'etat Camp Columbia 10-Mar-1952` |
| 5 | HISTÓRIA | Um jovem advogado, Fidel Castro, tenta derrubá-lo na Justiça. O pedido vai para o lixo. | E/D | "AÇÃO CONTRA O GOLPE" amassada na lixeira | MOTION (`AmassarLixeira`) | `AmassarLixeira` (`reconstruction=True`, `boil="paper"`, `amassaMs` sincronizado em "lixo", rótulo "ARQUIVADO") | papel + impacto | — |
| 6 | HISTÓRIA | Em vinte e seis de julho de 1953, Fidel ataca o Quartel Moncada. | E | "26 JUL 1953" / "QUARTEL MONCADA" | FOTO (`contraste`) | Fidel preso após o ataque a Moncada (`moncada`), aproximação lenta | passagem + obturador | `Fidel Castro under arrest after the Moncada attack 1953` |
| 7 | HISTÓRIA | Dá tudo errado: vai preso, condenado a quinze anos. | E | "15 ANOS" / carimbo "PRESO" | MOTION (`NumeroNoticia` + `Carimbo`) | `NumeroNoticia` até 15 ("anos de prisão") + `Carimbo` ("PRESO", `boil="ink"`) | carimbo | — |
| 8 | HISTÓRIA | Mas sai anistiado em 1955, vai ao México e conhece um médico argentino: Che Guevara. | E/D | "MÉXICO, 1955" / rasgo revela Che Guevara | MOTION (`JanelaRasgada`) | `JanelaRasgada` rasga `moncada` para revelar `che` no centro, em stop-motion 10 qps | papel + toque | `Che Guevara Santa Clara January 1959` |
| 9 | HISTÓRIA | Em dezembro de 1956, voltam no iate Granma, aquele barco para doze. | E/D | "DEZ 1956" / rota Tuxpan → Cuba | MOTION (`Mapa`) | `Mapa` digital inclinado (Golfo do México → Playa Las Coloradas) com rota de navio | passagem | — |
| 10 | HISTÓRIA | Encalham no mangue, sofrem emboscada, e cerca de vinte chegam à Sierra Maestra. | E/D | "82 → ~20" / "SIERRA MAESTRA" | FOTO + OVERLAY | `sierra` (guerrilheiros na Sierra Maestra) + `RotuloFio` ("~20 SOBREVIVENTES") | impacto + giz | `Fidel Castro and his men in the Sierra Maestra` |
| 11 | HISTÓRIA | Batista chega a anunciar que Fidel morreu. | P | "BATISTA: 'FIDEL MORREU'" | FOTO (`noite_duotone`) + OVERLAY | `batista` em `look="noite_duotone"` + `EscureceFoco` + `RotuloFio` ("BOATO OFICIAL") | toque | `Fulgencio Batista 1938 Library of Congress` |
| 12 | VIRADA | Espera: acabou? Não. | P | "ESPERA: ACABOU?" | MOTION (`Manchete`) | **Corte para SILÊNCIO na trilha (`bgmParts`)** + `Manchete` com `boil="type"` | impacto | — |
| 13 | VIRADA | Nas montanhas, criam a Rádio Rebelde e ganham apoio nas cidades. | E | "RÁDIO REBELDE — 1958" | MOTION (`Descasca`) + OVERLAY | `Descasca` descasca `batista` para revelar `sierra` + `Espectro` de ondas de rádio | papel + toque | `Fidel Castro and his men in the Sierra Maestra` |
| 14 | VIRADA | Em 1958, os Estados Unidos suspendem armas para Batista. | E | "MAR 1958 — EMBARGO DE ARMAS" | MOTION (`Mapa` + `Proibido`) | `Mapa` EUA + Cuba com rota cortada por `Proibido` em boil | carimbo | — |
| 15 | VIRADA | No fim de dezembro, Che descarrila um trem blindado com um trator e toma Santa Clara. | E/D | "SANTA CLARA" / "TREM BLINDADO" | FOTO (`noite_duotone`) + OVERLAY | `trem` (Memorial do Trem Blindado) + `FluxoTraco` + `RotuloFio` ("TREM BLINDADO") | impacto + corte_ar | `Tren Blindado memorial in Santa Clara` |
| 16 | DESFECHO | Menos de doze horas depois, em primeiro de janeiro de 1959, Batista foge de avião. | E | "1º JAN 1959" / "BATISTA FOGE" | MOTION (`Mapa`) | Rota aérea Havana → República Dominicana (`icone="aviao"`) | passagem | — |
| 17 | DESFECHO | No dia oito, Fidel entra em Havana, | E | **"1959"** gigante atrás de Fidel (2,5D) | PORTRAIT (`palavraCamada`) | `PortraitScene` 2,5D de `fidel59` com **`palavraCamada: "1959"`** entre o fundo e o sujeito recortado | impacto | `Fidel Castro Montreal 1959 1` |
| 18 | DESFECHO | e o barco de doze | E | "8 JAN 1959 — HAVANA" | FOTO (`contraste`) | Foto clássica de Luis Korda (`havana59`: Fidel e Camilo Cienfuegos entrando em Havana) | obturador | `Luis Korda 02 Fidel Castro Camilo Cienfuegos Havana 1959` |
| 19 | PUNCHLINE | muda a Guerra Fria. | P | "O BARCO PARA 12" (loop) | FOTO + OVERLAY | Volta ao iate `granma` com `RotuloFio` ("82 EM 12 / MUDOU A GUERRA FRIA") fechando o loop com a cena 1 | impacto | `Granma yacht Havana Museum of the Revolution` |

## Embalagem
Veja `embalagem.md`: foco no contraste concreto "82 homens num barco para 12" + ano gigante `1959` atrás de Fidel em 2,5D.

## Ganchos
| Candidato | Mecanismo | Nota (0–12) |
|---|---|---|
| "Oitenta e dois homens num barco para doze... para derrubar um exército inteiro." | Contraste numérico absurdo + imagem literal imediata | **11/12** |
| "Um advogado perdeu um processo na Justiça e, sete anos depois, derrubou um ditador." | Resultado primeiro | 9/12 |
| "Em 1958, um trator derrubou um trem blindado e acabou com uma ditadura em 12 horas." | Detalhe tático específico | 9/12 |
| "Como Fidel Castro chegou ao poder em Cuba?" | Pergunta genérica de aula | 4/12 |
| "Você sabia que a Revolução Cubana começou em 1953?" | Clichê "você sabia" | 2/12 |

**Escolhido:** *"Oitenta e dois homens num barco para doze... para derrubar um exército inteiro."* — concreto, 100% verdadeiro, visual literal nos primeiros 2 s e permite loop perfeito na frase final.

## Por que compartilhar
Contraste inacreditável e fácil de contar na mesa do café: uma revolução que mudou a Guerra Fria começou com um processo arquivado, um ataque fracassado e 82 homens espremidos num iate feito para 12.

## Gancho de comentário
Candidatos:
1. "Se o Granma tivesse afundado naquela travessia de 1956, como você acha que seria a Guerra Fria nas Américas? ⛵"
2. "Qual virada foi mais improvável: escapar com ~20 homens na serra ou descarrilar um trem blindado com um trator? 🚂"

**Escolhido (vai para `comentario.txt`):** *"Se o Granma tivesse afundado naquela travessia de 1956, como você acha que seria a Guerra Fria nas Américas? ⛵"*

## Fatos
- Todas as datas, números e causalidades estão ancoradas em `fatos.json` com trechos literais da Wikipédia.
- Nota de consenso: o número exato de sobreviventes do *Granma* que se reagruparam na Sierra Maestra varia entre 16, 19 e 22 conforme o historiador; por isso o roteiro diz **"cerca de vinte sobreviventes"**, fiel ao consenso sem cravar número disputado.
- Trilha por partes (`bgmParts`): `bgm_mystery` (tensão até "Fidel morreu") → **`silencio`** (2,2 s no pivô "Espera: acabou? Não.") → `bgm_quirky` a partir de `81.5s` (melhor janela contínua de 25 s medida por `scripts/ouvir_trilha.py`).

## Versões
- A (cronológica pelo contraste do *Granma* 82 em 12, arco `cronologico`, escolhida): amarra toda a linha do tempo de 1952 a 1959 sem perder o fio e fecha em loop no barco.
- B (`fim_primeiro` começando pela fuga de Batista em 1º/01/1959 às 3h): forte no início, mas perdia ritmo ao voltar 7 anos no meio de 73 s.
- C (`investigacao` pelo episódio do trem blindado de Santa Clara): boa cena única, mas deixava 1952–1957 subexplicados para quem pediu a história completa da Revolução Cubana.
- Nota: revisão fria feita localmente sem subagente externo nesta sessão (sinalizado para nova checagem antes da publicação).

## Mudanças na montagem final
- Cenas 1 e 19: a foto do iate Granma não pôde ser baixada; entrou uma maquete do barco com 82 bonecos (12 em âmbar, 70 em vermelho) e a placa "LOTAÇÃO: 12".
- Sierra Maestra em cartão, para mostrar o grupo inteiro; Rádio Rebelde e Havana sem título sobre os rostos.
