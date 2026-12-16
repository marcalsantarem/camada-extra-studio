# Por que julho tem esse nome? — [ + HISTÓRIA ]
slug: mes-de-julho · hostVariant: soldado_romano · estrutura: antes_depois · duração alvo: 20s · palavras: 55

| # | Bloco | Texto falado | Função | Na tela (mudo) | Tipo | Visual (hostVariant / expression / movement + motion) | SFX | B-roll (query) |
|---|---|---|---|---|---|---|---|---|
| 1 | GANCHO | Julho já teve nome de número… e mudou por causa de um assassinato. | P | `before_after`: "MÊS 5: QUINTILIS" → "JULHO" + carimbo "44 a.C." | 3D | Palco 3D (`stage`): explicador `padrao` (`curioso` → `chocado`, `parado` → `apontando`) + `before_after` | pop_in, vine_boom_soft | — |
| 2 | CONTEXTO | Em Roma, o ano começava em março. Por isso o quinto mês chamava Quintílis. | E | `[ ROMA · CALENDÁRIO ]` + `flow_nodes`: "MARÇO (1)" → "QUINTÍLIS (5)" | BROLL+HOST | Foto real do calendário romano (*Fasti Antiates Maiores*) com destaque `lens` + `hostOverlay` `soldado_romano` (`apontando`, `curioso`) | camera_click, pop_in | `Fasti Antiates Maiores Roman calendar` |
| 3 | VIRADA | Em quarenta e seis antes de Cristo, Júlio César reformou o calendário. Dois anos depois, foi assassinado. | E | `year_counter` 46 → 44 a.C. + carimbo "ASSASSINADO" | BROLL+HOST | Foto real do busto de Júlio César (*Tusculum portrait*) com destaque `circle` + `hostOverlay` `soldado_romano` (`chocado`, `segurando`) | whoosh_fast, camera_click, stamp_hit | `Julius Caesar Tusculum portrait` |
| 4 | PUNCHLINE / LOOP | O Senado homenageou César dando o nome dele ao mês em que nasceu: Iúlius, julho. E deixou o número cinco pra trás. | D | `layer_stack`: "QUINTÍLIS (5º)" / "IÚLIUS (CÉSAR)" / "JULHO" | 3D | Rua/arena romana 3D (`field` com colunas `shape`): explicador `soldado_romano` (`neutro` → `pulando`) + `layer_stack` + fechamento discreto | whoosh_heavy, ding_idea | — |

## Ganchos
| Candidato | Mecanismo | Nota (0–12) |
|---|---|---|
| Você sabia que julho se chamava Quintílis? | Curiosidade fraca ("Você sabia") | 4 |
| Júlio César mudou o seu calendário. | Afirmação genérica sem lacuna | 6 |
| Por que julho não tem nome de número como dezembro? | Pergunta boa, mas longa para 3s | 9 |
| O quinto mês do ano mudou de nome depois de um crime. | Lacuna de curiosidade, mas vago ("quinto mês") | 9 |
| **Julho já teve nome de número… e mudou por causa de um assassinato.** | Contraste + risco/crime + imagem literal em <3s | **12** |
| Antes de 44 a.C., ninguém dizia julho. | Data primeiro, menos impacto imediato | 8 |

**Escolhido:** *"Julho já teve nome de número… e mudou por causa de um assassinato."* — Abre uma lacuna dupla (nome de número + assassinato) em 12 palavras (~3s) com imagem literal imediata (`QUINTILIS → JULHO`).

## Por que compartilhar
"Fato rápido para contar na mesa": quase todo mundo já estranhou setembro/outubro/novembro/dezembro, mas poucos sabem que julho era o número 5 e mudou após a morte de Júlio César.

## Fatos (verificáveis)
- No calendário romano pré-juliano, o ano começava em março (*Martius*); o 5º mês chamava-se **Quintilis** (do latim *quintus*, "quinto"), assim como *Sextilis* (6º), *September* (7º), *October* (8º), *November* (9º) e *December* (10º).
- Em **46 a.C.**, **Júlio César** implementou a reforma do calendário romano (calendário juliano, em vigor a partir de 45 a.C.).
- Após o assassinato de Júlio César em **15 de março de 44 a.C.**, o Senado Romano (por lei proposta por Marco Antônio) renomeou *Quintilis* para **Iulius** (Julho) em homenagem ao mês de nascimento de César (12 ou 13 de julho de 100 a.C.).
- Desfecho fechado: o novo nome permaneceu definitivamente no calendário juliano e depois no calendário gregoriano (1582) que usamos hoje.
