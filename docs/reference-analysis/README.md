# Evidências da Fase 2

- `*_Fixation.jpg` etc.: contact sheets a 1 fps (60 quadros) de cada referência.
- `transicao_*.jpg`: tiras a 8 fps mostrando como a cena troca por movimento de câmera.
- `metrics.json`: duração, loudness, momentos de mudança de enquadramento e legendas lidas por OCR (texto bruto, com ruído).

## Reanálise de qualidade (dez/2026): por que as referências são muito superiores

Tiras: `qualidade_*.jpg` (1 quadro a cada 6,5s). A primeira análise mediu ritmo, áudio e legendas, e isso nós já acompanhamos. O abismo está na **imagem** e na **encenação**.

| Aspecto | Referências | Camada Extra hoje |
|---|---|---|
| Cenários | Um cenário próprio por história, cheio de detalhe: convés de navio, ilha com forte, varanda com lampião, sala com papel de parede, aeroporto com painel de partidas, estrada com plantação e cerca. Texturas (madeira, pedra, grama alta), vegetação rica e água. | 6 cenários genéricos feitos de formas básicas: chão liso, caixas, cilindros. |
| Objetos de cena | Contam a piada sozinhos: caixote "CARCASS – KEEP FROM FLAME", baú "SHOT", contas "FINAL NOTICE" na mesa, placa "WILL FLY FOR FOOD", painel "DEPARTURES". O texto aparece **dentro do mundo**. | Placas genéricas e cubos com rosto. |
| Luz e atmosfera | Hora do dia com intenção: pôr do sol roxo, neve à noite com janelas quentes, chuva com reflexos, raios de luz, desfoque de fundo, fumaça e nuvens volumosas. Correção de cor forte. | Luz chapada, céu em gradiente e névoa simples. |
| Personagens | Mesmo traço Stick-Bean, mas com roupa (listras, colete, gola, distintivo), cabelo, chapéus variados, sombreamento e luz no corpo. Sentam, seguram objetos (bala de canhão, pá, lampião, xícara), dirigem, entram no cenário. | Corpo cápsula de cor única, 9 ações, sem segurar objetos de verdade, nunca sentados. |
| Câmera | Grande variedade: plano geral de cenário, ponto de vista do personagem (de dentro do carro, atrás do canhão), corte em camadas (túmulo embaixo da terra), tela dividida (Nova York × Tóquio), prancheta técnica ("TELEPORT MK II – CLASSIFIED"). | Plano médio ou fechado num chão vazio, com whips. |
| Profundidade | Primeiro plano, meio e fundo sempre ocupados: objetos à frente, ação no meio, cenário ao fundo. | Personagem no meio de um vazio. |

Conclusão: o ganho não vem de ajustar parâmetros do motor atual. Vem de (1) **biblioteca de cenários e objetos 3D de verdade**, (2) **iluminação/pós-processamento** e (3) **personagens mais ricos que interagem com objetos**. E cada episódio precisa de um cenário próprio montado para a história, não de um cenário de catálogo.
